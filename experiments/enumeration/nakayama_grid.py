"""Subcategory/pretorsion counting grids for Nakayama-type thin algebras.

Three families, all with the thin support engine
(lib/python/subcat/thinreps.py), GF(2), Theorem A pretorsion criterion
(pretorsion-partner ledger row 1, strict reject form):

  (A) linear Nakayama kA_n/rad^l  (orientation word R^{n-1}, max_run = l),
      2 <= l <= n-1 nontrivial; the hereditary column l >= n is the known
      Genocchi/Bell/median-Genocchi story and is included for l = n-1+1
      only as calibration when cheap.
  (B) cyclic Nakayama kQ~_n/rad^k, 2 <= k <= n (k = n included when
      affordable; all vertex dims stay <= 1 for k <= n).
  (C) orientation x truncation: every quiver-iso class of A_n orientations
      with rad^l = 0 (monomial line algebras), n <= 5, l in {2, 3}.

Reported per case: |L_Q|, |L_S|, #PT, #torsion, |im phi|,
#middles (= |L_I| by pretorsion-partner rows 34/44, calibrated against the
image-closed census).  Calibration targets embedded below abort the run on
mismatch: linear (3,2) PT 91 L_I 28 |L_Q| 18; (4,2) L_I 100; (4,3) L_I 304;
cyclic (2,2) L_I 13, (3,2) 45, (3,3) 178 (image-closed
data/image-closed/li_small_census.json).

Run from repo root:

    uv run python experiments/enumeration/nakayama_grid.py [NMAX_LINEAR]

Writes data/enumeration/nakayama_grid_v1.json and
results/enumeration/nakayama_grid_v1.md.
"""

import json
import sys
import time
from pathlib import Path

from subcat.thinreps import ThinAlgebra, cyclic_nakayama, line_algebra, orientation_classes

REPO = Path(__file__).resolve().parents[2]

NMAX_LINEAR = int(sys.argv[1]) if len(sys.argv) > 1 else 6

CONVENTIONS = (
    "GF(2); linear Nakayama = word R^(n-1) with max_run=l (rad^l = 0); "
    "cyclic Nakayama kQ~_n/rad^k arcs; PT by Theorem A (row 1, strict); "
    "middles = |L_I| (rows 34/44)."
)

CALIBRATION = {
    ("lin", 3, 2): dict(PT=91, middles=28, LQ=18),
    ("lin", 4, 2): dict(middles=100),
    ("lin", 4, 3): dict(middles=304),
    ("cyc", 2, 2): dict(middles=13),
    ("cyc", 3, 2): dict(middles=45),
    ("cyc", 3, 3): dict(middles=178),
}


def check(kind, n, l, r):
    for k, v in CALIBRATION.get((kind, n, l), {}).items():
        assert r[k] == v, ("calibration failed", kind, n, l, k, r[k], v)


def main() -> None:
    print(CONVENTIONS)
    records = []

    for n in range(2, NMAX_LINEAR + 1):
        for l in range(2, n):
            t0 = time.time()
            A = ThinAlgebra(line_algebra(f"lin_n{n}_r{l}", "R" * (n - 1), max_run=l))
            r = A.pretorsion_count()
            r.update(kind="lin", n=n, l=l, seconds=round(time.time() - t0, 1))
            check("lin", n, l, r)
            records.append(r)
            print(
                f"lin  n={n} l={l}: LQ={r['LQ']:5d} PT={r['PT']:8d} "
                f"tors={r['torsion']:5d} imphi={r['im_phi']:5d} "
                f"L_I={r['middles']:6d} ({r['seconds']}s)"
            )

    for n in range(2, 6):
        for k in range(2, n + 1):
            if n * k > 20:
                print(f"cyc  n={n} k={k}: skipped (2^{n*k} subset scan too large)")
                continue
            t0 = time.time()
            A = ThinAlgebra(cyclic_nakayama(f"cyc_n{n}_r{k}", n, k))
            r = A.pretorsion_count()
            r.update(kind="cyc", n=n, l=k, seconds=round(time.time() - t0, 1))
            check("cyc", n, k, r)
            records.append(r)
            print(
                f"cyc  n={n} k={k}: LQ={r['LQ']:5d} PT={r['PT']:8d} "
                f"tors={r['torsion']:5d} imphi={r['im_phi']:5d} "
                f"L_I={r['middles']:6d} ({r['seconds']}s)"
            )

    for n in range(3, 6):
        for cls in orientation_classes(n):
            w = cls[0]
            if set(w) == {"R"} or set(w) == {"L"}:
                continue  # linear covered above
            for l in (2, 3):
                if l >= n:
                    continue
                t0 = time.time()
                A = ThinAlgebra(line_algebra(f"A{n}_{w}_r{l}", w, max_run=l))
                r = A.pretorsion_count()
                r.update(kind="orient", n=n, l=l, word=w, iso_class=cls,
                         seconds=round(time.time() - t0, 1))
                records.append(r)
                print(
                    f"or   n={n} w={w} l={l}: LQ={r['LQ']:5d} PT={r['PT']:8d} "
                    f"tors={r['torsion']:5d} imphi={r['im_phi']:5d} "
                    f"L_I={r['middles']:6d} ({r['seconds']}s)"
                )

    out = {
        "name": "nakayama_grid_v1",
        "date": "2026-07-12",
        "command": f"uv run python experiments/enumeration/nakayama_grid.py {NMAX_LINEAR}",
        "conventions": CONVENTIONS,
        "records": records,
    }
    (REPO / "data/enumeration").mkdir(parents=True, exist_ok=True)
    (REPO / "results/enumeration").mkdir(parents=True, exist_ok=True)
    (REPO / "data/enumeration/nakayama_grid_v1.json").write_text(json.dumps(out, indent=1))
    lines = [
        "# Nakayama-type counting grids v1",
        "",
        "- Date: 2026-07-12. Script: `experiments/enumeration/nakayama_grid.py`",
        f"- Command: `uv run python experiments/enumeration/nakayama_grid.py {NMAX_LINEAR}`",
        f"- Conventions: {CONVENTIONS}",
        "- Calibrations passed: linear (3,2) PT 91 / L_I 28 / |L_Q| 18;",
        "  (4,2)/(4,3) L_I 100/304; cyclic (2,2)/(3,2)/(3,3) L_I 13/45/178.",
        "",
        "| kind | n | l/k | word | |L_Q| | #PT | torsion | im phi | L_I |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for r in records:
        lines.append(
            f"| {r['kind']} | {r['n']} | {r['l']} | {r.get('word', '')} "
            f"| {r['LQ']} | {r['PT']} | {r['torsion']} | {r['im_phi']} "
            f"| {r['middles']} |"
        )
    (REPO / "results/enumeration/nakayama_grid_v1.md").write_text("\n".join(lines) + "\n")
    print("wrote data/enumeration/nakayama_grid_v1.json + results md")


if __name__ == "__main__":
    main()
