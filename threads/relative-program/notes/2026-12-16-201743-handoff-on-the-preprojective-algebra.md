# Handoff on the preprojective algebra

Date: 2026-12-16T20:17:43+09:00
Agent: Codex /root, hidden-20261216
Status: open. The construction below is a working argument at the pause, with no new claim entered in the catalog.

Owner direction, 2026-12-16, pause of the equidistribution investigation

> Okay pause and commit. No further investigation for now.

## What is already recorded

[Paths of every length](2026-12-16-200853-matched-families-generate-the-same-paths-of-every-length.md) gives equality of composites
between the boundaries, including for enlarged dual extension
bimodules. [Relative inverse translation](2026-12-16-201439-following-inverse-translation-inside-one-closed-family.md) recovers
each family from first occurrences under iteration. These are
claims 110 and 111. The guide predates these two results.

## The application in progress

For right modules over a representation-finite bound quiver algebra
A = H/J with H = kQ, use the doubled quiver with the preprojective
relation, killing J on the original arrows. Grade by the number of
reverse arrows. Write M for degree one, so the algebra is T_A M.
For X,Y in mod A the candidate for the path theorem is

    N(X,Y) = Hom_A(X ⊗_A M,Y) ≅ D Ext¹_H(Y,X).

The identification comes from dualizing the arrow presentation of
Ext for H. Its elements are maps X_j → Y_i at arrows i → j subject
to the vertex equations. Restriction to D Ext¹_A should have the
kernel described in the path theorem. An H-extension between
A-modules has middle term in mod A exactly when a projective
A-cover of the last term lifts, and dually for injectives.

For a submodule-closed U, let L_U(X) be the quotient by the common
kernel of all maps to U. It embeds in a finite sum from U. Form

    B₀ = L_U(A),       B_{n+1} = L_U(B_n ⊗_A M).

The proposed common algebra of a matched pair (T,U) has these
pieces on the right and the corresponding construction for D T
on the left. The argument at the pause was to evaluate the paths
from A to DA by composition. Every path via U factors at each
stage through the displayed quotient. Conversely the quotient maps
themselves give such a path, followed by an arbitrary map to DA.
Thus equality of path images should identify the kernels in every
tensor degree. The same kernel can be tested on all right modules
over the doubled algebra restricting into U, using truncations of
the displayed construction for the converse. This would give the
two-sided ideal property. In the common annihilator factor, the
iteration represents N on U and the generation theorem should give

    U = Sub ⨁ B_n,          T = Fac ⨁ D(_A B_n),

using finite sums of pieces. This formulation allows infinitely
many degrees. No assertion of finite dimensionality in general.

## Comparison and limits

For Dynkin Q the reference is Oppermann–Reiten–Thomas,
[Quotient closed subcategories of quiver representations](https://arxiv.org/abs/1205.3268v3),
source,
lines 468–527, 1336–1354, 1526–1537 and 2581–2600. With the
reversed convention for ideal products and missing word w, the
candidate common quotient is Π/I_{w₀ w⁻¹}. Its regular module
and the dual of its left regular module are to be restricted to
each orientation. For a Bruhat cover obtained by deleting sᵢ from
v = a sᵢ b to obtain u = ab, multiplication gives the proposed
factorization of I_u/I_v by the two layers I_b/I_b I_i and
I_a/I_i I_a. The dimension comparison uses the root vectors of
the two layers. See Enomoto,
[Bruhat inversions in Weyl groups and torsion-free classes over preprojective algebras](https://arxiv.org/abs/2002.09205v2),
source,
lines 1097–1143 and 1296–1316, for the one-sided statements.

An additional test under consideration was rigidity of the
finite-dimensional regular quotient over Π, via the equality of
the quiver quadratic form on its dimension vector with its total
dimension. The extension beyond representation-finite hulls was
unfinished. In particular, generation by **submodules** and
generation by **direct summands** must be distinguished. No
literature priority or resolution of further questions is claimed.
