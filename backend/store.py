"""SQLite persistence for the local workspace."""
import json
import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path

from .algorithms import TOPICS, LEVELS, make_question

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = Path(os.environ.get("EXAMGEN_DB", ROOT / "data" / "examgen.sqlite3"))


@contextmanager
def database():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys=ON")
    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def dumps(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def question_row(row):
    return {"id": row["id"], "topic": row["topic"], "level": row["level"],
            "question": row["question"], "options": json.loads(row["options"]), "correct": row["correct"]}


def init_db():
    with database() as db:
        db.executescript("""
        CREATE TABLE IF NOT EXISTS questions (
          id INTEGER PRIMARY KEY AUTOINCREMENT, topic TEXT NOT NULL, level TEXT NOT NULL,
          question TEXT NOT NULL, options TEXT NOT NULL, correct INTEGER NOT NULL);
        CREATE INDEX IF NOT EXISTS question_filter ON questions(topic,level);
        CREATE TABLE IF NOT EXISTS exams (
          id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, created TEXT NOT NULL,
          result TEXT NOT NULL, room TEXT, grades TEXT, responses TEXT, analysis TEXT);
        """)
        if db.execute("SELECT COUNT(*) FROM questions").fetchone()[0] == 0 and not db.execute(
                "SELECT 1 FROM sqlite_master WHERE type='table' AND name='settings'").fetchone():
            for topic in TOPICS:
                for level in LEVELS:
                    for i in range(500):
                        q = make_question(topic, level, i)
                        db.execute("INSERT INTO questions(topic,level,question,options,correct) VALUES(?,?,?,?,?)",
                                   (topic, level, q["question"], dumps(q["options"]), q["correct"]))
        db.execute("CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT)")
        return db.execute("SELECT value FROM settings WHERE key='demo_seeded'").fetchone() is not None
