import random
import math

import numpy as np
import pytest

from backend.algorithms import (TOPICS, LEVELS, code_bounds, derangement, derangement_count, estimate_ability,
                                distance, fisher_yates, fit_irt, generate, latin, make_question, seat_dsatur)
from backend.services import DEFAULT_MATRIX


def bank():
    return [{"id": i + 1, **make_question(t, l, j)}
            for i, (t, l, j) in enumerate((t, l, j) for t in TOPICS for l in LEVELS for j in range(500))]


def test_derangement_and_latin():
    assert [derangement_count(i) for i in range(8)] == [1, 0, 1, 2, 9, 44, 265, 1854]
    rng = random.Random(21)
    for n in range(2, 30):
        for _ in range(20):
            p = derangement(n, rng)
            assert sorted(p) == list(range(n))
            assert all(i != x for i, x in enumerate(p))
    with pytest.raises(ValueError):
        derangement(1, rng)
    for k in range(2, 12):
        square = latin(k)
        assert all(sorted(row) == list(range(1, k+1)) for row in square)
        assert all(distance(a, b) == k for i, a in enumerate(square) for b in square[:i])


def test_bounds():
    b = code_bounds(4, 3)
    assert b == {"ball": "7", "lower": "4", "upper": "12"}
    with pytest.raises(ValueError):
        code_bounds(3, 4)


def test_versions_and_seating():
    questions = bank()
    assert len(questions) == 3000
    assert len({q["question"] for q in questions}) == 3000
    result = generate(questions, DEFAULT_MATRIX, 24, 3, 42)
    assert len(result["versions"]) == 24
    assert result["min_distance"] >= 3
    original = {q["id"]: q["options"][q["correct"]] for q in questions}
    for v in result["versions"]:
        assert len(v["questions"]) == 12
        for q in v["questions"]:
            assert q["options"][q["correct"]] == original[q["id"]]
    assert result == generate(questions, DEFAULT_MATRIX, 24, 3, 42)
    seats = seat_dsatur(4, 6, [str(i) for i in range(4)], [[1, 2], [3, 4]])
    assert len(seats) == 22
    for a in seats:
        for b in seats:
            if a != b and max(abs(a["row"]-b["row"]), abs(a["col"]-b["col"])) <= 1:
                assert a["code"] != b["code"]
    with pytest.raises(ValueError):
        seat_dsatur(2, 2, ["101", "102", "103"], [])


def test_irt():
    rng = np.random.default_rng(42)
    theta = rng.normal(size=300)
    b = np.linspace(-1.2, 1.2, 12)
    p = 1 / (1 + np.exp(-(theta[:, None] - b)))
    x = (rng.random(p.shape) < p).astype(int)
    fit = fit_irt(x, iterations=30)
    assert fit["n"] == 300 and fit["m"] == 12
    assert math.isfinite(fit["log_likelihood"])
    assert all(0.15 <= item["a"] <= 4 and math.isfinite(item["b"]) for item in fit["items"])
    assert np.corrcoef(b, [item["b"] for item in fit["items"]])[0, 1] > 0.75
    items = [{"a": 1, "b": 0}] * 4
    assert abs(estimate_ability([1, 1, 0, 0], items)["theta"]) < 1e-8
    assert estimate_ability([1, 1, 1, 1], items)["theta"] is None


def test_shuffle():
    assert sorted(fisher_yates(range(20), random.Random(7))) == list(range(20))
