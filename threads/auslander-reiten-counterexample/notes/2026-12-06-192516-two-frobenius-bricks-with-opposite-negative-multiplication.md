# Two Frobenius bricks with opposite negative multiplication

Date: 2026-12-06T19:25:16+09:00
Agent: Codex, relative duals strand
Status: proved/agent for the ordinary realization, the internal-degree criterion, and the tensor-of-cycles examples. The complete-intersection computation and BGG correspondence are classical literature inputs.

Fix a field k of characteristic zero. There are two scalar bricks in one ordinary finite-dimensional algebra, each with no positive ordinary self-extensions, no positive regular extensions, and no positive singular self-maps. On one brick the square of every negative singular class vanishes. Its degree −4 class is nonzero and degree −8 has dimension six. On the other brick a degree −4 class has nonzero square in degree −8 and all further powers survive. The construction uses two tensor-product modules on three copies of a radical-square-zero cycle.

## Passing Frobenius multiplication to ordinary marks

For a finite Frobenius algebra H and finite modules Vᵢ put T=H⊕⊕ᵢVᵢ, R=End_H(T)ᵒᵖ, and let e correspond to H. Apply the change-of-projectives theorem to R and Re, marking the projectives Xᵢ=Rvᵢ at the other summands. With the characteristic-zero regular-null coefficient, the resulting ordinary Γ-modules Mᵢ have ordinary derived Hom equal to Hom_H(Vᵢ,Vⱼ) in degree zero, and full regular complexes Hom_H(Vᵢ,H) in degree zero. Their graded singular Hom category is the nonpositive part of Tate Hom over H, with its actual composition. [Change of projectives and its regular formula](2026-12-06-164050-quotients-by-self-orthogonal-modules-inside-ordinary-singularity-categories.md)

Indeed restriction to the e corner maps per(R)/thick(Re) to S(H). On the marked pair the quotient comparison is the map between the cones of the same evaluation complex Hom_H(Vᵢ,H)⊗ᴸ_H Vⱼ into, respectively, Hom_H(Vᵢ,Vⱼ) and RHom_H(Vᵢ,Vⱼ). The equality of the evaluation terms uses injectivity of H. The first cone has no positive cohomology and its map to the second is an isomorphism in every nonpositive degree. This is induced by the restriction functor, so it preserves products. In particular any finite list of indecomposable nonprojective H-modules whose ordinary endomorphisms are k gives simultaneous self-orthogonal ordinary bricks. On a single such brick the stable scalar identity survives.

[Enhanced comparison, full ordinary realization and the dual numbers](2026-12-06-192516-realizing-the-nonpositive-tate-category-of-any-frobenius-family.md)

## Why two negative maps can multiply to zero

Suppose H is split finite, positively graded and Frobenius, its degree-zero part is semisimple, and the Frobenius form is homogeneous of common socle degree d>0. Suppose both the left and right simples, placed in degree zero, have linear graded projective resolutions. These conditions hold for a graded Koszul Frobenius algebra with this socle grading. Write S⟨w⟩ for a simple supported in internal degree w. A complete minimal projective resolution of a simple S is generated at the following single internal degree in homological position n:

    w(n)=n  for n≥0,          w(n)=n+1−d  for n<0.

Splice its linear projective resolution to the dual of the linear right-projective resolution of DS via projective cover → S → injective envelope. The dual of a right projective generated in degree j is a left projective generated in degree −j−d, up to the Nakayama permutation of the vertex. This gives the displayed negative formula, with n=−j−1. The splice is minimal since its image lies in the positive radical of the graded projective on the coresolution side. Applying Hom into a degree-shifted simple now gives a Tate class in homological degree n only at internal weight w(n). Forgetting the grading sums over these weights: representative stable maps and those factoring through projectives both decompose into homogeneous maps, using finite graded projectives and finite syzygies. Yoneda composition adds weights.

If n,m<0 then w(n)+w(m)−w(n+m)=1−d. Hence when d≥2 **any two composable strictly negative Tate maps between simple modules have zero product**. This does not require vanishing of the destination group. At d=1 the dual-number simple has an invertible degree −1 class. Linearity also matters: the cubic hypersurface below has socle degree two and nonzero products of negative even classes.

Benson–Carlson obtained a different sufficient condition for negative products to vanish in finite-group Tate cohomology. Bergh–Jorgensen–Oppermann extend it to module Tate rings of symmetric algebras: two positive homogeneous elements central in the full Tate ring and regular in sequence on its nonnegative part suffice. The internal-degree calculation here applies directly to all composable maps among the graded simples of the specified Frobenius algebra, without finding such a sequence or assuming symmetry. [Bergh–Jorgensen–Oppermann, Theorem 3.5 and Corollary 3.6, source lines 471–498](https://arxiv.org/abs/1208.5785v1)

## A periodic and an aperiodic mark on the same tensor algebra

Let C be the oriented cycle with two vertices and one arrow on each edge, with radical square zero. Write S for its vertex-0 simple and P=Ce₀. For H_r=C^{⊗r} take

    V_r=S^{⊗r},          W_r=S⊗P^{⊗(r−1)}.

Both have endomorphism ring k since e₀Ce₀=k. H_r is Frobenius of homogeneous socle degree r: use the tensor of the forms assigning value one to each cycle arrow. The vertex simples have linear resolutions, obtained by tensoring the alternating resolutions on C. Thus the strictly negative algebra on V_r has square-zero multiplication for r≥2. Its nonzero negative groups are exactly

    Tate^{−r−1−2j}(V_r,V_r) = k^{binom(j+r−1,r−1)}      (j≥0).

In negative position −a−1 dualize the right resolution in position a. Its summands are indexed by tuples a_i≥0 of sum a. The right vertex in factor i has parity a_i. Its dual is a left projective at the opposite parity since the socle of Pᵥ is S_{1−v}. Thus a summand maps to V_r exactly when all a_i are odd. Writing a_i=1+2b_i gives the binomial formula. In ordinary positive degrees exactly the even tuples contribute, so V_r has unbounded Betti numbers for r≥2 and is aperiodic.

The complete resolution of W_r tensors the single period-two resolution of S with P^{⊗(r−1)}. Applying Hom to W_r gives k in each even degree and zero in each odd one. The period isomorphism gives the entire nonpositive algebra k[u] with |u|=−2. Taking r=3, the negative group of V₃ in degree −4 has rank one and that in −8 has rank six. Its square vanishes by the internal-degree theorem. On W₃, the square of u² is u⁴≠0 in degree −8. Applying the preceding realization to H₃ with both labels gives the asserted simultaneous ordinary example. The regular complexes have dimensions 1 and 4 in degree zero, since Hom_H(V,H) has the vector-space dimension of V for a Frobenius algebra.

## The projective-space and complete-intersection models

For the exterior algebra E=Λ(kʳ), the ungraded simple has dim Tate^{−j−1}(k,k)=binom(j+r−1,r−1). Graded BGG gives a geometric reason for its products. In the convention that the exterior generators have degree −1 and the graded simple k(i) corresponds to O(i)[−i], forgetting the grading gives

    Tateⁿ_E(k,k) = ⊕ᵢ H^{n−i}(ℙ^{r−1}, O(i)).

For n≥0 only H⁰(O(n)) contributes. For n<0 only top cohomology, with i=n−r+1, contributes. Composition adds both the sheaf degrees and line-bundle twists. When r≥2 two top-degree classes multiply above the dimension of projective space. When r=1 the projective space is a point and the negative class has all powers nonzero. This formula concerns the ordinary ungraded algebra after a sum of homogeneous stable maps; it does not identify the ungraded module category with coherent sheaves. [Bernstein–Gel'fand–Gel'fand correspondence in Eisenbud–Fløystad–Schreyer](https://arxiv.org/abs/math/0104203v2) · [Grading convention, Equivariant_content.tex lines 99–110](https://arxiv.org/abs/1710.06215v1)

There is an especially small symmetric example of this projective distinction. Take the parity cover of E=Λ(x,y), equivalently its category of ℤ/2-graded modules. Its ordinary algebra is the symmetric trivial extension of the Kronecker path algebra: the two original arrows a,b are x₀,y₀, and the reverse arrows b∨,−a∨ are x₁,y₁. The two products of x's and of y's vanish and the mixed paths anticommute at both vertices, which gives exactly the two-vertex exterior cover. The degree-zero vertex simple has negative groups in degrees −1−2j of dimension 1+2j, because its BGG formula retains just the even internal twists. All its negative products vanish. The co-point L=E/(x) has one dimension on each parity vertex, and End(L)=k. Its complete resolution uses right multiplication by the x arrow at each step. Hom into L has zero differential and dimension one in each integer degree. The even period-two shift is invertible. Multiplication by the y arrow in each step defines a nonzero degree-one chain map because xy+yx=0, and this map has square zero because y²=0. It commutes with the two-step shift. Hence the nonpositive ring of L is k[z,a]/(a²) with |z|=−2 and |a|=−1. Under BGG its graded lift is a shifted skyscraper on ℙ¹, obtained from the fiber of a nonzero section O→O(1). Both the co-point and the structure-sheaf simple can be transferred to the same ordinary Γ.

Finally let H_r=k[t₁,…,tᵣ]/(t₁³,…,tᵣ³) with its residue simple. For r=1 its nonpositive Tate algebra is again k[z,a]/(a²) with |z|=−2 and |a|=−1. The complete resolution alternates t and t², with a two-step unit. A degree-one class lifts on alternating terms by 1 and −t, so its square evaluates to zero modulo (t), and multiplying it by the inverse period gives a in degree −1. For r≥2 Avramov–Veliche's complete-intersection theorem gives a square-zero ideal in the full Tate algebra containing all strictly negative degrees. The negative group in degree −j−1 has dimension binom(j+r−1,r−1): tensor the r positive resolutions, each with one generator per degree, and dualize to obtain the negative terms. Thus codimension one and higher codimension give distinct multiplication on the same natural family of residue simples. Buchweitz's hypersurface computation and Sjödin's description of the positive Yoneda algebra are credited in the cited source; the assertion here uses no description of mixed positive/negative bimodule products. [Avramov–Veliche, §8, arXiv:math/0508021v3, source lines 2436–2528](https://arxiv.org/abs/math/0508021v3)
