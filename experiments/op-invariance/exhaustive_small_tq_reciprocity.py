"""Exhaustive mesh reciprocity over ALL valid translation quivers, n <= 5.

Exhaustive base-case verification of the valid-mesh reciprocity conjecture
(threads/op-invariance/notes/2026-07-16-115905-claude-mesh-reciprocity-is-
reversal-invariance-at-validity.md): for every finite valued translation
quiver satisfying [IT2] Definition 1.7 whose mesh matrix K is unimodular,
`Q_num(K^{-1}, q) = Q_num(K^{-T}, q)`.

Conventions:
- Vertices 0..n-1; the legacy tq format {"n", "arrows", "tau"} means all
  vertex weights 1 and all arrow valuations (1,1) (simple arrows); at most
  one arrow per ordered pair; loops allowed when valid; tau is an injective
  partial map given by its graph {z: tau(z)}; z is projective iff z is NOT
  a key of tau.  Validity is decided solely by
  it_abcd_battery.validate_valued_translation_quiver ([IT2] Def. 1.7); in
  this format the only nontrivial axiom is translation incidence: arrow
  (y,z) exists iff arrow (tau z, y) exists, at every nonprojective z.
- Mesh matrix K: column y is [y] + [tau y] - sum of sources of arrows into
  y (projective columns lack the tau term); function copied from
  mesh_pivot_reciprocity_sweep.
- Isomorphism = simultaneous relabeling of vertices in arrows and tau.
- Reciprocity is checked as q_poly == s_poly of a single numerical_polys
  call on H = K^{-1}: subset by subset, Q_num(H^T) = S_num(H) (transposing
  swaps the A^{-1}B- and CA^{-1}-nonnegativity gates and transposes the
  Schur complement), so Q_num(K^{-1},q) = Q_num(K^{-T},q) iff
  Q_num(H) = S_num(H).  This is exactly how
  mesh_pivot_reciprocity_sweep.analyze_tq records "reciprocity".

Enumeration (exact, up to isomorphism):
- taus: all injective partial maps on 0..n-1, grouped into conjugacy
  classes under S_n; one representative per class (minimal pair-mask).
- arrows: translation incidence forces arrow-set membership to be constant
  on each orbit of the injective partial map sigma(y,z) = (tau z, y)
  (defined for z nonprojective) on the n^2 ordered pairs, and every union
  of orbits satisfies incidence.  Orbits are paths ending at a free pair
  (projective target) or cycles; NOTE cycles carry one free bit each and
  are missed by naive forward closure from projective-target arrows only
  (e.g. the loop at a tau-fixed vertex).  All 2^(#orbits) arrow sets are
  enumerated; each specimen is still passed through the validator.
- dedup: within a tau class, iso classes = orbits of arrow masks under
  Stab(tau_rep) <= S_n; representative = orbit-minimal mask.  Equivalent
  to global min-over-n!-relabelings (cross-checked at n <= 3).

Self-checks (hard failures abort the run):
- n <= 3: independent brute force over ALL labeled (tau, arrow-set) pairs
  through the validator; labeled counts and canonical-key SETS must match.
- tau-empty class sizes must match OEIS A000595 (digraphs with loops up to
  iso): 2, 10, 104, 3044 for n = 1..4 (n = 5 recorded, warned only).
- the AR quiver of A2 (arrows (0,1),(1,2), tau {2: 0}) must occur up to
  iso among the valid n = 3 specimens and must validate.
- every enumerated specimen must pass the validator (else the closure
  logic is wrong: abort); the Bareiss integer determinant is cross-checked
  against exact fraction elimination on all n <= 4 specimens and every
  199th n = 5 specimen.

On any reciprocity failure: print the full tq immediately, write the
artifacts with the failure data, and stop the sweep (a minimal
counterexample beats a complete sweep).

Artifacts:
    data/op-invariance/exhaustive_small_tq_reciprocity.json
    results/op-invariance/exhaustive_small_tq_reciprocity.md

Run at repository root:

    uv run python experiments/op-invariance/exhaustive_small_tq_reciprocity.py
"""
from __future__ import annotations

from array import array
from collections import Counter
from datetime import datetime
from fractions import Fraction
from itertools import combinations, permutations
import json
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))
sys.path.insert(0, str(ROOT / "experiments/op-invariance"))

from it_abcd_battery import (  # noqa: E402
    it_abcd_ok,
    validate_valued_translation_quiver,
)

OUT_JSON = ROOT / "data/op-invariance/exhaustive_small_tq_reciprocity.json"
OUT_MD = ROOT / "results/op-invariance/exhaustive_small_tq_reciprocity.md"
COMMAND = (
    "uv run python experiments/op-invariance/"
    "exhaustive_small_tq_reciprocity.py"
)
CONVENTIONS = (
    "vertices 0..n-1; legacy tq format = vertex weights 1, arrow "
    "valuations (1,1); at most one arrow per ordered pair, loops allowed; "
    "tau an injective partial map, projective = not in dom(tau); validity "
    "= it_abcd_battery.validate_valued_translation_quiver ([IT2] Def. "
    "1.7); mesh matrix K columns [y]+[tau y]-[arrow sources into y] "
    "(projective columns lack the tau term); H = K^{-1} when |det K| = 1; "
    "reciprocity = Q_num(K^{-1},q) == Q_num(K^{-T},q), checked as "
    "q_poly == s_poly of one numerical_polys(H) call since "
    "Q_num(H^T) = S_num(H); enumeration exhaustive up to simultaneous "
    "vertex relabeling of (arrows, tau); exact integer/rational "
    "arithmetic throughout"
)
NOTES = [
    "sigma-cycle free bits: incidence partitions the n^2 ordered pairs "
    "into orbits of sigma(y,z)=(tau z, y); arrow sets = arbitrary unions "
    "of orbits; the spec's forward closure from projective-target arrows "
    "alone misses cycle orbits (e.g. a loop at a tau-fixed vertex), so "
    "each cycle orbit gets its own free bit",
    "dedup via tau conjugacy-class representatives + Stab(tau)-orbit "
    "minima instead of min over all n! relabelings per specimen; "
    "equivalent (cross-checked against brute force at n<=3) and needed "
    "for the 2^25-specimen empty-tau class at n=5",
    "Bareiss integer determinant used as unimodularity prefilter before "
    "the copied invert_unimodular; cross-checked against solve_exact on "
    "all n<=4 specimens and every 199th n=5 specimen",
    "IT-ABCD is computed for every valid iso class, not only unimodular "
    "ones; reciprocity is only defined/checked when |det K| = 1",
]
N_MAX = 5
DET_CROSSCHECK_STRIDE = 199
# digraphs with loops on n unlabeled vertices (= valid tqs with empty tau)
A000595 = {1: 2, 2: 10, 3: 104, 4: 3044, 5: 291968}

T0 = time.perf_counter()


# ---- exact linear algebra + mesh matrix -----------------------------------
# Copied verbatim from experiments/op-invariance/mesh_pivot_reciprocity_sweep
# .py (experiments may not import each other): solve_exact, numerical_polys,
# mesh_matrix, invert_unimodular.


def solve_exact(a, rhs):
    k = len(a)
    m = [
        [Fraction(v) for v in row] + list(rrow)
        for row, rrow in zip(a, rhs)
    ]
    det = Fraction(1)
    for col in range(k):
        piv = None
        for r in range(col, k):
            if m[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None, None
        if piv != col:
            m[col], m[piv] = m[piv], m[col]
            det = -det
        det *= m[col][col]
        inv = Fraction(1) / m[col][col]
        m[col] = [v * inv for v in m[col]]
        for r in range(k):
            if r != col and m[r][col] != 0:
                f = m[r][col]
                m[r] = [v - f * w for v, w in zip(m[r], m[col])]
    x = [row[k:] for row in m]
    return det, x


def numerical_polys(h, n):
    q_poly = Counter()
    s_poly = Counter()
    for mask in range(1 << n):
        e = [i for i in range(n) if (mask >> i) & 1]
        c = [i for i in range(n) if not (mask >> i) & 1]
        if not e:
            q_poly[0] += 1
            s_poly[0] += 1
            continue
        a = [[h[i][j] for j in e] for i in e]
        b = [[Fraction(h[i][j]) for j in c] for i in e]
        det, u = solve_exact(a, b)
        if det is None or abs(det) != 1:
            continue
        at = [[a[j][i] for j in range(len(e))] for i in range(len(e))]
        ctt = [
            [Fraction(h[r][i]) for r in c] for i in e
        ]
        _, vt = solve_exact(at, ctt)
        ca_inv = [[vt[i][r] for i in range(len(e))] for r in range(len(c))]
        schur_ok = True
        for r, zr in enumerate(c):
            for s_i, zs in enumerate(c):
                val = Fraction(h[zr][zs]) - sum(
                    ca_inv[r][i] * b[i][s_i] for i in range(len(e))
                )
                if val < 0:
                    schur_ok = False
                    break
            if not schur_ok:
                break
        if not schur_ok:
            continue
        if all(u[i][j] >= 0 for i in range(len(e)) for j in range(len(c))):
            q_poly[len(e)] += 1
        if all(
            ca_inv[r][i] >= 0
            for r in range(len(c))
            for i in range(len(e))
        ):
            s_poly[len(e)] += 1
    return dict(q_poly), dict(s_poly)


def mesh_matrix(tq):
    n = tq["n"]
    k = [[0] * n for _ in range(n)]
    mult = Counter(tq["arrows"])
    for y in range(n):
        k[y][y] += 1
        if y in tq["tau"]:
            k[tq["tau"][y]][y] += 1
        for (s, t), m in mult.items():
            if t == y:
                k[s][y] -= m
    return k


def invert_unimodular(k):
    n = len(k)
    rhs = [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    det, inv = solve_exact(k, rhs)
    if det is None or abs(det) != 1:
        return None
    h = [[inv[i][j] for j in range(n)] for i in range(n)]
    for row in h:
        for v in row:
            if v.denominator != 1:
                raise AssertionError("unimodular inverse not integral")
    return [[int(v) for v in row] for row in h]


# ---- own machinery ---------------------------------------------------------


class ReciprocityFailure(Exception):
    def __init__(self, payload):
        super().__init__("reciprocity failure")
        self.payload = payload


def det_int(mat):
    """Fraction-free (Bareiss) determinant of a square integer matrix."""
    k = len(mat)
    m = [row[:] for row in mat]
    sign = 1
    prev = 1
    for col in range(k - 1):
        piv = None
        for r in range(col, k):
            if m[r][col]:
                piv = r
                break
        if piv is None:
            return 0
        if piv != col:
            m[col], m[piv] = m[piv], m[col]
            sign = -sign
        pc = m[col][col]
        row_c = m[col]
        for r in range(col + 1, k):
            row_r = m[r]
            mrc = row_r[col]
            for cc in range(col + 1, k):
                row_r[cc] = (row_r[cc] * pc - mrc * row_c[cc]) // prev
            row_r[col] = 0
        prev = pc
    return sign * m[k - 1][k - 1]


def build_transformer(pair_perm, nn, lo):
    """Lookup tables (lo_t, hi_t) so that the image of an nn-bit pair mask
    m under the pair permutation is lo_t[m & ((1<<lo)-1)] | hi_t[m >> lo]."""
    img = [1 << p for p in pair_perm]
    lo_t = [0] * (1 << lo)
    for v in range(1, 1 << lo):
        lo_t[v] = lo_t[v & (v - 1)] | img[(v & -v).bit_length() - 1]
    hi_t = [0] * (1 << (nn - lo))
    for v in range(1, 1 << (nn - lo)):
        hi_t[v] = hi_t[v & (v - 1)] | img[lo + (v & -v).bit_length() - 1]
    return lo_t, hi_t


def build_all_transformers(n):
    nn = n * n
    lo = min(13, nn)
    lomask = (1 << lo) - 1
    transformers = [
        build_transformer(
            [g[s] * n + g[t] for s in range(n) for t in range(n)], nn, lo
        )
        for g in permutations(range(n))
    ]
    return transformers, lo, lomask


def all_partial_injections(n):
    for k in range(n + 1):
        for dom in combinations(range(n), k):
            for img in permutations(range(n), k):
                yield dict(zip(dom, img))


def tau_mask_of(tau, n):
    return sum(1 << (z * n + x) for z, x in tau.items())


def arrow_mask_of(arrows, n):
    m = 0
    for s, t in arrows:
        m |= 1 << (s * n + t)
    return m


def sigma_components(n, tau):
    """Orbits of sigma(y,z) = (tau z, y) on the n^2 pair slots, as masks."""
    nn = n * n
    parent = list(range(nn))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    for z, x in tau.items():
        for y in range(n):
            ra, rb = find(y * n + z), find(x * n + y)
            if ra != rb:
                parent[ra] = rb
    comps = {}
    for p in range(nn):
        r = find(p)
        comps[r] = comps.get(r, 0) | (1 << p)
    return sorted(comps.values())


def decode_arrows(mask, n):
    arrows = []
    m = mask
    while m:
        low = m & -m
        p = low.bit_length() - 1
        arrows.append((p // n, p % n))
        m ^= low
    return arrows


def global_key(n, arrows, tau, transformers, lo, lomask):
    """Canonical (tau_mask, arrow_mask) over all n! relabelings."""
    tm = tau_mask_of(tau, n)
    am = arrow_mask_of(arrows, n)
    return min(
        (lt[tm & lomask] | ht[tm >> lo], lt[am & lomask] | ht[am >> lo])
        for lt, ht in transformers
    )


def process_specimen(n, mask, tau, stats, check_counter):
    arrows = decode_arrows(mask, n)
    tq = {"n": n, "arrows": arrows, "tau": dict(tau)}
    ok, reason = validate_valued_translation_quiver(tq)
    if not ok:
        raise AssertionError(
            f"closure bug: constructed specimen fails validator: {reason}; "
            f"tq={tq}"
        )
    stats["valid_iso"] += 1
    k = mesh_matrix(tq)
    d = det_int(k)
    check_counter[0] += 1
    if n <= 4 or check_counter[0] % DET_CROSSCHECK_STRIDE == 0:
        rhs = [[Fraction(1 if i == j else 0) for j in range(n)]
               for i in range(n)]
        dref, _ = solve_exact(k, rhs)
        dref = 0 if dref is None else dref
        if dref != d:
            raise AssertionError(
                f"det crosscheck failed: bareiss={d} exact={dref}; tq={tq}"
            )
    abcd, _ = it_abcd_ok(tq)
    if abcd:
        stats["it_abcd"] += 1
    if d in (1, -1):
        stats["unimodular"] += 1
        if abcd:
            stats["it_abcd_unimodular"] += 1
        h = invert_unimodular(k)
        if h is None:
            raise AssertionError(
                f"invert_unimodular disagrees with det={d}; tq={tq}"
            )
        qp, sp = numerical_polys(h, n)
        stats["reciprocity_checked"] += 1
        if qp != sp:
            stats["reciprocity_failures"] += 1
            payload = {
                "n": n,
                "tq": {
                    "n": n,
                    "arrows": arrows,
                    "tau": {str(z): x for z, x in tau.items()},
                },
                "mesh_matrix": k,
                "det": d,
                "H": h,
                "q_poly": {str(kk): v for kk, v in sorted(qp.items())},
                "s_poly": {str(kk): v for kk, v in sorted(sp.items())},
                "it_abcd": bool(abcd),
            }
            print(
                "RECIPROCITY FAILURE (minimal counterexample candidate):",
                flush=True,
            )
            print(json.dumps(payload, indent=1), flush=True)
            raise ReciprocityFailure(payload)


def sweep_n(n, stats, checks, keys_store):
    nn = n * n
    transformers, lo, lomask = build_all_transformers(n)

    taus = list(all_partial_injections(n))
    stats["tau_total"] = len(taus)
    classes = {}
    for tau in taus:
        tm = tau_mask_of(tau, n)
        canon = min(lt[tm & lomask] | ht[tm >> lo] for lt, ht in transformers)
        entry = classes.setdefault(canon, {"size": 0, "rep": None})
        entry["size"] += 1
        if tm == canon and entry["rep"] is None:
            entry["rep"] = tau
    stats["tau_classes"] = len(classes)
    assert all(e["rep"] is not None for e in classes.values())
    assert sum(e["size"] for e in classes.values()) == len(taus)

    check_counter = [0]
    n_fact = 1
    for i in range(2, n + 1):
        n_fact *= i
    for ci, canon in enumerate(sorted(classes)):
        entry = classes[canon]
        tau = entry["rep"]
        stab = [
            (lt, ht)
            for lt, ht in transformers
            if lt[canon & lomask] | ht[canon >> lo] == canon
        ]
        assert entry["size"] * len(stab) == n_fact, (tau, entry["size"])
        comps = sigma_components(n, tau)
        c = len(comps)
        stats["labeled_valid"] += entry["size"] * (1 << c)
        if c == nn:  # every orbit is a singleton (empty tau)
            iterator = range(1 << nn)
        else:
            arr = array("l", [0])
            for cm in comps:
                arr.extend(array("l", [a | cm for a in arr]))
            iterator = arr
        visited = bytearray(((1 << nn) + 7) >> 3)
        reps = 0
        orbit_total = 0
        uni_before = stats["unimodular"]
        for m in iterator:
            if (visited[m >> 3] >> (m & 7)) & 1:
                continue
            orbit = {m}
            add = orbit.add
            for lt, ht in stab:
                add(lt[m & lomask] | ht[m >> lo])
            for pm in orbit:
                visited[pm >> 3] |= 1 << (pm & 7)
            orbit_total += len(orbit)
            reps += 1
            rep_mask = min(orbit)
            process_specimen(n, rep_mask, tau, stats, check_counter)
            if keys_store is not None:
                keys_store.add((canon, rep_mask))
            if n == 5 and reps % 20000 == 0:
                print(
                    f"    ... n=5 class {ci + 1}: reps={reps} "
                    f"valid_iso={stats['valid_iso']} "
                    f"unimodular={stats['unimodular']} "
                    f"elapsed={time.perf_counter() - T0:.0f}s",
                    flush=True,
                )
        assert orbit_total == (1 << c), (tau, orbit_total, c)
        stats["per_class"].append(
            {
                "tau": {str(z): x for z, x in tau.items()},
                "class_size": entry["size"],
                "n_sigma_components": c,
                "iso_reps": reps,
                "unimodular": stats["unimodular"] - uni_before,
            }
        )
        if not tau and n in A000595:
            ok = reps == A000595[n]
            checks.append(
                {
                    "check": f"A000595 empty-tau digraph count n={n}",
                    "expected": A000595[n],
                    "observed": reps,
                    "ok": ok,
                }
            )
            if n <= 4:
                assert ok, (n, reps)
            elif not ok:
                print(
                    f"WARNING: n=5 empty-tau class has {reps} iso reps, "
                    f"OEIS A000595 gives {A000595[n]}",
                    flush=True,
                )
        if n == 5:
            print(
                f"  [n=5 class {ci + 1}/{len(classes)}] tau={tau} c={c} "
                f"reps={reps} elapsed={time.perf_counter() - T0:.0f}s",
                flush=True,
            )


def brute_force_check(n, stats, keys_store, checks):
    """Independent completeness check for small n: run EVERY labeled
    (tau, arrow-set) pair through the validator and canonicalize over all
    n! relabelings; labeled count and canonical-key set must match the
    component-based enumeration exactly."""
    nn = n * n
    transformers, lo, lomask = build_all_transformers(n)
    labeled = 0
    keys = set()
    for tau in all_partial_injections(n):
        for mask in range(1 << nn):
            tq = {"n": n, "arrows": decode_arrows(mask, n), "tau": dict(tau)}
            ok, _ = validate_valued_translation_quiver(tq)
            if not ok:
                continue
            labeled += 1
            keys.add(
                global_key(n, tq["arrows"], tau, transformers, lo, lomask)
            )
    ok = labeled == stats["labeled_valid"] and keys == keys_store
    checks.append(
        {
            "check": f"brute-force labeled+iso cross-check n={n}",
            "labeled_bruteforce": labeled,
            "labeled_enumerated": stats["labeled_valid"],
            "iso_bruteforce": len(keys),
            "iso_enumerated": len(keys_store),
            "ok": ok,
        }
    )
    assert ok, (n, labeled, stats["labeled_valid"], len(keys),
                len(keys_store))


def anchor_check(keys_store, checks):
    """The AR quiver of A2 must be among the valid n=3 specimens."""
    n = 3
    tq = {"n": n, "arrows": [(0, 1), (1, 2)], "tau": {2: 0}}
    ok, reason = validate_valued_translation_quiver(tq)
    assert ok, f"A2 anchor fails validator: {reason}"
    transformers, lo, lomask = build_all_transformers(n)
    key = global_key(n, tq["arrows"], tq["tau"], transformers, lo, lomask)
    present = key in keys_store
    checks.append(
        {
            "check": "A2 AR quiver present up to iso at n=3",
            "ok": bool(present),
        }
    )
    assert present, "A2 anchor missing from n=3 enumeration"


def write_artifacts(per_n, checks, failure, elapsed, complete):
    stamp = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "script": (
            "experiments/op-invariance/exhaustive_small_tq_reciprocity.py"
        ),
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "date": stamp,
        "n_max": N_MAX,
        "complete": complete,
        "elapsed_seconds": round(elapsed, 2),
        "per_n": {str(n): s for n, s in per_n.items()},
        "self_checks": checks,
        "failure": failure,
        "notes": NOTES,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=1, sort_keys=True))
    lines = [
        "# Exhaustive small-translation-quiver mesh reciprocity (n <= 5)",
        "",
        f"Script: `{payload['script']}`",
        f"Command: `{COMMAND}`",
        f"Date: {stamp}",
        f"Conventions: {CONVENTIONS}",
        "",
        "Exhaustive enumeration of ALL valid finite valued translation "
        "quivers ([IT2] Definition 1.7; legacy weights-1/valuations-(1,1) "
        "format; loops allowed) up to isomorphism, per vertex count n; "
        "the reciprocity `Q_num(K^{-1},q) = Q_num(K^{-T},q)` is checked "
        "on every specimen whose mesh matrix K is unimodular.",
        "",
        "| n | taus | tau classes | labeled valid | valid iso | "
        "unimodular K | IT-ABCD | IT-ABCD & unimodular | "
        "reciprocity checked | failures |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for n, s in sorted(per_n.items()):
        lines.append(
            f"| {n} | {s['tau_total']} | {s['tau_classes']} | "
            f"{s['labeled_valid']} | {s['valid_iso']} | {s['unimodular']} "
            f"| {s['it_abcd']} | {s['it_abcd_unimodular']} | "
            f"{s['reciprocity_checked']} | {s['reciprocity_failures']} |"
        )
    lines.append("")
    lines.append("Self-checks:")
    for c in checks:
        extra = ""
        if "expected" in c:
            extra = f" (expected {c['expected']}, observed {c['observed']})"
        lines.append(
            f"- {c['check']}: {'ok' if c['ok'] else 'FAILED'}{extra}"
        )
    lines.append("")
    if failure:
        lines.append("## RECIPROCITY FAILURE (minimal counterexample)")
        lines.append("")
        lines.append("```json")
        lines.append(json.dumps(failure, indent=1))
        lines.append("```")
    elif complete:
        lines.append(
            "Reciprocity failures: NONE.  The valid-mesh reciprocity "
            "conjecture holds exhaustively for every valid finite valued "
            "translation quiver with n <= 5 vertices (valuations (1,1)) "
            "and unimodular mesh matrix."
        )
    else:
        lines.append("Reciprocity failures: none so far (RUN INCOMPLETE).")
    lines.append("")
    lines.append(f"Elapsed: {elapsed:.0f}s")
    lines.append("")
    lines.append("Notes / deviations:")
    for note in NOTES:
        lines.append(f"- {note}")
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n")


def main():
    checks = []
    per_n = {}
    failure = None
    status = 0
    for n in range(1, N_MAX + 1):
        stats = {
            "tau_total": 0,
            "tau_classes": 0,
            "labeled_valid": 0,
            "valid_iso": 0,
            "unimodular": 0,
            "it_abcd": 0,
            "it_abcd_unimodular": 0,
            "reciprocity_checked": 0,
            "reciprocity_failures": 0,
            "per_class": [],
        }
        per_n[n] = stats
        t_n = time.perf_counter()
        keys_store = set() if n <= 3 else None
        try:
            sweep_n(n, stats, checks, keys_store)
            if n <= 3:
                brute_force_check(n, stats, keys_store, checks)
            if n == 3:
                anchor_check(keys_store, checks)
        except ReciprocityFailure as exc:
            failure = exc.payload
            status = 1
        stats["seconds"] = round(time.perf_counter() - t_n, 2)
        print(
            f"n={n}: valid_iso={stats['valid_iso']} "
            f"unimodular={stats['unimodular']} it_abcd={stats['it_abcd']} "
            f"it_abcd_unimodular={stats['it_abcd_unimodular']} "
            f"reciprocity_failures={stats['reciprocity_failures']} "
            f"({stats['seconds']}s)",
            flush=True,
        )
        complete = failure is None and n == N_MAX
        write_artifacts(
            per_n, checks, failure, time.perf_counter() - T0, complete
        )
        if failure:
            print("stopping sweep at first reciprocity failure", flush=True)
            break
    print(
        f"wrote {OUT_JSON.relative_to(ROOT)} and {OUT_MD.relative_to(ROOT)}",
        flush=True,
    )
    return status


if __name__ == "__main__":
    raise SystemExit(main())
