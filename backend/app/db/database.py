"""SQLite database connection and schema initialization (designed for easy PostgreSQL migration)."""
import os
import json
import sqlite3
from contextlib import contextmanager
from typing import Generator
from app.core.config import settings
from app.db.seed_data import INTERVIEW_QUESTIONS, MOCK_TEST_QUESTIONS


def _ensure_dir(path: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)


@contextmanager
def get_db() -> Generator[sqlite3.Connection, None, None]:
    db_path = settings.sqlite_path
    _ensure_dir(db_path)
    conn = sqlite3.connect(db_path, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db() -> None:
    with get_db() as conn:
        cur = conn.cursor()
        cur.executescript("""
            CREATE TABLE IF NOT EXISTS interview_questions (
                id TEXT PRIMARY KEY,
                category TEXT NOT NULL,
                difficulty TEXT NOT NULL,
                question TEXT NOT NULL,
                expected_points TEXT NOT NULL,
                sample_answer TEXT NOT NULL,
                hint TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS mock_questions (
                id TEXT PRIMARY KEY,
                category TEXT NOT NULL,
                difficulty TEXT NOT NULL,
                qtype TEXT NOT NULL,
                question TEXT NOT NULL,
                code TEXT,
                options TEXT NOT NULL,
                correct_indices TEXT NOT NULL,
                explanation TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS interview_sessions (
                id TEXT PRIMARY KEY,
                created_at TEXT NOT NULL,
                mode TEXT NOT NULL,
                difficulty TEXT NOT NULL,
                categories TEXT NOT NULL,
                total_questions INTEGER NOT NULL,
                status TEXT NOT NULL,
                current_index INTEGER DEFAULT 0,
                asked_ids TEXT DEFAULT '[]',
                transcript TEXT DEFAULT '[]',
                report TEXT
            );

            CREATE TABLE IF NOT EXISTS mock_test_results (
                id TEXT PRIMARY KEY,
                created_at TEXT NOT NULL,
                mode TEXT NOT NULL,
                topic TEXT,
                total_questions INTEGER NOT NULL,
                correct_count INTEGER NOT NULL,
                incorrect_count INTEGER NOT NULL,
                unanswered_count INTEGER NOT NULL,
                percentage REAL NOT NULL,
                time_taken_seconds INTEGER NOT NULL,
                topic_breakdown TEXT NOT NULL,
                answers TEXT NOT NULL
            );
        """)

        # Seed interview questions idempotently
        for q in INTERVIEW_QUESTIONS:
            cur.execute(
                """INSERT OR IGNORE INTO interview_questions
                   (id, category, difficulty, question, expected_points, sample_answer, hint)
                   VALUES (?, ?, ?, ?, ?, ?, ?)""",
                (
                    q["id"],
                    q["category"],
                    q["difficulty"],
                    q["question"],
                    json.dumps(q["expected_points"]),
                    q["sample_answer"],
                    q["hint"],
                ),
            )

        # Seed mock test questions idempotently
        for q in MOCK_TEST_QUESTIONS:
            cur.execute(
                """INSERT OR IGNORE INTO mock_questions
                   (id, category, difficulty, qtype, question, code, options, correct_indices, explanation)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (
                    q["id"],
                    q["category"],
                    q["difficulty"],
                    q["qtype"],
                    q["question"],
                    q.get("code"),
                    json.dumps(q["options"]),
                    json.dumps(q["correct_indices"]),
                    q["explanation"],
                ),
            )
