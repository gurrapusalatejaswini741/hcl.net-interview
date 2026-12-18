"""Voice interview session endpoints."""
import json
import uuid
import random
from datetime import datetime, timezone
from typing import List, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from app.db.database import get_db
from app.services.gemini_service import evaluate_answer, generate_final_report

router = APIRouter(prefix="/api/interview", tags=["Voice Interview"])


class StartInterviewRequest(BaseModel):
    mode: str = Field(default="Standard", description="Quick | Standard | Full | Custom")
    difficulty: str = Field(default="Intermediate", description="Beginner | Intermediate | Advanced")
    categories: List[str] = Field(default_factory=list)
    num_questions: Optional[int] = None


class AnswerRequest(BaseModel):
    session_id: str
    question_id: str
    answer: str


@router.post("/start")
def start_interview(req: StartInterviewRequest):
    mode_counts = {"Quick": 5, "Standard": 10, "Full": 20}
    total = req.num_questions or mode_counts.get(req.mode, 10)
    total = max(1, min(total, 20))

    with get_db() as conn:
        cur = conn.cursor()
        rows = cur.execute("SELECT * FROM interview_questions").fetchall()

    pool = [dict(r) for r in rows]
    if req.categories:
        filtered = [q for q in pool if q["category"] in req.categories]
        if filtered:
            pool = filtered

    diff_match = [q for q in pool if q["difficulty"] == req.difficulty]
    other = [q for q in pool if q["difficulty"] != req.difficulty]
    random.shuffle(diff_match)
    random.shuffle(other)
    ordered = (diff_match + other)[:total]

    session_id = str(uuid.uuid4())
    now = datetime.now(timezone.utc).isoformat()
    first = ordered[0]
    first_public = {
        "id": first["id"],
        "category": first["category"],
        "difficulty": first["difficulty"],
        "question": first["question"],
        "hint": first["hint"],
    }

    with get_db() as conn:
        conn.execute(
            """INSERT INTO interview_sessions
               (id, created_at, mode, difficulty, categories, total_questions, status, current_index, asked_ids, transcript)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                session_id,
                now,
                req.mode,
                req.difficulty,
                json.dumps(req.categories),
                len(ordered),
                "active",
                0,
                json.dumps([q["id"] for q in ordered]),
                json.dumps([]),
            ),
        )

    return {
        "session_id": session_id,
        "total_questions": len(ordered),
        "current_index": 0,
        "question": first_public,
    }


@router.post("/answer")
def submit_answer(req: AnswerRequest):
    with get_db() as conn:
        row = conn.execute("SELECT * FROM interview_sessions WHERE id = ?", (req.session_id,)).fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="Interview session not found.")
        if row["status"] != "active":
            raise HTTPException(status_code=400, detail="Interview session has already ended.")

        q_row = conn.execute("SELECT * FROM interview_questions WHERE id = ?", (req.question_id,)).fetchone()
        if not q_row:
            raise HTTPException(status_code=404, detail="Question not found.")

        transcript = json.loads(row["transcript"])
        asked_ids = json.loads(row["asked_ids"])

        evaluation = evaluate_answer(
            question=q_row["question"],
            answer=req.answer,
            expected_points=json.loads(q_row["expected_points"]),
            sample_answer=q_row["sample_answer"],
            difficulty=q_row["difficulty"],
            category=q_row["category"],
            history=transcript,
        )

        transcript.append({
            "question_id": q_row["id"],
            "category": q_row["category"],
            "difficulty": q_row["difficulty"],
            "question": q_row["question"],
            "answer": req.answer,
            "evaluation": evaluation,
        })

        next_index = row["current_index"] + 1
        next_question = None
        if next_index < len(asked_ids):
            nq = conn.execute(
                "SELECT id, category, difficulty, question, hint FROM interview_questions WHERE id = ?",
                (asked_ids[next_index],),
            ).fetchone()
            if nq:
                next_question = dict(nq)

        conn.execute(
            "UPDATE interview_sessions SET current_index = ?, transcript = ? WHERE id = ?",
            (next_index, json.dumps(transcript), req.session_id),
        )

    return {
        "evaluation": evaluation,
        "next_index": next_index,
        "next_question": next_question,
        "is_last": next_question is None,
    }


@router.post("/end/{session_id}")
def end_interview(session_id: str):
    with get_db() as conn:
        row = conn.execute("SELECT * FROM interview_sessions WHERE id = ?", (session_id,)).fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="Interview session not found.")

        transcript = json.loads(row["transcript"])
        report = generate_final_report(transcript, row["difficulty"])

        conn.execute(
            "UPDATE interview_sessions SET status = 'completed', report = ? WHERE id = ?",
            (json.dumps(report), session_id),
        )

    return {
        "session_id": session_id,
        "status": "completed",
        "report": report,
        "transcript": transcript,
    }
