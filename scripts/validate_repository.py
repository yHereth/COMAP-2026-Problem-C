"""Validate archived data alignment and fan-share normalization, without rerunning R."""
import csv
from collections import defaultdict
from math import isclose
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def rows(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def key(row):
    return tuple(row[c] for c in ("season", "week_number", "celebrity_name"))

def equal(a, b):
    if a == b:
        return True
    try:
        return isclose(float(a), float(b), rel_tol=1e-10, abs_tol=1e-10)
    except (ValueError, TypeError):
        return False

def main():
    raw = rows("data/raw/2026_MCM_Problem_C_Data.csv")
    assert len(raw) == 421
    processed = rows("data/processed/mmc5.csv")
    assert len(processed) == 4631
    active = {key(r): r for r in processed
              if float(r["JS_weekly_percentage_points"]) > 0 and float(r["JS_weekly_rank"]) > 0}
    assert len(active) == 2777
    for model in ("rank", "score"):
        predictions = rows(f"results/predictions/fan_predictions_{model}_model.csv")
        assert len(predictions) == 2777
        assert {key(r) for r in predictions} == set(active)
        totals = defaultdict(float)
        for r in predictions:
            baseline = active[key(r)]
            assert all(equal(r[c], baseline[c]) for c in r.keys() & baseline.keys()), key(r)
            share = float(r["fan_share"])
            assert 0 <= share <= 1
            assert isclose(float(r["fan_points"]), 100 * share, abs_tol=1e-9)
            totals[(r["season"], r["week_number"])] += share
        assert len(totals) == 335
        assert all(isclose(v, 1, abs_tol=1e-9) for v in totals.values())
        print(f"{model}: 2,777 matched observations; all 335 weekly shares sum to 1.")
    plots = ROOT / "figures/season_rank"
    assert all((plots / f"season_{i}_rank.png").is_file() for i in range(1, 35))
    print("PASS: archive alignment, fan-share normalization and all 34 plot files checked.")
    print("This is an archive check, not an independent validation of model performance.")

if __name__ == "__main__":
    main()
