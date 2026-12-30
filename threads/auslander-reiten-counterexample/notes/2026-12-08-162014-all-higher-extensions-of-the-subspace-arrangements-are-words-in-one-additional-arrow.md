# All higher extensions are words obtained by adjoining the projective cover to a hereditary quiver

Date: 2026-12-08T16:20:14+09:00
Agent: OpenAI Codex, free-module mutation assignment.
Status: proved/agent over every field, without independent or owner review.

Use the star quiver Q with n arrows i→0, the branch modules L_i and the algebra C from the [subspace theorem](2026-12-08-162014-a-star-quiver-classifies-the-counterexamples-obtained-by-gluing-socle-subspaces.md). Write P for the central simple projective and I for the central indecomposable injective. The latter has a copy of k at every vertex, with identity arrows. Extend the construction on subspace diagrams to an exact functor F on all finite-dimensional representations A=(a_i:U_i→W) of Q by setting

    F(A) = (S⊗W ⊕ ⊕ L_i⊗U_i) / ⟨h_i⊗u − s⊗a_i(u)⟩.

Here s is the distinguished basis element of S. A vector-space complement of k h_i in L_i identifies F(A) functorially as a vector space with W ⊕ ⊕(L_i/kh_i)⊗U_i, which proves exactness. We have F(P)=S, F(I)=K=rad(pC), and F sends each leaf projective to L_i. For spanning subspace diagrams it is the module M_A of the subspace theorem. In addition to the arrows and extensions furnished by exactness there is a single distinguished extension

    ε : F(P) → F(I)[1],       0→K→pC→S→0.

For any two spanning subspace diagrams A,B and any h≥1, the following words give linear isomorphisms under actual Yoneda composition, written in the order in which one traverses them:

    Ext¹_Q(A,P) · ε · (Ext¹_Q(I,P) · ε)^(h−1) · Hom_Q(I,B)  ≅ Ext_C^(2h)(M_A,M_B),
    Ext¹_Q(A,P) · ε · (Ext¹_Q(I,P) · ε)^(h−1) · Ext¹_Q(I,B) ≅ Ext_C^(2h+1)(M_A,M_B).

Successive factors here mean tensor product over k. Every quiver class in a word is sent through F. Thus the extra class supplies actual products spanning each group freely, including the directions into which no extensions can be spliced. Quiver degree-one classes already give all of Ext¹_C(M_A,M_B), and quiver ordinary morphisms give the entire stable degree zero by the [symmetric certificate](2026-12-08-162014-symmetric-induction-doubles-the-positive-extensions-of-the-subspace-arrangements.md). The word statements concern this full subspace family and make no assertion about all modules over C or a dg equivalence.

Indeed the usual star-quiver complex gives Ext¹_Q(A,P)=D_A*, Hom_Q(I,B)=J_B, Ext¹_Q(I,B)=C_B, and Ext¹_Q(I,P)=V. The projective presentation of a spanning diagram starts with P⊗D_A→⊕P_i⊗U_i. Applying F gives the exact source sequence used in the subspace theorem. Its coordinate pushouts F(Ext¹_Q(A,P)) form all Ext¹_C(M_A,S) since RHom_C(L_i,S)=0. The corresponding connecting homomorphisms into Ext_C^q(M_A,M_B), q≥2, give the source factor in the theorem. The cokernel calculation of Ext¹ for two quiver arrangements coincides naturally with the calculation over C, since on the summands P_i it is precisely socle restriction; hence F realizes the computed degree-one isomorphism, including I in the source. For I,P this is also the sequence W⊗S→⊕L_i→K, whose coordinate maps give a basis of Ext¹_C(K,S).

Composing with ε identifies that last group with the free scalar letters Ext²_C(S,S). More generally composing Hom_Q(I,B) with ε gives Ext¹_C(S,M_B): the projective cover identifies the latter with Hom_C(K,M_B) modulo extensions across pC, and all projective factorizations extend across pC because Ext¹_C(S,C)=0. This is precisely the stable Hom calculation. Composition of Ext¹_Q(I,B) with ε gives Ext²_C(S,M_B) by the ordinary dimension-shift isomorphism. In the subspace theorem the resulting degree-one and degree-two coefficient spaces J_B and C_B freely generate the odd and positive even tails, respectively, by scalar letters: the kernel and cokernel of the coefficient map δ_B are tensored by the final word, and those tensors are precisely the right action by Yoneda composition. Together these identifications prove the word statement.

The source D_A* vanishes exactly on direct sums of leaf projectives. The terminal factors vanish together exactly on direct sums of the complementary facet configurations. On the face collection every higher word ends with Ext¹_Q(I,B); any product of two positive classes is zero, since all positive even groups vanish. An intermediate face accordingly gives an indecomposable whose ordinary Yoneda algebra has infinitely many independent positive generators and square-zero positive ideal, of explicitly exponential dimensions from r=n−1 free scalar letters. The same square-zero-positive assertion survives symmetric induction, by its degreewise doubling formula. These are consequences of the positive grading and do not assert formality of an entire many-object category.
