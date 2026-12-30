"""Orientation spectrum of subcategory/pretorsion counts in hereditary type A.

For every quiver-iso class of orientations of the A_n line (2 <= n <= NMAX),
compute with the thin support engine (lib/python/subcat/thinreps.py):

  |L_Q|, |L_S|  (ORT check: both = (n+1)!),
  #PT           (pretorsion theories, Theorem A criterion =
                 pretorsion-partner ledger row 1; strict form r(X)=r(t(X))),
  #torsion      (pairs with T cap F = 0; Catalan check C_{n+1}),
  |im phi|      (distinct minimal partners, via intersections of partner sets,
                 pretorsion-partner row 13),
  #middles      (distinct T cap F = |L_I|, pretorsion-partner rows 34/44).

Conventions: GF(2); orientation word w over {R, L}, w[i] = R means arrow
i -> i+1; quiver-iso classes identify w with reverse(flip(w)); the opposite
algebra is flip(w).  Calibration targets embedded below must match or the
run aborts: PT 17/155/163/2073/2297/2441/38227, torsion Catalan, im phi
15/14/52/46/43/203, middles 56/64/608/784/880/9440 (pretorsion-partner
ledger rows 9/18; image-closed li_small_census; median Genocchi row 35).

Run from repo root:

    uv run python experiments/enumeration/type_a_orientation_spectrum.py [NMAX]

Writes data/enumeration/type_a_orientation_spectrum_v1.json and
results/enumeration/type_a_orientation_spectrum_v1.md (appending _n6 suffix
for NMAX >= 6 is NOT done: one file, scope recorded inside).
"""

import json
import sys
import time
from math import comb, factorial
from pathlib import Path

from subcat.thinreps import ThinAlgebra, line_algebra, opposite_word, orientation_classes

REPO = Path(__file__).resolve().parents[2]

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 5

CONVENTIONS = (
    "GF(2); w[i]=R means arrow i->i+1; iso classes w ~ reverse(flip(w)); "
    "PT by Theorem A (pretorsion-partner row 1, strict reject form); "
    "middles = |L_I|; im phi via partner-set intersections (row 13)."
)

CALIBRATION = {
    ("R", None): dict(PT=17, torsion=5, im_phi=5, middles=8),
    ("RR", None): dict(PT=155, torsion=14, im_phi=15, middles=56),
    ("RL", None): dict(PT=163, torsion=14, im_phi=14, middles=64),
    ("RRR", None): dict(PT=2073, torsion=42, im_phi=52, middles=608),
    ("RRL", None): dict(PT=2297, torsion=42, im_phi=46, middles=784),
    ("RLR", None): dict(PT=2441, torsion=42, im_phi=43, middles=880),
    ("RRRR", None): dict(PT=38227, torsion=132, im_phi=203, middles=9440),
}


def catalan(m: int) -> int:
    return comb(2 * m, m) // (m + 1)


def main() -> None:
    print(CONVENTIONS)
    records = []
    for n in range(2, NMAX + 1):
        for cls in orientation_classes(n):
            w = cls[0]
            t0 = time.time()
            A = ThinAlgebra(line_algebra(f"A{n}_{w}", w))
            r = A.pretorsion_count()
            r.update(
                word=w,
                iso_class=cls,
                n=n,
                opposite=opposite_word(w),
                seconds=round(time.time() - t0, 1),
            )
            assert r["LQ"] == factorial(n + 1) == r["LS"], ("ORT check failed", r)
            assert r["torsion"] == catalan(n + 1), ("Catalan check failed", r)
            key = (w, None)
            if key in CALIBRATION:
                for k, v in CALIBRATION[key].items():
                    assert r[k] == v, ("calibration failed", w, k, r[k], v)
            records.append(r)
            print(
                f"n={n} w={w:8s} PT={r['PT']:9d} tors={r['torsion']:5d} "
                f"imphi={r['im_phi']:6d} L_I={r['middles']:7d} ({r['seconds']}s)"
            )
        # op-invariance verification (pretorsion-partner row 11): the counts
        # of a class and of its opposite's class must agree.
        by_word = {}
        for rec in records:
            if rec["n"] == n:
                for word in rec["iso_class"]:
                    by_word[word] = rec
        for rec in records:
            if rec["n"] == n:
                mate = by_word[rec["opposite"]]
                assert mate["PT"] == rec["PT"], ("op-invariance failed", rec, mate)
    out = {
        "name": "type_a_orientation_spectrum_v1",
        "date": "2026-07-12",
        "command": f"uv run python experiments/enumeration/type_a_orientation_spectrum.py {NMAX}",
        "conventions": CONVENTIONS,
        "nmax": NMAX,
        "records": records,
    }
    (REPO / "data/enumeration").mkdir(parents=True, exist_ok=True)
    (REPO / "results/enumeration").mkdir(parents=True, exist_ok=True)
    (REPO / "data/enumeration/type_a_orientation_spectrum_v1.json").write_text(
        json.dumps(out, indent=1)
    )
    lines = [
        "# Type A orientation spectrum v1",
        "",
        f"- Date: 2026-07-12; scope n = 2..{NMAX}, every quiver-iso class.",
        "- Script: `experiments/enumeration/type_a_orientation_spectrum.py`",
        f"- Command: `uv run python experiments/enumeration/type_a_orientation_spectrum.py {NMAX}`",
        f"- Conventions: {CONVENTIONS}",
        "- Checks passed: |L_Q| = |L_S| = (n+1)!, torsion = Catalan C_{n+1},",
        "  calibration table (pretorsion rows 9/18, image-closed census,",
        "  median Genocchi), op-invariance of #PT within each n.",
        "",
        "| n | word | #PT | torsion | im phi | L_I = #middles |",
        "|---|---|---|---|---|---|",
    ]
    for r in records:
        lines.append(
            f"| {r['n']} | {r['word']} | {r['PT']} | {r['torsion']} "
            f"| {r['im_phi']} | {r['middles']} |"
        )
    (REPO / "results/enumeration/type_a_orientation_spectrum_v1.md").write_text(
        "\n".join(lines) + "\n"
    )
    print("wrote data/enumeration/type_a_orientation_spectrum_v1.json + results md")


if __name__ == "__main__":
    main()
