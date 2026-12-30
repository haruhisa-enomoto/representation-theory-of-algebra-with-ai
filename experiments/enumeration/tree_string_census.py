"""Census of tree string algebras: L_Q / R_Q / L_I / R_I beyond the line.

Tree string algebras (string algebras on tree quivers) are always
representation-finite and THIN (walks on a tree do not repeat vertices),
so the thin support engine applies. This is the owner-requested
string/gentle/rad^2-zero broadening beyond type-A lines.

Cases: 3-star and 4-star quivers with rad^2 = 0 or gentle relations
(the 4-star gentle "crossing" pattern = two composing flows through the
hub — the bh-campaign row 28 crossing algebra), a 6-vertex gentle
caterpillar, and an E6-shaped gentle tree. String-algebra conditions
are validated before building (in/out degree <= 2, one surviving
composition per arrow side).

Checks: |L_Q| = |L_S| in every case (the OP count identity on this
class); rad^2 = 0 cases must have palindromic R_Q (the cross-thread
r2z theorem, bh row 28a).

Conventions: GF(2); arrows listed with relations as arrow-index pairs
(a, b) = "a then b is zero"; R_X coefficient lists by #ind.

Run from repo root:

    uv run python experiments/enumeration/tree_string_census.py

Writes data/enumeration/tree_string_census_v1.json and
results/enumeration/tree_string_census_v1.md.
"""

import json
from pathlib import Path

from subcat.thinreps import ThinAlgebra, tree_string_algebra

REPO = Path(__file__).resolve().parents[2]

CONVENTIONS = (
    "GF(2); tree string algebras; relations are arrow-index pairs (a,b) "
    "meaning composite a-then-b = 0; R_X by #ind."
)

CASES = [
    ("star3_2in1out_r2z", 4, [(1, 0), (2, 0), (0, 3)], [(0, 2), (1, 2)], True),
    ("star3_2in1out_gentle", 4, [(1, 0), (2, 0), (0, 3)], [(0, 2)], False),
    ("star4_2in2out_r2z", 5, [(1, 0), (2, 0), (0, 3), (0, 4)],
     [(0, 2), (0, 3), (1, 2), (1, 3)], True),
    ("star4_2in2out_gentle_crossing", 5, [(1, 0), (2, 0), (0, 3), (0, 4)],
     [(0, 3), (1, 2)], False),
    ("caterpillar_gentle", 6, [(0, 1), (1, 2), (2, 3), (4, 1), (2, 5)],
     [(3, 1), (1, 2)], False),
    ("e6_shape_gentle", 6, [(0, 1), (1, 2), (2, 3), (3, 4), (5, 2)],
     [(4, 2)], False),
]


def check_string(nverts, arrows, relations):
    rel = set(relations)
    for v in range(nverts):
        assert sum(1 for (s, t) in arrows if t == v) <= 2
        assert sum(1 for (s, t) in arrows if s == v) <= 2
    for a, (s, t) in enumerate(arrows):
        succ = [b for b, (s2, _) in enumerate(arrows) if s2 == t and (a, b) not in rel]
        pred = [b for b, (_, t2) in enumerate(arrows) if t2 == s and (b, a) not in rel]
        assert len(succ) <= 1 and len(pred) <= 1, f"not string at arrow {a}"


def qpoly(masks):
    mx = max(bin(m).count("1") for m in masks)
    c = [0] * (mx + 1)
    for m in masks:
        c[bin(m).count("1")] += 1
    return c


def main():
    print(CONVENTIONS)
    records = []
    for name, nv, arrows, rels, is_r2z in CASES:
        check_string(nv, arrows, rels)
        A = ThinAlgebra(tree_string_algebra(name, nv, arrows, rels))
        LQ, LS, LI = A.enumerate_LQ(), A.enumerate_LS(), A.enumerate_LI()
        rq, ri = qpoly(LQ), qpoly(LI)
        assert len(LQ) == len(LS), (name, "OP count identity fails?!")
        palin = rq == rq[::-1]
        if is_r2z:
            assert palin, (name, "r2z theorem violated?!")
        rec = {"case": name, "n_ind": A.n, "LQ": len(LQ), "LI": len(LI),
               "R_Q": rq, "R_I": ri, "R_Q_palindromic": palin}
        records.append(rec)
        print(f"{name}: #ind={A.n} |LQ|={len(LQ)} |LI|={len(LI)} "
              f"R_Q palin={palin}")
        print(f"   R_Q={rq}")
        print(f"   R_I={ri}")
    out = {"name": "tree_string_census_v1", "date": "2026-07-13",
           "command": "uv run python experiments/enumeration/tree_string_census.py",
           "conventions": CONVENTIONS, "records": records}
    (REPO / "data/enumeration").mkdir(parents=True, exist_ok=True)
    (REPO / "results/enumeration").mkdir(parents=True, exist_ok=True)
    (REPO / "data/enumeration/tree_string_census_v1.json").write_text(
        json.dumps(out, indent=1))
    lines = ["# Tree string algebra census v1", "",
             f"- Command: `{out['command']}`",
             f"- Conventions: {CONVENTIONS}",
             "- |L_Q| = |L_S| checked (OP count identity) in every case;",
             "  rad^2-zero cases verified palindromic (r2z theorem).", "",
             "| case | #ind | |L_Q| | |L_I| | R_Q palindromic |",
             "|---|---|---|---|---|"]
    for r in records:
        lines.append(f"| {r['case']} | {r['n_ind']} | {r['LQ']} | {r['LI']} "
                     f"| {r['R_Q_palindromic']} |")
    lines += ["", "Full polynomials in the JSON."]
    (REPO / "results/enumeration/tree_string_census_v1.md").write_text(
        "\n".join(lines) + "\n")
    print("wrote tree_string_census_v1 data + results")


if __name__ == "__main__":
    main()
