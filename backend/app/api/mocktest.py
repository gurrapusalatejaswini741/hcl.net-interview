"""Mock test generation and grading endpoints."""
import json
import uuid
import random
from datetime import datetime, timezone
from typing import Dict, List, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.db.database import get_db

router = APIRouter(prefix="/api/mocktest", tags=["Mock Test"])


class StartMockTestRequest(BaseModel):
    mode: str = "Quick"  # Topic | Full | Quick
    topic: Optional[str] = None
    count: Optional[int] = None


class SubmitMockTestRequest(BaseModel):
    mode: str
    topic: Optional[str] = None
    question_ids: List[str]
    answers: Dict[str, List[int]]
    time_taken_seconds: int = 0


@router.post("/start")
def start_mock_test(req: StartMockTestRequest):
    with get_db() as conn:
        rows = conn.execute("SELECT * FROM mock_questions").fetchall()

    pool = [dict(r) for r in rows]
    if req.mode == "Topic" and req.topic:
        pool = [q for q in pool if q["category"] == req.topic]
        if not pool:
            raise HTTPException(status_code=404, detail="No questions found for selected topic.")

    random.shuffle(pool)
    target = req.count or (30 if req.mode == "Full" else (10 if req.mode == "Quick" else len(pool)))
    selected = pool[:target]

    public_questions = [
        {
            "id": q["id"],
            "category": q["category"],
            "difficulty": q["difficulty"],
            "qtype": q["qtype"],
            "question": q["question"],
            "code": q["code"],
            "options": json.loads(q["options"]),
        }
        for q in selected
    ]

    duration_minutes = 30 if req.mode == "Full" else (10 if req.mode == "Quick" else max(5, len(public_questions)))
    return {
        "mode": req.mode,
        "topic": req.topic,
        "duration_seconds": duration_minutes * 60,
        "questions": public_questions,
    }


@router.post("/submit")
def submit_mock_test(req: SubmitMockTestRequest):
    with get_db() as conn:
        placeholders = ",".join("?" for _ in req.question_ids)
        rows = conn.execute(
            f"SELECT * FROM mock_questions WHERE id IN ({placeholders})",
            tuple(req.question_ids),
        ).fetchall()

    q_map = {r["id"]: dict(r) for r in rows}
    correct = 0
    incorrect = 0
    unanswered = 0
    topic_stats: Dict[str, Dict[str, int]] = {}
    details = []

    for qid in req.question_ids:
        q = q_map.get(qid)
        if not q:
            continue
        expected = sorted(json.loads(q["correct_indices"]))
        given = sorted(req.answers.get(qid, []))
        cat = q["category"]
        topic_stats.setdefault(cat, {"total": 0, "correct": 0})
        topic_stats[cat]["total"] += 1

        if not given:
            status = "unanswered"
            unanswered += 1
        elif given == expected:
            status = "correct"
            correct += 1
            topic_stats[cat]["correct"] += 1
        else:
            status = "incorrect"
            incorrect += 1

        details.append({
            "id": qid,
            "category": cat,
            "question": q["question"],
            "options": json.loads(q["options"]),
            "selected": given,
            "correct_indices": expected,
            "status": status,
            "explanation": q["explanation"],
        })

    total = len(details)
    percentage = round((correct / total) * 100, 1) if total else 0.0
    result_id = str(uuid.uuid4())
    now = datetime.now(timezone.utc).isoformat()

    with get_db() as conn:
        conn.execute(
            """INSERT INTO mock_test_results
               (id, created_at, mode, topic, total_questions, correct_count, incorrect_count,
                unanswered_count, percentage, time_taken_seconds, topic_breakdown, answers)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                result_id,
                now,
                req.mode,
                req.topic,
                total,
                correct,
                incorrect,
                unanswered,
                percentage,
                req.time_taken_seconds,
                json.dumps(topic_stats),
                json.dumps(req.answers),
            ),
        )

    weak_topics = [
        cat for cat, s in topic_stats.items()
        if s["total"] > 0 and (s["correct"] / s["total"]) < 0.6
    ]

    return {
        "result_id": result_id,
        "total_questions": total,
        "correct_count": correct,
        "incorrect_count": incorrect,
        "unanswered_count": unanswered,
        "percentage": percentage,
        "time_taken_seconds": req.time_taken_seconds,
        "topic_breakdown": topic_stats,
        "weak_topics": weak_topics,
        "details": details,
    }
