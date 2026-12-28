"""Reproducible experiments for the discrete mathematics assignment."""
import argparse
import csv
import itertools
import json
import math
import os
import random
import time
from collections import Counter
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from backend.algorithms import (code_bounds, derangement, derangement_count, distance,
                                fisher_yates, fit_irt, generate)
from backend.services import DEFAULT_MATRIX
from backend.algorithms import TOPICS, LEVELS, make_question


def gamma_q(a, x):
    """Regularized upper incomplete gamma, for chi-square tail probabilities."""
    if x <= 0:
        return 1.0
    factor = math.exp(-x + a * math.log(x) - math.lgamma(a))
    if x < a + 1:
        term = total = 1 / a
        for n in range(1, 10000):
            term *= x / (a + n)
            total += term
            if abs(term) < abs(total) * 1e-14:
                break
        return max(0.0, min(1.0, 1 - total * factor))
    b, c = x + 1 - a, 1e300
    d = 1 / b
    h = d
    for i in range(1, 10000):
        an = -i * (i - a)
        b += 2
        d = an * d + b
        if abs(d) < 1e-300:
            d = 1e-300
        c = b + an / c
        if abs(c) < 1e-300:
            c = 1e-300
        d = 1 / d
        delta = d * c
        h *= delta
        if abs(delta - 1) < 1e-14:
            break
    return max(0.0, min(1.0, factor * h))


def chi_square(counts, outcomes):
    total = sum(counts.values())
    expected = total / outcomes
    stat = sum((v - expected) ** 2 / expected for v in counts.values()) + (outcomes-len(counts)) * expected
    return {"samples": total, "outcomes": outcomes, "expected": expected, "chi2": stat,
            "df": outcomes-1, "p": gamma_q((outcomes-1)/2, stat/2) if outcomes > 1 else None}


def uniform_experiment(full):
    rng = random.Random(20261226)
    results = []
    for q in range(2, 9 if full else 7):
        n = 500000 if full else 20000
        permutations, rejected, direct = Counter(), Counter(), Counter()
        labels = list(range(q))
        for _ in range(n):
            p = fisher_yates(labels, rng)
            permutations[tuple(p)] += 1
            while any(i == v for i, v in enumerate(p)):
                p = fisher_yates(labels, rng)
            rejected[tuple(p)] += 1
            direct[tuple(derangement(q, rng))] += 1
        results.append({"q": q, "fisher_yates": chi_square(permutations, math.factorial(q)),
                        "rejection": chi_square(rejected, derangement_count(q)),
                        "direct": chi_square(direct, derangement_count(q))})
    return results


def code_experiment():
    rng = random.Random(17)
    output = []
    for q in (4, 6, 8, 10, 12):
        for d in (2, 3, 4):
            selected = []
            for _ in range(5000):
                candidate = fisher_yates(range(q), rng)
                if all(distance(candidate, old) >= d for old in selected):
                    selected.append(candidate)
                if len(selected) == 100:
                    break
            bounds = code_bounds(q, d)
            output.append({"q": q, "d": d, "greedy_size": len(selected), "search_cap": 100, **bounds})
    return output


def irt_experiment(out):
    rng = np.random.default_rng(2026)
    n, m = 2000, 60
    a = rng.uniform(0.8, 1.8, m)
    b = rng.uniform(-1.8, 1.8, m)
    theta = rng.normal(size=n)
    p = 1 / (1 + np.exp(-a * (theta[:, None] - b)))
    x = (rng.random((n, m)) < p).astype(int)
    np.savetxt(out / "irt-response.csv", x, fmt="%d", delimiter=",")
    measures = []
    for size in (500, 2000):
        start = time.perf_counter()
        fit = fit_irt(x[:size])
        aa = np.array([v["a"] for v in fit["items"]])
        bb = np.array([v["b"] for v in fit["items"]])
        measures.append({"n": size, "m": m, "mse_a": float(np.mean((aa-a)**2)),
                         "mse_b": float(np.mean((bb-b)**2)), "iterations": fit["iterations"],
                         "converged": fit["converged"], "seconds": time.perf_counter()-start})
        if size == n:
            with (out / "irt-estimates.csv").open("w", encoding="utf-8", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["item", "a_true", "b_true", "a_em", "b_em"])
                writer.writerows((j+1, a[j], b[j], aa[j], bb[j]) for j in range(m))
    return measures


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true", help="500.000 mẫu cho mỗi bậc q ≤ 8")
    parser.add_argument("--confirm-direct", action="store_true", help="Kiểm tra bổ sung bộ sinh trực tiếp q=8")
    parser.add_argument("--out", default="docs/experiment-data")
    args = parser.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    if args.confirm_direct:
        rng = random.Random(314159)
        counts = Counter(tuple(derangement(8, rng)) for _ in range(500000))
        result = chi_square(counts, derangement_count(8))
        (out / "direct-q8-check.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
        print(result)
        return
    start = time.perf_counter()
    bank = [{"id": i+1, **make_question(t, l, j)}
            for i, (t,l,j) in enumerate((t,l,j) for t in TOPICS for l in LEVELS for j in range(500))]
    tick = time.perf_counter()
    versions = generate(bank, DEFAULT_MATRIX, 24, 3, 42)
    report = {"generation": {"bank": len(bank), "codes": len(versions["versions"]),
                              "questions": 12, "min_distance": versions["min_distance"],
                              "seconds": time.perf_counter()-tick},
              "uniformity": uniform_experiment(args.full), "codes": code_experiment(),
              "irt": irt_experiment(out)}
    report["seconds"] = time.perf_counter()-start
    (out / "results.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Đã ghi kết quả vào", out)


if __name__ == "__main__":
    main()
