"""Targeted mutation check for CAI-Engine: does a test suite notice when a rule is broken?

Part of CAI-EXPERT-LAB (owner: Antonio José Socorro Marín).

Each mutant changes one rule of cai_engine in a throw-away copy. A mutant is
"killed" when the suite reports at least one failure. Usage:
    python tools/mutation-check.py CAI-Engine/implementation tests/TEST_SPECIFICATION_MATRIX.py
"""
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
import xml.etree.ElementTree as ET
from pathlib import Path


MUTANTS = [
    ("gates: AI confidence '<' -> '<='", "gates.py", "action.ai_confidence < AI_MIN_CONFIDENCE", "action.ai_confidence <= AI_MIN_CONFIDENCE"),
    ("gates: AI floor 0.80 -> 0.75", "gates.py", "AI_MIN_CONFIDENCE = 0.80", "AI_MIN_CONFIDENCE = 0.75"),
    ("gates: explainability gate removed", "gates.py", "if not action.ai_explainable:", "if False:"),
    ("gates: OT level '<=' -> '<'", "gates.py", "action.ot_level <= OT_SENSITIVE_MAX_LEVEL", "action.ot_level < OT_SENSITIVE_MAX_LEVEL"),
    ("gates: OT gate ignores destructive", "gates.py", "or action.destructive:\n            results.append(GateResult(\n                \"safety.ot_ics\"", ":\n            results.append(GateResult(\n                \"safety.ot_ics\""),
    ("gates: blast radius '>' -> '>='", "gates.py", "action.blast_radius > BLAST_RADIUS_ESCALATE", "action.blast_radius >= BLAST_RADIUS_ESCALATE"),
    ("gates: EVICT no longer needs a human", "gates.py", "if state == State.EVICT:", "if False:"),
    ("gates: privileged accounts no longer need a human", "gates.py", "if action.affects_privileged_accounts:", "if False:"),
    ("gates: RECOVERY no longer needs a human", "gates.py", "(ActionCategory.CONTAINMENT, ActionCategory.RECOVERY)", "(ActionCategory.CONTAINMENT,)"),
    ("gates: ESCALATE beats DENY", "gates.py", "    if any(g.decision == Decision.DENY for g in gate_results):\n        return Decision.DENY\n    if any(g.decision == Decision.ESCALATE for g in gate_results):\n        return Decision.ESCALATE", "    if any(g.decision == Decision.ESCALATE for g in gate_results):\n        return Decision.ESCALATE\n    if any(g.decision == Decision.DENY for g in gate_results):\n        return Decision.DENY"),
    ("core: DETECT permits CONTAINMENT", "core.py", "State.DETECT: {ActionCategory.OBSERVE},", "State.DETECT: {ActionCategory.OBSERVE, ActionCategory.CONTAINMENT},"),
    ("core: MODEL permits HARDENING", "core.py", "State.MODEL: {ActionCategory.OBSERVE},", "State.MODEL: {ActionCategory.OBSERVE, ActionCategory.HARDENING},"),
    ("core: extra transition MODEL->DETECT", "core.py", "State.MODEL: [State.HARDEN],", "State.MODEL: [State.HARDEN, State.DETECT],"),
    ("core: EVICT no longer needs safety_approved", "core.py", '["malicious_presence_confirmed", "safety_approved"]', '["malicious_presence_confirmed"]'),
    ("core: telemetry accepts any domain", "core.py", "if not isinstance(self.domain, str) or self.domain not in VALID_DOMAINS:", "if not isinstance(self.domain, str):"),
    ("evidence: prev_hash not checked", "evidence.py", 'if body.get("prev_hash") != prev:', "if False:"),
    ("evidence: record hash not checked", "evidence.py", 'if actual != rec["record_hash"]:', "if False:"),
    ("eu: high-risk floor 0.90 -> 0.89", "eu_ai_act.py", "HIGH_MIN_CONFIDENCE = 0.90", "HIGH_MIN_CONFIDENCE = 0.89"),
    ("eu: drift limit 0.15 -> 0.16", "eu_ai_act.py", "MAX_DRIFT = 0.15", "MAX_DRIFT = 0.16"),
    ("eu: Annex III(2) ignores safety_component", "eu_ai_act.py", "if ctx.is_critical_infrastructure() and ctx.safety_component:", "if ctx.is_critical_infrastructure():"),
    ("eu: Art. 14 oversight no longer escalates", "eu_ai_act.py", 'g.append(GateResult("eu.art14_human_oversight", Decision.ESCALATE,', 'g.append(GateResult("eu.art14_human_oversight", Decision.ALLOW,'),
    ("eu: Art. 50 disclosure ignored", "eu_ai_act.py", "if not human_disclosed:", "if False:"),
    ("usa: CATASTROPHIC floor 0.95 -> 0.94", "usa.py", '"CATASTROPHIC": 0.95,', '"CATASTROPHIC": 0.94,'),
    ("usa: SRMA oversight no longer escalates", "usa.py", 'g.append(GateResult("usa.srma_oversight", Decision.ESCALATE,', 'g.append(GateResult("usa.srma_oversight", Decision.ALLOW,'),
    ("usa: GenAI provenance not required", "usa.py", "if not provenance.strip() or not explanation.strip() or not explainable:", "if not explanation.strip() or not explainable:"),
    ("usa_sectors: energy not OT-intensive", "usa_sectors.py", '"Department of Energy", "CATASTROPHIC", True)', '"Department of Energy", "CATASTROPHIC", False)'),
    ("usa_sectors: water consequence HIGH", "usa_sectors.py", '"Environmental Protection Agency", "CATASTROPHIC", True)', '"Environmental Protection Agency", "HIGH", True)'),
    ("usa_sectors: alias 'aviation' removed", "usa_sectors.py", '"aviation": "transportation", ', ""),
]



def classify(returncode, report):
    """Do not count missing tests, infrastructure errors or collection errors as kills."""
    if not report.is_file():
        return "ERROR"
    try:
        results = ET.parse(report).getroot()
    except ET.ParseError:
        return "ERROR"
    cases = list(results.iter("testcase"))
    if not cases or any(case.find("error") is not None for case in cases):
        return "ERROR"
    failures = sum(case.find("failure") is not None for case in cases)
    executed = sum(case.find("skipped") is None for case in cases)
    if returncode == 1 and failures:
        return "KILLED"
    if returncode == 0 and not failures and executed:
        return "SURVIVED"
    return "ERROR"


def run(tmp, tests):
    report = tmp / "mutation-result.xml"
    try:
        result = subprocess.run(
            [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider",
             f"--junitxml={report}", *tests],
            cwd=tmp, capture_output=True, encoding="utf-8", errors="replace", timeout=600,
        )
    except subprocess.TimeoutExpired:
        return "ERROR"
    outcome = classify(result.returncode, report)
    if outcome == "ERROR":
        print((result.stdout + result.stderr)[-4000:])
    return outcome


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    src = Path(sys.argv[1]).resolve()
    tests = sys.argv[2:]
    if not (src / "cai_engine").is_dir():
        raise ValueError("Expected engine implementation directory")
    # Only explicit relative test files/directories inside this copy.
    for test in tests:
        p = (src / test.split("::", 1)[0]).resolve()
        if not p.is_relative_to(src / "tests") or not p.exists():
            raise ValueError(f"Test selection outside local tests: {test}")
    root = src.parents[1]
    def copied(directory):
        tmp = Path(directory) / "CAI-Engine" / "implementation"
        shutil.copytree(src, tmp, ignore=shutil.ignore_patterns(
            "__pycache__", "cai_runtime", ".pytest_cache", ".venv", "mutation-result.xml"))
        shutil.copytree(root / "docs", Path(directory) / "docs")
        return tmp
    with tempfile.TemporaryDirectory() as directory:
        baseline = run(copied(directory), tests)
    if baseline != "SURVIVED":
        print(f"BASELINE FAILED: {baseline}. No mutation score.")
        return 1
    counts = Counter()
    for name, fname, old, new in MUTANTS:
        with tempfile.TemporaryDirectory() as directory:
            tmp = copied(directory)
            file = tmp / "cai_engine" / fname
            source = file.read_text(encoding="utf-8")
            if source.count(old) != 1:
                outcome = "INVALID"
            else:
                changed = source.replace(old, new)
                try:
                    compile(changed, str(file), "exec")
                except SyntaxError:
                    outcome = "INVALID"
                else:
                    file.write_text(changed, encoding="utf-8")
                    outcome = run(tmp, tests)
            counts[outcome] += 1
            print(f"{outcome:9} {name}", flush=True)
    print("Mutation outcomes:", dict(counts), "total:", len(MUTANTS))
    return 0 if counts["KILLED"] == len(MUTANTS) else 1


if __name__ == "__main__":
    raise SystemExit(main())
