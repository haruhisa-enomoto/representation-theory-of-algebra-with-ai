# Backward maps are forced, and the ordinary diagonal needs at least four steps

Date: 2026-12-16T17:20:23+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Let A be split basic finite-dimensional over k with a source p and
a different sink t. Our arrows are in the direction of Ext¹, so S_p
is injective and S_t projective. Let the finite left module category
be the heart of a bounded t-structure in a k-linear triangulated
category. Assume finite-dimensional maps between heart objects and
vanishing above degree three. Suppose a fully faithful triangulated
endofunctor preserves the heart with matrix T or a positive power
of T, where

    T = [ 1     lᵗ   ],           l=(1,…,1)ᵗ,       z_i≥1,
        [ z   I+zlᵗ  ]

the first entry is p, and z has one entry per nonsource index
(i.e. i≠p). Write χ_{ij} for the Euler characteristic from S_i
to S_j, and λ>1 for the larger root of x+x⁻¹=2+lᵗz.

**Theorem.** The entire column into p below the diagonal is constant
c, and the row from p off the diagonal is constant b. They satisfy

    −c−λ b ≥ λ z_t,          b+λ c ≥ 1.                              (1)

In particular c≥1 and b≤−z_t−1. For every i≠p,

    dim Hom(S_i,S_p[2]) = c + dim Hom(S_i,S_p[3]).

At i=t this dimension is exactly c. Dually there is an excess of
at least z_t+1 of degrees one and three together over degree two
from p to every other vertex.

For the [original five-level embedding](2026-12-12-gorenstein-symmetry-simplified-proof.md)
the Yoneda group Ext² in the union heart 𝓗 from S_i to S_p vanishes
for every i≠p. Thus **every** such lift creates genuinely new maps
in degree two. In a smooth connective dg matrix lift as in the
[comparison with the heart](2026-12-16-160302-the-first-maps-missed-by-the-heart-and-negative-cohomology-at-infinity.md)
the derived algebra of infinite predecessors necessarily has
H^{−1}≠0. This includes lifts of all positive powers. For the
ordinary algebra E of infinite predecessors we have

    E is FP₃ over Eᵉ,              pd_{Eᵉ} E ≥ 4.                      (2)

This last lower bound involves no choice of lift. More generally
we identify that projective dimension when the ordinary diagonal
is perfect.

## 1. Two estimates at the ends

Write

    χ = [ a    Bᵗ ].
        [ C     D ]

Full faithfulness gives TᵗχT=χ. For a power the same equation
follows by diagonalizing T over ℝ, since the eigenvalues are
1,λ,λ⁻¹ and all are positive. Indeed T fixes (0,ker lᵗ)
pointwise and has the indicated reciprocal pair on the remaining
plane. Put u=T e_p. Since T e_j=u+e_j for j≠p, invariance first
gives uᵗχu=a, then

    zᵗD=−a lᵗ,      Dz=−a l,       a=B_j+C_i    for all i,j≠p.

Thus B=b l, C=c l and a=b+c. This is the
[invariant form equation](2026-12-16-103736-prescribing-the-euler-form-and-the-ordinary-cartan-group.md)
before imposing a length bound on the lift.

Let Z_j denote the m-th iterate of a simple under the given functor.
Each Z_i contains S_t to a multiplicity tending to infinity. It
also surjects onto a sum of copies of S_p of multiplicity tending
to infinity. These are the vertex dimensions by the source and
sink conditions. Restriction in the source and projection in the
target are both surjective on maps of degree three, by the degree
bound. But dim Hom(Z_i,Z_j[3]) is fixed. Therefore for all m large

    Hom(S_t,Z_j[3]) = 0,       Hom(Z_i,S_p[3]) = 0.

It follows also that Hom(S_t,S_p[3])=0. Ext¹ in the indicated
directions is zero by projectivity and injectivity in the heart.
The argument for the signs here is a specialization of the
[reciprocal eigenvalue argument](2026-12-12-140700-a-reciprocal-eigenvalue-for-a-fully-faithful-action-in-three-extension-degrees.md).

Take the positive right eigenvector r of T with entries

    r_p=1/λ,                r_i=z_i/(λ−1)    (i≠p).

Thus lᵗz=(λ−1)²/λ. Taking positive linear combinations of the
inequalities on the iterated columns just obtained gives

    (χr)_t   = c/λ−a/(λ−1)  ≥ r_t,
    (χᵗr)_p  = (b+λ c)/λ    ≥ r_p.

These are (1). Substituting the upper bound on b into the second
inequality gives (λ−λ⁻¹)c≥1+z_t. Integrality gives both asserted
signs. The formula for the second maps uses injectivity of S_p in
the heart, with no enhancement hypothesis.

## 2. The dimension of the ordinary diagonal

Take now any finite-dimensional split directed A and fully faithful
exact F=C⊗_A− on its finite modules with all tensor powers of C
right projective generators. Use

    A_s=End_{right A}(C^{⊗s}),    E=colim_s A_s,    𝓗=colim_F A-mod.

If E is homologically smooth, then

    pd_{Eᵉ} E = sup { j : Ext^j_𝓗(X,Y)≠0 for some X,Y in 𝓗 }.           (3)

To see this, apply the [adjoint colimit theorem](2026-12-16-160906-iterating-adjoints-exchanges-smoothness-and-properness.md).
There is a finite perfect bimodule X over A, a summand of Γ^r A
for some r≥0, such that Γ^l X≃X for some l>0. Here

    Γ Z = Q⊗ᴸ_A Z⊗ᴸ_A C,            Q=Hom_{right A}(C,A).

In particular X has homology in nonnegative homological degrees.
It computes the extensions of U,V in any common stage by

    RHom_A(X⊗ᴸ_A U,V).

Take its minimal finite projective complex. It starts in degree zero
since a minimal bottom term survives in homology if nonzero.
Testing on all pairs of simples reads off precisely its projective
multiplicities, with zero differential. Thus the right side of (3)
is the highest term of this complex.

Write J_s for Morita transport to A_s in both variables followed by
derived induction to E on both sides. The same theorem gives
J₀ X≃E, so this highest term bounds the left side from above.
Conversely, if E has projective dimension d, its perfectness allows
a resolution of length d by finite projectives, by truncating a
finite resolution at the projective syzygy. The finite matrices
for this complex, their idempotents and all their equations descend
to a stage A_sᵉ. Transport back to A, obtaining a complex Y in
degrees 0,…,d with J_s Y≃E. Since J₀ X=J_s Γ^s X, an isomorphism
and inverse exist after applying Γ^a to Γ^s X and Y for some a,
by the finite-stage map formula (4) of the same theorem. Increase
a so that s+a is divisible by l. The functor Γ preserves projective
complexes term by term, so X≃Γ^a Y has projective length at most d.
This proves (3).

## 3. Consequences for the five levels

For the original F, the [vanishing in the heart](2026-12-16-160302-the-first-maps-missed-by-the-heart-and-negative-cohomology-at-infinity.md#5-a-visible-degree-two-obstruction-in-the-original-construction)
is intrinsic to F once established using one particular lift. Taking
any positive power leaves the union heart and its initial stage
unchanged. Part 1 forces the missing degree-two maps for every
lift of the indicated length. They persist in the union under that
lift by full faithfulness. The comparison theorem cited there
identifies the first failure with H^{−1} of the derived predecessor
algebra for the dg lifts in its scope.

If Dᵇ(𝓗) were proper and the right side of (3) at most three, its
full subcategory on objects with all cohomologies in the initial
A-mod would give such a lift. Indeed the stage is wide and extension
closed, the restricted t-structure is bounded, and the twist of
the union restricts to a fully faithful endofunctor acting by F.
This contradicts the vanishing in the heart. Finally E is FP₃ by
[the partial resolution criterion](2026-12-16-170833-yoneda-finiteness-partial-diagonals-and-the-two-novikov-directions.md).
If its projective dimension were at most three, the third syzygy
would be finite projective and E would be smooth. The adjoint
colimit theorem and (3) give the prohibited properness and length.
This proves (2).

In particular either some third Yoneda space in 𝓗 is infinite,
or a higher Yoneda group is nonzero, possibly both. Indeed all
spaces through degree two are finite, and the heart has finite
Yoneda dimension bounded by the global dimension of A. These
arguments do not decide which alternative holds. The degree bound
in Part 1 is essential. With one more generator degree the invariant
Euler form can even be chosen to vanish.
