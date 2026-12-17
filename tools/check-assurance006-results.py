"""Verify the exact pytest outcome contract; do not treat arbitrary skips as xfail."""
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

PASS_TARGET = 734
EXPECTED = {
    "test_truncating_the_tail_is_detected[1]",
    "test_truncating_the_tail_is_detected[2]",
    "test_truncating_the_tail_is_detected[4]",
    "test_rewriting_the_whole_chain_is_detected",
}


def check(path):
    root = ET.parse(path).getroot()
    cases = root.findall(".//testcase")
    if len(cases) != PASS_TARGET + len(EXPECTED):
        raise ValueError(f"Unexpected testcase count: {len(cases)}")
    failed = set()
    passed = 0
    for case in cases:
        if case.find("failure") is not None or case.find("error") is not None:
            raise ValueError(f"Failure/error: {case.attrib}")
        skipped = case.find("skipped")
        if skipped is None:
            passed += 1
            continue
        if (skipped.get("type") != "pytest.xfail"
                or case.get("classname") not in ("tests.TEST_SPECIFICATION_MATRIX", "TEST_SPECIFICATION_MATRIX")):
            raise ValueError(f"Unexpected skip: {case.attrib}")
        name = case.get("name")
        if name not in EXPECTED or name in failed:
            raise ValueError(f"Unexpected or duplicate xfail: {name}")
        failed.add(name)
    if passed != PASS_TARGET or failed != EXPECTED:
        raise ValueError("Exact expected outcome contract not met")
    print(f"Outcome contract: {passed} passed, {len(failed)} known xfailed; no errors or other skips")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: check-assurance006-results.py <pytest-junit.xml>")
    check(Path(sys.argv[1]))
