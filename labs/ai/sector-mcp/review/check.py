"""Validate the laboratory snapshot without executing a service or authorizing an action."""

import csv
import hashlib
import io
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from calculations import run

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
ROOT = LAB.parents[2]
IMPL = ROOT / "CAI-Engine/implementation"
DOCS = ROOT / "docs/USA/sector-frameworks"


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def read(path):
    return path.read_text(encoding="utf-8-sig")


def check_views(s, doc, sheet, section, svg):
    """Require an inline view of the right asset, not only a link to the file."""
    server = s["server"]
    title = svg.getroot().findtext("{http://www.w3.org/2000/svg}title")
    require(title == s["title"] + " review architecture", server + " SVG title")
    for view, body, folder, root in (
        ("profile", doc, "../../../labs/ai/sector-mcp/", "../../../"),
        ("design", sheet, "../", "../../../../"),
        ("index", section, "", "../../../"),
    ):
        images = re.findall(r"^!\[[^\]\n]+\]\(([^)\n]+)\)$", body, re.MULTILINE)
        expected = folder + "diagrams/" + server + ".svg"
        require(images == [expected], f"{server} {view} inline figure")
        require(f"]({root}SECURITY.md)" in body, f"{server} {view} policy")
        example = folder + "crypto/examples/sector_review/" + s["sector"] + ".rs"
        require(f"]({example})" in body, f"{server} {view} Rust link")
    for body in (doc, sheet):
        for token in (
            "Antonio José Socorro Marín",
            "Exclude from every fixture",
            s["forbidden"],
            "Operational use remains on HOLD",
        ):
            require(token in body, server + " disclosure " + token)
    for op in s["ops"]:
        line = "| " + op["boundary"] + " | "
        line += ", ".join(f"`{field}`" for field in op["fields"])
        require(line + f" | `{op['code']}` |" in doc, op["rid"] + " field map")


def observations(rows):
    results = run()
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow(
        [
            "test_id",
            "stage",
            "requirement",
            "observed_reference_value",
            "reference_check",
            "domain_execution",
        ]
    )
    for row in rows:
        tid = row["Test ID"]
        writer.writerow(
            [
                tid,
                row["Stage"],
                row["Requirement ID"],
                repr(results.pop(tid)),
                "PASS",
                "NOT RUN",
            ]
        )
    require(not results, "Unexpected observations")
    return buf.getvalue()


def main():
    sys.path.insert(0, str(IMPL))
    from cai_engine.usa import CONFIDENCE_FLOOR
    from cai_engine.usa_sectors import SECTORS

    data = json.loads(read(LAB / "contracts/sector-catalogue.json"))
    require(
        (data["status"], data["scope"], data["effects"])
        == ("UNSIGNED_DESIGN_ONLY", "D", "none permitted"),
        "Scope changed",
    )
    sectors = data["sectors"]
    require(
        len(sectors) == 16 and {s["sector"] for s in sectors} == set(SECTORS),
        "Sector coverage",
    )
    for field in ("id", "deployment", "server", "account", "namespace", "index"):
        require(len({s[field] for s in sectors}) == 16, field)
    router = read(LAB / "contracts/sector_model.rs")
    crypto = read(LAB / "crypto/src/lib.rs")
    docs = {p.name: read(p) for p in DOCS.glob("CAI-USA-*-Framework-Application.md")}
    rows = list(csv.DictReader(io.StringIO(read(HERE / "sector-cases.csv"))))
    cases = {r["Test ID"]: r for r in rows}
    require(len(cases) == len(rows) == 144 and len(docs) == 16, "Matrix coverage")
    index = read(LAB / "SECTORS.md")
    require((ROOT / "SECURITY.md").is_file(), "Missing security policy")
    seen = set()
    for s in sectors:
        key, server, dep = s["sector"], s["server"], s["deployment"]
        profile = SECTORS[key]
        require(
            (profile.srma, profile.consequence, profile.ot_intensive)
            == (s["agency"], s["consequence"], s["ot"] == "yes")
            and s["ot"] in ("yes", "no"),
            key,
        )
        require(
            float(s["floor"]) == CONFIDENCE_FLOOR[profile.consequence], key + " floor"
        )
        require(f'("{key}", "{dep}")' in crypto, key + " cryptographic context")
        block = router.split(f'sector: "{key}",', 1)[1].split("}", 1)[0]
        for field in ("deployment", "account", "namespace"):
            require('"' + s[field] + '"' in block, key + " " + field)
        sheet = read(LAB / "sectors" / (server + ".md"))
        svg = ET.parse(LAB / "diagrams" / (server + ".svg"))
        require(svg.getroot().tag.endswith("svg"), server)
        (name,) = [n for n, d in docs.items() if "#### " + s["id"] + "-R01" in d]
        doc = docs.pop(name)
        marker = "\n## " + s["id"] + " · "
        require(index.count(marker) == 1, key + " index section")
        section = index.split(marker, 1)[1].split("\n## ", 1)[0]
        check_views(s, doc, sheet, section, svg)
        require(
            name in sheet
            and server + ".md" in doc
            and server + ".svg" in doc
            and dep in doc
            and dep in sheet,
            server,
        )
        for number in (1, 2):
            example = f"{key}-{number}.json"
            require(
                example in doc
                and json.loads(read(IMPL / "examples/sectors" / example))["proposal"][
                    "context"
                ]["sector"]
                == key,
                example,
            )
        require(len(s["ops"]) == 3, server)
        for i, o in enumerate(s["ops"], 1):
            rid = o["rid"]
            require(
                rid == s["id"] + f"-R0{i}"
                and o["op"] not in seen
                and '"' + o["op"] + '"' in block,
                rid,
            )
            seen.add(o["op"])
            for token in (rid, o["op"], o["code"], o["proof"]):
                require(token in sheet and token in doc, rid + " " + token)
            for suffix, stage, setup in zip(
                "NXR", ["Nominal", "Exception", "Recovery"], o["cases"], strict=True
            ):
                row = cases.pop(rid + "-" + suffix)
                for field, value in {
                    "Stage": stage,
                    "Sector key": key,
                    "Requirement ID": rid,
                    "Setup and expected result": setup,
                    "Execution status": "NOT RUN",
                    "Required behavior": o["req"],
                    "Evidence required": o["proof"],
                }.items():
                    require(row[field] == value, rid + " " + field)
    require(not cases and not docs, "Unmapped rows")
    require(
        observations(rows) == read(HERE / "observations.csv"), "Reference result drift"
    )
    for row in csv.DictReader(
        io.StringIO(read(HERE / "sector-profile-hashes.tsv")), delimiter="\t"
    ):
        require(
            hashlib.sha256(
                (ROOT / row["repo_path"]).read_bytes().replace(b"\r\n", b"\n")
            ).hexdigest()
            == row["candidate_sha256"],
            row["repo_path"],
        )
    for line in read(LAB / "SHA256SUMS.txt").splitlines():
        digest, name = line.split("  ", 1)
        require(hashlib.sha256((LAB / name).read_bytes()).hexdigest() == digest, name)
    print(
        "48 inline figures, 16 profiles, 32 examples, 48 operation mappings and 144 synthetic checks passed. Domain cases remain NOT RUN."
    )


if __name__ == "__main__":
    main()
