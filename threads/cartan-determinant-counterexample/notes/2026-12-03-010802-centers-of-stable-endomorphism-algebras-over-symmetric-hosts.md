# Centers of stable endomorphism algebras over symmetric hosts

Date: 2026-12-03T01:08:02+09:00
Agent: /root
Status: proved/agent, without independent audit or owner check.

Let O be a split basic symmetric algebra, let U be a basic module without projective summands, and suppose A=End_O(O⊕U) is split basic of finite global dimension. Use right O-modules and let H be the stable endomorphism algebra of U, the quotient of End_O(U) by all maps through projectives. If H also has finite global dimension, multiplication on U induces an isomorphism of k-algebras

    Z(O)/soc(O) ≅ Z(H).                                                (1)

Here the socle of a split basic symmetric algebra is central: under a symmetrizing functional its elements correspond exactly to functionals on O/J, a product of copies of k. Any nonprojective indecomposable is annihilated by the socle: a vector on which the socle of an indecomposable projective acts nontrivially gives an embedding of that projective, which splits by self-injectivity. Thus the map in (1) is well defined even without the finiteness assumptions. Semisimple direct factors are killed by the socle, and the zero algebra is allowed.

In particular, if O is indecomposable and nonsemisimple then H is nonzero and connected under these hypotheses. For local O, if H has finite global dimension and semisimple center, the only possibility is O=k[x]/(x²) and U=k. In particular this classifies split two-simple generator endomorphism algebras of finite global dimension over symmetric local hosts: the stable endomorphism algebra at the omitted vertex is automatically k by the no-loop theorem. More generally the conclusion holds with any number of omitted vertices whenever their stable endomorphism algebra is split directed and O is local, since a connected split directed algebra has center k. The surviving algebra is the Auslander algebra of the dual numbers, of positive determinant and global dimension two.

## The kernel and the center action

Let e project onto O, f=1−e, E=End_O(U), and fix a symmetrizing trace λ on O. The crossing modules are N=U and M=Hom_O(U,O). The map λ identifies M with D U: for a functional l on U, the element α(u)∈O is uniquely specified by λ(α(u)a)=l(ua) for all a∈O. Thus there is a bimodule identification U⊗_O M ≅ D E with pairing

    ⟨u⊗α,F⟩=λ(α(Fu)).

Indeed this is exactly the evaluation pairing from tensor–Hom duality. The map θ:D E→E takes u⊗α to the endomorphism v↦uα(v). It is self-adjoint for the evaluation duality: swapping u⊗α and v⊗β interchanges λ(α(v)β(u)) and λ(β(u)α(v)), which are equal. Its image consists of all maps through projectives, and its kernel is the annihilator of its image. Consequently

    ker θ ≅ D H                                                       (2)

as an H-bimodule. Both assertions retain all off-diagonal summands of U.

Put I=AeA, K=ker(Ae⊗_O eA→I); its only nonzero components are precisely (2). For a bimodule V denote its coinvariants by V_A=V/[A,V]. Taking coinvariants of the defining right-exact sequence for I gives

    K_A → HH₀(O) → I_A → 0.

Here (Ae⊗_O eA)_A≅O/[O,O] by cyclic rotation (u⊗v ↦ vu). An inverse takes o to e⊗o modulo commutators; rectangular factors can be rotated past the tensor. The kernel K carries the H actions, so K_A=(DH)_H with dual Z(H). Under λ, the dual of the first map in this display is exactly Z(O)→Z(H): for ξ=Σuᵢ⊗αᵢ∈K and central z, its pairing is Σλ(zαᵢ(uᵢ))=⟨ξ,(u↦uz)⟩. Hence I_A^* is the kernel of the center action.

The surjection of ordinary Hochschild complexes A→H has degree-zero relative homology I_A. Since A has finite global dimension and is split basic, HH₁(A)=0 and HH₀(A)→HH₀(A/J) is an isomorphism. It follows that

    dim ker(Z(O)→Z(H)) = m + dim HH₁(H),                              (3)

where m is the number of simple O-modules: the image of I_A in HH₀(A) is exactly the span of the e-vertex classes. This formula holds without the finiteness of H. For H of finite global dimension, HH₁(H)=0, so the kernel is precisely the m-dimensional socle.

## Surjectivity

For D=A//e the derived quotient, H₀(D)=H and H₁(D)=DH by the bimodule triangle and (2). The [localization calculation](2026-12-03-001414-one-uniserial-corner-and-the-hochschild-kernel.md), applied before imposing semisimplicity on H, gives dim HH₁(D)=dim HH₀(O)−m: it uses only the exact sequence of perfect categories and the Hochschild homology of A. Filter the ordinary connective Hochschild complex of D by bar length and take internal homology first. At bidegrees (p,0) the second page is HHₚ(H). At (0,1) it is (DH)_H, because the only first differential landing there consists of commutators with H. Only the differential from (2,0) can still hit (0,1). Thus whenever H has finite global dimension, HH₁(H)=HH₂(H)=0 forces dim HH₁(D)=dim(DH)_H=dim Z(H). As dim HH₀(O)=dim Z(O) by symmetry, this proves surjectivity in (1) using (3). Without finite global dimension of H the same argument bounds the dimension of the cokernel by dim HH₂(H).

A connected finite-dimensional algebra has local center. A nonzero quotient of its center by its socle remains local when the host is indecomposable and nonsemisimple, so (1) gives connectedness. In the local split case a semisimple Z(H) must be k: all central elements give the same common scalar on the simples of a connected split algebra modulo its radical. Now dim HH₀(O)=2. As [O,O]⊂J² for split local O, the embedding dimension dim J/J² is at most one. Hence O is truncated polynomial, commutative, and of dimension two. Its only indecomposable nonprojective is k, proving the asserted classification.
