"""Check repository navigation and implemented interface counts; no writes."""
import ast
import csv
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


def require(condition, label):
    if not condition:
        raise ValueError(label)


def main():
    names = set(subprocess.check_output(
        ["git", "-C", str(ROOT), "ls-files", "-z"], text=True, encoding="utf-8"
    ).split("\0"))
    focused = [
        "README.md", "docs/README.md", "docs/REPOSITORY-STATUS.md",
        "docs/SECTOR-TRACEABILITY.md", "labs/README.md", "audits/README.md",
        "audits/PUBLICATION-RECONCILIATION-2026-12-14.md",
        "audits/CHG-CAI-REPOSITORY-DOCS-005.md", "tools/README.md",
        "CAI-Engine/implementation/TOOL-INTERFACES.md", "SECURITY.md",
    ]
    require(set(focused).issubset(names), "Missing navigation documents")
    markdown = sorted(p for p in names if p.endswith(".md"))
    checked = 0
    for relative in markdown:
        document = ROOT / relative
        require(relative in names, relative + " not tracked")
        body = document.read_text(encoding="utf-8-sig")
        body = re.sub(r"(?ms)^ *```[^\n]*\n.*?^ *```[^\n]*$", "", body)
        for target in re.findall(r"\]\(([^)\n]+)\)", body):
            url = urlsplit(target)
            if url.scheme or url.netloc or not url.path:
                continue
            p = (document.parent / unquote(url.path)).resolve()
            require(p.is_relative_to(ROOT) and p.exists(), f"{relative}: broken local target {target}")
            checked += 1
    impl = ROOT / "CAI-Engine/implementation"
    mcp = ast.parse((impl / "cai_engine/mcp_server.py").read_text(encoding="utf-8"))
    tools = {node.name for node in ast.walk(mcp)
             if isinstance(node, ast.FunctionDef) and any(
                 isinstance(d, ast.Call) and isinstance(d.func, ast.Attribute)
                 and d.func.attr == "tool" for d in node.decorator_list)}
    require(tools == {"cai_status", "cai_govern", "cai_verify", "cai_report"}, "MCP interface drift")
    cli = ast.parse((impl / "cai_engine/cli.py").read_text(encoding="utf-8"))
    commands = {n.args[0].value for n in ast.walk(cli)
                if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                and n.func.attr == "add_parser" and n.args and isinstance(n.args[0], ast.Constant)}
    require(commands == {"init", "status", "set", "ingest", "propose", "govern", "approval-request", "approve",
                         "deny", "transition", "verify", "report"}, "CLI interface drift")
    lab = ROOT / "labs/ai/sector-mcp"
    cat = json.loads((lab / "contracts/sector-catalogue.json").read_text(encoding="utf-8"))
    sectors = cat["sectors"]
    require(len(sectors) == 16 and cat["status"] == "UNSIGNED_DESIGN_ONLY", "Sector catalogue scope")
    sector_index = (ROOT / "docs/SECTOR-TRACEABILITY.md").read_text(encoding="utf-8")
    ops = [op for s in sectors for op in s["ops"]]
    require(len(ops) == len({op["rid"] for op in ops}) == 48, "Requirement IDs")
    require(all(op["rid"] in sector_index and op["op"] in sector_index for op in ops), "Missing index entry")
    with (lab / "review/sector-cases.csv").open(encoding="utf-8-sig", newline="") as f:
        cases = list(csv.DictReader(f))
    require(len(cases) == 144 and all(r["Execution status"] == "NOT RUN" for r in cases), "Domain case boundary")
    require({r["Test ID"] for r in cases} == {op["rid"] + "-" + suffix for op in ops for suffix in "NXR"}, "Case IDs")
    print(f"Repository register: {len(markdown)} Markdown sources, {checked} local references; "
          f"{len(commands)} CLI commands, {len(tools)} MCP tools, 16 sectors, 48 requirements, 144 domain cases NOT RUN")


if __name__ == "__main__":
    main()
