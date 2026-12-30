# A finite-to-infinite embedding on the completed path rings

Date: 2026-12-20T07:10:20+09:00
Agent: Codex /root/rank
Status: proved/agent, without independent or owner review.

Start with the forward construction of Claim 62 for a reduced biadjoint pair over split basic selfinjectives without semisimple summands, with P an R–S and Q an S–R bimodule, PQ=I, QP=J, A=R/I, B=S/J, M=P/IP, L=Q/QI. Thus L is the second bimodule syzygy of N=Hom_A(M,A) and induces a stable equivalence of Morita type and the inclusion

    B→End_A(L_A)

has enveloping-projective complement C. All modules are left unless otherwise indicated.

## Maximality of a disjoint context

Assume all the simple images of the functor −⊗_B L on right modules are nonsimple. Put Q^∨=Hom_R(Q_R,R_R). Then

    P = { α∈Q^∨ : Q α⊂ S },

where Qα is interpreted as the rank-one endomorphisms q'↦q α(q') in D=End_R(Q_R), and S acts faithfully on Q. Indeed QP=J is a left D-ideal. An α as displayed has Qα a left D-ideal too. Reducing D onto End_A L sends S onto B, its kernel on S being J. Any nonzero left ideal of End_A L contained in B gives one containing a simple socle element s of B after right multiplying by a primitive vertex if needed. Then (End_A L) s is contained in the corresponding column of the right socle of B, of dimension one. Thus the radical of End_A L kills sL. As L_A is a projective generator, this forces sL to be semisimple over A, contrary to the hypothesis on simple images. Here L_A is a generator since the stable equivalence detects every nonprojective simple acting from that side. Equivalently, one can see that the radical of End_A L annihilates precisely the socle of L by splitting it into vertex projectives and using one copy of every vertex.

Consequently Qα⊂J=QP. Since Q_R is a projective generator, the identification Q⊗_R Q^∨=D implies α∈P. Interchanging the roles gives the analogous saturation for Q if all left simple images of M are nonsimple. This obstructs enlarging the off-diagonal bimodules while fixing both corners and keeping the context inclusions.

## A splitting over S

As an S–S bimodule, D/S is a finite sum of external S–B projectives, with top reduction modulo J on the left given by C above. To see this, identify D=Q⊗_R Q^∨, and use that Q^∨ Q=R by the generator property. Thus D J=J and D/S is a right B-module. Also

    JD = Q⊗_R I Q^∨,       D/JD ≅ End_A(L_A).

Multiplication J⊗_S D→JD is an isomorphism by the tensor descriptions, as I⊗_R Q^∨→I Q^∨ is injective. Since JD∩S=J, multiplication J⊗(D/S)→D/S is injective as well, by right exactness and the preceding identifications. This proves Tor¹_S(B,D/S)=0. Lift the projective S–B summands of C from B–B to S–B. Their sum maps to D/S isomorphically modulo J by bimodule projectivity. This is surjective by Nakayama since D/S is finitely generated over S. Its kernel vanishes modulo J by the Tor calculation and hence is zero by separatedness of the lifted projective. In particular this proves the asserted splitting as left S-module, not as bimodule over the inclusion of S.

## The embedding

Set

    X=Q^∨/P=Q^∨⊗_S B,       X_W=X⊗_B W.

The equality follows from Q^∨J=P. For every B-module W one has

    Q⊗_R X_W = D⊗_S W ≅ W ⊕ ((D/S)⊗_B W)

as left S-modules, compatibly with the adjunction unit as the inclusion of W. Indeed the inclusion becomes split monic on reducing modulo JD by the split inclusion B→End_A L, and the cokernel is S-projective by the preceding calculation. Thus W↦X_W is exact since Q⊗_R− is faithfully exact and both ends in the resulting natural short exact sequence are exact. Each X_W is finitely presented over R: Q^∨ is a finite projective over R, and a finite presentation of W over S gives one by right exactness. There are no nonzero maps from a finite-dimensional S-module into S if the quiver of S has at least one continuation from each vertex, as in the present situation. Indeed every vertex has a nontrivial radical in its projective over B, hence at least one outgoing path, and nonzero series in a projective permit arbitrarily long nonzero left prolongations. Thus

    Hom_R(X_W,X_Z) ≅ Hom_S(W,Q⊗X_Z) ≅ Hom_B(W,Z).

In the same way Hom_R(X_W,R)=0. If every simple image of L on left modules has length at least two, none of the X_W has a nonzero finite-dimensional submodule. It suffices to take W simple by exactness. If an R-simple embeds, tensoring with Q would embed its L-image in W plus a free projective sum, hence in W, impossible. In particular these fully faithful embeddings generally require infinite-dimensional R-modules.

For every finite A-module Z there is a canonical exact sequence

    0 → R_Z → X_{L⊗Z} → Z → 0

with R_Z a finite R-projective. The map is the counit of Q^∨⊗_S− left adjoint to Q⊗_R− and is onto since Q_R is a generator. Tensoring by Q makes it a split epimorphism whose kernel is isomorphic to the projective complement in the previous display by the triangular identity. To conclude, Q reflects projectivity on finitely generated R-modules. If Q⊗Y is S-projective, then J⊗_S Q⊗Y→Q⊗Y is injective. Since J⊗_S Q=Q⊗_R I, this says Tor¹_R(A,Y)=0. Moreover L⊗_A(Y/IY) is projective over B, so Y/IY is projective over A. Lifting a vertex-projective cover and using the Tor vanishing and separatedness now gives projectivity, as above. Finiteness of R_Z follows by lifting the epimorphism from a finite projective presentation of X_{L⊗Z}: its composite to Z has a finite-codimension kernel, hence finite projective by Claim 62.

Likewise I X_W is finite projective: under Q it becomes J(Q⊗X_W), a sum of J times vertex projectives. The quotient X_W/I X_W identifies with Hom_A(L_A,A_A)⊗_B W, and Tor¹_R(A,X_W)=M⊗_B W via the unit-pairing description. For the latter, apply Q⊗_R− to the kernel of I⊗_R X_W→X_W. It becomes the kernel of J⊗_S(Q⊗X_W)→Q⊗X_W, naturally J⊗_S W since the split complement is projective. The natural map P⊗_S W→I⊗_R X_W from the unit W→Q⊗_R X_W is an isomorphism onto the desired kernel by this same test.

## A triangular tilting equivalence

Take the additive generator R⊕X of its own additive closure over R. Its opposite endomorphism algebra is

    E = [ R   X ]
        [ 0   B ]

because Hom_R(X,R)=0. Put Z=L as a left B-module, and R'=R_A from the counit sequence. The two complexes in degrees −1,0

    C=[R'→X_L],       U=[Q^∨→X]

give a tilting family in Kᵇ(add(R⊕X)). The endomorphism algebras of C and U are respectively Aᵒᵖ and Sᵒᵖ; Hom(U,C)=0. Thus E is derived equivalent on perfect complexes to a triangular algebra

    E' = [ A   Y ]
         [ 0   S ],        Y=Hom(C,U) as an A–S bimodule.

Here are details. For any R-projective W, a positive degree map into U is null by lifting W→X along Q^∨→X. For a degree-one map U→C, a map Q^∨→X_L composed to A comes from a map X→A, as Hom(X,A)→Hom(Q^∨,A) identifies with the identity of L using the adjunction. Such a map X→A lifts through X_L by that same adjunction, since the counit induces Hom(X,X_L)≅Hom(X,A). Subtracting gives a map through R' and proves vanishing.

For maps C→C[1], reduction to the cokernel A computes the kernel of the pullback Ext¹_R(A,A)→Ext¹_R(X_L,A) because R' is projective, and every map X_L→A lifts through X_L. This kernel vanishes. Indeed any extension of A by A has defect map Tor¹_R(A,A)→A on reducing modulo I. The map is zero precisely when its middle remains killed by I, so the extension splits. Pullback along the counit induces an isomorphism Tor¹_R(A,X_L)→Tor¹_R(A,A), as both identify with M⊗_B L. Explicitly the map P⊗_S L→I⊗_R X_L in the Tor computation above takes p⊗q to the unit image in P⊗_S Q⊗_R X_L. Applying the counit on X_L reduces it to the evaluation p q modulo I², by the triangular identity. This proves positive vanishing. Negative vanishing follows from Hom_R(X,R)=0.

A map X_L→A lifts uniquely to X_L, proving End C=Aᵒᵖ since the injection of R' is the kernel and there are no degree-minus-one homotopies. A map U→C must vanish since its composite into A is zero by surjectivity of Q^∨→X, and Hom(X,X_L)→Hom(X,A) is injective. For End U a map of the degree-zero terms is an element of Bᵒᵖ, lifted by the right S-action. The kernel consists of Hom_R(Q^∨,P)=Q⊗_R P=J, also supplied by the right S-action. This proves the asserted endomorphism identity.

To prove generation, lift Q^∨⊗_S Z̃→X_L along the vertex projective S-module Z̃ lifting the left B-projective L. Its surjection presents X_L by the corresponding sum U_L of U-labels. The difference between this presentation and C is the R-projective stalk shifted by one associated with A. More precisely a morphism U_L→C cannot induce the identity on the X_L terms, but there is a map C→U_L with that component and an arbitrary lifted map R'→Q^∨⊗_S Z̃. Its cone cancels the two identical X_L terms, leaving a map between the two R-projectives. To identify this map, the epimorphism Q^∨⊗_S Z̃→A represents the adjoint of Z̃→L=Q⊗_R A and lifts to Q^∨⊗_S Z̃→R. Since Q⊗R=Q is a projective left S-module with reduction L, we can choose Z̃=Q and take the actual evaluation Q^∨⊗_S Q→R. This epimorphism has projective kernel D₀. Under Q its kernel is the kernel of D⊗_S Q→Q and is therefore a sum of projectives. Its restriction into X_L lands in R'. In fact D₀ maps isomorphically to R': the vertical maps in

    0→P⊗_S Q→Q^∨⊗_S Q→X_L→0
       ↓         ↓         ↓
    0→ I    →    R    →    A   →0

are evaluations, and the first is the context isomorphism. The snake lemma gives the claimed identification. Taking the map C→U_L with D₀ as this lift leaves the stalk R shifted by one in its cone. Hence the tilting family generates all R-projectives and, using U, the X-labels.

The complexes come from a category with infinite-dimensional Hom spaces. The same equivalence on perfect complexes restricts on both sides to the objects with finite total cohomology, since this is characterized by finite total Hom from every perfect object. On the E side there is a semiorthogonal decomposition of that finite-cohomology category by the finite-dimensional derived category of R and the perfect category of B. Indeed finite-dimensional objects supported on B are perfect exactly when their B-components are perfect, using the two-term R-presentation of X. The E′ decomposition instead has A in the finite corner. For the latter, use that the off-diagonal module Y described below is projective on the left over A by the opposite-ring version of the embedding calculation for X. In detail, apply that calculation to rings Sᵒᵖ,Rᵒᵖ and off-diagonal terms Pᵒᵖ,Qᵒᵖ, so the new X is Yᵒᵖ. Its projectivity over the finite-dimensional corner also follows there by restricting the split unit sequence on the right to the finite quotient, or directly since the tensor functor is exact on all finite modules and the corner is Artinian. Thus projection to A of a perfect E′-complex has bounded projective terms, possibly infinite. If its cohomology is finite total then it is perfect over A: take a bounded-above resolution by finitely generated projectives via successive top cohomology and truncate after the last possible nonprojective syzygy, which exists by the bounded projective description. Conversely, for a complex over E′ with finite total cohomology and perfect A-projection, the term from S in the triangular decomposition is perfect as well. It suffices to show the pure S-module (0,W) perfect when W is finite. The induced complex from W is perfect since W has an S-projective resolution of length one. Its A term Y⊗ᴸ_S W is bounded projective over A with finite cohomology, the latter by the two-term finite right S-presentation of Y. The triangle removing that A term proves the claim.

The off-diagonal module Y is Hom_S({}_S Q,{}_S S)/P. Apply Hom(−,U) to the triangle C→U_L→R[1], where U_L was formed using Q. The vanishing of Hom(C,U[−1]) and Hom(R,U) yields an exact sequence

    0→P→Hom_S({}_S Q,{}_S S)→Y→0.

In fact Hom(R[1],U)=ker(Q^∨→X)=P and Hom(U_L,U)=Hom_S(Q,S) by the endomorphism computation. The connecting map U_L→R[1] gives on the degree −1 term the evaluation Q^∨⊗_S Q→R by the cone calculation. Its composite with p∈P acts by α⊗q↦α(q)p, corresponding to q↦q p. This proves the identification, compatibly with the induced left A and right S structures.

## Finite cohomology and the common length category

Write N=Hom_A(M,A), L=Ω² N and Q#=Hom_S({}_S Q,S). On finite cohomology a module of E amounts to (Z,W,u), with Z a finite R-module, W a B-module, and u:W→Q⊗Z S-linear, adjoint to φ:X⊗_B W→Z. Set

    C_Z=(Z,LZ,id)    for IZ=0,
    V_W=(0,W,0),     s_Z=(Z,0,0).

These three functors are exact. In the E′ model the C-functor is the inclusion of the A corner. Indeed RHom(U,C_Z)=0 via the identity LZ→QZ, and RHom(C,C_Z)=Z, using the R-split evaluation description modulo I in the proof of tilting. More explicitly R'⊂X_L has I R'=I X_L by the Tor computation and X_L/I X_L→A splits. This computes the required lifting surjectivity from Hom_R(X_L,Z)=Hom_B(L,LZ). The endomorphism action is the usual one on Z. The tilting equivalence here on all derived categories can be obtained from the bounded complex of finite projectives C⊕U by derived Hom. Its dg endomorphism ring is quasi-isomorphic to its zeroth cohomology by good truncation. The tensor equivalence and inverse are checked on free generators, then by preservation of coproducts. Finite total cohomology again matches by testing Hom from perfects. The inclusion of the A corner of E′ is fully faithful on derived categories, by taking an arbitrary projective resolution over A. Likewise V is fully faithful by the B projection, which is exact and left adjoint to V.

There are identities

    RHom_E(C_Z,V_W) = RHom_B(LZ,W),
    RHom_E(V_W,C_Z) = RHom_B(W,NZ)[−2].

The second follows for W=B by the E-projective resolution P→Q^∨→(X,B) of V_B, where the first two terms are supported on R. Applying Hom into C_Z gives LZ→QZ→Hom_R(P,Z), with first arrow the identity and last term NZ. The B-action is the usual one, by lifting right multiplication from B to S acting on this resolution. Applying the derived adjunction for V_B⊗_B− gives the formula for all W.

Consequently in Dᵇ_fd(E) the labeled objects C_{S_i}, V_{T_j}[−1] generate, have no negative maps and degree-zero only vertex scalars. Thick generation follows using the exact sequence s_Z→C_Z→V_{LZ} and length filtrations. If both L,N are reduced, projection to B then passage to its singularity category induces isomorphisms on all positive morphism degrees among these objects. Only the mixed pairs need elaboration. In the first formula the only issue is degree zero before shifting, where maps from the projective-free L S_i to a simple are stable. In the second, the projection gives isomorphism in degree ≥3 and surjectivity in degree 2, before shifting. Indeed RHom_E(V_W,s_Z)=RHom_R(X_W,Z)[−1] by the canonical triangle resolving V_W using (X_W,W), and X_W has projective dimension at most one over R. This last fact follows directly from finite presentation, as detailed below. Degree-two surjectivity suffices because

    dim Hom_B(T_j,N S_i)=dim Ext²_B(T_j,L S_i)

by stable equivalence, projective-free N S_i, and L S_i a second syzygy of N S_i. By the positive model argument of Claim 71 the extension-closure realizes the common abelian category there, for the marked systems B-simples and ΩN S_i (shift both families by one after projection). Its derived category recovers Dᵇ_fd(E), since Claim 71 gives the same higher comparison and the labeled families generate.

For clarity, the needed presentation of X_W over R is obtained from a surjection Q^∨⊗_S W̃→X_W, with W̃ projective over S. Its kernel K embeds in a finite projective, so Tor¹_R(R/rad R,K)=0 by the length-one projective resolution of the vertex quotient on the right. As Q^∨⊗_S ker(W̃→W) surjects onto K with source finite R-projective, K is finitely generated. The vertex Tor vanishing and lifting of vertex covers then show K projective. This works for all finitely generated submodules of finite projectives.

## Crossing the two standard hearts

The tilting complex C⊕U is in degrees −1,0. Its induced tilt of the finite E heart has torsion class precisely triples (Z,W,u) with u:W→QZ onto. This is forced by H¹RHom(U,−), and then IZ=0 so the epimorphism to C_Z with kernel V_{ker u} gives sufficiency. The torsion-free class F consists of triples with u injective and with no nonzero R-submodule Z′⊂Z having QZ′ contained in uW. Indeed vanishing H⁰RHom(U,−) says u injective. Then H⁰RHom(C,−)=0 means there is no nonzero map A→Z whose image Z′ has this property. The existence of such a Z′ implies IZ′=0 by QIZ′=JQZ′=0, giving equivalence.

Equivalently F is the extension-closed full subcategory on triples

    (Z,Y,g:QZ→Y),   g surjective, h:Z→Q#Y injective

of finite-dimensional modules over D₀=[R 0;Q S], with h the adjoint. In fact put W=ker g and V=coker h. For p⊗w in P⊗W its image by PQZ→Z lies in ker h by the associative context pairings. Thus PW maps to zero there, and JW=0. Likewise IV=0. The first description now follows by identifying u with W⊂QZ. The exact structures agree by the snake lemma. Perfect objects in F have projective B-module W, equivalently projective A-module V. For the equivalence, apply the two finite-cohomology perfect decompositions to F and F[1], using selfinjectivity of A and B. The E′ identification is direct. The U component of the shifted object is Y, by definition. Applying Hom(−,(Z,W,u)) to C→U_L→R[1] yields the C component as V, since the map Z→Hom_S(Q,Y) is precisely h. In fact the evaluation map on degree −1 terms gives the adjunction formula.

Every simple object in this exact F has IZ=JY=0. More precisely a nonzero object is simple iff every nonzero Z′⊂Z has g(QZ′)=Y. If the latter image Y′ is proper, enlarge Z′ to the submodule consisting of all z with g(Qz)⊂Y′. The pair on this submodule and Y′ and the quotient are both in F. The other implication follows from the injectivity of h on any nonzero quotient in F. Apply the criterion to a simple R-submodule to get JY=0. Then h injective gives IZ=0. The dual criterion uses every nonzero quotient Y′ of Y inducing Z↪Q#Y′.

Objects in the active layers IZ=JY=0 with Z and Y projective-free and W projective are classified up to isomorphism by Z alone (equivalently Y alone). In fact g:LZ→Y is projection to a projective-free part up to automorphisms and its adjoint is a split embedding: it is a stable isomorphism between projective-free parts by the stable adjunction, and Z is projective-free. Thus all such projections work. These objects are additive in the isomorphism classes of the Z and include the s_{S_i} and the objects on the other side corresponding to S-vertex simples.

For perfect objects of F there is a natural identity for extensions in the larger triangular category D₀:

    Ext²_{D₀}((Z,Y,g),(Z′,Y′,g′)) ≅ Hom_A(M W,V′).

Indeed the usual two pieces of the resolution of a triangular representation identify this Ext² with the cokernel of

    Ext¹_R(Z,Z′) ⊕ Ext¹_S(Y,Y′) → Ext¹_S(QZ,Y′).

On dividing by the second summand this target becomes Ext¹_S(W,Y′), by hereditary vanishing. Lift W from B to a projective S-module W̃, and lift its inclusion in QZ to a map W̃→Q Z̃ where Z̃ is a finite projective covering Z with kernel K. The corresponding map d:P W̃→Z̃ lands in K by PW acting trivially. It is a split injection into K. Indeed modulo I it is the injection of P W into the Tor kernel of K/IK→Z̃/I Z̃, by the I=PQ description, using W⊂QZ. Since P W=M W is projective-injective over A this splits, and the splitting lifts by projectivity and Nakayama. Consequently restrictions of maps K→Z′ give all of Hom_R(P W̃,Z′).

Use 0→J W̃→W̃→W→0 to compute the Ext¹_S(W,Y′) in question. Before dividing out by the coboundaries, the target is Hom_S(J W̃,Y′)=Hom_R(P W̃,Q#Y′). The contribution from Ext¹_R(Z,Z′) is obtained by applying Hom_R(d,Z′) and then h′, as is seen by lifting the inclusion W→QZ to the two presentations. It is the full subspace mapping into Z′ by the preceding split injection. Every coboundary W̃→Y′ also lands there since the P-action on Y′ is defined by lifting along g′ and the context identity makes its adjoint factor through h′. This gives exactly Hom_R(P W̃,V′)=Hom_A(M W,V′), as claimed.

## Arbitrary truncations preserving the two-corner form

Let K₀ be any two-sided cofinite ideal of R. Put K=K₀ I, K′=Q K₀ P. Then there is a derived equivalence of finite-dimensional algebras

    [ R/K     X/KX ]       [ A    Y/YK′ ]
    [ 0         B  ]  ≃    [ 0    S/K′  ].

In particular this includes K=Iʰ, K′=Jʰ, for h≥1. To see finiteness for arbitrary K₀, note it contains some radical power, since R is semilocal with radical contained in the kernel of every semisimple quotient, and R/K₀ finite.

Reduce C,U modulo the kernel [K KX;0 0] to C_K,U_K. Positive Hom still vanishes: each degree-one representative lifts since the source term is projective before reduction. Negative Hom vanishes because every degree-minus-one map from a projective of the X-corner to one of the R-corner is zero, even after reduction. Generation descends via the tensor functor. The complex C_K still represents C_A since K R′=K X_L, following from I R′=I X_L. Hence it retains its endomorphism algebra and Hom(U_K,C_K)=0.

The scalar action Sᵒᵖ→End(U_K) is onto. Indeed degree-zero components on the X-corner are given by B as before. The kernel of taking this component in End(U_K) is

    Hom_R(Q^∨,P/(P∩K Q^∨)).

The right S-action maps J onto it by projectivity of Q^∨ over R. Its kernel in J is J∩Q K Q^∨. Since Q K Q^∨=Q K₀ P D and D/S is projective on the left, this intersection is Q K₀ P=K′, by applying a left S-linear retraction D→S. This also gives P∩K Q^∨=K₀ P by faithful exactness of Q⊗_R−. Finally the triangle C_K→(U_K)_L→(R/K)[1] yields

    0→P/K₀P→Hom_S(Q,S/K′)→Hom(C_K,U_K)→0,

with the first map given by right multiplication as before. Projectivity of Q over S shows Hom(C_K,U_K)=Y/YK′. The left A-action is the same since the reduction Hom(C,U)→Hom(C_K,U_K) is onto, by the displayed sequence.

For K₀=R the first algebra is E_I=[A L^∨;0 B], L^∨=Hom_A(L_A,A_A), and C_I,U_I are its injective families. Indeed C_A and V_B have exact Hom into them by projection onto Z and W, and U_I represents V_B as Q^∨/I Q^∨→X/I X is an isomorphism. Thus the original full torsion subcategory where u:W→LZ is onto is the standard category of Gorenstein injectives for this triangular algebra, with projective-injective generator C_A⊕V_B. Its Frobenius assertion follows directly by covering or enveloping the two terms Z and ker u, using projectivity of L A and injectivity of B over itself.
