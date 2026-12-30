"""Construct binary extension implications from finite AR Hom hammocks.

Construction uses integer ladder values and bounded multiplicity enumeration.
Preserved extension tables and closure certificates are verification inputs
only. No weight solver or new algebra/module computation is run.
"""

import hashlib
import json
import platform
import sys
from datetime import datetime
from itertools import combinations_with_replacement
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.finite_ar_reconstruction import _ladder_sum


def support_mask(vector):
    return sum(1 << i for i, value in enumerate(vector) if value)


def close(mask, rules):
    rounds = 0
    while True:
        following = mask
        for premise, conclusion in rules:
            if premise & mask == premise:
                following |= conclusion
        if following == mask:
            return mask, rounds
        mask = following
        rounds += 1


def bounded_vectors(columns, projectives, bound):
    """All nonnegative mu with H mu <= bound and equality at projectives."""
    n = len(columns)

    def visit(j, residual, prefix):
        if j == n:
            if all(residual[p] == 0 for p in projectives):
                yield tuple(prefix)
            return
        limit = min(residual[i] // value
                    for i, value in enumerate(columns[j]) if value)
        for multiplicity in range(limit + 1):
            following = tuple(residual[i] - multiplicity * columns[j][i]
                              for i in range(n))
            yield from visit(j + 1, following, prefix + [multiplicity])

    yield from visit(0, tuple(bound), [])


def construct(right, tau):
    n = len(right)
    columns = tuple(_ladder_sum(right, tau, tuple(int(i == j) for i in range(n)))
                    for j in range(n))
    projectives = tuple(j for j in range(n) if not any(row[j] for row in tau))
    hom = tuple(zip(*columns))
    mesh = tuple(tuple(int(i == j) - right[i][j] + tau[i][j]
                       for j in range(n)) for i in range(n))
    assert all(sum(hom[i][k] * mesh[k][j] for k in range(n)) == int(i == j)
               for i in range(n) for j in range(n)), "ladder/mesh inverse mismatch"
    assert all(sum(hom[p][j] for p in projectives) > 0 for j in range(n))
    table = []
    for a, b in combinations_with_replacement(range(n), 2):
        bound = tuple(columns[a][i] + columns[b][i] for i in range(n))
        vectors = list(bounded_vectors(columns, projectives, bound))
        # Independent witness checks after recursive enumeration.
        assert len(vectors) == len(set(vectors))
        split = tuple(int(i == a) + int(i == b) for i in range(n))
        assert split in vectors
        conclusion = 0
        for mu in vectors:
            value = tuple(sum(hom[i][j] * mu[j] for j in range(n)) for i in range(n))
            assert all(value[i] <= bound[i] for i in range(n))
            assert all(value[p] == bound[p] for p in projectives)
            conclusion |= support_mask(mu)
        premise = (1 << a) | (1 << b)
        table.append({"pair": [a, b], "premise_mask": premise,
                      "conclusion_mask": conclusion & ~premise,
                      "multiplicity_witnesses": vectors})
    return {"hom_matrix": hom, "projectives": projectives, "pairs": table}


def main():
    source = ROOT / "data/enomoto-questions/eno011-extension-check.json"
    raw = source.read_bytes()
    prior = json.loads(raw)
    assert prior["complete"]
    output = {"date": datetime.now().astimezone().isoformat(), "agent": "/root",
              "python": platform.python_version(),
              "source": str(source.relative_to(ROOT)),
              "source_sha256": hashlib.sha256(raw).hexdigest(), "cases": []}
    for case in prior["cases"]:
        n = case["indecomposables"]
        record = construct(case["theta_right"], case["tau_right"])
        rules = [(r["premise_mask"], r["conclusion_mask"])
                 for r in record["pairs"] if r["conclusion_mask"]]
        actual_extensions = [(1 << e["quotient"] | 1 << e["submodule"],
                              support_mask(e["middle"])) for e in case["extensions"]]
        pair_index = {tuple(r["pair"]): r for r in record["pairs"]}
        for e in case["extensions"]:
            key = tuple(sorted((e["quotient"], e["submodule"])))
            witnesses = pair_index[key]["multiplicity_witnesses"]
            assert tuple(e["middle"]) in witnesses, "recorded extension missing"
        decisions = {c["support_mask"]: c["closed"] for c in case["certificates"]}
        assert set(decisions) == set(range(1 << n))
        closed = [mask for mask, value in decisions.items() if value]
        closures = []
        for mask in range(1 << n):
            expected = (1 << n) - 1
            for superset in closed:
                if mask & superset == mask:
                    expected &= superset
            result, rounds = close(mask, rules)
            from_extensions, _ = close(mask, actual_extensions)
            assert result == expected == from_extensions, (case["name"], mask)
            closures.append({"support_mask": mask, "closure_mask": result,
                             "rounds": rounds})
        record.update({"name": case["name"], "source_field": case["field"],
                       "indecomposables": n, "theta_right": case["theta_right"],
                       "tau_right": case["tau_right"],
                       "dimension_vectors": case["dimension_vectors"],
                       "nontrivial_rules": len(rules),
                       "admitted_vectors": sum(len(r["multiplicity_witnesses"])
                                               for r in record["pairs"]),
                       "checked_supports": len(closures), "closed_supports": len(closed),
                       "max_rounds": max(c["rounds"] for c in closures),
                       "closures": closures})
        output["cases"].append(record)
        print(json.dumps({k: record[k] for k in
                          ("name", "indecomposables", "nontrivial_rules", "admitted_vectors",
                           "checked_supports", "closed_supports", "max_rounds")}))
    destination = ROOT / "data/extension-closed-subcategories/binary-hammock-implications.json"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(output, indent=2) + "\n")
    print(destination.relative_to(ROOT))


if __name__ == "__main__":
    main()
