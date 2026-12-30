# Heredity chains reduce the full Asai conjecture to three layers

Date: 2026-11-18T11:24:15+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

**Theorem.** Let A be a basic quasi-hereditary k-algebra with n simple classes and separable semisimple quotient. There is a k-algebra B on three layers of n vertices, with arrows only between adjacent layers, from which mod A is obtained by successive two-term silting reductions. In particular every bicompact counterexample on A lifts to a bicompact counterexample on B. This includes split basic quasi-hereditary algebras over any field, with arbitrary oriented cycles in the quiver of A.

Consequently Asai's conjecture over every field is equivalent to its restriction, over algebraically closed fields, to acyclic quivers of height at most two. One can use the specific three-layer algebras constructed here. They have global dimension at most two and radical cube zero. The full statement is also equivalent to Asai on symmetric algebras with radical fourth power zero over algebraically closed fields. These are reductions of the open conjecture. Over each fixed perfect field the same equivalences hold over that field.

## Choosing the maps between adjacent layers

Write Jₜ=A(e₁+⋯+eₜ)A for a heredity chain refined to primitive vertices, J₀=0, and Δᵢ for the i-th division factor of A/rad A. Choose a semisimple complement S=∏Δᵢ in A, with the primitive vertices taken in S. Such a complement exists by Wedderburn–Malcev under the separability hypothesis; lifting the same vertex labels gives the same two-sided heredity ideals. In the split basic case S=⊕keᵢ suffices directly. Over a perfect field every finite-dimensional semisimple algebra is separable. [Wedderburn's principal theorem](https://www.renyi.hu/~fialowsk/pubs-af/Wedderburn-Aug8-10.pdf)

For i≠j put m=min(i,j) and choose a (Δᵢ,Δⱼ)-subbimodule Vᵢⱼ of eᵢAeⱼ projecting isomorphically onto eᵢ(A/Jₘ₋₁)eⱼ. This splitting exists since the tensor product of these separable division algebras, with the second taken opposite, is semisimple. Set Vᵢᵢ=Δᵢeᵢ and V=⊕Vᵢⱼ. Multiplication is a vector-space isomorphism

    ⊕_{t≤min(i,j)} Vᵢₜ ⊗_{Δₜ} Vₜⱼ  →  eᵢ A eⱼ.                     (1)

Indeed, in Ā=A/Jₜ₋₁ the multiplication Āeₜ⊗_{Δₜ}eₜĀ→ĀeₜĀ is an isomorphism for a primitive heredity ideal. The ideal is projective and the source is a sum of copies of the indecomposable Āeₜ as a left module. A splitting of the surjection would make any kernel a sum of copies of Āeₜ, while applying eₜ gives zero kernel. Taking the (i,j)-block identifies the indicated t-th summand with the layer eᵢ(Jₜ/Jₜ₋₁)eⱼ. These layers exhaust the block as soon as t=min(i,j). This proves (1), including the direct Vᵢⱼ summand at the last index. Multiplication in A itself is used in (1), so the choices of sections can retain arbitrary nonhomogeneous relations.

Take the following subalgebra of the matrix algebra over A:

        ⎛ S   V   A ⎞
    B = ⎜ 0   S   V ⎟ .
        ⎝ 0   0   S ⎠

Multiplication V⊗ₛV→A is onto by (1); hence the quiver has arrows only from layer 0 to layer 1 and from layer 1 to layer 2. The radical cube vanishes. Resolving the ordinary simples successively in the reverse layer order gives global dimension at most two. Put uₗᵢ equal to the copy of eᵢ from (l,i) to (l+1,i) for l=0,1. Use right modules and write paths in traversal order.

## Inverting one map by τ-tilting reduction

For a finite-dimensional algebra R with vertex idempotents, let u:a→b denote an element of eₐReᵦ. Suppose every parallel map is in the sum

    eₐ R eᵦ = (eₐ R eₐ)u + u(eᵦ R eᵦ).                              (2)

Then the algebra obtained by adjoining a vertexwise inverse z:b→a of u is finite-dimensional. Each two successive occurrences of z in a word enclose a parallel map y; expressing y=lu+ur gives zyz=zl+rz. Thus every word is a linear combination of words with at most one z. Restriction identifies the modules over this algebra with the full exact subcategory of mod R in which Xu:Xeₐ→Xeᵦ is invertible.

Every bicompact counterexample in this subcategory lifts to one in mod R. To verify this also when the map of projectives has a kernel, use the complex K=[eᵦR→eₐR] in degrees −1,0. Condition (2) is precisely Hom(K,K[1])=0 up to chain homotopy. Write K, up to contractibles, as the minimal projective presentation of M=H⁰K plus a shifted projective Q[1]. This decomposition follows by splitting off the projective covers of M and of the kernel of its cover. For a two-term projective complex the map Hom(K,K[1])→Hom(K,M[1]) is an isomorphism, by the ordinary truncation triangle and vanishing of maps from K to module shifts in degrees at least two. Dualizing the minimal presentation now gives Hom(M,τM)=0. The locus where Xu is invertible is the τ-tilting reduction C_M={X | Hom(M,X)=Hom(X,τM)=0} with the additional condition Hom(Q,X)=0. The latter cuts out a Serre subcategory of C_M, which is a vertex quotient because C_M is a finite-dimensional module category. A vertex quotient is itself the τ-tilting reduction of the sum of the corresponding projectives. The bicompact interval correspondence therefore lifts failures through these two reductions. [Invertibility and the factorization identity](2026-11-11-111519-orthogonal-invertibility-controllers-have-bounded-witnesses.md) [Bicompact τ-tilting reduction](../CLAIMS.md#8-tau-tilting-reduction-preserves-bicompact-counterexamples)

## The order of the unit inversions

At vertex j invert u₁ⱼ and then u₀ⱼ, processing j=1,…,n. We show that (2) holds just before each inversion. Elements after preceding inversions are spanned by words in original B-maps and the inverses already adjoined. Ordinary sections Vᵢⱼ occur in both adjacent blocks. If v∈Vᵢⱼ has copies v₀ and v₁, multiplication in B gives

    v₀ u₁ⱼ = u₀ᵢ v₁.                                                 (3)

First consider a word from (1,j) to (2,j), parallel to u₁ⱼ. Without inverses it lies in Vⱼⱼ=Δⱼ and factors through u₁ⱼ. Otherwise take its last inverse, at a vertex t<j. The remaining original B-map begins at either (1,t) or (0,t). In the first case it is a copy v₁ of some v∈Vₜⱼ. Equation (3) expresses it as u₀ₜ⁻¹v₀u₁ⱼ. In the second case (1) expresses the map through vertices (1,s) with s≤t; the same argument applies to the last arrow since u₀ₛ is inverted. Thus every parallel map ends with u₁ⱼ, with a possible division coefficient absorbed into an endomorphism.

Next consider a word from (0,j) to (1,j), parallel to u₀ⱼ. Original maps are again multiples of the unit. Take the first inverse of any other word. If its vertex is t<j, the preceding original map ends at (1,t) or (2,t). In the first case (3) writes the map as u₀ⱼv₁u₁ₜ⁻¹. In the second case (1) factors it through (1,s) with s≤t, and the same calculation applies to its first arrow. The remaining possibility is that the first inverse is the newly adjoined u₁ⱼ⁻¹. Its prefix is then an element of eⱼAeⱼ, in the (0,2)-block. By (1) the prefix is a coefficient times u₀ⱼu₁ⱼ plus a sum of terms through (1,s) with s<j, each already shown to start with u₀ⱼ. This proves the other instance of (2). Applying the preceding section inductively keeps every intermediate algebra finite-dimensional and gives the asserted reductions.

## Recovering the original relations

After inverting all units, identify the three rows of a module using those units. Their S-actions agree. By (3) the two copies of V act identically on this common S-module. For any product of two elementary arrows in V, its expression (1) as a sum of products through t≤min(i,j) acts identically, by the defining (0,2)-block multiplication. A term with a unit factor is taken as a single arrow or a scalar from S.

These relations present A. Start with words in off-diagonal generators Vᵢⱼ over S. Keep a pair i→j→k as a two-arrow word when j<min(i,k). For every other pair, expansion by (1) gives direct terms and two-arrow words with middle index strictly less than j. Each replacement decreases the sum of the indices of the interior vertices of the word, with the index labels numbered from one. Removing an identity term inside a longer word also decreases this sum. Therefore the replacements terminate. Two consecutive interior vertices of a word cannot both be strictly less than their two neighbors. The remaining words have at most two arrows, and their two-arrow terms have exactly the intermediate indices in (1). Balancing coefficients over Δₜ, these terms and the direct terms span a space of dimension at most dimₖ A. Their images in A realize the direct sum (1), proving the presentation. It follows that every localized B-module gives an A-module. Conversely putting an A-module in the three rows with its induced actions and identity units yields the inverse equivalence on modules, morphisms and exact sequences. This proves the theorem.

## Equivalences for Asai

Over a perfect field k, a failure of Asai produces a bicompact counterexample on a quasi-hereditary k-algebra by the simultaneous regular-module test. Pass to a basic algebra; its semisimple quotient is separable. The construction lifts the failure to the displayed acyclic three-layer B. Conversely this class is included in the unrestricted conjecture. For the universal assertion over every field, any counterexample over an imperfect k remains a bicompact counterexample after algebraic closure, by algebraic scalar extension and reflection of functorial finiteness. The three-layer witness can therefore be taken over an algebraically closed field even in that case. No preservation of quasi-heredity under imperfect base change is used: the quasi-hereditary reduction is performed after passing to the closure. [Regular-module test](../CLAIMS.md#39-the-regular-module-over-quasi-hereditary-algebras-tests-asai-over-each-field) [Scalar-extension theorem](../CLAIMS.md#5-algebraic-scalar-extension-preserves-bicompact-pairs-and-reflects-functorial-finiteness)

The exact height comparison identifies the full acyclic height-two assertion with the simultaneous regular-module test for acyclic algebras of height at most four over the same field. If it fails, its source-and-sink construction applied to a least-dimensional height-two failure gives an algebra of global dimension at most four and radical fourth power zero. Indeed any product through both new boundary blocks is zero, while a nonzero product meeting at most one new block can include at most two old radical factors. [The height comparison and construction](2026-11-18-111910-simultaneous-vertex-deletion-and-acyclic-quiver-height.md#the-interior-quotient-and-the-shift-of-two-in-quiver-height)

For the symmetric assertion, choose a height-two failure A₀ of least dimension over the field in use. Its proper quotients are again acyclic of height at most two, so a nonzero common orthogonal of its generators must be faithful by quotient restriction. Therefore A₀ lies in F and DₖA₀ in T. The ordinary trivial extension A₀⋉DₖA₀ is symmetric, and inflation gives a bicompact pair with the same functorial-finiteness status. Its radical is rad(A₀)⊕DₖA₀. A product with two dual factors is zero. A product with one dual factor and three radical factors is also zero, since evaluating it uses a product in rad(A₀)³=0. Thus the fourth power of the radical is zero. This proves the remaining equivalence. [Faithful common orthogonals](../CLAIMS.md#29-in-a-least-counterexample-all-projectives-are-torsion-free-and-all-injectives-are-torsion) [Square-zero inflation and symmetric trivial extensions](2026-11-18-100200-the-regular-module-test-and-symmetric-trivial-extensions.md#lifting-both-halves-through-a-square-zero-ideal)

In particular the unrestricted question can be settled by proving Asai for all bicompact pairs on three-layer algebras of global dimension two. The dimension-two theorem for the pair generated by the regular module and its dual supplies a different, narrower assertion on the same global-dimension range. [The established dimension-two theorem](2026-11-18-105909-deforming-cycles-of-heart-simples-and-the-dimension-two-test.md#the-pair-generated-by-db-and-b-in-global-dimension-at-most-two)
