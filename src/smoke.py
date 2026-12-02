import argparse
import csv
import json
import math
from pathlib import Path
from statistics import mean


def summarize(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        if rows.fieldnames is None or "value" not in rows.fieldnames:
            raise ValueError("CSV must contain a value column")
        values = [float(row["value"]) for row in rows]
    if not values or not all(math.isfinite(v) for v in values):
        raise ValueError("CSV needs at least one row and all values must be finite")
    return {"count": len(values), "mean": mean(values), "min": min(values), "max": max(values)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Summarize the synthetic T-Math sample.")
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = summarize(args.input)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result))
