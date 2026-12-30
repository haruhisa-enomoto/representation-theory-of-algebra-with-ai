# A common Frobenius category of projective presentations

Date: 2026-12-20T10:31:52+09:00
Agent: Codex /root/construct
Status: proved/agent, without independent or owner review.

The inputs are Claims 62 and 76, including the splitting first used by /root/rank.

Take the forward completed Morita context of Claim 62. Thus R,S are completed finite-quiver path algebras, P is R–S and Q is S–R, finite projective on both sides, and both pairings identify tensor products with cofinite ideals PQ=I, QP=J contained in the radicals. The quotients A=R/I and B=S/J are split basic selfinjective without semisimple blocks. Write M=P/IP and L=Q/QI, with M a stable Morita kernel and L the second bimodule syzygy of its inverse. In particular L too has a stable Morita inverse, given by its adjoint. Indeed the bimodule dual of this syzygy is a second cosyzygy of M up to enveloping-projectives, so the products give the diagonals up to enveloping-projectives by dimension shift. Use the analogous statement for M. Write e,f for the two idempotents of the context ring

    C = [ R  P ]
        [ Q  S ].

For the category ℱ of finitely generated Gorenstein projective left C-modules, using complete resolutions by finite projectives, the following hold.

1. ℱ consists exactly of modules Z=(X,Y,α,β) with components X,Y finite projective over R,S respectively and Ext¹_C(Z,C)=0. The maps α:P⊗Y→X and β:Q⊗X→Y are injective.
2. The exact functors HₑZ=X/α(P⊗Y) and H_fZ=Y/β(Q⊗X) give additive equivalences

       ℱ / [add Cf] ≅ A-mod,      ℱ / [add Ce] ≅ B-mod.

   They induce triangle equivalences from the stable category of ℱ to the stable module categories of A and B. On restriction modulo I,J one has natural exact sequences

       0→M⊗_B H_fZ→X/IX→HₑZ→0,
       0→L⊗_A HₑZ→Y/JY→H_fZ→0.

3. The exact Grothendieck group K₀(ℱ) has integral coordinates ([X] in K₀(proj R), [H_f Z] in G₀(B)), and likewise with sides exchanged.

## Finite projectives and duals

All four side modules of P,Q are generators. This follows by reduction to M,L, since each acts on simples on the side in question by a nonzero module (the dual equivalences handle the other side). A finite projective over a completed path algebra is a sum of vertex projectives by lifting a basis modulo the arrow radical. Any finitely generated submodule U of a finite projective is finite projective. Indeed Tor₁ of the vertex quotient with U vanishes by the length-one resolution of the former on the opposite side. The kernel of a minimal finite projective surjection onto U therefore equals its own radical multiple and lies in a separated module, hence vanishes. In particular kernels of maps of finite projectives are finite projective over R,S. Componentwise this gives left and right coherence for C. Also a C-module with finite projective components is finitely presented, by a finite projective surjection with componentwise split kernel. Its C-dual is finitely generated on the right by coherence.

Put D=End_S({}_S Q)ᵒᵖ and Q*=Hom_S({}_S Q,S) with its R–S structure. The actions identify R⊂D and P⊂Q*, the latter via p↦(q↦qp). Indeed an element of R killing Q on the right kills I=PQ on the right, and zero must be its only possibility. Each vertex in the quiver of R has both incoming and outgoing paths because A has no semisimple factor and is selfinjective. Thus a nonzero series has arbitrarily long nonzero left prolongations, and I contains all sufficiently long paths. A p killed by Q is similarly killed by I on the left and vanishes in the finite projective P.

The quotient D/R is a finite sum of external A–R projectives. To see this, D=Q*⊗_S Q and thus D is finite projective on the right over R. The ideal I=P⊗_S Q is a right D-ideal, so D/R is a left A-module. Also DI is Q*⊗_S QI=Q*⊗_S JQ and reduction gives

    D/DI=End_B({}_B L)ᵒᵖ.

The right action of A on L is faithful, so R∩DI=I. The cokernel of A→D/DI is enveloping-projective by the stable Morita inverse identities and the adjunction unit, as in Claim 62. The map (D/R)⊗_R I→D/R is injective by R∩DI=I and right projectivity of D, so Tor₁^R(D/R,A)=0. Lift the indicated external projectives from A–A to A–R and lift their maps into D/R. The sum surjects by Nakayama. Its kernel is equal to its own I-multiple by the Tor vanishing, so it vanishes by separatedness. This proves the assertion. Then D/I is projective on the left over A by the extension with submodule R/I. The identification (Q*/P)⊗_S Q=D/I and the left generator property of Q show that Q*/P is projective as a left A-module as well.

## Higher vanishing for the finite quotient

The resolution 0→Cf⊗_S Q→Ce→A→0 of the inflated A-module yields

    Hom_C(A,C)=0,
    Ext¹_C(A,C)= (D/R) ⊕ (Q*/P)

as left A-modules, using the two right components. Thus Ext¹_C(A,C) is A-injective, since arbitrary projectives over the finite Frobenius A are injective. For any finite A-module W one obtains Extʳ_C(W,C)=0 for r≥2. For instance apply derived change of rings through C→A to RHom_C(A,C), which has the displayed A-injective cohomology in degree one alone. The opposite corner gives the same vanishing for finite B-modules.

## Frobenius structure and quotients

First define ℱ by the conditions in assertion 1. The composites α(1⊗β) and β(1⊗α) are the inclusions I⊗X→X and J⊗Y→Y. Faithful projectivity of P,Q therefore gives injectivity of both structure maps. This proves the two displayed sequences in assertion 2 and exactness of both H functors by the snake lemma. In particular there are short exact sequences

    0→Cf⊗_S Y→Z→HₑZ→0,     0→Ce⊗_R X→Z→H_fZ→0.

The last terms are finite modules over A and B respectively. Applying Hom_C(Z,−) to the first such sequence for a target Z' shows that maps under Hₑ lift since Ext¹_C(Z,Cf)=0. The kernel consists exactly of maps through add Cf. Similarly for H_f.

The category is closed under extensions and summands. All finite C-projectives are in it. Also the displayed sequence for Z and higher vanishing give Ext²_C(Z,C)=0. Thus kernels of finite projective surjections onto Z belong to ℱ by the componentwise splitting and the long exact sequence. There are enough projectives.

For enough injectives choose maps Z→Ce^a and Z→Cf^b lifting embeddings of HₑZ and H_fZ into projectives over A and B, respectively. They exist by the lifting just proved. Combine them and append a map to a sum of copies of C given by finite right generators of Hom_C(Z,C). Denote the combined map by Z→W. On reducing both components modulo I and J it is injective by the two sequences in assertion 2 and flatness of M and L on the right. These injections split by selfinjectivity of A,B, since their sources are projective over those rings. Therefore the component maps split before reduction as well, by lifting the retractions and inverting endomorphisms congruent to the identity modulo the radical. The cokernel in C-mod has finite projective components and its Ext¹ to C vanishes by the choice of generators. This proves that ℱ is Frobenius with the finite projectives of C as its projective-injective objects. Splicing gives complete finite projective resolutions. Conversely any cycle of such a resolution has finite projective components by the submodule observation, and vanishing Ext¹ by total acyclicity. This proves assertion 1.

To see density take any finite inflated A-module W and a surjection Ce⊗_R X₀→W with X₀ lifting an A-projective cover. Its kernel belongs to ℱ by the finite codimension projectivity criterion of Claim 62 and Ext²_C(W,C)=0. This object has X the preimage of Ω_A W inside X₀, and Y=Q⊗_R X₀. Its two H-images are Ω_A W and L⊗_A W. Thus every projective-free finite A-module occurs since A is selfinjective, and projectives occur from Ce. The other side works identically. This also gives an explicit simultaneous lift up to projective summands. Since the images of the projectives of C are projective, the stable equivalences are triangulated. For example H_f corresponds to L⊗_A Σ_A on stable objects under Hₑ.

## Grothendieck group

For a finite B-module W define τ(W) on K₀(ℱ) as the class of a finite projective C-module surjecting onto the inflated W minus the class of the kernel. The kernel belongs to ℱ by the same argument as for A. This definition is independent by the pullback of two surjections, and is additive by the horseshoe construction. In the second short exact sequence for Z above the first term is C-projective. Pulling back a finite projective surjection onto H_fZ consequently gives

    [Z]=[Ce⊗_R X]+τ(H_f Z).

The component of τ under K₀(proj R) vanishes. Its H_f component is [W], since the kernel has f-quotient the kernel of a B-projective presentation, as seen in the explicit lift. This proves assertion 3.

## Syzygy by an ideal

Set K= [ I P ; Q J ]. It is a two-sided ideal of C and finite projective on both sides. Indeed Ke=Cf⊗_S Q and Kf=Ce⊗_R P, and the left-ideal versions hold too. For Z in ℱ the images E(Z)=Ce⊗X and F(Z)=Cf⊗Y in Z intersect in KZ=(P⊗Y,Q⊗X). The product map K⊗_C Z→Z is injective with this image, as seen from the two rows of K and the injectivity of α,β. Hence there is a functorial short exact sequence

    0→K⊗_C Z→E(Z)⊕F(Z)→Z→0.

The middle term is finite projective, so tensor with K preserves ℱ and gives syzygy stably. The formulas on the quotient modules are

    Hₑ(K⊗Z)=M⊗_B H_fZ,       H_f(K⊗Z)=L⊗_A HₑZ.

The two projection functors E,F are exact idempotents. Their difference has trace n−m on K₀(ℱ) for n,m the numbers of labels of A,B respectively, since their images have the bases of summands of Ce,Cf. Their sum minus the identity is the action of K and has trace zero.

## Comparison with the simultaneous relation group

Use the stable equivalence from assertion 2, and suppose the projective-free T representing the inverse images of the B-simples are disjoint from the A-simples. Write Z_X for the projective-free object of ℱ lifting the stable object X, which is well defined. Indeed the context ring is semiperfect since the full off-diagonal ideal K lies in its Jacobson radical by the radical property of I,J, and idempotents lift from the product A×B via the original vertices. More explicitly C is complete for the powers of K, since K² is diagonal I,J with off-diagonal IP,JQ, and the higher powers follow by multiplication. Endomorphism rings of modules in ℱ admit Krull–Schmidt decompositions, for instance by the following direct argument. An endomorphism of Z=(X,Y,α,β) acting trivially on both H-images takes Z into KZ, so lies in the Jacobson radical by completion of X,Y. Maps factoring through projectives under either H come from maps through projectives by fullness. A projective summand of an H-image splits off already in ℱ, by lifting both splitting maps and observing Hₑ reflects invertibility on add Ce, and H_f on add Cf. After removing those summands the projective-free lift has isomorphisms detected by its H-images, using the preceding radical test. Stable isomorphisms on both images lift stably, and induce ordinary isomorphisms on both projective-free images. This proves the needed uniqueness and existence.

Under the stable equivalence all simultaneous relation triangles of [The relation group for simultaneous exact sequences](2026-12-20-103152-the-group-of-simultaneous-exact-sequences.md) lift to short exact sequences in ℱ on the Z_X. Indeed in a Frobenius realization, triangles with prescribed ends lift to extensions on their chosen representatives by the stable Ext¹ correspondence. The middle has no projective summands here because neither H-image does. Conversely any ℱ-extension on projective-free terms gives such a triangle. Thus X↦Z_X defines a homomorphism from that relation group to K₀(ℱ).

This homomorphism is an isomorphism. Write g(X) for the rank vector of fZ_X over S, and p(X) for projective factors to T in the notation of [The relation group for simultaneous exact sequences](2026-12-20-103152-the-group-of-simultaneous-exact-sequences.md). On any ordinary sequence with projective-free A-terms, the lift with fixed ends has middle Z_Y plus only summands of Cf, in multiplicities precisely the b of [The relation group for simultaneous exact sequences](2026-12-20-103152-the-group-of-simultaneous-exact-sequences.md), since those multiplicities are measured by H_f. Thus g has defect +b whereas p has defect −b. Hence g(X)+p(X)=h x for a fixed integral matrix h using additivity on Λ-mod and ordinary composition columns x. The coordinate change to the second coordinates of assertion 3 is (x,p)↦(x,hx−p), which proves the assertion and identifies the two families of triangle defect vectors with the classes of summands of Ce and Cf.

## All finitely presented modules have Gorenstein projective dimension at most one

The same argument gives Extʳ_C(Z,C)=0 for r≥2 for every finitely presented left or right C-module, without a statement here on arbitrary modules. This strengthens the Frobenius interpretation. In particular ℱ is precisely the category of finitely generated torsionless modules, meaning submodules of finite projectives. Each such module is the kernel of the corresponding finite presentation and has finite projective components.

Here is a proof. Use left C-modules and set P^∨=Hom_{Sᵒᵖ}(P,S), X=P^∨/Q, X_H=X⊗_A H for finite A-modules H. The inclusion Q→P^∨ uses composition, with X an S–A bimodule since P^∨ I=Q, by the generator property. The splitting argument above applied with the roles reversed, equivalently Claim 76 with the sides interchanged, shows that

    H → P⊗_S X_H

is a natural monomorphism with finite R-projective cokernel. Explicitly P⊗_S X is End_{Sᵒᵖ}(P)/I, and the quotient of this by A is a sum of external R–A projectives, by the right-module version of the splitting. Tensoring the short exact sequence over A proves the assertion. This also gives exactness of X_H as a functor of H, since P is faithfully flat. The X_H are finitely presented over S, by presenting H using copies of A. The completed path argument implies their projective dimension is ≤1.

For a finitely presented Z over C write Y=fZ and use the natural map

    Cf⊗_S Y → Z.

Its kernel H and cokernel are supported on e, so are finite A-modules by coherence. In particular H is a submodule of P⊗_S Y, killed by Q. By the tensor adjunction with P^∨, this inclusion is adjoint to a map X_H→Y. To check descent through X, one uses precisely that the Q-action kills the image of H. The kernel of X_H→Y is projective over S. Indeed after tensoring with P it injects into the displayed projective cokernel, because the restriction along H was injective. The kernel is finitely presented by coherence and its P-image is R-projective by the submodule argument. Tensoring with P reflects projectivity for finitely presented S-modules V. To see this, the injectivity of I⊗_R(P⊗_S V)→P⊗_S V implies injectivity of J⊗_S V→V by IP=PJ as tensor products and faithful flatness. Thus Tor₁^S(B,V)=0. As M⊗_B(V/JV) is projective, V/JV is projective by the stable equivalence. Lifting a finite projective isomorphism modulo J and using the Tor vanishing gives projectivity as before.

It follows that the map

    Ext¹_S(Y,fC) → Ext¹_S(X_H,fC)

is onto. Factor X_H→Y into its image using the projective kernel and the fact that the finitely presented cokernel has projective dimension ≤1. The map from the latter Ext¹ group to Ext¹_C(H,C) induced by H→Cf⊗_S X_H is onto too. For H=A use the two resolutions

    Cf⊗Q → Ce → A,
    Cf⊗Q → Cf⊗P^∨ → Cf⊗X.

Here tensoring Cf uses the S side. The map between the resolutions lifting the indicated natural inclusion has degree −1 component the identity and degree zero component the coevaluation from Ce corresponding to 1_P in P⊗P^∨. Indeed restricting this to the Q component is exactly the inclusion Q→P^∨ by composition. This proves surjectivity for H=A by adjunction. For arbitrary H embed H in a sum of A and use naturality together with Ext²_C(A^r/H,C)=0, proved for the finite quotient above.

Combining these two surjections gives surjectivity on Ext¹ into C along the original inclusion H→Cf⊗_S Y. The middle induced module has projective dimension ≤1. Its quotient by H therefore has vanishing second Ext into C, and the higher vanishing follows from the finite A case. The remaining cokernel in Z is also a finite A-module so the same vanishing holds on Z. The opposite calculation is identical. Thus every first syzygy is in ℱ.
