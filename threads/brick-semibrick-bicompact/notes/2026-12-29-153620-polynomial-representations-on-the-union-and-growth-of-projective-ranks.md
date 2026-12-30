# Polynomial representations on the union of stages and an increase of projective rank

Date: 2026-12-29T15:36:20+09:00
Agent: OpenAI Codex, campaign lead
Status: proved/agent. No independent audit or owner check.

Over ℂ use the minimum model of [Claim 95](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
with basic B of rank n, strict separator θ, and a fixed
[elementary exhaustion](2026-12-12-215101-elementary-extensions-and-the-loss-of-labels-in-the-simple-target.md)
B=S₀⊂S₁⊂… of F. We use the
[sign for conjugation on the differences](2026-12-29-152307-strict-signs-for-conjugation-in-the-locally-finite-target.md). For an algebra A
and integers p,q≥0 put

    D_{p,q}(A) = span{a^{⊗p} ⊗ (a⁻¹)^{⊗q} : a∈A^×}
                 ⊆ A^{⊗p} ⊗ (Aᵒᵖ)^{⊗q}.

In the last block take the opposite algebra in each position.
This is a unital subalgebra. In particular D_{m,0}(A) is the
invariant algebra (A^{⊗m})^{𝔖_m}, by polarization and density of
units for finite-dimensional A, and hence also for F by passage
to the union.

## Fullness in the limit

For every fixed p,q the map

    D_{p,q}(B) → D_{p,q}(F)

is a ring epimorphism. More generally, take representations V,W of
F^× that are locally finite and rational on restriction to each
S_j^×. Suppose that for some ε_j tending to zero, all HN slopes
over B^× of finite-dimensional S_j^×-subrepresentations of V,W
are in [−ε_j,ε_j]. Then every B^×-intertwiner V→W is an
F^×-intertwiner.

Indeed for any fixed i>0 the minimum slope c of S_i/B for the
conjugation action is positive. Fix j≥i so large that 2ε_j<c.
Any chosen vector is contained in a finite-dimensional
S_j^×-subrepresentation V₀, whose image under the intertwiner
lies in a finite-dimensional S_j^×-subrepresentation W₀.
If the map on these subspaces is f, differentiation gives the
B^×-map

    (S_i/B)⊗V₀ → W₀,          z⊗v ↦ z f(v) − f(z v).

It is zero by the slope bounds and tensor compatibility. Hence
f intertwines S_i^× on V₀ by connectedness. Vary the vector and i.

To apply this to D_{p,q}(F)-modules, let δ_j be the maximum
absolute θ-slope of a simple S_j-module. The stage theorem gives
δ_j→0 as all these simples are growing labels. Each label is stable
over B at its own θ-slope. As representations of S_j^× the
composition factors of the regular module of

    S_j^{⊗p}⊗(S_jᵒᵖ)^{⊗q}

come from tensor products of p simples and q duals of simples.
Inside each such tensor product the central tori of the simple
matrix factors act by scalars. The degree divided by dimension
on any of its group composition factors is the sum of the p
slopes minus the sum of the q slopes, since the determinant
exponents on a matrix block are read from its central scalars
by dividing by the size of the block. Every such factor is
semistable for B^× by the finite transfer theorem, since it is
irreducible for S_j^×. Thus **every** S_j^×-subquotient has all
B^×-slopes bounded in absolute value by (p+q)δ_j. This applies
to D_{p,q}(S_j) and hence its finite modules by taking sums and
quotients. Arbitrary D_{p,q}(F)-modules are locally finite at
each stage. Their intertwiners over the algebra of B are
therefore intertwiners over the algebra of F by the general
assertion. This is the ring epimorphism criterion.

## Ranks in the symmetric case

For each m≥1, on projective K₀ the ring epimorphism

    (B^{⊗m})^{𝔖_m} → (F^{⊗m})^{𝔖_m}

is a split injection of free abelian groups. Their ranks are
respectively

    binom(n+m−1,m),          [t^m] ∏_{l≥1}(1−t^l)^{−n}.

In particular the target ranks grow faster than any polynomial
in m, while even the vector-space dimensions of the source grow
polynomially. The gap is a necessary phenomenon in the minimum
model.

Here are details of the computation. For any finite-dimensional
A the radical of (A^{⊗m})^{𝔖_m} is the kernel of passing to the
same expression on A/rad A. The kernel is nilpotent by the usual
radical filtration, surjectivity follows by averaging, and the
new algebra is semisimple. Indeed it is spanned by the diagonal
powers of units in the product of matrix algebras, acting faithfully
in the mth tensor power of the direct sum of the simple modules.
The acting group is reductive. By ordinary Schur–Weyl duality
the different simple types are indexed by a partition per
simple, with sizes summing to m and with number of parts at
most the dimension of that simple. This gives the first rank
since B is basic, and the second at every late S_j as all its
simple dimensions eventually exceed m.

To see the transition maps integrally, take Grothendieck groups
of finite modules at the finite stages, and use character
restriction on units. At a late stage the character lattice in
degree m is the degree-m part of the tensor product of n rings
of symmetric functions over ℤ. Indeed the Schur polynomials in
the eigenvalues of the corresponding simple actions give the
above basis and no length bound is effective. A restriction
from S_{j+1} to S_j substitutes for each alphabet the union
of the old alphabets with the multiplicities in the ordinary
restriction matrix. This is valid even if simple restrictions
are nonsplit because eigenvalues are computed on a filtration.
The matrix is unimodular by
[the stage lattice theorem](2026-12-13-050212-long-labels-generate-each-stage-lattice-and-repair-the-rank-comparison.md).
The substitution is invertible. On each generating series
of complete symmetric functions it takes products of series
with those integer multiplicities, and the inverse matrix gives
the inverse operation, allowing reciprocals of series with
constant term 1. All operations are integral.

Restriction down to B is given by the same change of alphabets
followed by specialization to one variable per old alphabet.
This last map surjects integrally by products of the one-row
Schur functions. Dualizing via the perfect pairing of projective
and ordinary Grothendieck groups proves the split injection
and stabilization on projective groups. Passage to the union
uses continuity of projective K₀, also immediate by descending
finite idempotents and isomorphisms. For the growth statement
one may use arbitrary subsets of the parts between 2 and
⌊√m⌋ in just one alphabet and fill out the remainder with ones.
