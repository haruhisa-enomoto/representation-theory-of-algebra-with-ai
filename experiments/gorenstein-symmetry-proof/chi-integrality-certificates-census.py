#!/usr/bin/env python3
"""P-38: chi-integrality certificates for infinite self-injective dimension
across the whole homogeneous census.

Claim 42(2) + claim 44: if id(_A A) < infinity then the left-Cartan
system C^T x = C 1 has an integer solution (namely x = chi). The mirror
system C x' = C^T 1 plays the same role for id(A_A) (Cartan of A^op is
C^T). Contrapositive: if a system has NO integer solution, that side's
self-injective dimension is INFINITE — a certificate needing only the
Cartan matrix.

For length-homogeneous ideals (every censused stratum file), the Cartan
matrix is pure key arithmetic:
  dim e_v A e_w = [v = w] + #arrows(v -> w)
                + sum_d (#paths_d(v -> w) - rank of the ideal component),
with d running over the degrees below the Loewy length. No engine.

Sweep: ALL rows of every homogeneous stratum file (GS-1, 2, 4, 5, 6, 7,
8, 11 — GF(2) and GF(3), Loewy 4 and 5, two/three/four simples).
Classification per row:
  - both systems unsolvable over Z: both ids infinite CERTIFIED — the
    row is decided (GSC holds vacuously), upgraded from "undecided";
  - exactly one side unsolvable: that side is infinite certified; the
    row is a counterexample iff the OTHER side is finite — target list;
  - both solvable: no information.

Validation built in:
  - every GORENSTEIN row of every file must have both systems solvable
    (asserted — a single failure would falsify the pipeline);
  - the 9 GF(2) + 26 GF(3) id-2 anchors must reproduce the stored chi
    vectors exactly (asserted against the P-34/P-35 data files),
    pinning the orientation convention via the asymmetric LT value.

Output: data/gorenstein-symmetry-proof/chi-integrality-certificates-census.json
"""

from __future__ import annotations

import json
import time
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CX = ROOT / "data/gorenstein-symmetry-counterexample"
OUT_FILE = ROOT / "data/gorenstein-symmetry-proof/chi-integrality-certificates-census.json"

FILES = sorted(
    p.name
    for p in CX.glob("stratum*.json")
)


def paths_of_degree(arrows, degree):
    endpoints = {n: (s, t) for n, s, t in arrows}
    by_source = {}
    for n, s, t in arrows:
        by_source.setdefault(s, []).append((n, t))
    answer = []

    def extend(prefix, position):
        if len(prefix) == degree:
            answer.append(tuple(prefix))
            return
        for n, t in by_source.get(position, ()):
            extend(prefix + [n], t)

    for n, s, t in arrows:
        extend([n], t)
    components = {}
    for p in answer:
        if len(p) != degree:
            continue
        components.setdefault(
            (endpoints[p[0]][0], endpoints[p[-1]][1]), []
        ).append(p)
    return components


def rank_of_members(members, field):
    if field == "GF(2)":
        n = len(members)
        rank = n.bit_length() - 1
        assert 1 << rank == n, "GF(2) subspace list size not a power of 2"
        return rank
    return len(members)  # GF(3): independent RREF rows


def cartan_from_key(arrows, nverts, loewy, key, field):
    C = [[0] * nverts for _ in range(nverts)]
    for v in range(nverts):
        C[v][v] = 1
    for _, s, t in arrows:
        C[s - 1][t - 1] += 1
    degrees = list(range(2, loewy))
    assert len(key) == len(degrees), (len(key), degrees)
    for part, degree in zip(key, degrees):
        comps = paths_of_degree(arrows, degree)
        part_map = {tuple(c): members for c, members in part}
        assert set(part_map) <= set(comps), (set(part_map), set(comps))
        for (s, t), paths in comps.items():
            members = part_map.get((s, t), [0] if field == "GF(2)" else [])
            rank = rank_of_members(members, field)
            assert 0 <= rank <= len(paths)
            C[s - 1][t - 1] += len(paths) - rank
    return C


def _solvable_check(M, b):
    """Exact integer-solvability by Smith normal form (fresh, textbook)."""
    A = [row[:] for row in M]
    n, m = len(A), len(A[0])
    U = [[int(i == j) for j in range(n)] for i in range(n)]  # row ops
    t = 0
    while t < min(n, m):
        # find global minimal nonzero entry in A[t:][t:]
        piv = None
        best = None
        for i in range(t, n):
            for j in range(t, m):
                if A[i][j] and (best is None or abs(A[i][j]) < best):
                    piv, best = (i, j), abs(A[i][j])
        if piv is None:
            break
        i0, j0 = piv
        A[t], A[i0] = A[i0], A[t]
        U[t], U[i0] = U[i0], U[t]
        for row in A:
            row[t], row[j0] = row[j0], row[t]
        dirty = False
        for i in range(n):
            if i != t and A[i][t]:
                q = A[i][t] // A[t][t]
                A[i] = [x - q * y for x, y in zip(A[i], A[t])]
                U[i] = [x - q * y for x, y in zip(U[i], U[t])]
                if A[i][t]:
                    dirty = True
        for j in range(m):
            if j != t and A[t][j]:
                q = A[t][j] // A[t][t]
                for row in A:
                    row[j] -= q * row[t]
                if A[t][j]:
                    dirty = True
        if dirty:
            continue
        t += 1
    c = [sum(U[i][k] * b[k] for k in range(n)) for i in range(n)]
    for i in range(n):
        d = A[i][i] if i < m else 0
        if d:
            if c[i] % d:
                return False
        else:
            if c[i]:
                return False
    return True


def rational_solution(M, b):
    n = len(M)
    aug = [[Fraction(x) for x in row] + [Fraction(bb)] for row, bb in zip(M, b)]
    r = 0
    for c in range(n):
        piv = next((i for i in range(r, n) if aug[i][c]), None)
        if piv is None:
            continue
        aug[r], aug[piv] = aug[piv], aug[r]
        aug[r] = [x / aug[r][c] for x in aug[r]]
        for i in range(n):
            if i != r and aug[i][c]:
                f = aug[i][c]
                aug[i] = [x - f * y for x, y in zip(aug[i], aug[r])]
        r += 1
    # unique solution only when full rank
    if r < n:
        return None
    return [aug[i][n] for i in range(n)]


def analyse_row(arrows, nverts, loewy, key, field):
    C = cartan_from_key(arrows, nverts, loewy, key, field)
    Ct = [[C[j][i] for j in range(nverts)] for i in range(nverts)]
    row_sums = [sum(C[i]) for i in range(nverts)]
    col_sums = [sum(C[j][i] for j in range(nverts)) for i in range(nverts)]
    left_ok = _solvable_check(Ct, row_sums)   # C^T chi = C 1
    right_ok = _solvable_check(C, col_sums)   # C chi' = C^T 1
    det = None
    if nverts == 2:
        det = C[0][0] * C[1][1] - C[0][1] * C[1][0]
    return C, det, left_ok, right_ok


def main() -> None:
    t0 = time.time()
    summary = []
    targets = []
    validation_failures = 0
    for name in FILES:
        data = json.loads((CX / name).read_text())
        arrows = [tuple(a) for a in data["arrows"]]
        nverts = max(max(s, t) for _, s, t in arrows)
        loewy = 5 if "loewy5" in name else 4
        field = data.get("field", "GF(2)")
        assert field in ("GF(2)", "GF(3)"), field
        counts = {
            "rows": 0,
            "certified_both_infinite": 0,
            "left_only_infinite": 0,
            "right_only_infinite": 0,
            "no_information": 0,
            "gorenstein_checked": 0,
        }
        for idx, row in enumerate(data["rows"]):
            counts["rows"] += 1
            C, det, left_ok, right_ok = analyse_row(
                arrows, nverts, loewy, row["key"], field
            )
            assert sum(map(sum, C)) == row["algebra_dimension"], (
                name, idx, C, row["algebra_dimension"]
            )
            if row["status"] == "gorenstein":
                counts["gorenstein_checked"] += 1
                assert left_ok and right_ok, (name, idx, C)
                continue
            if not left_ok and not right_ok:
                counts["certified_both_infinite"] += 1
            elif not left_ok:
                counts["left_only_infinite"] += 1
                targets.append(
                    {"file": name, "row_index": idx, "side_open": "right",
                     "cartan": C, "key": row["key"]}
                )
            elif not right_ok:
                counts["right_only_infinite"] += 1
                targets.append(
                    {"file": name, "row_index": idx, "side_open": "left",
                     "cartan": C, "key": row["key"]}
                )
            else:
                counts["no_information"] += 1
        summary.append({"file": name, "field": field, "loewy": loewy, **counts})
        print(name, counts, flush=True)

    # anchor validation: reproduce stored chi on the 35 id-2 anchors
    anchors_checked = 0
    gf2 = json.loads(
        (ROOT / "data/gorenstein-symmetry-proof/euler-chi-vectors-id2-gf2-loewy4.json").read_text()
    )
    p32_quivers = {
        "LT": (("x", 1, 1), ("a", 1, 2), ("b", 1, 2), ("c", 2, 1)),
        "LL": (("x", 1, 1), ("y", 2, 2), ("a", 1, 2), ("b", 2, 1)),
    }
    for r in gf2["results"]:
        arrows = p32_quivers[r["class"]]
        C, det, _, _ = analyse_row(arrows, 2, 4, r["key"], "GF(2)")
        Ct = [[C[j][i] for j in range(2)] for i in range(2)]
        chi = rational_solution(Ct, [sum(C[0]), sum(C[1])])
        assert chi == [Fraction(x) for x in r["chi"]], (r["class"], C, chi, r["chi"])
        anchors_checked += 1
    gf3 = json.loads(
        (ROOT / "data/gorenstein-symmetry-proof/euler-chi-vectors-id2-gf3-loewy4.json").read_text()
    )
    for r in gf3["results"]:
        arrows = p32_quivers[r["class"]]
        C, det, _, _ = analyse_row(arrows, 2, 4, r["key"], "GF(3)")
        Ct = [[C[j][i] for j in range(2)] for i in range(2)]
        chi = rational_solution(Ct, [sum(C[0]), sum(C[1])])
        assert chi == [Fraction(x) for x in r["chi"]], (r["class"], C, chi, r["chi"])
        anchors_checked += 1
    print(f"anchor validation: {anchors_checked}/35 chi vectors reproduced")

    totals = {}
    for s in summary:
        for k in ("rows", "certified_both_infinite", "left_only_infinite",
                  "right_only_infinite", "no_information", "gorenstein_checked"):
            totals[k] = totals.get(k, 0) + s[k]
    print("TOTALS:", totals)
    OUT_FILE.write_text(
        json.dumps(
            {
                "schema": "chi-integrality-certificates-v1",
                "scope": (
                    "every row of every homogeneous census stratum file "
                    f"({len(FILES)} files); pure Cartan key arithmetic, "
                    "no engine; validated on all 35 id-2 anchors and on "
                    "every Gorenstein row"
                ),
                "files": summary,
                "totals": totals,
                "anchors_validated": anchors_checked,
                "one_sided_targets": targets,
                "total_seconds": round(time.time() - t0, 2),
            },
            indent=1,
        )
    )
    print("wrote", OUT_FILE)


if __name__ == "__main__":
    main()
