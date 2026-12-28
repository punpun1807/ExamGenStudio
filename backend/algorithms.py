"""Discrete mathematics and item response algorithms used by the application."""
import math
import random
from collections import Counter
from functools import lru_cache

import numpy as np

TOPICS = ("Số học", "Tổ hợp", "Đồ thị")
LEVELS = ("Cơ bản", "Vận dụng")


def fisher_yates(values, rng):
    result = list(values)
    for i in range(len(result) - 1, 0, -1):
        j = rng.randrange(i + 1)
        result[i], result[j] = result[j], result[i]
    return result


@lru_cache(maxsize=128)
def derangement_count(n):
    if n < 0:
        raise ValueError("Bậc phải không âm.")
    a, b = 1, 0
    if n == 0:
        return a
    for i in range(2, n + 1):
        a, b = b, (i - 1) * (a + b)
    return b


def derangement(n, rng):
    if n < 0 or n == 1 or n > 100:
        raise ValueError("Bậc phải bằng 0 hoặc từ 2 đến 100.")
    if n == 0:
        return []
    counts = [derangement_count(i) for i in range(n + 1)]

    def build(labels):
        m = len(labels)
        if not m:
            return {}
        first = labels[0]
        target = rng.choice(labels[1:])
        rest = labels[1:]
        if rng.randrange(counts[m - 2] + counts[m - 1]) < counts[m - 2]:
            p = build([x for x in rest if x != target])
            p[first], p[target] = target, first
        else:
            p = build(rest)
            previous = next(x for x in rest if p[x] == target)
            p[previous], p[first] = first, target
        return p

    p = build(list(range(n)))
    return [p[i] for i in range(n)]


def latin(k):
    if not 1 <= k <= 100:
        raise ValueError("Bậc Latin phải từ 1 đến 100.")
    return [[(r + c) % k + 1 for c in range(k)] for r in range(k)]


def distance(a, b):
    if len(a) != len(b):
        raise ValueError("Hai hoán vị phải cùng độ dài.")
    return sum(x != y for x, y in zip(a, b))


def code_bounds(q, d):
    if not 1 <= d <= q <= 100:
        raise ValueError("Cần 1 ≤ d ≤ q ≤ 100.")
    volume = sum(math.comb(q, i) * derangement_count(i) for i in range(d))
    return {"ball": str(volume), "lower": str((math.factorial(q) + volume - 1) // volume),
            "upper": str(math.factorial(q) // math.factorial(d - 1))}


def make_question(topic, level, index):
    """Deterministic parameterized questions with independently computed answers."""
    u, v = 3 + index // 25, 2 + index % 25
    if topic == "Số học":
        if level == "Cơ bản":
            prompt, answer = f"ƯCLN của {u * v} và {v * (u + 1)} bằng bao nhiêu?", v
            distractors = [2*v, u*v, v*(u+1)]
        else:
            prompt, answer = f"Số ước dương của 2^{u} × 3^{v} bằng bao nhiêu?", (u + 1) * (v + 1)
            distractors = [u*v, (u+1)*v, u+v+2]
    elif topic == "Tổ hợp":
        if level == "Cơ bản":
            prompt, answer = f"Có bao nhiêu cách chọn 2 phần tử từ {u * 25 + v} phần tử?", math.comb(u * 25 + v, 2)
            distractors = [2*answer, (u*25+v)*(u*25+v+1)//2, u*25+v-1]
        else:
            prompt, answer = f"Số cách chọn 2 phần tử từ nhóm {u} và 1 phần tử từ nhóm {v} là bao nhiêu?", math.comb(u, 2) * v
            distractors = [math.comb(u, 2)+v, u*v, math.comb(u+v, 3)]
    else:
        if level == "Cơ bản":
            prompt, answer = f"Một cây có {u * 25 + v} đỉnh. Số cạnh của cây là bao nhiêu?", u * 25 + v - 1
            distractors = [u*25+v, u*25+v+1, 2*(u*25+v-1)]
        else:
            prompt, answer = f"Đồ thị hai phía đầy đủ có hai tập đỉnh kích thước {u} và {v}. Số cạnh là bao nhiêu?", u * v
            distractors = [u+v, (u-1)*v, u*v//2]
    rng = random.Random(f"{topic}:{level}:{index}")
    choices = list(dict.fromkeys([answer, *distractors, answer+1, answer+2, answer+4]))[:4]
    options = fisher_yates([str(value) for value in choices], rng)
    return {"topic": topic, "level": level, "question": prompt, "options": options,
            "correct": options.index(str(answer))}


def generate(bank, matrix, k, d, seed):
    if not 1 <= k <= 100:
        raise ValueError("Số mã phải từ 1 đến 100.")
    rng = random.Random(seed)
    chosen, used = [], set()
    for row in matrix:
        count = row["count"]
        if not isinstance(count, int) or count < 0:
            raise ValueError("Số câu trong ma trận không hợp lệ.")
        pool = [q for q in bank if q["topic"] == row["topic"] and q["level"] == row["level"] and q["id"] not in used]
        if len(pool) < count:
            raise ValueError(f"Không đủ câu cho {row['topic']} / {row['level']}.")
        for q in fisher_yates(pool, rng)[:count]:
            chosen.append(q)
            used.add(q["id"])
    if not 1 <= len(chosen) <= 100 or not 0 <= d <= len(chosen):
        raise ValueError("Đề cần 1–100 câu và khoảng cách không vượt số câu.")
    versions, orders = [], []
    lookup = {q["id"]: q for q in chosen}
    for _ in range(max(2000, k * 300)):
        order = fisher_yates(list(lookup), rng)
        if any(distance(order, old) < max(1, d) for old in orders):
            continue
        questions = []
        for qid in order:
            q = lookup[qid]
            indices = fisher_yates(list(range(len(q["options"]))), rng)
            questions.append({**q, "options": [q["options"][i] for i in indices],
                              "correct": indices.index(q["correct"])})
        orders.append(order)
        versions.append({"code": str(101 + len(versions)), "questions": questions})
        if len(versions) == k:
            break
    if len(versions) < k:
        raise ValueError(f"Chỉ tìm được {len(versions)}/{k} mã trong ngân sách thử. Hãy giảm số mã hoặc khoảng cách.")
    distances = [[distance(a, b) for b in orders] for a in orders]
    minimum = min((distances[i][j] for i in range(k) for j in range(i)), default=0)
    return {"versions": versions, "distances": distances, "min_distance": minimum, "required_distance": d}


def seat_dsatur(rows, cols, codes, blocked):
    if rows < 1 or cols < 1 or rows * cols > 500 or not codes:
        raise ValueError("Phòng cần 1–500 vị trí và ít nhất một mã đề.")
    if len(set(map(tuple, blocked))) != len(blocked) or any(r < 1 or r > rows or c < 1 or c > cols for r, c in blocked):
        raise ValueError("Tọa độ ghế trống không hợp lệ hoặc bị lặp.")
    skip = set(map(tuple, blocked))
    vertices = [(r, c) for r in range(1, rows + 1) for c in range(1, cols + 1) if (r, c) not in skip]
    available = set(vertices)
    adjacent = {v: {(v[0] + dr, v[1] + dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1)
                    if (dr or dc) and (v[0] + dr, v[1] + dc) in available} for v in vertices}
    colors, counts = {}, Counter()
    while len(colors) < len(vertices):
        def priority(v):
            return (len({colors[n] for n in adjacent[v] if n in colors}), len(adjacent[v]), -v[0], -v[1])
        v = max((v for v in vertices if v not in colors), key=priority)
        used = {colors[n] for n in adjacent[v] if n in colors}
        choices = [i for i in range(len(codes)) if i not in used]
        if not choices:
            raise ValueError("DSATUR chưa tìm được cách xếp với số mã hiện có. Hãy tăng số mã.")
        color = min(choices, key=lambda i: (counts[i], i))
        colors[v] = color
        counts[color] += 1
    return [{"row": r, "col": c, "code": codes[colors[(r, c)]], "color": colors[(r, c)]} for r, c in vertices]


def fit_irt(response, iterations=60):
    """Marginal maximum likelihood EM, normal quadrature and bounded logistic M steps."""
    x = np.asarray(response, dtype=float)
    if x.ndim != 2 or min(x.shape) < 2 or not np.isin(x, [0, 1]).all():
        raise ValueError("IRT cần ma trận 0/1 có ít nhất hai thí sinh và hai câu.")
    n, m = x.shape
    nodes, weights = np.polynomial.hermite.hermgauss(21)
    theta = nodes * math.sqrt(2)
    log_prior = np.log(weights / math.sqrt(math.pi))
    a, c = np.ones(m), np.zeros(m)
    last, converged, history = -np.inf, False, []
    for iteration in range(iterations + 1):
        logits = a[:, None] * theta + c[:, None]
        logp = -np.logaddexp(0, -logits)
        logq = -np.logaddexp(0, logits)
        joint = x @ (logp - logq) + logq.sum(axis=0) + log_prior
        peak = joint.max(axis=1, keepdims=True)
        raw = np.exp(joint - peak)
        norm = raw.sum(axis=1, keepdims=True)
        posterior = raw / norm
        ll = float((peak + np.log(norm)).sum())
        history.append(ll)
        if abs(ll - last) < 1e-5:
            converged = True
            break
        if iteration == iterations:
            break
        last = ll
        total = posterior.sum(axis=0)
        correct = x.T @ posterior
        for j in range(m):
            aj, cj = a[j], c[j]
            def objective(aa, cc):
                z = aa * theta + cc
                return float((correct[j] * -np.logaddexp(0, -z) + (total - correct[j]) * -np.logaddexp(0, z)).sum())
            for _ in range(8):
                p = np.exp(-np.logaddexp(0, -(aj * theta + cj)))
                e, w = correct[j] - total * p, total * p * (1 - p)
                g = np.array([e @ theta, e.sum()])
                h = np.array([[w @ (theta * theta), w @ theta], [w @ theta, w.sum()]]) + np.eye(2) * 1e-8
                delta = np.linalg.solve(h, g)
                if np.linalg.norm(delta) < 1e-5:
                    break
                old = objective(aj, cj)
                f = 1.0
                while f > 0.001:
                    na, nc = np.clip(aj + f * delta[0], 0.15, 4.0), cj + f * delta[1]
                    if objective(na, nc) >= old - 1e-9:
                        aj, cj = na, nc
                        break
                    f /= 2
                if f <= 0.001:
                    break
            a[j], c[j] = aj, cj
    items = [{"a": float(a[j]), "b": float(-c[j] / a[j]), "rate": float(x[:, j].mean())} for j in range(m)]
    return {"items": items, "theta": (posterior @ theta).tolist(), "log_likelihood": ll,
            "iterations": len(history) - 1, "converged": converged, "n": n, "m": m}


def estimate_ability(answers, items):
    """Fixed-item MLE using safeguarded Newton iterations."""
    x = np.asarray(answers, dtype=float)
    if len(x) != len(items) or not len(x) or not np.isin(x, [0, 1]).all():
        raise ValueError("Đáp ứng không khớp tham số câu.")
    if np.all(x == 0) or np.all(x == 1):
        return {"theta": None, "status": "Không có cực đại hữu hạn", "iterations": 0}
    a = np.array([i["a"] for i in items])
    b = np.array([i["b"] for i in items])
    def likelihood(t):
        z = a * (t - b)
        return float((x * -np.logaddexp(0, -z) + (1-x) * -np.logaddexp(0, z)).sum())
    t = 0.0
    for iteration in range(1, 101):
        p = np.exp(-np.logaddexp(0, -a * (t-b)))
        gradient = float((a * (x-p)).sum())
        curvature = float((a*a*p*(1-p)).sum())
        if abs(gradient) < 1e-8:
            return {"theta": t, "status": "Hội tụ", "iterations": iteration}
        if curvature < 1e-12:
            break
        step, old, scale = gradient / curvature, likelihood(t), 1.0
        while scale > 1e-8 and likelihood(t + scale * step) < old:
            scale /= 2
        t += scale * step
    return {"theta": t, "status": "Đạt giới hạn lặp", "iterations": 100}
