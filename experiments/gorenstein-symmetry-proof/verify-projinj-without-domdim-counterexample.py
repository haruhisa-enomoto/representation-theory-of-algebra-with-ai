#!/usr/bin/env python3
"""P-28 verification: proj-injective does not force domdim >= 1.

Witness algebra: quiver 1 -a-> 2 -d-> 3 with a loop g at 3, monomial
relations ad = dg = gg = 0, over GF(2). Claims verified:

- P(1) is projective-injective (so the claim-32 proj-inj case is live);
- E(A_A) is not projective, i.e. domdim(A_A) = 0;
- r(zeta) != 0, consistent with claim 35's equivalence
  r(zeta) = 0 <=> E(A_A) projective;
- I(3) = E(P(2)) = E(P(3)) has dimension 3 > 2 = max projective
  dimension (the hand-proof pivot).
"""

from __future__ import annotations

import qpa

FIELD = qpa.Field.prime(2)


def compose_towards(first, second):
    for left, right in ((first, second), (second, first)):
        try:
            candidate = left.compose(right)
        except Exception:
            continue
        if (
            candidate.source.dimension == first.source.dimension
            and candidate.range.dimension == second.range.dimension
        ):
            return candidate
    raise RuntimeError("no valid composition order found")


def main() -> None:
    quiver = qpa.Quiver.indexed(3, [(1, 2, "a"), (2, 3, "d"), (3, 3, "g")])
    parent = qpa.PathAlgebra(FIELD, quiver)
    a = parent.generator("a")
    d = parent.generator("d")
    g = parent.generator("g")
    algebra = parent.quotient([a * d, d * g, g * g])

    projs = algebra.indecomposable_projectives()
    dims = [p.dimension for p in projs]
    print("projective dimensions:", dims)
    assert dims == [2, 2, 2], dims

    proj_inj = [i + 1 for i, p in enumerate(projs) if p.is_injective]
    print("projective-injective vertices:", proj_inj)
    assert proj_inj == [1], proj_inj

    a_mod = qpa.MatrixModule.direct_sum(projs)
    iota = a_mod.injective_envelope()
    i0 = iota.range
    print("dim E(A_A) =", i0.dimension, "; projective:", i0.is_projective)
    assert not i0.is_projective
    dom_dim = a_mod.dominant_dimension(10)
    print("domdim(A_A) =", dom_dim)
    assert str(dom_dim) == "0", dom_dim

    injs = algebra.indecomposable_injectives()
    inj_dims = [m.dimension for m in injs]
    print("injective dimensions:", inj_dims)
    assert inj_dims[2] == 3, inj_dims

    homs = i0.hom_basis_to(a_mod)
    lams = [compose_towards(iota, h) for h in homs]
    lams = [lam for lam in lams if not lam.is_zero]
    assert lams, "zeta = 0 unexpectedly"
    zeta_incl = qpa.ModuleHomomorphism.sum_list(
        [lam.image_inclusion() for lam in lams]
    )
    r_zeta_incl = qpa.ModuleHomomorphism.intersection_list(
        [lam.kernel_inclusion() for lam in lams]
    )
    print("dim zeta =", zeta_incl.source.dimension)
    print("dim r(zeta) =", r_zeta_incl.source.dimension)
    assert r_zeta_incl.source.dimension > 0

    print("ALL CHECKS PASS: proj-injective exists, domdim(A_A) = 0,")
    print("r(zeta) != 0 — claim 33(a)'s second arrow does not reverse.")
    print(
        "engine:",
        f"qpa rust port, PORT_GIT_COMMIT={getattr(qpa, 'PORT_GIT_COMMIT', 'unknown')}",
    )


if __name__ == "__main__":
    main()
