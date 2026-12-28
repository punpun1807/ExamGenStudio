"""Exercise a portable build with a temporary database."""
import asyncio
import csv
import io
import os
from pathlib import Path
import sys
import uuid

sys.path.insert(0, str(Path(sys.argv[1]).resolve()))


async def check():
    print("Importing application", flush=True)
    from backend.main import app
    from backend.services import (
        DEFAULT_MATRIX, analyze, create_exam, grade_csv, sample_csv, save_room, simulate,
    )
    from backend.pdf_export import export_pdf

    print("Starting application", flush=True)
    async with app.router.lifespan_context(app):
        print("Creating demo exam", flush=True)
        exam = create_exam("Portable smoke", DEFAULT_MATRIX, 4, 3, 42)
        rows = list(csv.reader(io.StringIO(sample_csv(exam["id"]))))
        for j in range(2, 5):
            rows[1][j] = chr(65 + (ord(rows[1][j]) - 65 + 1) % 4)
        out = io.StringIO(newline="")
        csv.writer(out).writerows(rows)
        grades = grade_csv(exam["id"], out.getvalue())["grades"]
        assert grades[0]["correct"] == 9 and grades[0]["score"] == 7.5
        assert len(save_room(exam["id"], 4, 6, [])["seats"]) == 24
        assert export_pdf(exam).startswith(b"%PDF")
        simulate(exam["id"], 30, 42)
        fit = analyze(exam["id"])
        assert fit["n"] == 30 and fit["m"] == 12
        print("PASS: startup, generation, grading, seats, PDF, IRT")


if __name__ == "__main__":
    db = Path(sys.argv[1]).resolve().parent / ("smoke-" + uuid.uuid4().hex + ".sqlite3")
    os.environ["EXAMGEN_DB"] = str(db)
    try:
        asyncio.run(check())
    finally:
        db.unlink(missing_ok=True)
