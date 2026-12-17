"""Cross-check fixed Rust results against the unsigned design-only catalogue and Python fixtures."""

import csv
import json
import sys
from pathlib import Path

from calculations import run


def compare(lines):
    review = Path(__file__).resolve().parent
    src = review.parent / "contracts/sector-catalogue.json"
    registry = json.loads(src.read_text(encoding="utf8"))
    measured = run()
    expected = {}
    for sector in registry["sectors"]:
        for op in sector["ops"]:
            for stage in "NXR":
                key = op["rid"] + "-" + stage
                expected[key] = [
                    sector["sector"],
                    sector["deployment"],
                    op["op"],
                    repr(measured.pop(key)),
                ]
    if measured or len(expected) != 144:
        raise ValueError("Reference coverage changed")
    with (review / "observations.csv").open(encoding="utf8", newline="") as stream:
        pending = expected.copy()
        for row in csv.DictReader(stream):
            if (
                row["observed_reference_value"] != pending.pop(row["test_id"])[-1]
                or row["reference_check"] != "PASS"
                or row["domain_execution"] != "NOT RUN"
            ):
                raise ValueError("Observation drift")
        if pending:
            raise ValueError("Missing reference row")
    for index, line in enumerate(lines, 1):
        fields = line.rstrip("\r\n").split("\t")
        if len(fields) != 5 or expected.pop(fields[0], None) != fields[1:]:
            raise ValueError(f"Invalid Rust observation at line {index}")
    if expected:
        raise ValueError(f"Missing {len(expected)} Rust observations")


if __name__ == "__main__":
    compare(sys.stdin)
    print("PASS: 144 scoped Rust observations match Python. Domain execution remains open.")
