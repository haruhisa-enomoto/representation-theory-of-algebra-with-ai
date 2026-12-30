# Balanced source and receiver filtrations force infinite left dimension for arbitrary right coefficients

Date: 2026-11-18T15:10:20+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

In the rational five-vertex signed construction let F be any nonzero old module of vector v=(1,4,6,4,1). Suppose the left receiver U and a left module A have filtrations by F, dim U=mv, dim A=nv with m,n≥2. Take E=A/P₀ᵈ for an embedded P₀ᵈ, d>0, and use M=P₀ᵈ⊕E as the first source. Assume U admits a quotient onto F annihilating the pointing α(P₀), Hom(F,M)≠0, and the first product kills E in its original J e₀ component.

For every added right coefficient B with B e₀=k and every joint row surjection (g,q):C→R₀⊕B which is an isomorphism at zero, the left regular injective dimension is infinite. The right regular dimension is infinite whenever a forward regular evaluation cone contains a shift of the intermediate simple. No projective-dimension bound on B,C or their kernel is required. The [indecomposable exterior receiver](2026-11-18-150933-an-indecomposable-quartic-receiver-and-a-quotient-persisting-under-all-signed-powers.md) satisfies all left-side hypotheses for each scalar triple. In particular changing its two right coefficients alone cannot produce a finite left side. Finiteness of the right side for other intermediate actions is a separate question.

## The graded reduction

Write b,c for the dimension vectors of B,C and w=(1,−1,1,−1,1). In the [graded source elimination](2026-11-18-142407-a-nonsplit-product-passes-the-first-extension-comparisons-in-dimension-1560.md) the old block is H=G+yJ_c+ymv bᵀ. Since det(G+yJ_c)=1 and (G+yJ_c)⁻¹v=w, one has det H=1+my bᵀw and adj(H)v=w. The full determinant is

    1 + m(bᵀw)y + n(cᵀw)y².

If bᵀw or cᵀw is nonzero, its leading coefficient is a nonunit integer because m,n≥2. The [graded regular criterion](2026-11-18-124512-coupling-the-entire-last-column-and-the-graded-kernel-at-the-two-roots.md) then proves both ordinary regular dimensions infinite. Hence assume bᵀw=cᵀw=0. Since G⁻¹v=w, the Euler characteristics of both right rows tensored with F vanish. The same holds for R₀, whose resolution is G₄²→G₀². Thus N=ker(g,q) has χ(N⊗^L A)=0 and N e₀=0.

As before QT=iM[1] and Q(iP₀) contains the pointed receiver V_α=(U,k,α). Thus Q²T contains V_α[1]. Write rD M for the old inflated right dual. For the opposite auxiliary evaluation tested on an object Y the source is rD M⊗^L QY and the target is Yₚ[1].

## The three possible tensors on F

If B⊗F≠0, the [ordinary quotient test](2026-11-18-150933-an-indecomposable-quartic-receiver-and-a-quotient-persisting-under-all-signed-powers.md#an-ordinary-quotient-test-for-the-two-regular-dimensions) gives infinite left dimension and nonzero powers of T at arbitrarily large exponents.

Suppose instead B⊗F=0 but B⊗^L F≠0. Its zero Euler characteristic requires a nonzero positive even homology group. Take the largest nonzero degree j, so j≥2. Along the filtration of U all higher groups vanish, and the top Tor of its first F submodule injects into Tor_j(B,U). Thus the latter is nonzero.

Consider both Q(iU) and Q V_α. In their old added term the vector-space homology of degree j gives U⊗Tor_j(B,U). The signed arrow for V_α reaches that term through the vector map B e₀→B⊗^L U from the pointing, which has zero projection onto any positive degree. Its old original component reaches only the separate original term. For both inputs the original field projection factors through Tor_j(R₀,U)=0, by pd R₀=1. Projectivity of P₀ and splitting complexes over the ground field now identify the field action in degree j with α tensored with

    Tor_j(C,U) → Tor_j(B,U).

Every independent image gives V_α[j] as a direct summand and every independent cokernel gives iU[j]. At least one occurs, identically for the two inputs. Thus one object Y∈{V_α,iU} is reached from V_α and recurs on itself. Both objects surject onto iF. The ordinary homology of rD M⊗^L Y therefore surjects onto D Hom(F,M)≠0. Testing the opposite evaluation on this recurring Y puts a nonzero source group in degree j≥2, while the target has at most degree one. This proves infinite left dimension and persistence of the powers of T.

Finally suppose B⊗^L F=0. It kills U and A by their filtrations. The signed arrow in Q V_α is zero on E because its original component kills E and its added target vanishes. It splits off iE[1]. The deleted-bottom sequence gives

    B⊗^L E = kᵈ[1],          N⊗^L E ≅ N⊗^L A.

If the latter has any positive homology in degree j, its map into Tor_j(C,E) is injective. Indeed Tor_{j+1}(R₀⊕B,E)=0 by pd R₀=1 and the displayed B tensor. Its classes vanish under both structural projections, splitting off T[j] from Q(iE). This makes T recur. The opposite evaluation on T is (D M⊗^L M)[1]→k[1], and End(M) has dimension greater than one.

If there is no positive homology, the zero Euler characteristic gives N⊗^L E=0. The field comparison on E is then a derived isomorphism to the two separate quotient rows. In particular Q(iE) contains V_α[1]ᵈ, so V_α recurs. On V_α the opposite auxiliary evaluation contains (D M⊗^L E)[1] in its source and k[1] in its target. The old Euler pairing gives χ(E,M)=−dn, since χ(A,M)=0 for their multiples of v and χ(P₀,M)=n. Thus E has a positive Ext group into M. This gives a source degree at least two and proves infinite left dimension. Both alternatives retain nonzero arbitrarily high powers of T, giving the claimed right conclusion whenever its evaluation cone reaches T.

## A necessary condition in the other orientation

For finite right regular dimension the two alternating sums bᵀw,cᵀw must vanish. In this case the proof gives nonzero powers of T for arbitrarily large exponents, irrespective of the forward regular evaluations. On the forward intermediate input S(D C), any joint-kernel class of Tor_j(C,D C) for j≥1 splits off a copy of T[j] from its signed tensor. Its map to the ordinary target T is zero. Therefore finite right dimension also requires surjectivity for every j≥1 of

    Extʲ(R₀,C) ⊕ Extʲ(B,C) → Extʲ(C,C)

over Γᵒᵖ by precomposition with (g,q). The same argument on an old primitive requires the corresponding maps with target R_i=e_iJ and B. Indeed the old restriction of D(e_iK) is D R_i⊕D B⊗D(e_iU), and the target D(e_iΛ) is an ordinary module. All e_iU are nonzero here. These tests concern the actual positive-degree field projections. Their satisfaction alone does not establish termination of the forward regular cones.

In degrees j≥2 the stronger necessary condition is Extʲ(C,Y)=0 for all Y=C,B,R₀,…,R₄. In fact the proof gives persistence of both T and V_α: in the ordinary quotient case V_α retains the quotient, in the higher Tor case it reaches the recurring object, and in the invisible case it reaches either itself or the recurring T. On every forward input just used the original field projection in degree j is zero since pd R₀=1. The added part of the signed arrow factors over the field through B e₀ tensored with the input field complex. That complex has degrees at most zero: it is ordinary on S(D C), and on D(e_iK) it is the dual of a two-term row in degrees zero and one. Thus the added degree-j field classes split according to q. A nonzero joint kernel gives T[j], and any nonzero image gives V_α[j]. Either maps to zero in the ordinary evaluation target and has nonzero arbitrarily high powers. This proves the required Ext vanishing independently of the higher projective dimensions of the right coefficients.
