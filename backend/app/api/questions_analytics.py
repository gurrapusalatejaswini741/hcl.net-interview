"""Filterable question bank and dashboard analytics endpoints."""
import json
from typing import Optional
from fastapi import APIRouter
from app.db.database import get_db

questions_router = APIRouter(prefix="/api/questions", tags=["Question Bank"])
analytics_router = APIRouter(prefix="/api/analytics", tags=["Analytics"])


@questions_router.get("")
def list_questions(category: Optional[str] = None, difficulty: Optional[str] = None, search: Optional[str] = None):
    query = "SELECT * FROM interview_questions WHERE 1=1"
    params = []
    if category:
        query += " AND category = ?"
        params.append(category)
    if difficulty:
        query += " AND difficulty = ?"
        params.append(difficulty)
    if search:
        query += " AND (LOWER(question) LIKE ? OR LOWER(sample_answer) LIKE ?)"
        term = f"%{search.lower()}%"
        params.extend([term, term])

    with get_db() as conn:
        rows = conn.execute(query, tuple(params)).fetchall()

    return {
        "count": len(rows),
        "items": [
            {
                "id": r["id"],
                "category": r["category"],
                "difficulty": r["difficulty"],
                "question": r["question"],
                "sample_answer": r["sample_answer"],
                "hint": r["hint"],
            }
            for r in rows
        ],
    }


@analytics_router.get("/dashboard")
def get_dashboard_analytics():
    with get_db() as conn:
        interviews = conn.execute(
            "SELECT * FROM interview_sessions WHERE status = 'completed' ORDER BY created_at DESC"
        ).fetchall()
        tests = conn.execute(
            "SELECT * FROM mock_test_results ORDER BY created_at DESC"
        ).fetchall()

    interview_scores = []
    weak_counts = {}
    for r in interviews:
        if r["report"]:
            rep = json.loads(r["report"])
            interview_scores.append(rep.get("technical_score", 0))
            for t in rep.get("weak_topics", []):
                weak_counts[t] = weak_counts.get(t, 0) + 1

    test_scores = [r["percentage"] for r in tests]
    avg_mock = round(sum(test_scores) / len(test_scores), 1) if test_scores else 0.0
    best_score = max(interview_scores + test_scores) if (interview_scores or test_scores) else 0.0

    recent = []
    for r in interviews[:5]:
        rep = json.loads(r["report"]) if r["report"] else {}
        recent.append({
            "type": "Voice Interview",
            "title": f"{r['mode']} ({r['difficulty']})",
            "score": rep.get("technical_score", 0),
            "date": r["created_at"],
        })
    for r in tests[:5]:
        recent.append({
            "type": "Mock Test",
            "title": f"{r['mode']}" + (f" - {r['topic']}" if r["topic"] else ""),
            "score": r["percentage"],
            "date": r["created_at"],
        })
    recent.sort(key=lambda x: x["date"], reverse=True)

    return {
        "total_interviews": len(interviews),
        "total_mock_tests": len(tests),
        "average_mock_score": avg_mock,
        "best_score": best_score,
        "weak_topics": sorted(weak_counts.items(), key=lambda x: x[1], reverse=True)[:5],
        "recent_activity": recent[:8],
    }
