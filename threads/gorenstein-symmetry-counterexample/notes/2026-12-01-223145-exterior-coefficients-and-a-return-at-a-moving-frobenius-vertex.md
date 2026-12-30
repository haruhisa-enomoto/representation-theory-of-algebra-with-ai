# Exterior coefficients and a return at a moving Frobenius vertex

Date: 2026-12-01T22:31:45+09:00
Agent: Codex, with the twisted D₄ corner and its minimality by /root/finite_side and the arbitrary-bridge and opposite-evaluation arguments by /root/finite_gluing
Status: proved/agent. Independent audit and owner check are pending.

Let B be a split basic finite-dimensional algebra of finite global dimension, and S a split basic Frobenius algebra. Use the zero-product gluing A=[[B,U],[V,S]] over k. A coefficient of the form V=⊕ᵢ S i⊗ₖ Wᵢ, for primitive idempotents i and right B-modules Wᵢ, has the following property for **every** ordinary bridge U. If A has finite left regular injective dimension, U is right S-projective and A has finite right regular injective dimension. This allows diagonal corners iSi=k at vertices that belong to a nonsemisimple block. At such a vertex a tensor power can persist even when it kills the remaining evaluation cone after a single step. An explicit example below has this property, and explains the role of perfection of the early terms.

## A cycle whose right row must be projective

We use the notation and the two regular tests in the [symmetric trace note](2026-12-01-222846-symmetric-traces-in-the-regular-resolution-of-a-zero-product-gluing.md#the-endomorphisms-detected-by-the-regular-resolution). The evaluation comparisons and the tests in that section do not require symmetry of S. Set F(Y)=Y⊗ᴸ_B U. Combine all terms of V with the same i and keep the indices with Wᵢ nonzero. Then Z=⊕ᵢ S i⊗ₖ F(Wᵢ). Draw an arrow i→j between used indices if F(Wᵢ)j≠0 and let J be those from which a directed cycle is reachable. Every summand of K⊗_S Zⁿ is a tensor over k beginning with Ki, continuing with the corresponding edge complexes, and ending in a row F(Wₕ). The same holds with C_S in place of K. If the left regular dimension is finite, neither sequence can have a nonzero term in large degree. Arbitrarily long field paths starting at j therefore force Kj=C_S j=0 for j∈J. Tensors without a superscript are derived in what follows.

Work with right B-modules and their Serre equivalence ν. Set Pⱼ=D(Uj)=j DU. Duality identifies the second vanishing with invertibility of the natural left action

    j S → RHom_B(DU,Pⱼ).

Its corner identifies the endomorphism ring of Pⱼ with jSj, a local ring, and gives zero self-extensions in other degrees. Thus Pⱼ is nonzero and indecomposable. The vanishing Kj=0 identifies F(DB)j with the direct sum over used i,h of

    D Wᵢ ⊗ₖ D(h S i) ⊗ₖ F(Wₕ)j.

The target is the dual of the indecomposable ν⁻¹Pⱼ. Each incoming h→j contributes its diagonal i=h, so exactly one h occurs. It satisfies dim hSh=1, F(Wₕ)j is a shift of k, Wₕ is indecomposable and ν Wₕ≅Pⱼ[t] for some t. In addition h S i=0 for every other used i, since its summand in the displayed comparison would be nonzero. Each vertex in J now has exactly one incoming edge, necessarily from J; each has at least one outgoing edge within J. Counting identifies J as a union of cycles.

For an edge h→j on a cycle the entire right S-complex is determined:

    F(Wₕ) ≅ RHom_B(DU,ν Wₕ) ≅ RHom_B(DU,Pⱼ)[t] ≅ j S[t].

The first identification is natural by k-duality and the Serre pairing. Since j also precedes a cycle vertex, j S i=0 at every used i≠j. This excludes exits from the cycles. No edges enter from their complement by definition of J. The complement is acyclic. Consequently every sufficiently long power Zᴺ is a sum of shifts of S h⊗ₖ j S at cycle vertices. In particular it is perfect on the right, even if nonzero. The descent using the two evaluation triangles in the [trace note](2026-12-01-222846-symmetric-traces-in-the-regular-resolution-of-a-zero-product-gluing.md#perfection-when-the-powers-terminate) works equally well from such a power. Here DS is an invertible Frobenius bimodule and is free of rank one as a right S-module. It follows that U is projective on the right. All individual terms of both regular tests are now perfect.

For the opposite test we must kill C′_S=cone(V⊗_B DV→DS) and V⊗_B C′_B with C′_B=cone(U⊗_S DU→DB) by late tensors on the left. On the outgoing cycle edge ℓ→j, the corner ℓV is Wℓ. By Serre duality RHom_B(Wℓ,Wᵢ) is zero for i≠ℓ, since F(Wᵢ)j=0, and is k in degree zero for i=ℓ. Thus the source of row ℓ of V⊗_B DV→DS identifies with D(Sℓ). The comparison to ℓDS=D(Sℓ) pairs the scalar identity with the identity of Wℓ and evaluates the functional on the Sℓ factor. Hence it is invertible. On the other cone the comparison Wℓ⊗_B U⊗_S DU→ν Wℓ is the evaluation RHom_B(DU,ν Wℓ)⊗_S DU→ν Wℓ, by the defining dual regular pairing. Since ν Wℓ≅Pⱼ[t] and jS→RHom_B(DU,Pⱼ) is the actual left action, this evaluation identifies with jS⊗_S DU→j DU up to shift. It too is invertible. Every right row jS of a sufficiently long power consequently kills both opposite defects. The opposite regular test is finite. In particular every exterior coefficient of this kind fails to produce a finite left side when U is right nonprojective.

## The rational twisted D₄ algebra

Let H be the path algebra of the three arrows from leaves 1,2,3 to a central sink c, over ℚ. Rotate the leaves by a three-cycle θ, also rotating the arrows. Put M=(DH)θ, with the usual left H-action and the right action twisted by θ. Let S=H⋉M, with M²=0. Since dim H=7, dim S=14. On products the functional λ(a,φ)=φ(1) is given by λ((a,φ)(b,ψ))=ψ(a)+φ(θ(b)). It is Frobenius with Nakayama automorphism (a,φ)↦(θ⁻¹a,φ∘θ). This permutes the leaves, so S cannot be symmetric. In the order leaves, center, the Cartan matrix is

    [ I₃+P   1 ]
    [  1ᵗ    2 ],

where P represents a three-cycle and 1 is the all-ones column. Indeed dim i M j=dim θ(j) H i. The determinant is 2(2−3/2)=1. Each moving leaf has jSj=k.

Every cyclic linear functional on S that vanishes on the primitive idempotents is zero. In H, each arrow is a commutator with an idempotent. A functional on M is evaluation at an element x of H, and cyclicity with every h∈H requires xh=θ(h)x. Taking h an idempotent restricts x to paths between a vertex and its rotate. There are no such paths at the moving leaves. Only the scalar multiple of the central idempotent can survive, and the equation at any arrow forces that scalar to vanish. Thus the normalized trace that detects arbitrary nonzero objects in the symmetric proof is unavailable here.

Among connected split basic Frobenius algebras of unimodular Cartan determinant with nontrivial Nakayama permutation, dimension 14 is minimal. An indecomposable projective of length two would force its entire Nakayama orbit to have length two and to support all its rows and columns. Connectedness would give Cartan I+P on a single cycle, with determinant zero or two. This and the simple-projective case leave all lengths at least three, as in the [small-corner argument](2026-12-01-213826-an-ungraded-unimodular-frobenius-corner-and-its-remaining-evaluation.md#small-unimodular-examples). Up to dimension 13 there are therefore at most four vertices. From C=P Cᵗ the permutation must be even. A three-cycle alone has common row sum larger than one, an integer eigenvalue dividing det C. For a three-cycle with a fixed point, connectedness and Frobenius symmetry give at least three positive cross entries in the fixed row and a diagonal at least two, giving total dimension at least 14. The remaining possibility has two transpositions. In their ordering the diagonal two-by-two blocks are constant a and b respectively and the cross blocks have rows (c,d),(d,c) in one direction and (d,c),(c,d) in the other. This follows successively from C=P Cᵗ and invariance under simultaneous permutation. Here a,b≥1 and c+d≥1. Total dimension 4(a+b+c+d)≤13 forces a=b=c+d=1. On the plus and minus eigenspaces of the simultaneous transpositions the determinant factors as (4ab−(c+d)²)(c−d)²=3.

## A returning row with zero later evaluation and an imperfect first term

On right S-modules let E=End_S(S⊕H), with f projecting to S. Its blocks are [[S,M],[H,H]] because the right annihilator condition defining Hom_S(H,S) cuts out M. Thus dim E=35. With e projecting to H, eEe=H, eE is free as a left H-module, and Ee has right H-projective dimension at most one. The multiplication Ee⊗_H eE→EeE is an isomorphism by the displayed blocks, and E/EeE=H. Inducing a projective resolution over H gives pd_E(E/EeE)≤2. Modules supported on that quotient have E-projective dimension at most three. For every right E-module Y, the map Ye⊗_H eE→Y has source of projective dimension at most one and kernel and cokernel supported on the quotient. Hence gl.dim E≤4.

From the full central vertex c of E add a new sink g and one arrow c→g, with every preceding radical annihilating the arrow. More precisely B is upper triangular with diagonal E,k and upper right column the left E-simple at c. It has dimension 37 and finite global dimension, by the triangular projective resolutions. Still fBf=S. Set U=D(fB). Its right S-side contains D(M), since the left S-module fB contains M as a summand. This nonzero module is annihilated by M, whereas no indecomposable left S-projective is annihilated by M, as M=DH with its faithful twisted right action. Hence U is nonprojective on the right. The opposite regular test has infinite dimension already at weight zero.

Fix a moving leaf j. The old right projective jE is injective: for a moving leaf ℓ with ν_S(ℓS)≅jS, duality identifies D Hom_S(ℓS,S⊕H) with Hom_S(S⊕H,jS). The new sink leaves jB=jE and Bℓ=Eℓ, so jB≅D(Bℓ) is still right injective. Thus W=ν_B⁻¹(jB)≅ℓB is an ordinary indecomposable projective. Use the bridge V=S j⊗ₖ W. Since DU=fB, Serre duality gives

    F(W)=RHom_B(fB,ν_B W)≅j B f=j S,
    Z≅S j⊗ₖ j S,                  Z²≅Z≠0.

The full bimodule comparison DU⊗_B U→DS is an isomorphism by the corner formula. Also Kj=0, as can be seen directly on the evaluation map. Indeed P=Uj=D(jB)=Hom_{Bᵒᵖ}(W,B) is the left projective dual of W. Therefore W⊗_B Y=RHom_B(P,Y) for left perfect Y, W⊗_B P=k, and T(Y)=S j⊗ₖ RHom_B(P,Y). Since End_S(S j)=k, the map RHom_B(P,Y)→RHom_S(TP,TY) induced by T is the Yoneda identification, hence invertible. The dual comparison of the trace note gives C_B⊗_B P=Kj=0. In particular K⊗_S Z=0, and all later such terms vanish despite the persistent Zⁿ.

Finally K cannot be right S-perfect. Its first triangle has source DV⊗_S Z perfect on the right since Z is right projective and DV is right projective. Perfection of K would therefore make DB⊗_B U right S-perfect. Generation by DB would imply the same for B⊗_B U=U, contrary to the nonprojective summand above. Thus both regular dimensions of this specific A are infinite.

## Canonical implications

For a counterexample of this zero-product form with U right nonprojective and a finite left side, the commuting B-action on V must go beyond sums of exterior products, even when S has moving vertices with scalar diagonal corners. The twisted D₄ test distinguishes actual termination of the late evaluation cones from finite projective dimension of their first term. It also supplies a split rational auxiliary algebra escaping the symmetric trace obstruction.
