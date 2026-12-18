"""Gemini API service for contextual evaluation, hints, follow-ups, and final report generation.
Gracefully falls back to deterministic heuristic evaluation if GEMINI_API_KEY is not configured or API fails.
"""
import json
import re
from typing import Dict, Any, List, Optional
import httpx
from app.core.config import settings


def _call_gemini_json(prompt: str) -> Optional[Dict[str, Any]]:
    if not settings.gemini_api_key or settings.gemini_api_key == "your_gemini_api_key_here":
        return None

    url = (
        f"https://generativelanguage.googleapis.com/v1beta/models/"
        f"{settings.gemini_model}:generateContent?key={settings.gemini_api_key}"
    )
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": 0.4,
            "responseMimeType": "application/json",
        },
    }
    try:
        with httpx.Client(timeout=20.0) as client:
            resp = client.post(url, json=payload)
            resp.raise_for_status()
            data = resp.json()
            text = data["candidates"][0]["content"]["parts"][0]["text"]
            return json.loads(text)
    except Exception:
        return None


def evaluate_answer(
    question: str,
    answer: str,
    expected_points: List[str],
    sample_answer: str,
    difficulty: str,
    category: str,
    history: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """Evaluate a candidate's answer contextually using Gemini AI, with heuristic fallback."""
    trimmed = (answer or "").strip()
    if len(trimmed) < 5:
        return {
            "technical_score": 15,
            "communication_score": 25,
            "confidence_score": 20,
            "is_correct": False,
            "feedback": "Your answer was very brief. Try explaining the core concept and giving a quick example.",
            "strengths": ["Attempted to respond"],
            "missing_points": expected_points[:4],
            "follow_up": f"Would you like to give an example related to {category}?",
            "suggested_answer": sample_answer,
            "used_ai": False,
        }

    prompt = f"""You are a senior HCL Technologies .NET Developer technical interviewer.
Evaluate this candidate's answer constructively in simple, clear English.
Category: {category}
Difficulty: {difficulty}
Question: {question}
Key expected concepts: {', '.join(expected_points)}
Reference answer: {sample_answer}
Previous turns count: {len(history)}
Candidate answer: {trimmed}

Return strict JSON with keys:
- technical_score (int 0-100)
- communication_score (int 0-100)
- confidence_score (int 0-100)
- is_correct (bool)
- feedback (string, 2-3 constructive sentences)
- strengths (list of 1-3 short strings)
- missing_points (list of 0-4 short strings)
- follow_up (string, concise relevant follow-up question or empty string)
- suggested_answer (string, concise ideal answer with example)
"""
    ai_result = _call_gemini_json(prompt)
    if ai_result and "technical_score" in ai_result:
        ai_result["used_ai"] = True
        return ai_result

    # Deterministic fallback when Gemini key is absent
    lower = trimmed.lower()
    words = re.findall(r"\b\w+\b", lower)
    hits = [kw for kw in expected_points if kw.lower() in lower]
    misses = [kw for kw in expected_points if kw.lower() not in lower]

    coverage = (len(hits) / max(len(expected_points), 1))
    length_bonus = min(20, len(words) // 3)
    tech_score = min(96, int(coverage * 78 + length_bonus))
    comm_score = min(95, 50 + min(30, len(words)) + (10 if "." in trimmed else 0))
    fillers = sum(lower.count(f) for f in [" um ", " uh ", " maybe ", " i guess ", " not sure "])
    conf_score = max(35, min(95, 72 + (10 if len(words) >= 20 else -8) - fillers * 8))

    is_correct = tech_score >= 60
    feedback = (
        f"Good explanation covering {', '.join(hits[:3])}. "
        if hits
        else "You shared a starting idea, though key technical terms were missing. "
    )
    if misses:
        feedback += f"To make this stronger for an HCL .NET interview, also mention {', '.join(misses[:3])}."
    else:
        feedback += "Strong structure—adding a brief production example makes it stand out."

    return {
        "technical_score": tech_score,
        "communication_score": comm_score,
        "confidence_score": conf_score,
        "is_correct": is_correct,
        "feedback": feedback,
        "strengths": [f"Mentioned {h}" for h in hits[:3]] or ["Clear attempt at explaining the topic"],
        "missing_points": misses[:4],
        "follow_up": f"Can you share a real-world example of how you'd apply {misses[0] if misses else category} in a .NET API?",
        "suggested_answer": sample_answer,
        "used_ai": False,
    }


def generate_final_report(transcript: List[Dict[str, Any]], difficulty: str) -> Dict[str, Any]:
    """Generate a comprehensive post-interview evaluation report."""
    answered = [t for t in transcript if t.get("evaluation")]
    if not answered:
        return {
            "technical_score": 0,
            "communication_score": 0,
            "confidence_score": 0,
            "problem_solving_score": 0,
            "accuracy": 0,
            "correct_count": 0,
            "incorrect_count": 0,
            "weak_topics": [],
            "recommendations": ["Complete at least one question to generate personalized feedback."],
        }

    avg_tech = round(sum(t["evaluation"]["technical_score"] for t in answered) / len(answered))
    avg_comm = round(sum(t["evaluation"]["communication_score"] for t in answered) / len(answered))
    avg_conf = round(sum(t["evaluation"]["confidence_score"] for t in answered) / len(answered))
    correct_count = sum(1 for t in answered if t["evaluation"]["is_correct"])
    incorrect_count = len(answered) - correct_count
    accuracy = round((correct_count / len(answered)) * 100)

    ps_items = [
        t["evaluation"]["technical_score"]
        for t in answered
        if "Problem Solving" in t.get("category", "") or "SQL" in t.get("category", "")
    ]
    problem_solving = round(sum(ps_items) / len(ps_items)) if ps_items else avg_tech

    topic_scores: Dict[str, List[int]] = {}
    for t in answered:
        cat = t.get("category", "General")
        topic_scores.setdefault(cat, []).append(t["evaluation"]["technical_score"])

    weak_topics = [
        cat for cat, scores in topic_scores.items()
        if (sum(scores) / len(scores)) < 68
    ]

    recommendations = []
    if weak_topics:
        recommendations.append(f"Prioritize revision on: {', '.join(weak_topics)}.")
    if avg_comm < 70:
        recommendations.append("Structure answers as: Definition -> How it works -> Practical .NET example.")
    if avg_conf < 70:
        recommendations.append("Practice answering aloud with a 60-second timer to reduce hesitation.")
    recommendations.append(f"When you consistently score 75%+ on {difficulty}, advance to the next difficulty tier.")

    return {
        "technical_score": avg_tech,
        "communication_score": avg_comm,
        "confidence_score": avg_conf,
        "problem_solving_score": problem_solving,
        "accuracy": accuracy,
        "correct_count": correct_count,
        "incorrect_count": incorrect_count,
        "weak_topics": weak_topics,
        "recommendations": recommendations,
    }
