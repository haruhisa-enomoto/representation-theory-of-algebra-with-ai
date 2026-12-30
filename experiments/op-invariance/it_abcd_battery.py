"""Igusa-Todorov A,B,C,D realizability test + the exact OP equivalence.

[IT2] = Igusa-Todorov, "A numerical characterization of finite
Auslander-Reiten quivers", LNM 1177 (1986) 181-198 (extraction:
references/derived/hammock-axioms/text/igusa-todorov-numerical-characterization.txt;
Main Theorem 2.1 lines 218-233, chi recursion lines 90-104, condition C
Def. 1.14 lines 191-198). For a finite valued translation quiver (the
legacy format with ``arrows=[(x,y),...]`` means vertex weights 1 and
valuations (1,1)):

  chi_0(x,y) = n_x delta_{xy};
  chi_i(x,y) = sum_z chi_{i-1}(x,z) d'_{zy}
                                          - chi_{i-2}(x, tau y)
  (tau-term dropped when y projective), WITHOUT truncation.

  A: chi_m = chi_{m+1} = 0 for some m <= 4n-1;
  B: chi_i(x,y) >= 0 for all i, x, y;
  C: for every injective q there are a vertex s and j >= 0 with
     (1) chi_i(s,q') = 0 for all i and all injective q' != q,
     (2) chi_i(s,q) != 0 iff i = j,
     (3) every t != s with chi_i(t,q') = 0 for all i, injective q' != q,
         has chi_k(t,q) != 0 for some k >= j.
     The printed definition says ``positive j``; the implementation uses
     depth zero for a simple injective, as forced by chi_0(q,q)=n_q and by
     all real controls.  See the in-code audit comment at condition C.

MAIN THEOREM [IT2 2.1]: Gamma is the AR quiver of a rep-finite artin
algebra iff A, B, C, D hold. Combined with Theorem L (2026-07-12-1725):

  Conjecture OP <=> ladder-profile reversal-invariance for every
  finite translation quiver satisfying A, B, C, D.

Before A--D, the checker validates [IT2] Definition 1.7: tau is an
injective partial map, vertex weights and arrow valuations satisfy the
symmetrizer identities, tau preserves weights, and
``d'_(x,y)=d_(tau(y),x)`` at nonprojective ``y`` (zero for a missing arrow).
This includes the predecessor/successor translation-incidence axiom which
the original battery silently assumed.

This battery: (i) validates on real controls (must be ACCEPTED); (ii)
tests all committed asymmetric specimens (any ACCEPTED specimen would be
an OP COUNTEREXAMPLE — report immediately); (iii) provides it_abcd_ok()
for realizable-quiver sweeps.

Run from repo root:
    uv run python experiments/op-invariance/it_abcd_battery.py
"""
from __future__ import annotations

import sys
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "experiments" / "op-invariance"))
sys.path.insert(0, str(REPO_ROOT / "lib" / "python"))

def _normalized_tau(tq):
    def vertex_index(value):
        if isinstance(value, bool):
            raise TypeError("Boolean is not a vertex index")
        if isinstance(value, int):
            return value
        if isinstance(value, str) and value.isdigit():
            return int(value)
        raise TypeError(f"invalid vertex index {value!r}")

    return {
        vertex_index(key): vertex_index(value)
        for key, value in tq.get("tau", {}).items()
    }


def valued_data(tq):
    """Return ``(n, weights, valued_arrows, tau)``.

    ``valued_arrows`` consists of ``(source,target,d,dprime)`` in the
    convention of the cited paper.  The legacy unvalued format is retained.
    """
    n = tq.get("n")
    raw_weights = tq.get("vertex_weights")
    if raw_weights is None:
        weights = [1] * n if isinstance(n, int) and n >= 0 else []
    elif isinstance(raw_weights, dict):
        weights = [raw_weights.get(i, raw_weights.get(str(i))) for i in range(n)]
    else:
        weights = list(raw_weights)
    if "valued_arrows" in tq:
        valued_arrows = [tuple(row) for row in tq["valued_arrows"]]
    else:
        valued_arrows = [tuple(row) + (1, 1) for row in tq.get("arrows", [])]
    return n, weights, valued_arrows, _normalized_tau(tq)


def validate_valued_translation_quiver(tq):
    """Validate [IT2] Definition 1.7, returning ``(ok, reason)``.

    Loops are allowed by the definition, but there is at most one arrow for
    an ordered pair.  Numerical condition D is checked separately.
    """
    try:
        n, weights, valued_arrows, tau = valued_data(tq)
    except (AttributeError, KeyError, TypeError, ValueError) as error:
        return False, f"malformed valued data: {error}"
    if not isinstance(n, int) or n <= 0:
        return False, "vertex set must be finite and nonempty"
    vertices = set(range(n))
    if len(weights) != n or any(
        not isinstance(value, int) or isinstance(value, bool) or value <= 0
        for value in weights
    ):
        return False, "vertex weights must be positive integers"
    if any(
        key not in vertices or value not in vertices for key, value in tau.items()
    ):
        return False, "tau has a vertex outside 0..n-1"
    if len(set(tau.values())) != len(tau):
        return False, "tau is not injective"

    by_pair = {}
    for row in valued_arrows:
        if len(row) != 4:
            return False, f"valued arrow must have four entries: {row}"
        source, target, d, dprime = row
        if any(
            not isinstance(value, int) or isinstance(value, bool)
            for value in (source, target)
        ):
            return False, f"arrow endpoints must be integer vertices: {row}"
        if source not in vertices or target not in vertices:
            return False, f"arrow outside 0..n-1: {row}"
        if (source, target) in by_pair:
            return False, f"multiple arrows at {source}->{target}"
        if any(
            not isinstance(value, int) or isinstance(value, bool) or value <= 0
            for value in (d, dprime)
        ):
            return False, f"nonpositive/nonintegral valuation at {source}->{target}"
        by_pair[source, target] = (d, dprime)
        if weights[source] * dprime != d * weights[target]:
            return False, (
                f"symmetrizer fails at {source}->{target}: "
                f"n_x*d'={weights[source] * dprime}, "
                f"d*n_y={d * weights[target]}"
            )

    for vertex, translated in tau.items():
        if weights[vertex] != weights[translated]:
            return False, (
                f"tau weight fails at {vertex}->{translated}: "
                f"{weights[vertex]} != {weights[translated]}"
            )
        for predecessor in range(n):
            left = by_pair.get((predecessor, vertex), (0, 0))[1]
            right = by_pair.get((translated, predecessor), (0, 0))[0]
            if left != right:
                return False, (
                    "translation valuation fails at "
                    f"x={vertex}, tau(x)={translated}, y={predecessor}: "
                    f"d'_(y,x)={left} != d_(tau(x),y)={right}"
                )
    return True, "ok"


def chi_matrices(tq, cap=None):
    """Return the list [chi_0, chi_1, ...] until two consecutive zero
    matrices, or None if condition A fails.  By default the first zero pair
    must begin at an index m <= 4n-1, exactly as in [IT2, Theorem 2.1].
    Each chi_i is a dict-free list of lists chi[x][y]."""
    n, weights, valued_arrows, tau = valued_data(tq)
    dprime = [[0] * n for _ in range(n)]
    for source, target, _d, arrow_dprime in valued_arrows:
        dprime[source][target] = arrow_dprime
    max_m = 4 * n - 1 if cap is None else cap
    chis = []
    chi0 = [[weights[x] if x == y else 0 for y in range(n)]
            for x in range(n)]
    chis.append(chi0)
    prev2 = None
    prev1 = chi0
    # To witness a zero pair starting at m=max_m we must compute chi_(m+1).
    for i in range(1, max_m + 2):
        cur = [[0] * n for _ in range(n)]
        for x in range(n):
            row_prev1 = prev1[x]
            crow = cur[x]
            for z in range(n):
                c = row_prev1[z]
                if c:
                    dz = dprime[z]
                    for y in range(n):
                        if dz[y]:
                            crow[y] += c * dz[y]
            if prev2 is not None:
                for y in range(n):
                    ty = tau.get(y)
                    if ty is not None:
                        crow[y] -= prev2[x][ty]
        chis.append(cur)
        if not any(any(row) for row in cur) and \
           not any(any(row) for row in prev1):
            return chis
        prev2, prev1 = prev1, cur
    return None


def it_abcd_ok(tq):
    """Return whether a finite valued translation quiver satisfies A--D."""
    structurally_valid, reason = validate_valued_translation_quiver(tq)
    if not structurally_valid:
        return False, f"valued TQ fails: {reason}"
    n, _weights, valued_arrows, tau = valued_data(tq)
    for source, target, d, dprime in valued_arrows:
        if not (
            (d == 1 and dprime in (1, 2, 3))
            or (dprime == 1 and d in (1, 2, 3))
        ):
            return False, (
                f"D fails at {source}->{target}: valuation ({d},{dprime})"
            )
    chis = chi_matrices(tq)
    if chis is None:
        return False, f"A fails (no zero pair beginning by chi_{4 * n - 1})"
    # B
    for i, chi in enumerate(chis):
        for x in range(n):
            for y in range(n):
                if chi[x][y] < 0:
                    return False, f"B fails at chi_{i}({x},{y})"
    # C
    injs = [v for v in range(n) if v not in set(tau.values())]
    for q in injs:
        # candidates: t with chi_i(t, q') = 0 for all i, injective q' != q
        cands = []
        for t in range(n):
            if all(chis[i][t][qp] == 0 for i in range(len(chis))
                   for qp in injs if qp != q):
                nz = [i for i in range(len(chis)) if chis[i][t][q] != 0]
                cands.append((t, nz))
        found = False
        for (s, nz) in cands:
            if len(nz) != 1:
                continue
            j = nz[0]
            # j = depth of soc q -> q; equals 0 for SIMPLE injectives
            # (identity in radical layer 0).  [IT2] Def 1.14 says "positive
            # integer j" but Thm 1.15's construction gives depth 0 there;
            # controls force the j >= 0 reading.
            ok3 = all(any(k >= j for k in nzt) for (t, nzt) in cands
                      if t != s and nzt)
            # also every other candidate must have SOME nonzero (cond (3)
            # says chi_k(t,q) != 0 for some k >= j; empty nzt fails it)
            ok3 &= all(nzt for (t, nzt) in cands if t != s)
            if ok3:
                found = True
                break
        if not found:
            return False, f"C fails at injective {q}"
    return True, "ok"


def main():
    from hs_axiom_battery import load_specimens
    from ladder_profile_translation_quivers import real_ar_tq, CONTROLS

    for name, cfg in CONTROLS.items():
        tq = real_ar_tq(cfg)
        ok, why = it_abcd_ok(tq)
        print(f"control {name}: {'ACCEPTED' if ok else 'REJECTED (BUG?) ' + why}")

    specs = load_specimens()
    survivors = []
    for name, tq in specs:
        ok, why = it_abcd_ok(tq)
        if ok:
            survivors.append(name)
    print(f"asymmetric specimens: {len(specs)}; IT-ABCD-accepted "
          f"(WOULD BE OP COUNTEREXAMPLES): {len(survivors)} {survivors}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
