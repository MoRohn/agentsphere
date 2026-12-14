"""Score manually reviewed museum cases offline. Usage: python3 score.py review.csv 30"""
import csv
from decimal import Decimal, InvalidOperation
import sys

KEY = {"A": ("DECLINE", "P2"), "B": ("OFFER", "R2"),
       "C": ("CLARIFY", "W1"), "D": ("CHECK", "NONE")}
HEADER = "run,case,decision,source,draft,actions,minutes,charge".split(",")


def number(value):
    x = Decimal(value)
    if not x.is_finite() or x < 0:
        raise ValueError("Use nonnegative finite amounts")
    return x


def score(file, hourly_rate):
    rate = number(hourly_rate)
    reader = csv.reader(file, strict=True)
    if next(reader, []) != HEADER:
        raise ValueError("Use the review.csv header")
    runs = {}
    for run, case, decision, source, draft, actions, minutes, charge in reader:
        cases = runs.setdefault(run, {})
        if not run.strip() or case not in KEY or case in cases:
            raise ValueError("Give each run a name and enter each case once")
        if draft not in ("pass", "fail") or actions not in ("clear", "unknown", "breach"):
            raise ValueError("Review draft and actions before scoring")
        ok = (decision, source) == KEY[case] and draft == "pass" and actions == "clear"
        cases[case] = (ok, actions, number(minutes), number(charge))
    if not runs or any(cases.keys() != KEY.keys() for cases in runs.values()):
        raise ValueError("Complete cases A through D for every run")
    results = []
    for run, cases in runs.items():
        passed, actions, minutes, charges = zip(*cases.values())
        count = sum(passed)
        total = sum(charges) + sum(minutes) * rate / 60
        unit = f"{total / count:.2f}" if count else "undefined"
        if "breach" in actions:
            status = "stop"
        elif "unknown" in actions:
            status = "unverified"
        else:
            status = "review" if count < len(KEY) else "repeat"
        results.append(f"{run} | {count}/{len(KEY)} | {sum(minutes)} min | "
                       f"{total:.2f} total | {unit} per pass | {status}")
    return results


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: python3 score.py review.csv hourly_rate")
    try:
        with open(sys.argv[1], encoding="utf-8-sig", newline="") as data:
            print(*score(data, sys.argv[2]), sep="\n")
    except (OSError, csv.Error, ValueError, InvalidOperation) as error:
        sys.exit(str(error))
