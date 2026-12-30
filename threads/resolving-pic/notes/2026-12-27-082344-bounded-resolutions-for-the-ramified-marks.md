# Bounded resolutions exclude a common core for the ramified marks

Date: 2026-12-27T08:23:44+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Use the [ramified crossed extension](2026-12-26-172400-ramification-in-deformations-of-two-marks.md)
with old quotient B, auxiliary idempotent e and E=eAe, including both
auxiliary factors. Take either mark X. The argument on resolutions
also works for the same pushforward construction of degree d>1
with the regularity conclusion below, provided E has finite global
dimension and eA is left E-projective.

**Proposition.** If a finite module Y has Ext_A^n(Y,X)=0 for n≫0,
the dimensions of the terms of its minimal projective resolution
are bounded. Thus a contravariantly finite resolving category
consisting of such Y satisfies counting. In particular the two
marks cannot occur in the same complete hereditary core.

## The old quotient

First B=H⋉T has finite global dimension. Here H is the Kronecker
algebra and T is a sum of R_b ⊗ D R_a on disjoint lists of
slopes. Thus T ⊗ᴸ_H T=0 since the Hom and first Ext between
distinct regular simples vanish. In the triangle obtained by
tensoring

    T → B → H

on the right over H with an inflated H-module Z, the middle
term is perfect over B by heredity of H. The first term, with
left action through H, is also perfect over B. Indeed it is
isomorphic to the induction of T ⊗ᴸ_H Z from H, by the same
triangle and the vanishing of the derived square of T. This
proves perfectness of Z, and includes all the simple B-modules.
Also E has finite global dimension. Its triangular diagonal
blocks have this property by directedness or the calculation
for B. For a triangular extension, simples from one block
inflate along the projective columns on that side. For the
other block, derived induction of a simple yields a perfect
complex projecting to the simple there and its map to the
inflation has cone supported on the first block. This gives
the assertion by induction.

Let P be the minimal A-projective resolution of Y, in homological
degrees n≥0. Set C=B⊗_A P and Z_n=H_n C. By
[regularity of positive Tor](2026-12-26-184340-regularity-of-positive-tor-for-the-folded-pushforward.md)
all Z_n for n≥1 restrict to regular H-modules. Formula (2)
there for l=2,3 computes Z_{l+2j} on restriction by applying
the j-fold pushforward to Z_l. Indeed Z_{l−1} is regular and
has no higher Tor under that pushforward. A torsion sheaf has
the same total length under the pushforward over the given
algebraically closed field, so these dimensions stay bounded.

The complex C is minimal since the radical maps into the radical
under the quotient. Applying (B/rad B) ⊗ᴸ_B − to C, its homology
in degree n is therefore the top of C_n. The hyper-Tor sequence
bounds its dimension by

    Σ_{u=0}^{g} dim Tor_u^B(B/rad B,Z_{n−u}),

with g the global dimension of B and negative indices zero.
This is bounded independently of n, using a fixed resolution
of B/rad B. It bounds every old projective multiplicity in P.

## The auxiliary terms

Project onto the auxiliary corner. The complex eP consists of
projective E-modules since eA is left E-projective, and resolves
eY. On tensoring with E/rad E it is exact in all degrees above
the global dimension of E. Write the resulting graded spaces as

    O_n ⊕ L_n,

from the old and auxiliary projectives of P respectively.
The dimensions of O_n are bounded by the preceding calculation.
The differential has zero L_n→L_{n−1} block, by minimality of P
and e(rad A)e=rad E. In the exact range the kernel of the block
L_n→O_{n−1} is contained in the projection of the image from
degree n+1 to L_n. Consequently

    dim L_n ≤ dim O_{n−1} + dim O_{n+1}.

This bounds all remaining projective multiplicities.

## Counting

Apply [specialization of the bounded-syzygy theorem](2026-12-27-082224-specializing-bounded-syzygies.md)
to a special precover of A/rad A in the stated category. The
field is algebraically closed. If the core contained both marks,
their classes modulo two would be independent by Hom pairing and
would map to zero in the ambient group. The projectives already
give ambient rank s(A)−1 modulo two by the Schur complement in
the construction. This contradicts rank K₀(C)=s(A) and freeness
from the [exact rank theorem](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md).
This argument about a common core leaves individual membership
undecided.
