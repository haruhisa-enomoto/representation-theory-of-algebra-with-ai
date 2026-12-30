"""Control for the push-down transfer theorem (covering strand, stratum S1).

Target statement.  Let `F: R -> A = R/G` be a Galois covering of locally bounded
k-categories, `G` acting freely on objects and on `ind R`, `R` locally
representation-finite, `F_lambda` the push-down.  Then

    Phi(C~) = { F_lambda X : X in C~ }

is an inclusion-preserving bijection from the `G`-stable subsets of `ind R` onto
the subsets of `ind A`, with `|Phi(C~)| = |C~/G|`, and it restricts to

    L_Q(R)^G  ~=  L_Q(A),        L_S(R)^G  ~=  L_S(A).

The script checks every clause on finite Galois coverings `R = kQ/rad^l` ->
`A = k(Q/G)/rad^l` given by a free action of a cyclic `G` on a quiver `Q`.
Two families are covered:

  * cyclic Nakayama, `Lambda(m*n,l) -> Lambda(n,l)`.  The bases are
    self-injective and NOT representation-directed -- exactly the class the
    covering route is meant to reach.
  * radical-square-zero cycles with equivariant pendant vertices.  These bases
    are neither Nakayama nor self-injective, so the closure lattices are not of
    the special Nakayama shape.

Closure runs on `subcat.qpa_lattice`, which delegates to QPA (Rust port):

  * `QuiverAlgebra.all_indec_modules_of_length_at_most`  (AllIndecModulesOfLengthAtMost)
  * `MatrixModule.right_fac_approximation`               (TraceOfModule)
  * `MatrixModule.reject_of`                             (RejectOfModule)
  * `MatrixModule.isomorphic_to`                         (IsomorphicModules)
  * `QuotientAlgebra.module_from_integer_matrices`       (checked module constructor)

Closure uses collective generation, as it must:
`t_C(X) = sum_{Y in C} t_Y(X)` and `r_C(X) = intersect_{Y in C} r_Y(X)`.  The
only hand-written mathematics is GF(p) row reduction applied to matrices QPA
produced.

Usage:
    bash tools/uv-run python experiments/op-invariance/covering_transfer_control.py
"""
from __future__ import annotations

import argparse
import itertools
import json
import time
from pathlib import Path

import qpa

from subcat.qpa_lattice import (
    Closure, arrow_int_matrices, enumerate_ind, profile, twist_module)

REPO = Path(__file__).resolve().parents[2]


# ------------------------------------------------------- covering geometry

class Covering:
    """A free action of a cyclic G on a quiver Q, with R = kQ/rad^l, A = R/G.

    Since the action is free on vertices, the orbit category `A` is again a
    quiver algebra, with quiver Q/G and the induced truncation.
    """

    def __init__(self, name, vertices, arrows, sigma_v, sigma_a, order, loewy,
                 bound, p):
        self.name, self.order, self.p = name, order, p
        self.vertices = list(vertices)
        self.arrows = list(arrows)                # (src, tgt, name)
        self.sigma_v, self.sigma_a = sigma_v, sigma_a
        self.vidx = {v: i for i, v in enumerate(self.vertices)}
        self.aidx = {a[2]: i for i, a in enumerate(self.arrows)}

        self._check_automorphism()
        self.v_orbits = self._orbits(self.vertices, sigma_v)
        self.a_orbits = self._orbits([a[2] for a in self.arrows], sigma_a)
        assert all(len(o) == order for o in self.v_orbits), "action must be free"

        field = qpa.Field.prime(p)
        self.cover = qpa.QuotientAlgebra.truncated(
            field, qpa.Quiver(self.vertices, self.arrows), loewy)

        self.v_rep = {v: o[0] for o in self.v_orbits for v in o}
        base_vertices = [o[0] for o in self.v_orbits]
        base_arrows = []
        for o in self.a_orbits:
            src, tgt, nm = self.arrows[self.aidx[o[0]]]
            base_arrows.append((self.v_rep[src], self.v_rep[tgt], o[0]))
        self.base = qpa.QuotientAlgebra.truncated(
            field, qpa.Quiver(base_vertices, base_arrows), loewy)
        self.base_vidx = {v: i for i, v in enumerate(base_vertices)}
        self.base_aidx = {a[2]: i for i, a in enumerate(base_arrows)}
        self.base_arrows = base_arrows
        self.bound = bound

    def _check_automorphism(self):
        for src, tgt, nm in self.arrows:
            s2, t2, n2 = self.arrows[self.aidx[self.sigma_a[nm]]]
            assert (s2, t2) == (self.sigma_v[src], self.sigma_v[tgt]), \
                f"sigma is not a quiver automorphism at {nm}"

    def _orbits(self, items, sigma):
        seen, out = set(), []
        for x in items:
            if x in seen:
                continue
            orb, y = [], x
            while y not in seen:
                seen.add(y)
                orb.append(y)
                y = sigma[y]
            out.append(orb)
        return out

    # -- module operations -------------------------------------------------

    def _arrow_ints(self, module):
        return arrow_int_matrices(module, self.arrows, self.vidx, self.p)

    def twist(self, module):
        """{}^sigma M, the twist along the quiver automorphism sigma."""
        return twist_module(self.cover, module, self.arrows, self.vertices,
                            self.vidx, self.aidx, self.sigma_v, self.sigma_a,
                            self.p)

    def push_down(self, module):
        """(F_lambda M)(vbar) = sum over the fibre; arrows act by their unique lifts."""
        dims, ints = module.dimension_vector, self._arrow_ints(module)
        fibre = {o[0]: o for o in self.v_orbits}
        offset, new_dims = {}, []
        for vbar in self.base_vidx:
            acc, table = 0, {}
            for v in fibre[vbar]:
                table[v] = acc
                acc += dims[self.vidx[v]]
            offset[vbar] = table
            new_dims.append(acc)

        actions = []
        for sbar, tbar, nm in self.base_arrows:
            rows_total, cols_total = new_dims[self.base_vidx[sbar]], new_dims[self.base_vidx[tbar]]
            if rows_total == 0 or cols_total == 0:
                continue
            block = [[0] * cols_total for _ in range(rows_total)]
            lifts = {self.arrows[self.aidx[a]][0]: a
                     for a in next(o for o in self.a_orbits if o[0] == nm)}
            assert set(lifts) == set(fibre[sbar]), "covering: one lift per fibre point"
            for v in fibre[sbar]:
                mat = ints[self.aidx[lifts[v]]]
                if not mat:
                    continue
                w = self.arrows[self.aidx[lifts[v]]][1]
                roff, coff = offset[sbar][v], offset[tbar][w]
                for a, row in enumerate(mat):
                    for b, val in enumerate(row):
                        block[roff + a][coff + b] = val % self.p
            actions.append((nm, block))
        return self.base.module_from_integer_matrices(new_dims, actions)


# --------------------------------------------------------------- one case

def run_case(cov: Covering) -> dict:
    started = time.time()
    p, order = cov.p, cov.order
    ind_cover, cover_stable = enumerate_ind(cov.cover, cov.bound)
    ind_base, base_stable = enumerate_ind(cov.base, cov.bound)

    # --- G acts on ind R
    twist = []
    for m in ind_cover:
        t = cov.twist(m)
        hit = [k for k, x in enumerate(ind_cover) if x.isomorphic_to(t)]
        assert len(hit) == 1, "the twist must permute ind R"
        twist.append(hit[0])

    orbits, seen = [], set()
    for i in range(len(ind_cover)):
        if i in seen:
            continue
        orb, j = [], i
        while j not in seen:
            seen.add(j)
            orb.append(j)
            j = twist[j]
        orbits.append(sorted(orb))
    free = all(len(o) == order for o in orbits)

    # --- F_lambda: ind R / G  ->  ind A
    orbit_to_base, pushdown_indec, constant_on_orbits = [], True, True
    for orb in orbits:
        img = cov.push_down(ind_cover[orb[0]])
        parts = img.decompose()
        pushdown_indec &= (len(parts) == 1)
        hit = [k for k, x in enumerate(ind_base) if x.isomorphic_to(parts[0])]
        assert len(hit) == 1
        orbit_to_base.append(hit[0])
        for other in orb[1:]:
            alt = cov.push_down(ind_cover[other]).decompose()
            constant_on_orbits &= (len(alt) == 1 and alt[0].isomorphic_to(parts[0]))
    ind_bijection = sorted(orbit_to_base) == list(range(len(ind_base)))

    # --- closures.  Upstairs only the G-stable subsets matter, and those are
    #     exactly the unions of orbits, so both sides cost 2^|ind A|.
    cover_clo, base_clo = Closure(ind_cover, p), Closure(ind_base, p)
    stable_candidates = [
        tuple(sorted(i for o in pick for i in orbits[o]))
        for k in range(len(orbits) + 1)
        for pick in itertools.combinations(range(len(orbits)), k)
    ]
    lq_stable, ls_stable = cover_clo.families(stable_candidates)
    lq_base, ls_base = base_clo.families(base_clo.all_subsets())

    orbit_index = {i: oi for oi, orb in enumerate(orbits) for i in orb}

    def transport(family):
        out = set()
        for c in family:
            ors = {orbit_index[i] for i in c}
            assert len(ors) * order == len(c), "a G-stable set is a union of free orbits"
            out.add(frozenset(orbit_to_base[o] for o in ors))
        return out

    q_exact = transport(lq_stable) == set(lq_base)
    s_exact = transport(ls_stable) == set(ls_base)

    rq_base, rs_base = profile(lq_base, len), profile(ls_base, len)
    rq_up = profile(lq_stable, lambda c: len(c) // order)
    rs_up = profile(ls_stable, lambda c: len(c) // order)

    return {
        "case": cov.name,
        "field": f"GF({p})",
        "group": f"Z/{order}",
        "ind_cover": len(ind_cover),
        "ind_base": len(ind_base),
        "enumeration_bound": cov.bound,
        "enumeration_stabilized": cover_stable and base_stable,
        "orbits": len(orbits),
        "free_action": free,
        "pushdown_preserves_indec": pushdown_indec,
        "pushdown_constant_on_orbits": constant_on_orbits,
        "pushdown_bijective_on_ind": ind_bijection,
        "L_Q_base": len(lq_base),
        "L_S_base": len(ls_base),
        "L_Q_cover_G_stable": len(lq_stable),
        "L_S_cover_G_stable": len(ls_stable),
        "transfer_Q_exact": q_exact,
        "transfer_S_exact": s_exact,
        "R_Q_base": rq_base,
        "R_S_base": rs_base,
        "R_Q_cover_orbit_graded": rq_up,
        "R_S_cover_orbit_graded": rs_up,
        "graded_match_Q": rq_base == rq_up,
        "graded_match_S": rs_base == rs_up,
        "op_holds_for_base": rq_base == rs_base,
        "seconds": round(time.time() - started, 2),
    }


# ------------------------------------------------------------- the families

def nakayama_covering(p, big, small, loewy) -> Covering:
    """Lambda(big,l) -> Lambda(small,l), G = Z/(big/small) shifting by `small`."""
    order = big // small
    verts = [f"v{i}" for i in range(big)]
    arrows = [(f"v{i}", f"v{(i + 1) % big}", f"a{i}") for i in range(big)]
    sv = {f"v{i}": f"v{(i + small) % big}" for i in range(big)}
    sa = {f"a{i}": f"a{(i + small) % big}" for i in range(big)}
    return Covering(f"Lambda({big},{loewy}) -> Lambda({small},{loewy})",
                    verts, arrows, sv, sa, order, loewy, loewy, p)


def pendant_cycle_covering(p, big, small, incoming: bool) -> Covering:
    """Cycle of length `big` with a pendant at every `small`-th vertex, rad^2 = 0.

    G = Z/(big/small) shifts by `small`.  The base is neither Nakayama nor
    self-injective, so its closure lattice is not of the Nakayama shape.
    """
    order = big // small
    pend = [i * small for i in range(order)]
    verts = [f"v{i}" for i in range(big)] + [f"p{i}" for i in pend]
    arrows = [(f"v{i}", f"v{(i + 1) % big}", f"a{i}") for i in range(big)]
    for i in pend:
        arrows.append((f"p{i}", f"v{i}", f"b{i}") if incoming
                      else (f"v{i}", f"p{i}", f"b{i}"))
    sv = {f"v{i}": f"v{(i + small) % big}" for i in range(big)}
    sv.update({f"p{i}": f"p{(i + small) % big}" for i in pend})
    sa = {f"a{i}": f"a{(i + small) % big}" for i in range(big)}
    sa.update({f"b{i}": f"b{(i + small) % big}" for i in pend})
    tag = "in" if incoming else "out"
    # rad^2 = 0, so every indecomposable has Loewy length <= 2 and corresponds to
    # an indecomposable of the separated quiver, whose components here are Dynkin
    # of rank <= 3; bound 4 is already past the top, and `enumerate_ind` witnesses
    # that by re-running at 5.
    return Covering(f"{big}-cycle + pendants({tag}) -> {small}-cycle + pendant, rad^2 = 0",
                    verts, arrows, sv, sa, order, 2, 4, p)


def engine_selftest(p: int) -> dict:
    """Peak A_3 (1 -> 2 <- 3): collective generation gives |L_Q| = 24, not 26.

    Calibrates the shared closure engine against the recorded regression fixture
    before any covering result is trusted.  Also pinned in
    `lib/python/subcat/test_qpa_lattice.py`.
    """
    field = qpa.Field.prime(p)
    quiver = qpa.Quiver(["v1", "v2", "v3"], [("v1", "v2", "a"), ("v3", "v2", "b")])
    alg = qpa.QuotientAlgebra.truncated(field, quiver, 2)
    inds, stable = enumerate_ind(alg, 4)
    clo = Closure(inds, p)
    lq, ls = clo.families(clo.all_subsets())

    def naive_closed(subset):
        """Deliberately wrong: tests quotients of single modules, not of sums."""
        return not any(xi not in subset and any(clo.in_fac(frozenset([yi]), xi)
                                                for yi in subset)
                       for xi in range(clo.n))

    naive = sum(1 for c in clo.all_subsets() if naive_closed(frozenset(c)))
    return {
        "ind": len(inds),
        "enumeration_stabilized": stable,
        "L_Q": len(lq),
        "L_S": len(ls),
        "L_Q_individual_quotient_criterion": naive,
        "matches_recorded_fixture": len(lq) == 24 and naive == 26,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--p", type=int, default=3)
    parser.add_argument("--out",
                        default="data/op-invariance/covering_transfer_control.json")
    args = parser.parse_args()
    p = args.p

    self_test = engine_selftest(p)
    print("selftest:", json.dumps(self_test))

    coverings = [
        nakayama_covering(p, 4, 2, 2),
        nakayama_covering(p, 4, 2, 3),
        nakayama_covering(p, 6, 3, 2),
        nakayama_covering(p, 6, 3, 3),
        nakayama_covering(p, 6, 2, 3),
        nakayama_covering(p, 6, 2, 4),
        nakayama_covering(p, 6, 3, 4),
        nakayama_covering(p, 9, 3, 3),
        nakayama_covering(p, 8, 2, 3),
        pendant_cycle_covering(p, 4, 2, incoming=True),
        pendant_cycle_covering(p, 4, 2, incoming=False),
        pendant_cycle_covering(p, 6, 3, incoming=True),
        pendant_cycle_covering(p, 6, 2, incoming=True),
        pendant_cycle_covering(p, 6, 2, incoming=False),
    ]
    results = []
    for cov in coverings:
        r = run_case(cov)
        print(json.dumps(r))
        results.append(r)

    ok = self_test["matches_recorded_fixture"] and all(
        r["free_action"] and r["pushdown_preserves_indec"]
        and r["pushdown_constant_on_orbits"] and r["pushdown_bijective_on_ind"]
        and r["enumeration_stabilized"] and r["transfer_Q_exact"]
        and r["transfer_S_exact"] and r["graded_match_Q"] and r["graded_match_S"]
        for r in results)

    payload = {
        "script": "experiments/op-invariance/covering_transfer_control.py",
        "engine": "Rust QPA port via import qpa",
        "claim": "push-down transfer: L_Q(A) ~= L_Q(R)^G and L_S(A) ~= L_S(R)^G, orbit-graded",
        "field": f"GF({p})",
        "selftest": self_test,
        "all_checks_pass": ok,
        "results": results,
    }
    out = REPO / args.out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2) + "\n")
    print("ALL CHECKS PASS" if ok else "FAILURE")


if __name__ == "__main__":
    main()
