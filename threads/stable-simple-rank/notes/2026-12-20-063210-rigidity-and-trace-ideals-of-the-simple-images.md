# Relative generators over the socle quotient

Date: 2026-12-20T06:32:10+09:00
Agent: Codex /root/rank
Status: proved/agent, without independent or owner review.

Assume a reduced biadjoint stable equivalence of Morita type between split basic selfinjective algebras without semisimple summands, as in Claim 65. Use F:B→A, G:A→B to distinguish source B with m labels and target A with n labels. Both take simple modules to projective-free modules. Put A₀=A/soc A, B₀=B/soc B. Write T=⊕F S_j, S_j the B-simples, and U=⊕G L_i for A-simples L_i. Let I_A=trace_A(T), the sum of all images of maps T→A, a two-sided ideal since right multiplications preserve this sum. Define I_B similarly with U. These are contained in the respective radicals since T,U have no projective summands. Write D_B=B/I_B and D_A=A/I_A.

For any A-module Z the condition I_A Z=0 is equivalent to G Z projective-free. Indeed the span of images of maps T→Z through projectives is I_A Z. The space of these maps corresponds by adjunction to the maps from the sum of B-simples to G Z through projectives, since adjunction descends to the indicated stable categories. Such maps vanish exactly when G Z has no projective summand. Since F G contains the identity and preserves projectives, G Z projective-free implies Z projective-free. Hence I_A contains the socle by testing on D_A. The same holds for B. In particular the quotient D_B is exactly the source quotient in Claim 65.

The sum of images of all maps from T through projectives into T is I_A T. In End_A(T) the ideal of these maps is its radical, by stable orthogonality and projective-freeness. More generally rad(End_A T)^r T=I_A^r T. Indeed if W=I_A^{r-1}T then every map T→A takes W into I_A^{r-1} times its image and these latter subspaces span I_A^r. Composing with every map A→T gives the assertion by induction. Over a symmetric A the ideal I_A is the orthogonal of ann_A(T) for the chosen associative form. In fact orthogonality to trace_A(T) says all functionals of the form t(f(a x)) vanish, where t is the symmetrizing form and f:T→A is arbitrary. These functionals detect a x=0 by ordinary Frobenius duality. Consequently faithfulness over A₀ implies I_A=rad A. The same proof works with a Frobenius form, taking the left orthogonal of the trace ideal.

Consider the full subcategory H of A₀-mod with objects isomorphic to F X, X in D_B-mod. It is closed under sums, summands and extensions. Indeed, every X in D_B-mod is projective-free and so is F X. A stable equivalence preserves indecomposable labels, so direct summands pose no problem. For extensions the comparison

   Ext¹_{D_B}(X,Y) → Ext¹_{A₀}(F X,F Y)

is bijective. The ordinary Ext¹ map on B and A is bijective by the stable equivalence. A short exact sequence in B-mod with the indicated ends comes from D_B exactly when its middle has projective-free F-image, which is exactly when the transported extension comes from A₀. In particular H is functorially finite in A₀-mod. For a fixed Z use F((G Z)[I_B])→ Z, where [I_B] denotes elements killed by I_B, with the map given by counit. This is a right approximation by adjunction. On the left use Z→F(G Z/I_B G Z), with the other adjunction.

The induced exact category H has m simple objects F S_j, with Jordan-Hölder multiplicities given by the D_B composition vector. To check exact simplicity and additivity it suffices to observe that X is recovered up to isomorphism by removing projective summands of G F X. Every conflation in H is isomorphic, as a conflation of A₀-mod, to one transported from D_B by the Ext¹ comparison. A composition series of X supplies a filtration by the F S_j and the D_B composition vector is additive on every such sequence. Similarly H has enough projectives and injectives, the two families being images of the projectives and injectives of D_B. Its Grothendieck group has rank m, and the inclusion H→A₀-mod induces the matrix of composition vectors of T. This inclusion need not induce an injection, even in equal-rank cases. When U is faithful over B₀, H=add T, so the whole family T is rigid over A₀.

## The other centralizer

Set E=End_A(T) acting on T on the left, C=End_E(T). Every simple A-module occurs in top_A T and in soc_A T. Indeed stable maps from a given simple into the T-labels and from them to that simple detect it by the two directions of stable Hom under the equivalence, and are actual maps on projective-free representatives. The image of A→C therefore uses all its primitive vertices.

There is an algebra surjection C→kⁿ with a section induced from the vertex algebra of A. If T is faithful over A₀, this surjection identifies the semisimple quotient of C. To see it, every A-linear map top_A T→soc_A T occurs as an element of E after inserting the quotient and the inclusion. Their common kernel is rad_A T and the sum of their images is soc_A T. Both spaces are preserved by C. On top_A T and soc_A T the induced endomorphisms of any c in C intertwine every such A-linear map. Consequently they preserve each vertex block, acting on its two spaces by the same scalar, as is seen by using all the rectangular matrix units in each block. This is the claimed surjection. Under faithfulness rad_A T=rad(E)T by the preceding trace calculation. Each element in the kernel then takes T into rad(E)T, so the kernel ideal is nilpotent by E-linearity. In this case the n nonzero E-modules e_i T are pairwise nonisomorphic indecomposables. There is no inference here that the map A₀→C is surjective or that the size of the basic algebra C equals the size of E.

## The stable endomorphism algebra on reversing the roles

Let Λ be the corner on T of the formal factorization construction in Claim 63, taking the composition convention in which End_A(T) acts on the left. Thus Λ has m scalar identities and the ideal L=Hom_A(T,A)⊗_A T of formal factorizations, whose elements act by (φ⊗u)(x)=φ(x)u. It maps onto E. It is Frobenius, by the trace duality in Claim 63 restricted to the Nakayama-stable family T. In this notation one has

    Hom_Λ(T,Λ) ≅ Hom_A(T,A),       φ ↦ (u ↦ φ⊗u).

The map is left Λ-linear in u by the rule of composition with a formal factorization. To see injection on φ, choose a Frobenius functional t with t(ab)=t(bν(a)) and a bijection α on T satisfying α(a u)=ν⁻¹(a)α(u), possible by Nakayama stability of T. The functional φ⊗u ↦ t(φ(α(u))) is balanced, and the induced pairing with T detects φ by Frobenius duality. Both spaces have dimension dim T, again by Frobenius duality. Consequently

    End_Λ(T)=C,   P_Λ(T,T)=image(I_A→C),   End_st,Λ(T)=C/image(I_A→C).

Indeed every map Λ→T evaluates the regular action on some x, so the composite T→Λ→T sends u to (φ⊗u)(x)=φ(x)u. These coefficients span the trace ideal by definition.

Thus the ordinary algebra acting on T from A, modulo its common annihilator, supplies the identity and all Λ-projective factors when T is faithful over A₀. The reverse stable endomorphism ring then surjects onto kⁿ with kernel the extra radical of C modulo rad A₀. In general this extra radical has not been shown to vanish.
