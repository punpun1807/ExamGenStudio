"""Application operations shared by the API, seed data and tests."""
import csv
import io
import json
import math
import random
from datetime import datetime, timedelta

from .algorithms import TOPICS, LEVELS, generate, seat_dsatur
from .store import database, dumps, question_row

DEFAULT_MATRIX = [{"topic": t, "level": l, "count": 2} for t in TOPICS for l in LEVELS]


def exam_row(row, full=False):
    if row is None:
        raise ValueError("Không tìm thấy kỳ thi.")
    result = json.loads(row["result"])
    grades = json.loads(row["grades"]) if row["grades"] else []
    summary = {"id": row["id"], "title": row["title"], "created": row["created"],
               "codes": len(result["versions"]), "questions": len(result["versions"][0]["questions"]),
               "candidates": len(grades), "min_distance": result["min_distance"],
               "average": sum(g["correct"] for g in grades) / len(grades) if grades else None}
    if full:
        summary.update(result=result, room=json.loads(row["room"]) if row["room"] else None,
                       grades=grades, analysis=json.loads(row["analysis"]) if row["analysis"] else None,
                       has_responses=bool(row["responses"]))
    return summary


def get_exam(exam_id, full=True):
    with database() as db:
        return exam_row(db.execute("SELECT * FROM exams WHERE id=?", (exam_id,)).fetchone(), full)


def create_exam(title, matrix, k, d, seed, created=None):
    if not title.strip() or len(title) > 120:
        raise ValueError("Tên kỳ thi cần 1–120 ký tự.")
    with database() as db:
        bank = [question_row(r) for r in db.execute("SELECT * FROM questions")]
        result = generate(bank, matrix, k, d, seed)
        cursor = db.execute("INSERT INTO exams(title,created,result) VALUES(?,?,?)",
                            (title.strip(), created or datetime.now().isoformat(timespec="seconds"), dumps(result)))
        return exam_row(db.execute("SELECT * FROM exams WHERE id=?", (cursor.lastrowid,)).fetchone(), True)


def save_room(exam_id, rows, cols, blocked):
    exam = get_exam(exam_id)
    codes = [v["code"] for v in exam["result"]["versions"]]
    seats = seat_dsatur(rows, cols, codes, blocked)
    room = {"rows": rows, "cols": cols, "blocked": blocked, "seats": seats}
    with database() as db:
        db.execute("UPDATE exams SET room=? WHERE id=?", (dumps(room), exam_id))
    return room


def grade_csv(exam_id, content):
    exam = get_exam(exam_id)
    versions = {v["code"]: v for v in exam["result"]["versions"]}
    ids = sorted(q["id"] for q in next(iter(versions.values()))["questions"])
    index = {qid: i for i, qid in enumerate(ids)}
    rows = list(csv.reader(io.StringIO(content.lstrip("\ufeff"))))
    if len(rows) < 2 or len(rows) > 20001:
        raise ValueError("CSV cần từ 1 đến 20.000 dòng thí sinh.")
    n = len(ids)
    if [s.strip().lower() for s in rows[0]] != ["id", "code"] + [f"q{i+1}" for i in range(n)]:
        raise ValueError(f"Tiêu đề CSV phải là id,code,Q1,…,Q{n}.")
    grades, responses, seen = [], [], set()
    for line, row in enumerate(rows[1:], 2):
        if not row or all(not s.strip() for s in row):
            continue
        row = [s.strip() for s in row]
        if len(row) != n + 2 or not row[0] or row[0] in seen or row[1] not in versions:
            raise ValueError(f"Dòng {line} có mã thí sinh, mã đề hoặc số cột không hợp lệ.")
        seen.add(row[0])
        bits = [0] * n
        for j, (q, answer) in enumerate(zip(versions[row[1]]["questions"], row[2:])):
            if answer.upper() not in ("", "A", "B", "C", "D"):
                raise ValueError(f"Dòng {line}, câu {j+1} cần A–D hoặc để trống.")
            bits[index[q["id"]]] = int(answer.upper() == chr(65 + q["correct"]))
        responses.append(bits)
        grades.append({"id": row[0], "code": row[1], "correct": sum(bits), "total": n,
                       "score": round(10 * sum(bits) / n, 2)})
    if not grades:
        raise ValueError("CSV không có thí sinh.")
    payload = {"ids": ids, "matrix": responses, "source": "CSV"}
    with database() as db:
        db.execute("UPDATE exams SET grades=?,responses=?,analysis=NULL WHERE id=?",
                   (dumps(grades), dumps(payload), exam_id))
    return {"grades": grades, "average": sum(g["score"] for g in grades) / len(grades)}


def sample_csv(exam_id, n=4, seed=41, perfect=False):
    exam = get_exam(exam_id)
    versions = exam["result"]["versions"]
    rng = random.Random(seed)
    out = io.StringIO(newline="")
    writer = csv.writer(out)
    writer.writerow(["id", "code"] + [f"Q{i+1}" for i in range(exam["questions"])])
    for i in range(n):
        version = versions[i % len(versions)]
        theta = rng.gauss(0, 1)
        answers = []
        for q in version["questions"]:
            b = ((q["id"] * 17) % 19 - 9) / 7
            p = 1 / (1 + math.exp(-1.3 * (theta - b)))
            answer = q["correct"] if perfect or i == 0 or rng.random() < p else rng.choice([j for j in range(4) if j != q["correct"]])
            answers.append(chr(65 + answer))
        writer.writerow([f"SV{i+1:03}", version["code"], *answers])
    return out.getvalue()


def simulate(exam_id, n, seed):
    if not 2 <= n <= 5000:
        raise ValueError("Số thí sinh mô phỏng cần từ 2 đến 5.000.")
    exam = get_exam(exam_id)
    qs = sorted(exam["result"]["versions"][0]["questions"], key=lambda q: q["id"])
    rng = random.Random(seed)
    params = [(0.8 + (q["id"] % 9) / 10, ((q["id"] * 17) % 19 - 9) / 7) for q in qs]
    matrix = []
    for _ in range(n):
        theta = rng.gauss(0, 1)
        matrix.append([int(rng.random() < 1 / (1 + math.exp(-a * (theta - b)))) for a, b in params])
    with database() as db:
        db.execute("UPDATE exams SET responses=?,analysis=NULL WHERE id=?",
                   (dumps({"ids": [q["id"] for q in qs], "matrix": matrix, "source": "Mô phỏng"}), exam_id))
    return {"n": n, "m": len(qs), "source": "Mô phỏng"}


def analyze(exam_id):
    from .algorithms import fit_irt
    with database() as db:
        row = db.execute("SELECT responses FROM exams WHERE id=?", (exam_id,)).fetchone()
    if not row or not row["responses"]:
        raise ValueError("Hãy chấm CSV hoặc mô phỏng trước khi ước lượng.")
    data = json.loads(row["responses"])
    fit = fit_irt(data["matrix"])
    fit["items"] = [{**item, "id": qid} for item, qid in zip(fit["items"], data["ids"])]
    fit["source"] = data["source"]
    with database() as db:
        db.execute("UPDATE exams SET analysis=? WHERE id=?", (dumps(fit), exam_id))
    return fit


def ability(exam_id, index):
    from .algorithms import estimate_ability
    with database() as db:
        row = db.execute("SELECT responses,analysis FROM exams WHERE id=?", (exam_id,)).fetchone()
    if not row or not row["responses"] or not row["analysis"]:
        raise ValueError("Hãy ước lượng EM trước.")
    data, fit = json.loads(row["responses"]), json.loads(row["analysis"])
    if not 0 <= index < len(data["matrix"]):
        raise ValueError("Số thứ tự thí sinh không hợp lệ.")
    return {**estimate_ability(data["matrix"][index], fit["items"]), "eap": fit["theta"][index]}


def seed_demo():
    with database() as db:
        if db.execute("SELECT 1 FROM settings WHERE key='demo_seeded'").fetchone():
            return
    titles = ["Kiểm tra Toán rời rạc · Chương 3", "Đánh giá giữa kỳ · Toán rời rạc",
              "Bài kiểm tra lý thuyết đồ thị", "Kiểm tra tổ hợp và hoán vị",
              "Đánh giá số học", "Kiểm tra đầu học phần"]
    for i in reversed(range(len(titles))):
        date = datetime.now() - timedelta(days=[0, 12, 34, 65, 96, 125][i])
        exam = create_exam(titles[i], DEFAULT_MATRIX, 4, 3, 100 + i, date.isoformat(timespec="seconds"))
        grade_csv(exam["id"], sample_csv(exam["id"], n=[48, 42, 36, 40, 32, 38][i], seed=70+i))
        if i == 0:
            save_room(exam["id"], 4, 6, [])
    with database() as db:
        db.execute("INSERT OR REPLACE INTO settings(key,value) VALUES('demo_seeded','1')")
