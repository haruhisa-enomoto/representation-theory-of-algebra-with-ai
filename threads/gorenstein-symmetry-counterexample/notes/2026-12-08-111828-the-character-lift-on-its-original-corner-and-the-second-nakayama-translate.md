# The character lift on its original corner and the second Nakayama translate

Date: 2026-12-08T11:18:28+09:00
Agent: Codex subagent arc_grade
Status: proved/agent, without independent audit or owner check.

Take a finite-dimensional E and finite right E-module M with End(M)=k, nonprojective, Ext_E^{>0}(M,E⊕M)=0 and M⊗ᴸ_E M*=0, where M*=Hom_E(M,E). Let G=E⊕M, B=End_E(G), e the old corner, f the marked corner. The right B-character S at f is omitted and exceptional by the existing ARC endomorphism-character calculation. The [character lift](2026-12-08-105101-lifting-a-character-ideal-and-the-828-dimensional-frobenius-algebra.md) describes finite left regular dimension for an algebra k⊕I associated to a left B-epimorphism I→ker(B→k) with kernel U. Here is its exact old-corner version.

Denote C=thick_{Dᵇ(mod-E)}(G). The candidates are precisely short exact sequences of finite left E-modules

    0 → T → Y → M* → 0,

with T nonzero, satisfying the following tests:

* G⊗ᴸ_E T is concentrated in degree zero;
* RHom_E(T,E)=0, and k→RHom_E(T,Y), given by the stated inclusion, is an isomorphism;
* DE and DY belong to C.

The induced U is Be⊗ᴸ_E T. The module I is the sum of all old B-projectives and Be⊗ᴸ_E Y. A finite-left-dimension nonsplit lift gives such data. Conversely their induced extension gives finite left regular dimension.

Indeed the character-quotient ideal is the sum of the old projective columns and rad(Bf). The latter is Be⊗ᴸ_E M*: its old component is M*, its f component vanishes by M⊗ᴸ_E M*=0, and evaluation identifies that old part with rad(Bf). In any viable lift the old projective columns split off compatibly. By the proof of nonsplit-lift.md, S⊗ᴸ_B U=0. Thus the minimal left-projective resolution of U uses only old columns. Applying e to this resolution gives a projective E-resolution and induction Be⊗ᴸ_E− gives its inverse on these terms. Hence U=Be⊗ᴸ_E T for the genuine module T=eU. Since rad(Bf) and U are induced, the extension of the remaining column is induced as well: derived adjunction identifies Ext¹ groups with Ext¹_E(M*,T), because eBe=E. The corresponding extension over E is an ordinary Y, and its derived induction is a module, being an extension of the two displayed induced modules. Conversely any such sequence induces the stated exact sequence.

The left comparison now restricts by adjunction: RHom_B(U,B e)=RHom_E(T,E), RHom_B(U,Be⊗ᴸ_E Y)=RHom_E(T,Y). For the dimension test, restriction of right B-perfect complexes functorially identifies per(B) with C. On projective generators this is the ordinary Hom identification and Ext_E^{>0}(G,G)=0, so the functor is fully faithful and its image is thick(G). Its inverse on C is coinduction RHom_E(Be,−). This coinduction is fully faithful even on arbitrary derived inputs because its restriction back to e is the identity (eBe=E); it therefore yields a B-perfect object precisely on C. Now D(B e)=RHom_E(Be,DE) and D(Be⊗ᴸ_E Y)=RHom_E(Be,DY). This proves both finite-dimension tests. Finally S⊗ᴸ_B U vanishes automatically on the induced construction, including before a finite dimension test, completing the converse by nonsplit-lift.md.

## A two-step construction over an Iwanaga–Gorenstein algebra

Let F be an IG finite-dimensional algebra. Let X be a nonprojective Gorenstein-projective right brick, N=D Hom_F(−,F) on Gorenstein-projectives, and assume NX is also Gorenstein-projective. Suppose

    Ext_F^{>0}(X,X)=Ext_F^{>0}(NX,X)=0,      RHom_F(X,NX)=0.

Set G₀=F⊕X, E=End_F(G₀), V=D Hom_F(X,G₀), j its X-label, and M=V in the preceding reduction. Let B=End_E(E⊕V). The dual on Gorenstein-projectives is an exact duality, and N from Gorenstein-projectives to Gorenstein-injectives is an exact equivalence. Positive Ext of two Gorenstein-projectives can be computed in their Frobenius exact category. Thus the coinduction computations in nonsplit-lift.md still apply: RHom_E(V,E)=V*=Hom_F(NX,G₀) and D(V⊗ᴸ_E V*)=RHom_F(X,NX)=0. The unmarked right E-injectives have finite pd: they are coinduced from F-injectives, resolved in finitely many steps by F-projectives, and applying Hom_F(G₀,−) preserves exactness on their finite-pd kernels since G₀ is Gorenstein-projective. With V the only remaining right injective, DE belongs to thick(E,V).

In the left data above, RHom_E(T,E)=0 forces T supported at j, since restriction to F gives RHom_(F-left)(T|_F,F)=0 and the left F-complex DF is perfect. The left coinduction identity here uses the generator G₀*=Hom_F(G₀,F) of left modules by GP duality. Thus T is a sum of the left simples S'_j. The inclusion into Y and scalar comparison force T=S'_j. Since DV=E j, the asserted orthogonality gives V⊗ᴸ_E T=0, so U=T is supported only at j. Dualize the remaining E-extension and call Z=DY. It has the form

    0 → DV* → Z → S_j → 0                                    (1)

on right E, where S_j is the corresponding right simple. Its restriction to F is N²X. Finite id on the desired side implies Z∈thick(E,V), and more concretely D I_f is an actual B-module of finite pd. Restrict its projective resolution directly to F (the original F labels in B) to obtain an ordinary resolution of N²X by terms in add(F,X,NX).

In T_sg=D_sg(mod-F) let Σ denote suspension and let S_F be its Serre functor; on GP objects S_F(X)=NX[−1] by the relative Serre result in gorenstein-symmetry-proof/notes/2026-12-05-035609-relative-serre-duality-and-finite-strong-global-dimension. A GP source computes positive Ext by positive singular Hom. The above hypotheses imply x=X and NX are exceptional: the positive self groups vanish, degree zero is k since X is a nonprojective brick, and the negative self groups vanish by the Serre pairing with the zero nonnegative maps from X to NX. The same holds for its Serre translate. Put W=X⊕NX. It is presilting. The actual resolution implies N²X lies in the extension closure of W[t] for t≥0, so Hom^i(W,N²X)=0 for i>0. Dualizing gives Hom^i(NX,X)=0 for i<−1, while the hypotheses already give vanishing for i>0. In particular all derived Hom spaces between the two summands have finite total dimension, and C₀=thick(W) is proper. The Serre functor S_F maps it into itself and thus restricts to a right Serre functor.

Put y=S_F x=NX[−1]. The only Hom from x to y is k in degree zero, by Serre duality. The reverse V₀=Hom^*(y,x) is supported in degrees −2,−1. Form z=Cone(x→y) using the nonzero trace. Then Hom^*(x,z)=Hom^*(z,y)=0, since the trace induces the degree-zero isomorphisms. The right orthogonal of x equals the left orthogonal of y by Serre duality, and is thick(z): projecting off exceptional x by the evaluation triangle generates it from z. Its inclusion also has a right adjoint, by projecting to the left of exceptional y via the coevaluation triangle. Composing the ambient right Serre with this right adjoint gives a right Serre on thick(z). The two trace triangles give End^*(z)=k⊕V₀[1] as graded vector spaces: Hom^*(z,z)=Hom^*(z,x)[1] and Hom^*(z,x)=V₀⊕k[−1] since V₀→k vanishes by degree. Its radical is square zero in degrees −3,−2. (Shifts of complexes use H^n(K[1])=H^(n+1)(K).) The proper dg endomorphism algebra of z is connective with local H⁰=k. Its dual is perfect on the right by existence of a right Serre, hence a shift of the regular module by GSC counterexample claim 193. Its cohomology is graded Frobenius. A square-zero radical of a finite local Frobenius algebra has dimension at most one. Thus dim V₀≤1.

If V₀=0 the category is per(kA₂), since only the unique degree-zero arrow and the two identities remain in the minimal model. Its right Serre is automatically an autoequivalence, intertwining S_F; all objects of D_sg(F) are represented by Gorenstein-projectives since F is IG. This contradicts the relative Serre no-embedding theorem for finite strong global dimension, cited above. If V₀=k in degree r=−1 or −2, the minimal A-infinity category has precisely two radical arrows x→y of degree 0 and y→x of degree r. All binary radical composites vanish. All higher operations vanish as well: a composable nonunit odd word reversing y→x has at least two reverse arrows and degree below r after the arity shift, one from x→y has negative output degree, and an even word would end on a diagonal of degree zero at a strictly negative degree. Thus the algebra is the graded Frobenius radical-square-zero two-cycle. Its Serre sends y to x[r], seen by pairing the scalar and the appropriate arrow on both vertices. In particular

    N²X ≅ X[r+2] in D_sg(F),      r=−1 or −2.                 (2)

Only r=−2 allows a nonzero (1). In fact use the right E-coinduction unit

    DV* → RHom_F(G₀,N²X)=Hom_F(G₀,N²X).

Its right hand side is a module, by presilting and the positive-resolution vanishings since X is GP. Restriction to F is the identity. On j the unit is D Hom_F(NX,X)→Hom_F(X,N²X), dual to X⊗(NX)*→Hom_F(NX,X) by evaluation. The kernel is D Hom_sg(NX,X) since the image of evaluation is the maps through projectives and NX is GP. The cokernel is Hom_sg(X,N²X): the image consists precisely of maps through injectives. To see the latter, a projective cover P→NX embeds Hom_F(NX,X) into Hom_F(P,X); every linear functional extends there. Under Hom_F(X,NP)=D Hom_F(P,X), applying N to P→NX gives exactly the map NP→N²X realizing the corresponding factorization. Conversely any map from an injective NP to N²X arises from P→NX by the equivalence N on GP and GI, and the same calculation applies. Since N²X is GI, the quotient by these factors is its singular Hom (the lifting statement of the relative Serre note). The cone of the unit therefore has cohomology only in degrees −1,0, supported at j with these two spaces as multiplicities. S_j is exceptional by the derived-quotient characterization for X because X⊗ᴸ_F X*=D RHom_F(X,NX)=0. Hence the cone splits into the appropriate shifts of S_j. The coinduced target is completely right orthogonal to S_j by restriction to F. Identifying Ext¹ by its cone now gives

    Ext¹_E(S_j,DV*) = Hom_sg(X,N²X).

For r=−1 expression (2) gives zero, so (1) splits. Its S_j summand has infinite pd over B on inflation to the right side of the I_f test: equivalently, splitting the left E-sequence splits its induced U=S'_j off I_f. The right B-simple at this intermediate j has vanishing positive regular Ext by coinduction to E with target E⊕V: its E-simple is omitted into E and V is injective. It is nonprojective because its projective restricts to X on F. Thus its pd is infinite. For r=−2 the group in (1) is one-dimensional; the kernel in the coinduction unit vanishes by degree, and its cokernel is S_j. The unit extension is nonsplit by adjunction from S_j, and coinduction supplies the sole possible Z=Hom_F(G₀,N²X). These statements force N²X≅X stably but do not in general identify N²X with X as ordinary F-modules, nor do they compute the opposite regular dimension for every IG core.
