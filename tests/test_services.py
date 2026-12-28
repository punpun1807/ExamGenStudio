import pytest
from uuid import uuid4
import csv
import io

from backend import store
from backend.services import DEFAULT_MATRIX, ability, create_exam, grade_csv, sample_csv, save_room, simulate, analyze
from backend.pdf_export import export_pdf


@pytest.fixture
def isolated_db(monkeypatch):
    path = store.ROOT / "data" / ("test-" + uuid4().hex + ".sqlite3")
    monkeypatch.setattr(store, "DB_PATH", path)
    store.init_db()
    yield
    path.unlink(missing_ok=True)


def test_complete_flow(isolated_db):
    exam = create_exam("Kiểm tra mẫu", DEFAULT_MATRIX, 24, 3, 42)
    assert exam["codes"] == 24
    csv = sample_csv(exam["id"], n=8, perfect=True)
    grades = grade_csv(exam["id"], csv)["grades"]
    assert all(g["correct"] == 12 and g["score"] == 10 for g in grades)
    room = save_room(exam["id"], 4, 6, [[2, 2]])
    assert len(room["seats"]) == 23
    simulate(exam["id"], 200, 42)
    fit = analyze(exam["id"])
    assert fit["n"] == 200 and fit["m"] == 12
    assert "eap" in ability(exam["id"], 0)
    assert export_pdf(exam, key=True, code="101").startswith(b"%PDF")
    assert export_pdf(exam, code="101").startswith(b"%PDF")
    with pytest.raises(ValueError):
        grade_csv(exam["id"], "id,code,Q1\nSV1,101,A")


def test_known_scores_across_versions(isolated_db):
    exam = create_exam("Kiểm chứng 48 phiếu", DEFAULT_MATRIX, 24, 3, 57)
    output = io.StringIO(newline="")
    writer = csv.writer(output)
    writer.writerow(["id", "code"] + [f"Q{i+1}" for i in range(12)])
    expected = []
    for i in range(48):
        version = exam["result"]["versions"][i % 24]
        wrong = i % 13
        answers = [chr(65 + ((q["correct"] + 1) % 4 if j < wrong else q["correct"]))
                   for j, q in enumerate(version["questions"])]
        writer.writerow([f"SV{i}", version["code"], *answers])
        expected.append(12 - wrong)
    actual = grade_csv(exam["id"], output.getvalue())["grades"]
    assert [g["correct"] for g in actual] == expected
