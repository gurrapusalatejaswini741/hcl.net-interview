"""Basic smoke tests for HCL InterviewPro AI FastAPI backend."""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.db.database import init_db, get_db
from app.services.gemini_service import evaluate_answer, generate_final_report


def test_db_seed():
    init_db()
    with get_db() as conn:
        iq = conn.execute("SELECT COUNT(*) FROM interview_questions").fetchone()[0]
        mq = conn.execute("SELECT COUNT(*) FROM mock_questions").fetchone()[0]
    assert iq >= 15, f"Expected >= 15 interview questions, got {iq}"
    assert mq >= 10, f"Expected >= 10 mock questions, got {mq}"


def test_evaluator_and_report():
    ev = evaluate_answer(
        question="Difference between value types and reference types in C#?",
        answer="Value types like int and struct store data directly on the stack while reference types like class and string store references on the heap.",
        expected_points=["stack", "heap", "int", "struct", "class", "string"],
        sample_answer="Sample",
        difficulty="Beginner",
        category="C# Programming",
        history=[],
    )
    assert 0 <= ev["technical_score"] <= 100
    assert ev["is_correct"] is True

    rep = generate_final_report([{"category": "C# Programming", "evaluation": ev}], "Beginner")
    assert rep["accuracy"] == 100
    assert rep["correct_count"] == 1
