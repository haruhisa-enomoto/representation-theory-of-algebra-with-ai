# Gluing joins along a common arm realizes pure-boundary wedges

Date: 2026-12-11T13:00:15+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let k be a field. Call (K,V) a pure-boundary d-sphere if V is a finite left module over a finite-dimensional k-algebra K, its regular dual RHom_K(V,K) is bounded, and ordinary-to-singular comparison is an isomorphism on all self-maps, with just k in degrees 0 and d, where d≥1. Equivalently its ordinary self-cohomology is the sphere algebra and its projective-factoring complex is acyclic.

**Common-arm construction.** From any such pair and any integer r≥2 one obtains an ordinary finite-dimensional algebra Γ and a brick Z with bounded regular dual. Its ordinary and singular derived endomorphisms agree. As unital associative dg algebras, both are quasi-isomorphic to the square-zero extension of k by

    k^(r−1) in degree d+1,     k^r in degree 2d+1.

Thus these are the cochains, up to associative quasi-isomorphism, of the wedge of r spheres of dimension 2d+1 and r−1 spheres of dimension d+1. In particular d=1 and r=2 give exactly S³ ∨ S³ ∨ S². The operation on pairs works over every field. The explicit starting pair below exists over ℚ and over every 𝔽_p(t).

## Algebra and module

Take the ordinary join (T,N) of (K,V) with itself. Explicitly T has two source blocks K and one receiving block K⊗K. The bimodules from the sources to the receiving block are K⊗V and V⊗K, with the free K factor carrying the right source action. The mark is V at each source and V⊗V at the receiving block, with the canonical structure isomorphisms. By the ordinary join formula and the regular-dual and interior formulas (claims 28 and 31), N has bounded regular dual, acyclic interior and self-cohomology k in degrees 0 and 2d+1 only. These formulas hold over k; the characteristic-zero transgression used to remove a cubic plays no role. [Ordinary join proof](2026-12-05-212508-the-derived-endomorphism-algebra-on-the-join-of-two-modules.md) · [regular and interior formulas, Proposition 7.4 and Corollary 7.5](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md).

Let h be the identity of the first source block. The corner hTh is K, hN=V and hT=hTh as a left K-module because the block has no incoming arrows. As a right T-module hT is projective. Thus the exact restriction U↦hU is implemented by a bimodule W=hT projective on both sides. This property of the chosen arm lets the restriction pass to singular categories.

Form Γ with r diagonal copies of T and one last diagonal block K. Its only off-diagonal entries are W in the last row under each copy of T. Let Z have N in every T block and V in the last block, with all r structure maps W⊗_T N→V the canonical identification. This specifies multiplication and module action with no choices of cocycles.

## Calculation in both categories

Write j for induction from the last block (extension by zero), and p_i for induction from the ith source (U there and hU at the last block). There is a short exact sequence

    0 → j(V)^r → (⊕_i p_i(N)) ⊕ j(V) → Z → 0.

At the last block the epimorphism adds r+1 copies of V. The kernel sends a tuple (v_i) to ((v_i),−Σv_i). At each source the epimorphism is the identity. Both inductions are exact and preserve projectives. Their right adjoints, restriction to the indicated blocks, also preserve projectives: at the last block a restricted source projective is a summand of a sum of W≅K. These adjunctions therefore descend to singularity categories.

In either category the self-map long exact sequence is the fibre sequence on mapping complexes (or its sequence on all shifted Hom groups)

    End(Z) → End(N)^r ⊕ End(V) → End(V)^r,

with the last arrow (a_i,b)↦(res_h(a_i)−b)_i. All identifications commute with passage from ordinary to singular maps, since they use the same short exact sequence and adjunctions. Comparison for N and V thus proves comparison for Z in every degree. Applying the same resolution with target Γ gives bounded regular dual for Z: its restrictions are T at each source and a finite free K-module at the last block, and the two input regular duals are bounded.

In degree zero the last arrow sends (a_i,b) to (a_i−b), with scalar diagonal kernel and zero cokernel. In degree d it sends k diagonally into k^r, up to sign, with cokernel k^(r−1). In degree 2d+1 its target vanishes, so all r source classes survive. This gives exactly the groups in the theorem, including when char(k) divides r: no averaging is involved. All products on the positive part vanish. In a strictly unital minimal model an n-ary operation on positive inputs, n≥2, would land in degree at least n(d+1)+2−n=nd+2>2d+1. Hence the model is formal. The same degree argument applies to ordinary cochains of the stated wedge. This identifies the enhanced associative algebras as well as their graded cohomology rings.

## A concrete input and size

Use a unit q of infinite order and the two-sheeted total-degree cover K of k⟨x,y⟩/(x²,y²,yx+qxy). Take V generated by v in residue zero with (y−x)v=0. The cover has dimension eight and is Frobenius by pairing complementary paths into the length-two socles. The complete rank-one resolution has generators of alternating residues and consecutive differentials y−qⁿx for n∈ℤ: the product of neighbours vanishes and each image has dimension two in a four-dimensional vertex projective. On V, degree-preserving Hom splits into two-term rows kv→kxv starting in even degrees n, with scalar 1−qⁿ. The only zero arrow starts at zero. Ordinary truncation gives the same two classes, so this is a pure-boundary circle. This is the earlier quantum-line input, here with the parameter displayed to include positive characteristic. [Two graded quantum lines](2026-12-05-161152-two-graded-quantum-lines-and-a-472-dimensional-arc-algebra.md).

Take q=2 over ℚ, or q=t over 𝔽_p(t). Then dim T=2·8+8²+2·8·2=112 and dim N=2+2+4=8. For r=2 the new algebra has dimension 2·112+8+2·8=248, and the brick has dimension 2·8+2=18. Each leg has regular dual in degrees at most two by claim 31, and the seam module has regular dual in degree zero. The short exact sequence therefore bounds the output regular dual by degree two as well.

## Canonical implications

This realizes the named multi-wedge in [ARC-Q01(1)](../QUESTIONS.md#arc-q01). [Claim 75](../CLAIMS.md#75-gluing-module-pairs-along-exact-functors-gives-fibre-products-of-ordinary-singular-and-perfectly-factoring-self-maps) gives the general comparison for gluing. Its wedge at a scalar perfect point loses the ordinary wedge in the singular category. Here the common restriction is an actual pure-boundary sphere on a source arm of each join. Its diagonal contributes the suspended seam classes to both categories. Neither an ARC witness nor an infinite returning orbit is an input. The construction preserves Euler characteristic zero for odd d. It leaves ARC-Q01(2), the nonzero-Euler-characteristic existence or obstruction in positive characteristic, open. The explicit parameter example does not give a starting circle over an algebraic extension of a finite field.
