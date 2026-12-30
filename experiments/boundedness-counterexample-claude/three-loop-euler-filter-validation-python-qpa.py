"""Numeric validation of the claim-21 Euler filter for LL<=2
modules over 3-loop J^3 = 0 local hosts.

For M = P^T/preimage(U), U <= V^T of dim u (so dim M = 4T - u,
rad M = V^T/U of dim r = 3T - u), the exact sequence
0 -> Hom(M,M) -> Hom(P^T,M) -> Hom(OmegaM,M) -> Ext^1(M,M) -> 0
gives the Euler identity

    ext1(M,M) = hom(OmegaM, M) - T*dim M + end(M).

Free families: Hom(top OmegaM, rad M) c Hom(OmegaM, M) and
k*id + Hom(top M, rad M) c End(M), so with u' = top OmegaM
= u + bT - dim(U*V):

    ext1(M,M) >= u'*r - (T^2 - 1).

This script samples states (T, u) across codim-1 and codim-2
hosts, builds M in qpa and checks, per module:
  (1) the exact Euler identity,
  (2) end(M) >= 1 + T*r,
  (3) hom(OmegaM, M) >= u'*r,
  (4) ext1 >= max(0, u'*r - T^2 + 1),
  (5) u' (qpa: dim Hom(OmegaM, k)) == u + bT - dim(U*V) (bitmask).
Any failure raises; success prints one line per host and a final
EULER FILTER VALIDATION PASSED line.
"""

import importlib.util
import json
import time
from pathlib import Path

import qpa

_here = Path(__file__).parent
_spec = importlib.util.spec_from_file_location(
    "sieve", _here / "three-loop-socle-tight-sieve-python-qpa.py")
sieve = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sieve)
_hunt = sieve._hunt
_tail = sieve._tail

TU_SAMPLES = [(1, 1), (1, 2), (2, 2), (2, 3), (2, 4),
              (3, 5), (3, 6), (3, 8)]


def pick_states(width, u, count=3):
    pool = []
    for basis in sieve.rref_subspaces(width, u):
        pool.append(basis)
        if len(pool) >= 400:
            break
    idx = sorted({0, len(pool) // 2, len(pool) - 1})
    return [pool[i] for i in idx][:count]


def uv_dim(mu, b, T, basis):
    rows = []
    for x in basis:
        for k in range(3):
            bits = []
            for i in range(T):
                v = (x >> (3 * (T - 1 - i))) & 7
                bits.extend(mu(_tail.bits3(v), _tail.bits3(4 >> k)))
            val = 0
            for bit in bits:
                val = (val << 1) | bit
            rows.append(val)
    return sieve.rank_bits([r for r in rows if r])


def check_host(kind, label, forms):
    mu = _tail.mu_maps(forms)
    b = len(forms)
    field, alg = _hunt.build_host(forms)
    QA = qpa.QuiverAlgebra.from_quotient_algebra(alg)
    zero = field.element(0)
    k_mod = QA.right_module_over_path_algebra_with_dimensions(
        [1], [(g, [[zero]]) for g in sieve.GENS])
    checked = 0
    ext1_zero = []
    for T, u in TU_SAMPLES:
        for basis in pick_states(3 * T, u):
            m = sieve.build_module(QA, field, T, None, list(basis))
            assert m is not None, (label, T, basis)
            r = 3 * T - u
            assert int(m.dimension) == 4 * T - u, (label, T, basis)
            omega = m.first_syzygy()
            u_qpa = len(omega.hom_basis_to(k_mod))
            u_pred = u + b * T - uv_dim(mu, b, T, basis)
            assert u_qpa == u_pred, \
                (label, T, basis, "u'", u_qpa, u_pred)
            hom_om = len(omega.hom_basis_to(m))
            end = len(m.hom_basis_to(m))
            e1 = int(m.ext1(m).dimension)
            ident = hom_om - T * int(m.dimension) + end
            assert e1 == ident, \
                (label, T, basis, "identity", e1, ident)
            assert end >= 1 + T * r, (label, T, basis, "end", end)
            assert hom_om >= u_qpa * r, \
                (label, T, basis, "hom", hom_om, u_qpa * r)
            bound = u_qpa * r - T * T + 1
            assert e1 >= max(0, bound), \
                (label, T, basis, "bound", e1, bound)
            if e1 == 0:
                ext1_zero.append((T, u, basis))
            checked += 1
    print(f"euler {kind} {label}: {checked} modules OK, "
          f"{len(ext1_zero)} rigid (all must be T=3 u=8): "
          f"{[(t, uu) for t, uu, _ in ext1_zero]}", flush=True)
    assert all(t == 3 and uu == 8 for t, uu, _ in ext1_zero), \
        (label, ext1_zero)


def main():
    started = time.perf_counter()
    classes = [(tuple(c), s) for c, s in json.loads(
        Path("data/boundedness-counterexample-claude/"
             "three-loop-codim2-classes.json").read_text())]
    picks = [("codim1", "00b", [0x00b]),
             ("codim1", "014", [0x014])]
    for index in (40, 98, 270):
        span, _ = classes[index]
        label = "-".join(f"{v:03x}" for v in sorted(span))
        forms = []
        rows_seen = []
        for v in sorted(span):
            cand = rows_seen + [[(v >> (8 - 3 * i - j)) & 1
                                 for i in range(3)
                                 for j in range(3)]]
            if len(_hunt.kernel_basis_gf2(cand, 9)) == \
                    9 - len(cand):
                rows_seen = cand
                forms.append(v)
        picks.append(("codim2", label, forms))
    for kind, label, forms in picks:
        check_host(kind, label, forms)
    print(f"EULER FILTER VALIDATION PASSED "
          f"[{round(time.perf_counter() - started, 1)}s]",
          flush=True)


if __name__ == "__main__":
    main()
