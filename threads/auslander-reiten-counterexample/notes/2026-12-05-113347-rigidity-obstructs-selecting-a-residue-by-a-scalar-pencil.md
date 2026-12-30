# Rigidity obstructs selecting a residue by a scalar pencil

Date: 2026-12-05T11:33:47+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent.

The finite-source correction for a split induction counit must fix a nonzero presilting mark and kill the other summands. Two tempting ways of making this selection with an auxiliary perfect complex face a rigidity obstruction. It applies also when the mark has zero class in the ambient Grothendieck group.

## A family over a curve

Let B be a proper dg algebra over k, and let K be perfect over B⊗R for the coordinate algebra R of an integral smooth affine curve. If some rational fiber at x is a nonzero perfect object Z with Hom(Z,Z[1])=0, then the generic fiber is nonzero. In particular no fiber can vanish. The assertion holds geometrically after extending k whenever the stated rigid point and another point are so defined.

Indeed localize at x. The relative mapping complex C=RHom_{B⊗R}(Z⊗R,K) is R-perfect and commutes with derived base change, by perfection of Z,K and properness of B. After localization R is a discrete valuation ring. The condition H¹(C⊗k(x))=0 gives H¹(C)=0 there by the base-change exact sequence and Nakayama's lemma. Consequently every degree-zero morphism on the special fiber lifts over that local ring. Lift the identity of Z, after identifying the fiber of K there. Its cone is R-perfect after forgetting B, and has zero special fiber. Derived Nakayama makes this cone zero over the local ring. K thus becomes the constant family Z at the generic point. If K vanished at another point, its perfect underlying R-complex would vanish on a neighborhood of that point and at the generic point, a contradiction. For a geometrically integral curve the same argument over an algebraic closure applies to arbitrary closed points.

In particular a single finite kernel with a polynomial scalar parameter cannot act on a fixed proper perfect auxiliary input by zero at one value and by a nonzero rigid object at another, when its evaluation is a perfect family in the output category. This rules out selecting an arithmetic residue by a flat one-parameter pencil with such auxiliary fibers. It applies to families with any finite number of terms. Genuinely discrete character data and families whose evaluations fail the perfection hypotheses require separate treatment.

## A single endomorphism

In an idempotent-complete Hom-finite algebraic triangulated category a nonzero presilting object Z cannot be the cone of an endomorphism of any object V. Indeed the finite-dimensional algebra End(V) gives the Fitting splitting of that endomorphism into an invertible part and a nilpotent endomorphism h on V₀. Thus Z≅cone(h). The octahedral axiom shows cone(h^j)∈thick(Z) for each j, so h^j=0 for large j gives V₀∈thick(Z). In the Grothendieck group of thick(Z) this would give [Z]=[V₀]−[V₀]=0. On the other hand per(RHom(Z,Z)) models thick(Z); the endomorphism dg algebra is quasi-isomorphic to its nonpositive truncation by presilting. Derived extension to the semisimple quotient of its degree-zero cohomology takes its regular module to the nonzero semisimple regular module. Its Grothendieck class is nonzero, proving the claim. In particular the doubled good output in a two-term cone cannot be absorbed by choosing a finite presilting auxiliary object, even if it belongs to an admissible subcategory with vanishing ambient Grothendieck group.

## An actual discrete idempotent on a finite kernel

For comparison, if a finite perfect correction functor P on a smooth proper window admits a genuine degree-zero endomorphism h of its bimodule, one may select a spectral summand directly. The finite-dimensional endomorphism algebra of the kernel gives the polynomial Fitting idempotent for h−1, and its image is a perfect subkernel P₁. It commutes with evaluation, and the mate idempotent has image P₁ᴿ on the right adjoint. Thus if P has a coaugmentation η, and its component in P₁ induces isomorphisms on the marks both for that map and for its mate, while the eigenvalue-one part vanishes on the unwanted summands, P₁ is precisely a finite-source correction in the sense of [the split counit criterion](2026-12-05-093639-correcting-a-split-counit-on-the-finite-source.md). An idempotent observed on the vector spaces of individual marks does not supply an endomorphism of the finite kernel. The existence of such a kernel in the arithmetic construction is open.
