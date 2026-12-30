# The marked projective quotient and its stabilizer compute the lower boundary

Date: 2026-11-18T16:19:54+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Use the [one-matrix subspace formulation](2026-11-18-161030-ordinary-disjoint-subspaces-with-one-full-matrix-action-test-asai-over-every-field.md#an-invariant-subspace-disjoint-from-one-fixed-tensor-power). The finite algebra L acts on F on the left, T⊂F is an ordinary subspace, and the L-submodule S⊆F⊗A satisfies S∩(T⊗A)=0, with A≠0. Put W=F* as a right L-module and Q=Tᵒ⊆W. The complete test is finite detection of a nonzero multiplicity V with an invariant Y⊆F⊗V avoiding T⊗V and having zero scalar map space to (A,S).

**Theorem.** The test is equivalent, preserving arbitrary and finite witness existence, to the two Hom tests on a one-point coextension where the incoming module is a quotient of one upstream projective generator by dim Q copies of the new simple projective sink. In particular its projective dimension is at most one. Its endomorphism algebra is opposite to H={l∈L: lT⊆T}. If H is semisimple then finite detection holds over every field, in every dimension and codimension of T. More generally the following increasing sequence of left ideals of L computes a generator with semisimple endomorphism algebra and gives an exact projective-dimension test on all lower canonical labels. Only ordinary finite algebra operations on L and W enter this test.

## The ordinary modules and the faithful quotient

Let B have upstream algebra L, scalar sink k and mixed right L-module W. A left B-module is a triple (X,V,d:W⊗_L X→V). Write P=(L,W,id) for the upstream projective generator and P_o=(0,k) for the simple projective at the sink. Take

    M=P/(0,Q),              N=(S,A,evaluation),

where evaluation W⊗_L S→A contracts the F factor. The inclusion of (0,Q) into P is an injection of projectives. A map M→(X,V,d) is specified exactly by an x∈X with d(q⊗x)=0 for all q∈Q. Vanishing makes X→F⊗V injective, with image Y disjoint from T⊗V. Conversely every such invariant Y gives that triple by evaluation. Since S embeds in F⊗A, maps from the triple to N are exactly the scalar maps on V taking Y into S and the cross-Hom is zero. A nonzero common orthogonal must have V≠0. Thus these are the [ordinary finite and arbitrary Hom tests](../CLAIMS.md#27-a-torsion-pair-is-functorially-finite-iff-no-module-of-any-dimension-is-orthogonal-to-both-classes). The endomorphism of M on L must be right multiplication by some l. The downstream operation is forced and exists precisely when Q l⊆Q, equivalently lT⊆T.

In any failure one may quotient B by the annihilator of an arbitrary witness to make it faithful. The quotient has an upstream quotient L′, a scalar sink and a mixed quotient W′, since the two vertex idempotents split the ideal into its four blocks. Both vertices survive in a witness. The new incoming module is still P′/(0,Q′) with Q′ the image of Q in W′, and the outgoing module is the largest submodule of N killed by that ideal. Its coinduced inclusion into (W′)* tensored with its sink space and the marked injectivity remain valid. The ordinary quotient Hom adjunctions preserve the failure. The faithful module embeds the regular algebra in a finite power of itself in the following sense: evaluate each element of B′ on finitely many witness vectors that jointly separate the finite-dimensional algebra. This embeds B′ in a finite sum of copies of the witness. Consequently Hom(M′,P′)=0. But this space is precisely {l∈L′: Q′ l=0}, by right multiplication on the source generator. Therefore in the faithful test the stabilizer acts faithfully on Q′, its dimension is at most (dim Q′)², and the map L′→Hom_k(Q′,W′) given by right action is injective. In particular dim L′≤dim Q′ dim W′. The new marking has dimension at most the original one.

## Extracting a semibrick without changing the torsion class

For any finite module D put J=rad End(D). Quotient by the sum JD of the images of its radical endomorphisms. This preserves its generated torsion class. Indeed JᶦD/Jⁱ⁺¹D is a quotient of a finite sum of D/JD, by a spanning family of products of i radical endomorphisms. Nilpotence gives a finite filtration recovering D. Iterating ends with a module whose endomorphism algebra is semisimple, since a nonzero endomorphism has nonzero image.

Such a module is a sum of copies of a semibrick, and its distinct indecomposables are exactly the lower canonical labels of its generated torsion class in a bicompact pair. For completeness, write E_i for the distinct summands and take X in the torsion class, filtered by quotients of sums of the E_i. Every nonzero map X→E_i is onto with kernel in the torsion class. On a single filtration factor, its composite with the epimorphism from a sum of the E_j is a split epimorphism, by Hom orthogonality and the division ring End(E_i). Its kernel on the factor is a quotient of a sum of the E_j. For several factors, if the restriction to the preceding term is onto the kernel is an extension by the last factor. If the restriction is zero use the kernel on the last factor instead. This proves the assertion by induction. Hence E_i belongs to the left wide boundary, has no proper nonzero torsion submodule and is one of its simples. Conversely every simple of that boundary receives a nonzero map from some E_i by torsion generation, hence is one of them. This also proves the assertion for nonsplit endomorphism division rings. The [lower-label projective-dimension theorem](2026-11-18-112819-low-dimensional-labels-and-the-quadratic-relation-matrices.md#universal-extensions-on-one-boundary) now gives finite detection when H is semisimple.

## The left ideals and the homological criterion

For M above start with I₀=0. For each current left ideal I put P_I=Q+W I in W. Form the algebra

    H_I={l∈L : I l⊆I, P_I l⊆P_I} / I.

It is the opposite endomorphism algebra of the cyclic triple M_I=(L/I, W/P_I, multiplication). The denominator I is an ideal of the displayed normalizer because W I⊆P_I. Write J_I⊂L for the inverse image of rad H_I in the normalizer. Replace I by L J_I until H_I is semisimple. This strictly increases dim I at each nonterminal step, because a nonzero radical class has a representative outside I. The actual quotient by the radical images on the two vertices has upstream component L/(L J_I) and sink component W/(P_I+W J_I). The latter equals W/(Q+W L J_I), proving the formula throughout the iteration.

For the terminal ideal I, the original incoming module and M_I generate the same torsion class by the preceding argument. All its canonical lower labels have projective dimension at most one exactly when

    I is projective as a left L-module,     W⊗_L I → W is injective.

In fact the kernel of P→M_I is (I,Q+WI,multiplication). A module of this triangular algebra is projective precisely when its upstream module is projective and its attachment is injective: the induced projective (I,W⊗_L I) and copies of the sink projective then split off and, conversely, these properties pass to direct summands of free modules. The multiplication condition is also Tor₁^L(W,L/I)=0. Since P is projective, the two conditions characterize projective dimension at most one of M_I. They imply finite detection by the same lower-label theorem, whether or not the initial stabilizer is semisimple. In particular a terminal ideal generated as a left ideal by an idempotent suffices. If L is hereditary only the multiplication condition remains.

## Canonical implications

Full Asai is already tested by one incoming projective quotient with a homogeneous semisimple projective kernel. Its stabilizer radical distinguishes the cases where the lower canonical labels retain projective dimension one. In a faithful failure the stabilizer embeds in the matrix algebra on the mark Q, and the terminal left ideal fails at least one of the two explicit homological conditions.
