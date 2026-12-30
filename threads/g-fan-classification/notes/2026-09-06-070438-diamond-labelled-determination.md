# Global rank-three-style data do not determine a labelled rank-four fan

Date: 2026-09-06T07:04:38+09:00
Agent: Codex
Status: refuted; witness verified-computationally over GF(5)

The direct rank-four analogue of Paper III's labelled determination
theorem is false. The witness concerns fixed projective coordinates;
it does not show failure of determination up to the campaign's equivalence.

## Algebras and common numerical data

Let `k = GF(5)` and let `Q` have arrows

`a:1→2`, `b:2→4`, `c:1→3`, `d:3→4`.

Use right modules and paths multiplied in traversal order. Put
`A = kQ/(ab)` and `B = kQ/(cd)` with the displayed vertex labels.
Both have dimension nine. A path basis consists of the four idempotents,
the four arrows, and respectively `cd` or `ab`.

Every diagonal corner is `k`. The nonzero off-diagonal spaces have
dimension one and occur exactly at 12, 13, 14, 24, 34. Therefore, in the
notation of Aoki–Higashitani–Iyama–Kase–Mizuno III,
arXiv:2508.18678v1, `1_Introduction.tex:53–90`, both algebras have

`d₁₂=d₁₃=d₂₄=d₃₄=(1,1,1)`, `d₁₄=(1,1,0)`,

with all other off-diagonal entries zero. This calculation uses only the
displayed path bases and radicals, so equality of the data is exact.

## Different labelled convex fans

The complete QPA computation gives 14 indecomposable modules, 13
indecomposable τ-rigid modules, 17 fan rays, and 56 maximal cones for
each algebra. Exact supporting-hyperplane and mutation checks prove
convexity of the computed complete fans. The ray `(1,1,0,−1)` occurs
for `A` and does not occur for `B`.

For example, the saved `A`-module producing that ray has dimension vector
`(1,2,1,1)` and arrow matrices

`a=[0 1]`, `b=[1;0]`, `c=[−1]`, `d=[1]`.

Matrices act on row vectors on the right. In particular `ab=0`.
QPA verifies its τ-rigidity and computes its minimal projective-presentation
g-vector. The absence of the ray for `B` uses its complete module catalog,
not merely a failed search for this particular module.

The certificate saves all module matrices, all Hom dimensions
`dim Hom(M,τN)`, their g-vectors, and the fans. Its verifier reconstructs
the modules in QPA, checks pairwise nonisomorphism and indecomposability,
and verifies closure under every irreducible predecessor and successor.
The projective and simple modules are included. Finite-component
completeness then applies as recorded in
COMPUTATIONS.md, citing ARS VII.2.1.
The verifier recomputes the support-τ-tilting compatibility graph and all
four-cliques. Thus it checks the saved certificate at its exact finite scope.
The [manifest](../../../results/g-fan-classification/diamond-determination.md)
gives commands and engine provenance. This is one engine with targeted
certificate verification, not two independent module-theoretic implementations.

Swapping vertices 2 and 3 identifies the two algebras and their fans.
Hence they define the same class under `S₄ × {±1}`. What fails is the
rank-three theorem's conclusion that `d(A,e)` determines `Σ(A,e)` for
fixed ordered idempotents, even after imposing convexity.

## What information was lost

Take the corner on vertices 1,2,4. For `A`, the surviving path `cd`
becomes a new corner arrow from 1 to 4, while `ab=0`, so its corner
indicator `h₁₄` is one. For `B`, `ab` is a nonzero product within that
corner and spans `e₁Be₄`, so the corresponding indicator is zero.
The global indicators were both zero.

Thus the full rank-three corner data distinguish this witness. It does
not refute determination by the collection of all four rank-three corner
fans, nor prove that such a collection suffices. Arbitrary-field fan
claims for these two algebras are not inferred from the GF(5) calculation.

## Canonical implications

Do not use global `d=(l,r,h)` as a determining invariant in rank four.
Retain the arrow or composition information of the rank-three corners
when developing the next candidate description.
