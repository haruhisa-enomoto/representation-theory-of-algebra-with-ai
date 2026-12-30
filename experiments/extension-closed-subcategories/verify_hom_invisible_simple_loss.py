"""Check a fixed cover whose lost simple is Hom-orthogonal to its new simple.

Only exact postprocessing of the preserved complete extension table is used.
The proof note supplies the algebraically closed scope via the earlier AR
flat theorem and an explicit interpretation of the modules.
"""

import argparse
from datetime import datetime
import hashlib
import json
from pathlib import Path


INPUT = Path("data/extension-closed-subcategories/d2-extension-tables.json")
OUTPUT = Path("data/extension-closed-subcategories/hom-invisible-simple-loss.json")
LOWER = [0, 1, 2, 6, 7, 13, 16]


def rules_for(case):
    return [(entry["u"], entry["v"], tuple(middle))
            for entry in case["middles"] for middle in entry["m"]]


def support(middle):
    return {i for i, value in enumerate(middle) if value}


def forcing_chain(seed, rules):
    known = set(LOWER) | {seed}
    causes = {}
    while 3 not in known:
        previous = set(known)
        for u, v, middle in rules:
            if u in known and v in known:
                added = support(middle) - known
                for x in added:
                    causes[x] = (u, v, middle)
                known.update(added)
                if 3 in known:
                    break
        assert known != previous, f"seed {seed} did not force S2"
    steps = []
    available = set(LOWER) | {seed}

    def trace(x):
        if x in available:
            return
        u, v, middle = causes[x]
        trace(u)
        trace(v)
        steps.append({"u": u, "v": v, "middle": list(middle)})
        available.update(support(middle))

    trace(3)
    return steps


def simples(selected, rules):
    result = set(selected)
    for u, v, middle in rules:
        if u in selected and v in selected and sum(middle) == 1:
            result.discard(middle.index(1))
    return sorted(result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", action="store_true")
    args = parser.parse_args()
    raw = INPUT.read_bytes()
    original = json.loads(raw)
    assert original["complete"]
    case = next(c for c in original["cases"]
                if c["field"] == 4 and not c["nonstandard"])
    rules = rules_for(case)
    n = len(case["dimensions"])
    assert n == 20
    if args.generate:
        payload = {
            "date": datetime.now().astimezone().isoformat(),
            "agent": "Codex /root",
            "backend": "exact integer and finite-table postprocessing",
            "input": {"path": str(INPUT), "sha256": hashlib.sha256(raw).hexdigest()},
            "case": {"field": 4, "nonstandard": False},
            "lower": LOWER, "upper": list(range(n)),
            "R": 13, "lost_simple": 16, "new_simple": 3,
            "old_simples": [1, 2, 6, 7, 16], "upper_simples": [2, 3],
            "forcing_chains": [
                {"seed": x, "steps": forcing_chain(x, rules)}
                for x in range(n) if x not in LOWER],
            "cuts_of_lost_simple": [
                [u, v] for u, v, middle in rules
                if sum(middle) == 1 and middle[16] == 1],
            "displayed_cut": {"submodule": 13, "middle": 16, "quotient": 14},
            "intermediate_cut": {"submodule": 3, "middle": 14, "quotient": 2},
            "approximation_cuts": [
                {"submodule": 3, "middle": 6, "quotient": 13},
                {"submodule": 13, "middle": 7, "quotient": 3},
            ],
        }
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_text(json.dumps(payload, indent=2) + "\n")
    cert = json.loads(OUTPUT.read_text())
    assert cert["input"]["sha256"] == hashlib.sha256(raw).hexdigest()
    lower, upper = set(cert["lower"]), set(cert["upper"])
    assert lower == set(LOWER) and upper == set(range(n))
    assert {(e["u"], e["v"]) for e in case["middles"]} == {
        (u, v) for u in range(n) for v in range(n)}
    assert len(case["middles"]) == n*n
    for u, v, middle in rules:
        assert len(middle) == n and all(z >= 0 for z in middle)
        expected = [x+y for x, y in zip(case["dimensions"][u], case["dimensions"][v])]
        actual = [sum(middle[j]*case["dimensions"][j][i] for j in range(n))
                  for i in range(2)]
        assert actual == expected
        if u in lower and v in lower:
            assert support(middle) <= lower
    r = cert["R"]
    assert {i for i in range(n) if case["ext"][r][i] == 0} == lower
    assert {i for i in range(n) if case["ext"][i][r] == 0} == lower
    assert simples(lower, rules) == cert["old_simples"]
    assert simples(upper, rules) == cert["upper_simples"]
    assert set(cert["upper_simples"]) - lower == {cert["new_simple"]}
    x, t = cert["lost_simple"], cert["new_simple"]
    assert x in cert["old_simples"] and x not in cert["upper_simples"]
    assert case["hom"][x][t] == case["hom"][t][x] == 0
    allowed = set(rules)
    assert {r["seed"] for r in cert["forcing_chains"]} == upper-lower
    for record in cert["forcing_chains"]:
        known = lower | {record["seed"]}
        for step in record["steps"]:
            u, v, middle = step["u"], step["v"], tuple(step["middle"])
            assert (u, v, middle) in allowed
            assert u in known and v in known
            known |= support(middle)
        assert t in known
    for cut_name in ("displayed_cut", "intermediate_cut"):
        cut = cert[cut_name]
        middle = tuple(int(i == cut["middle"]) for i in range(n))
        assert (cut["submodule"], cut["quotient"], middle) in allowed
    cuts = [[u, v] for u, v, middle in rules if sum(middle) == 1 and middle[x] == 1]
    assert cuts == cert["cuts_of_lost_simple"]
    assert all(t not in ends for ends in cuts)
    assert r in lower and r not in cert["old_simples"]
    for cut in cert["approximation_cuts"]:
        middle = tuple(int(i == cut["middle"]) for i in range(n))
        assert (cut["submodule"], cut["quotient"], middle) in allowed
        assert cut["middle"] in cert["old_simples"]
    print("Verified: closed lower support, Ext-perpendicular description, 13 cover")
    print("forcing certificates, simple families, Hom vanishing, and four displayed cuts.")


if __name__ == "__main__":
    main()
