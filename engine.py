import math, re, statistics
from collections import Counter

def words(s):
    return re.findall(r"[a-z0-9]+", s.lower())

def analyze(x):
    rows = []
    def emit(label, score, evidence):
        if not math.isfinite(score) or not 0 <= score <= 100:
            raise ValueError("Invalid score")
        rows.append(dict(label=str(label), score=round(score, 2), evidence=evidence))

    for k,values in x["meters"].items():
        history = values[:-1]
        if len(history)<3:
            raise ValueError("Need three baseline readings")
        m = statistics.median(history)
        mad = statistics.median(abs(v-m) for v in history)
        if not mad:
            raise ValueError("Flat baseline: review manually")
        z = .67449*(values[-1]-m)/mad
        emit(k,min(100,20*abs(z)),f"Latest {values[-1]} · baseline {m} · modified z {z:+.2f}")

    if not rows:
        raise ValueError("Supply at least one record")
    return sorted(rows, key=lambda r: -r["score"])
