"""FastAPI entry point for ExamGen Studio."""
import json
from contextlib import asynccontextmanager
from datetime import datetime
from typing import Literal

from fastapi import FastAPI, Query
from fastapi.responses import FileResponse, JSONResponse, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, model_validator

from .algorithms import TOPICS, LEVELS, code_bounds, derangement, derangement_count, latin
from .pdf_export import export_pdf
from .services import (DEFAULT_MATRIX, ability, analyze, create_exam, exam_row, get_exam, grade_csv,
                       sample_csv, save_room, seed_demo, simulate)
from .store import ROOT, database, dumps, init_db, question_row
import random


@asynccontextmanager
async def lifespan(app):
    init_db()
    seed_demo()
    yield


app = FastAPI(title="ExamGen Studio", version="1.0", lifespan=lifespan)


@app.exception_handler(ValueError)
async def value_error(request, exc):
    return JSONResponse(status_code=400, content={"detail": str(exc)})


class Question(BaseModel):
    topic: Literal["Số học", "Tổ hợp", "Đồ thị"]
    level: Literal["Cơ bản", "Vận dụng"]
    question: str = Field(min_length=3, max_length=1500)
    options: list[str] = Field(min_length=4, max_length=4)
    correct: int = Field(ge=0, le=3)

    @model_validator(mode="after")
    def validate_options(self):
        if len(set(x.strip() for x in self.options)) != 4 or any(not x.strip() for x in self.options):
            raise ValueError("Cần bốn phương án khác nhau và không để trống.")
        return self


class MatrixRow(BaseModel):
    topic: Literal["Số học", "Tổ hợp", "Đồ thị"]
    level: Literal["Cơ bản", "Vận dụng"]
    count: int = Field(ge=0, le=100)


class ExamRequest(BaseModel):
    title: str = Field(min_length=1, max_length=120)
    matrix: list[MatrixRow] = Field(min_length=1, max_length=6)
    k: int = Field(ge=1, le=100)
    d: int = Field(ge=0, le=100)
    seed: int = 42


class RoomRequest(BaseModel):
    rows: int = Field(ge=1, le=100)
    cols: int = Field(ge=1, le=100)
    blocked: list[list[int]] = []


class CsvRequest(BaseModel):
    content: str = Field(max_length=10_000_000)


class SimRequest(BaseModel):
    n: int = Field(default=200, ge=2, le=5000)
    seed: int = 42


@app.get("/api/config")
def config():
    return {"topics": TOPICS, "levels": LEVELS, "matrix": DEFAULT_MATRIX}


@app.get("/api/overview")
def overview():
    with database() as db:
        exams = [exam_row(r) for r in db.execute("SELECT * FROM exams ORDER BY created DESC,id DESC")]
        count = db.execute("SELECT COUNT(*) FROM questions").fetchone()[0]
    return {"questions": count, "exams": len(exams), "codes": sum(e["codes"] for e in exams),
            "candidates": sum(e["candidates"] for e in exams), "recent": exams[:8], "all": exams,
            "today": datetime.now().date().isoformat()}


@app.get("/api/questions")
def questions(page: int = Query(1, ge=1), size: int = Query(20, ge=1, le=100),
              topic: str = "", level: str = "", search: str = ""):
    where, args = [], []
    for col, val in (("topic", topic), ("level", level)):
        if val:
            where.append(col + "=?")
            args.append(val)
    if search:
        where.append("question LIKE ?")
        args.append("%" + search + "%")
    clause = " WHERE " + " AND ".join(where) if where else ""
    with database() as db:
        total = db.execute("SELECT COUNT(*) FROM questions" + clause, args).fetchone()[0]
        rows = db.execute("SELECT * FROM questions" + clause + " ORDER BY id LIMIT ? OFFSET ?",
                          [*args, size, (page - 1) * size]).fetchall()
    return {"total": total, "page": page, "items": [question_row(r) for r in rows]}


@app.post("/api/questions", status_code=201)
def add_question(q: Question):
    with database() as db:
        cur = db.execute("INSERT INTO questions(topic,level,question,options,correct) VALUES(?,?,?,?,?)",
                         (q.topic, q.level, q.question.strip(), dumps(q.options), q.correct))
    return {"id": cur.lastrowid}


@app.put("/api/questions/{qid}")
def update_question(qid: int, q: Question):
    with database() as db:
        cur = db.execute("UPDATE questions SET topic=?,level=?,question=?,options=?,correct=? WHERE id=?",
                         (q.topic, q.level, q.question.strip(), dumps(q.options), q.correct, qid))
        if not cur.rowcount:
            raise ValueError("Không tìm thấy câu hỏi.")
    return {"id": qid}


@app.delete("/api/questions/{qid}")
def delete_question(qid: int):
    with database() as db:
        cur = db.execute("DELETE FROM questions WHERE id=?", (qid,))
        if not cur.rowcount:
            raise ValueError("Không tìm thấy câu hỏi.")
    return {"deleted": qid}


@app.post("/api/exams", status_code=201)
def new_exam(req: ExamRequest):
    return create_exam(req.title, [r.model_dump() for r in req.matrix], req.k, req.d, req.seed)


@app.get("/api/exams/{exam_id}")
def exam_detail(exam_id: int):
    return get_exam(exam_id)


@app.post("/api/exams/{exam_id}/room")
def room(exam_id: int, req: RoomRequest):
    if any(len(pair) != 2 for pair in req.blocked):
        raise ValueError("Mỗi ghế trống cần một cặp hàng, cột.")
    return save_room(exam_id, req.rows, req.cols, req.blocked)


@app.post("/api/exams/{exam_id}/grade")
def grade(exam_id: int, req: CsvRequest):
    return grade_csv(exam_id, req.content)


@app.get("/api/exams/{exam_id}/sample")
def sample(exam_id: int, n: int = Query(4, ge=1, le=1000)):
    return Response(sample_csv(exam_id, n), media_type="text/csv; charset=utf-8",
                    headers={"Content-Disposition": 'attachment; filename="phieu-mau.csv"'})


@app.post("/api/exams/{exam_id}/simulate")
def simulation(exam_id: int, req: SimRequest):
    return simulate(exam_id, req.n, req.seed)


@app.post("/api/exams/{exam_id}/analyze")
def analysis(exam_id: int):
    return analyze(exam_id)


@app.get("/api/exams/{exam_id}/ability/{index}")
def estimate(exam_id: int, index: int):
    return ability(exam_id, index)


@app.get("/api/exams/{exam_id}/pdf")
def pdf(exam_id: int, key: bool = False, code: str | None = None):
    content = export_pdf(get_exam(exam_id), key, code)
    return Response(content, media_type="application/pdf",
                    headers={"Content-Disposition": f'attachment; filename="exam-{exam_id}-{ "key" if key else "paper" }.pdf"'})


@app.get("/api/math")
def math_tools(q: int = Query(8, ge=2, le=100), d: int = Query(3, ge=1, le=100),
               k: int = Query(4, ge=2, le=20), seed: int = 42):
    return {"bounds": code_bounds(q, d), "derangements": str(derangement_count(q)),
            "sample": derangement(q, random.Random(seed)), "latin": latin(k)}


app.mount("/static", StaticFiles(directory=ROOT / "frontend"), name="static")


@app.get("/")
def home():
    return FileResponse(ROOT / "frontend" / "index.html")
