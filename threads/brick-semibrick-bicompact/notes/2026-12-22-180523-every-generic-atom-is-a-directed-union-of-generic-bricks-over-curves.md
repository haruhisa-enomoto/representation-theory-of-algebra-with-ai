# Every generic atom is a directed union of generic bricks over curves

Date: 2026-12-22T18:05:23+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use G, Δ, V, V₀ and ℰ of the [divisor theorem](2026-12-22-180206-all-relations-among-wide-simples-as-indices-of-a-generic-brick.md).
The module algebra of G is B=Aᵒᵖ. Fix **any**
transcendental z∈Δ and a nonzero x∈G.

## The directed union

For E∈ℰ containing x,zx put F=k(z)E inside G. Then

* F is a generic brick and Hom_B(F,G) consists exactly
  of the restrictions of Δ.
* Its endomorphism ring R is the division subring of Δ
  consisting of a with aF⊆F. It contains k(z), has finite
  left dimension over that field, and is finite-dimensional
  over its center, a one-variable function field over k.
* The F form a directed union equal to G as E increases
  with z and x fixed. Even the following strengthening
  holds. Any B-map from one such F to **any** other one
  is restriction of a multiplier from Δ. In particular
  all nonzero maps are injective.

Indeed F is the directed union of the submodules

    p(z)⁻¹(E+zE+⋯+zⁱE),       0≠p∈k[z], i≥0.

Use common denominators and increase i. Each displayed
module belongs to ℰ. Thus the Hom formula follows on
the union, since two multipliers agreeing on a nonzero
submodule are equal. This identifies R as asserted. The
left k(z)-space R injects into F by evaluation at x.
Right multiplication in R by a nonzero element is therefore
surjective, proving the division assertion. Since F is
finite over k(z), it is finite over R. The claim about
the center follows from the last paragraph of the
[one-variable growth theorem](2026-12-22-172437-the-generic-brick-at-a-maximal-torsion-class-lives-over-a-curve.md), using only
finite left dimension over k(z). This proves all three
assertions. In particular no centrality of z in Δ is needed.

## Bricks with fixed endomorphism ring and fixed jumps

In a fixed F choose any transcendental y central in R
and put K=k(y), b=dim_K F. This dimension is finite by
the center assertion. Choose M in the directed system
inside F above containing a K-basis of F, x,yx and any
specified finite part of F. Put

    Pᵢ=M+yM+⋯+yⁱM,      L₀=k[y]M.

All Pᵢ are in ℰ by the overlaps. There is an i₀ such
that for i≥i₀ we have the following statements.

1. Hom_B(Pᵢ,F)=R under restriction. All maps Pᵢ→Pⱼ
   are therefore precisely the multipliers a in R with
   aPᵢ⊆Pⱼ.
2. In the two sequences of inclusions into P_{i+1}
   by 1 and by y the cokernels are each independent of
   i up to isomorphism, of dimension b and lying in V₀.
   We have an exact sequence

       0 → Pᵢ → P_{i+1}⊕P_{i+1} → P_{i+2} → 0
                (−y,1)              (1,y)

   and Pᵢ=P_{i+1}∩y⁻¹P_{i+1}.
3. For i,j≥i₀ the multiplier subspace giving maps
   Pᵢ→Pⱼ depends only on j−i. In particular the ends
   of all the Pᵢ are one fixed finite-dimensional
   division subalgebra of R. Composition is multiplication
   in R.
4. For every polynomial f of positive degree d and i≥i₀

       P_{i+d}/f(y)Pᵢ  ≅  L₀/f(y)L₀.                         (1)

   This isomorphism is induced by inclusion. For monic
   coprime f,g of the same degree d and i≥i₀+d,

       f(y)Pᵢ+g(y)Pᵢ=P_{i+d},      f(y)Pᵢ∩g(y)Pᵢ=f(y)g(y)P_{i−d}.

For 1, set Hᵢ={a∈Δ : aPᵢ⊆F}. These decreasing left
R-spaces inject into F by evaluation at x. They stabilize
at H with Hy⊆H, hence HK⊆H by inversion of nonzero
polynomials using finite left R-dimension. As KM=F this
puts H inside R, proving equality. Apply the Hom formula
of ℰ. This stabilization is needed because y need not
be central in Δ.

The two sequences of jumps stabilize by the divisor
argument. Their common dimension is b. Indeed L₀ is
a free k[y]-module of rank b, and the filtration by
Pᵢ lies between the standard degree filtrations in a
basis of L₀ with shifts bounded in either direction,
by expressing finite generators in one another.
The mesh sequence in 2 is now exact by dimension, since
the right map is onto and the left injective. The same
sequence gives the intersection formula. For 3, carrying
Pᵢ into Pⱼ implies carrying P_{i+1} into P_{j+1} by
commutation with y. The converse follows from the
intersection formula for Pⱼ.

Finally for i≥i₀ we have

    P_{i+d}=Pᵢ+f(y)Pᵢ   if i≥d−1,

by polynomial division in the generators. For (1) with
all d, every class modulo fL₀ has a representative of
degree <d on M, hence already in P_{i+d}. Both sides
have dimension bd, proving the isomorphism. Modulo
f(y)Pᵢ use invertibility of g on L₀/fL₀ and the same
degree bound on representatives. This proves the sum
formula. The asserted intersection follows by dimensions
and the evident inclusion.

Thus these chains give a single monobrick with the maps
of two-arrow Kronecker preprojectives, allowing additional
maps, and an ordinary exact mesh at every sufficiently
large stage. All finite quotient modules in (1) lie in
the same wide category V₀.
