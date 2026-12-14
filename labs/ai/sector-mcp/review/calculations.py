"""Small deterministic oracles for selected invariants. No runtime decision API."""

import json
from datetime import datetime
from decimal import Decimal as D
from pathlib import Path


def duration(intervals):
    if any(end is None or end < start for start, end in intervals):
        return None
    total = 0
    right = None
    for start, end in sorted(intervals):
        left = start if right is None else max(right, start)
        total += max(0, end - left)
        right = max(left, end)
    return total


def entries(rows):
    unique = {}
    for key, delta in rows:
        if key in unique and unique[key] != delta:
            return None
        unique[key] = delta
    return sum(unique.values())


def gap(times):
    start, end = (datetime.fromisoformat(s) for s in times)
    if start.utcoffset() is None or end.utcoffset() is None or end < start:
        return None
    return (end - start).total_seconds() // 60


def compare(name, fn, inputs, expected, out):
    for suffix, value, answer in zip("NXR", inputs, expected, strict=True):
        tid = f"{name}-{suffix}"
        observed = fn(value)
        if tid in out or type(observed) is not type(answer) or observed != answer:
            raise ValueError(f"{tid}: expected {answer!r}, got {observed!r}")
        out[tid] = observed


def run():
    out = {}

    def check(name, fn, inputs, expected):
        compare(name, fn, inputs, expected, out)

    # The order of each triple is nominal, exception, recovery.
    ok = [True, False, True]
    check(
        "CHEM-R01",
        lambda x: x[0] <= x[1] - x[2] and x[1] + x[2] < x[3],
        [(0, 3598, 1, 3600), (0, 3599, 2, 3600), (3600, 3605, 1, 7200)],
        ok,
    )
    sample = ("A", "B7", "S2", "M4", "mass")
    check(
        "CHEM-R02",
        lambda row: row == sample,
        [sample, (*sample[:-1], "volume"), sample],
        ok,
    )
    check(
        "CHEM-R03",
        lambda rec: rec[1] <= 480 < rec[2],
        [("R3", 420, 540), ("R4", 550, 600), ("R3", 420, 540)],
        ok,
    )

    ledger = [(i, 1) for i in range(12)] + [(i, -1) for i in range(12, 16)]

    def occupants(rows):
        delta = entries(rows)
        return None if delta is None else 30 + delta

    check(
        "CF-R01",
        occupants,
        [ledger, ledger + [(0, -1)], ledger + [(0, 1)]],
        [38, None, 38],
    )
    check(
        "CF-R02",
        lambda pairs: (
            len({a for a, b in pairs}) == len({b for a, b in pairs}) == len(pairs) == 2
        ),
        [
            [("C1", "A"), ("C2", "B")],
            [("C2", "A"), ("C2", "B")],
            [("C2", "A"), ("C1", "B")],
        ],
        ok,
    )
    check(
        "CF-R03", lambda start: max(0, 17 * 60 - start), [1020, 1005, 1030], [0, 15, 0]
    )

    def services(mapping):
        ids = set("ABC")
        unknown = 0
        for x in mapping:
            if x is None:
                unknown += 1
            else:
                ids.add(x)
        return len(ids), unknown

    check(
        "COMMS-R01",
        services,
        ["BCD", ["B", "C", "D", None], "BCDD"],
        [(4, 0), (4, 1), (4, 0)],
    )
    check(
        "COMMS-R02",
        lambda rec: (rec[2] - rec[1], None if rec[3] is None else rec[3] - rec[0]),
        [(0, 2, 7, 9), (0, 2, 7, None), (0, 2, 7, 12)],
        [(5, 9), (5, None), (5, 12)],
    )
    check("COMMS-R03", lambda x: set(x) == {"a", "b"}, ["ab", "a", "abb"], ok)

    check(
        "MFG-R01",
        lambda r: 100 <= r[0] <= 109 and r[1:] == ("D2", "H2"),
        [(104, "D2", "H2"), (104, "D2", "H3"), (104, "D2", "H2")],
        ok,
    )
    check(
        "MFG-R02",
        lambda verified: len(set().union(*verified)),
        [[{1, 2}, {2, 3}], [{1, 2}], [{2, 3}, {1, 2}]],
        [3, 2, 3],
    )
    check(
        "MFG-R03",
        lambda x: 9 <= D(x[0]) - D(x[1]) and D(x[0]) + D(x[1]) <= 11,
        [("10", "0.2"), ("10.9", "0.2"), ("10.6", "0.1")],
        ok,
    )

    check(
        "DAM-R01",
        lambda datum: D("2.03") - D("2.00") if datum == "D1" else None,
        ["D1", None, "D1"],
        [D(".03"), None, D(".03")],
    )
    check(
        "DAM-R02",
        lambda origins: len(set(origins)),
        [["S1", "S1", "F"], ["S1", "S1"], ["F", "S1"]],
        [2, 1, 2],
    )
    check(
        "DAM-R03",
        lambda revisions: revisions.count(6),
        [[6, 6, 6], [6, 5, 6], [6, 6, 6]],
        [3, 2, 3],
    )

    check(
        "DIB-R01",
        lambda pair: pair[0] in pair[1],
        [("A", {"A"}), ("B", {"A"}), ("B", {"A", "B"})],
        ok,
    )
    check(
        "DIB-R02",
        lambda package: ("R", package[0], "C") in package[1],
        [
            ("P1", {("R", "P1", "C")}),
            ("P2", {("R", "P1", "C")}),
            ("P2", {("R", "P2", "C")}),
        ],
        ok,
    )
    check(
        "DIB-R03",
        lambda record: (
            None
            if any("CANARY" in p for p in record[0])
            else (len(record[1]), sum(record[1]))
        ),
        [
            (names, [0, 1, 0, 0])
            for names in [["counts"], ["counts", "CANARY.txt"], ["counts", "approved"]]
        ],
        [(4, 1), None, (4, 1)],
    )

    check(
        "ES-R01",
        lambda proposal: (len({("A", 42), ("B", 42)}), proposal == "proximity-merge"),
        ["separate", "proximity-merge", "related-link"],
        [(2, False), (2, True), (2, False)],
    )
    check(
        "ES-R02",
        lambda rows: len({k for k, v in rows if v == "accepted"}),
        [
            [(1, "accepted"), (2, "accepted"), (3, x), (3, x)]
            for x in ["offered", "receipt", "accepted"]
        ],
        [2, 2, 3],
    )
    history = [(1, "open"), (2, "closed"), (3, "open")]
    check(
        "ES-R03",
        lambda rows: max(rows),
        [history, history + [history[1]], history + [history[2]]],
        [(3, "open")] * 3,
    )

    check(
        "EN-R01",
        lambda stamps: (
            len(set(range(8)) | set(range(6, 11))) if len(set(stamps)) == 1 else None
        ),
        [(1, 1), (1, 2), (2, 2)],
        [11, None, 11],
    )

    def interruption(end):
        a = duration([(0, 10), (6, end)])
        return None if a is None else a + duration([(2, 5)])

    check("EN-R02", interruption, [12, None, 12], [15, None, 15])
    check(
        "EN-R03",
        lambda reports: (reports.count("normal"), reports.count("unknown")),
        [["normal", "normal", x] for x in ["backup", "unknown", "normal"]],
        [(2, 0), (2, 1), (3, 0)],
    )

    check(
        "FIN-R01",
        entries,
        [[("K1", 1250), ("K1", v)] for v in (1250, 1520, 1250)],
        [1250, None, 1250],
    )
    check(
        "FIN-R02",
        lambda accounts: sum(
            amount != posted + rejected
            for amount, posted, rejected in accounts.values()
        ),
        [
            {"USD": (10000, 8500, 1500)},
            {"USD": (10000, 8480, 1500), "EUR": (980, 1000, 0)},
            {"USD": (10000, 8500, 1500), "EUR": (980, 980, 0)},
        ],
        [0, 2, 0],
    )
    check(
        "FIN-R03",
        lambda row: (row.count("confirmed"), row.count("rejected")),
        [["confirmed", "confirmed", x] for x in ["receipt", "preparer", "rejected"]],
        [(2, 0), (2, 0), (2, 1)],
    )

    check(
        "FA-R01",
        lambda links: {v for u, v in links if u == "C"} == {"D", "E"},
        [[("C", "D"), ("C", "E")], [("C", "D")], [("C", "E"), ("C", "D")]],
        ok,
    )
    check("FA-R02", lambda pack: 10 * pack - 90 - 30, [12, 10, 12], [0, -20, 0])
    check(
        "FA-R03",
        lambda rows: sorted(set(range(1, 7)) - set(rows)),
        [range(1, 7), [1, 2, 3, 3, 5, 6], [1, 2, 3, 3, 5, 6, 4]],
        [[], [4], []],
    )

    check(
        "GOVF-R01",
        lambda intervals: (
            len(intervals) == 4
            and max(a for a, b in intervals) < min(b for a, b in intervals)
        ),
        [[(0, 5)] * 4, [(0, 5)] * 3, [(0, 5)] * 3 + [(4, 6)]],
        ok,
    )
    check(
        "GOVF-R02",
        lambda shift: shift[0] <= shift[1] < shift[2],
        [(540, 719, 720), (540, 720, 720), (720, 720, 900)],
        ok,
    )
    check(
        "GOVF-R03",
        lambda rows: sorted(set(range(1, 9)) - set(rows)),
        [range(1, 9), [1, 2, 3, 4, 5, 5, 7, 8], [1, 2, 3, 4, 5, 5, 7, 8, 6]],
        [[], [6], []],
    )

    encounter = ("A", 7, "E2", "L9")
    check(
        "HPH-R01",
        lambda row: row == encounter,
        [encounter, ("B", 7, "E2", "L9"), encounter],
        ok,
    )
    check(
        "HPH-R02",
        lambda versions: (
            max(versions) if set(versions) == set(range(1, max(versions) + 1)) else None
        ),
        [[1, 2], [2], [2, 1]],
        [2, None, 2],
    )
    check(
        "HPH-R03",
        lambda acks: len(set(range(1, 10)) - set(acks)),
        [range(1, 10), range(1, 9), range(9, 0, -1)],
        [0, 1, 0],
    )

    check(
        "IT-R01",
        lambda row: row == ("S7", "M7", "A7"),
        [("S7", m, "A7") for m in ("M7", "M6", "M7")],
        ok,
    )
    check(
        "IT-R02",
        lambda owners: len(owners) if set(owners) == {"T1"} else 0,
        [["T1", "T1"], ["T1", "T1", "T2"], ["T1", "T1"]],
        [2, 0, 2],
    )
    check(
        "IT-R03",
        lambda r: r == ("A6", 4, "H6", 12),
        [("A6", 4, h, 12) for h in ("H6", "HX", "H6")],
        ok,
    )

    check("NUC-R01", lambda revision: revision == "R2", ["R2", "R3", "R2"], ok)
    check(
        "NUC-R02",
        lambda name: {"alias-P1": "P1"}.get(name, name) != "P1",
        ["P2", "alias-P1", "P3"],
        ok,
    )
    check(
        "NUC-R03",
        lambda active: len(set("ABCD") & set(active)),
        ["ABCD", "ABDD", "ABDC"],
        [4, 3, 4],
    )

    check(
        "TRANS-R01",
        gap,
        [
            ("2026-05-01T23:55Z", "2026-05-02T00:10Z"),
            ("2026-11-01T01:10", "2026-11-01T01:25"),
            ("2026-11-01T06:10Z", "2026-11-01T06:25Z"),
        ],
        [15.0, None, 15.0],
    )
    check("TRANS-R02", lambda minutes: minutes - 6 - 7, [15, 11, 18], [2, -2, 5])
    check(
        "TRANS-R03",
        lambda channels: channels.count(8),
        [[8, 8, 8], [8, 7, 8], [8, 8, 8]],
        [3, 2, 3],
    )

    check(
        "WATER-R01",
        lambda rows: len(
            {task for task, service in rows if service == "D" and task in {1, 2, 3, 4}}
        ),
        [[(1, "D"), (2, "D"), (3, x), (4, "D"), (4, "D")] for x in ("D", "W", "D")],
        [4, 3, 4],
    )
    check(
        "WATER-R02",
        lambda record: record[0] == "=" and D(record[1]) == D("0.5") * 1000,
        [("=", "500"), ("<", "500"), ("=", "500")],
        ok,
    )
    check(
        "WATER-R03",
        lambda times: sum(end < seen for end, seen in times),
        [[(1, 2), (3, 4), (5, x)] for x in (6, 4, 7)],
        [3, 2, 3],
    )
    return out


if __name__ == "__main__":
    rows = run()
    catalogue = json.loads(
        (Path(__file__).parents[1] / "contracts/sector-catalogue.json").read_text(
            encoding="utf-8"
        )
    )
    ids = {
        o["rid"] + "-" + stage
        for s in catalogue["sectors"]
        for o in s["ops"]
        for stage in "NXR"
    }
    if set(rows) != ids or len(rows) != 144:
        raise SystemExit("Incomplete fixture coverage")
    print(
        "144 reference checks passed. Domain execution and independent review remain open."
    )
