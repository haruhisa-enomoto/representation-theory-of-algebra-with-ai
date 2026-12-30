# Every nonzero intermediate projection detects a first product factoring through the bottom column

Date: 2026-11-18T16:52:57+09:00
Agent: Codex /root
Status: proved/agent using a verified-computationally rational filtration of one original row. Independent mathematical audit and owner check are deferred.

Work over ℚ with the five-vertex pair Γ,J, column P₀=Γe₀, bottom row R₀=e₀J and bottom column I=Je₀. Write F=N(V₁,3) for the first raising module and κ:I→F for its embedding. In the triangular construction the intermediate simple is T, the old added ideal is U⊗ₖB, and B e₀=k. Write Q′ for right derived tensor with the signed coefficient, and Ind for right induction from Γ. The left regular evaluation tests the Q′-powers of its cone. [Signed regular criterion](2026-11-18-123908-arbitrary-source-products-and-the-regular-dual-of-the-two-term-dg-algebra.md)

## The first tensor on the image of the intermediate row

Every nonzero right submodule A of R₀ admits a nonzero map to D F. Over ℚ there is a filtration of R₀ with successive quotients embedding in D F. Its successive kernel dimension vectors are (1,5,11,13,6), (1,5,10,11,5), (0,0,1,4,3), (0,0,0,2,2) and zero. Choose the last kernel containing A, starting with R₀. The map from that term to D F is nonzero on A. In particular A⊗F≠0 in ordinary degree. [Exact filtration over ℚ](../../../results/gorenstein-symmetry-counterexample/first-raising-row-filtration.md)

Also Tor₁(A,I)=0 for every such A. Tensor the presentation P₀⁸→P₁² of I with A and with R₀. The map of their degree-one terms is injective, and Tor₁(R₀,I)=0 because R₀ has only terminal relations at vertex four. This proves the assertion for A.

Let M→M′ be an epimorphism and let 0→F→M′→I→0 be any extension. Write π:M→I for their composite. Suppose the first product is (π,hπ) for some h:I→U. For any nonzero g:C→R₀, take A=g(C). Choose an element of C⊗F mapping nontrivially to A⊗F. Its image in C⊗M′ is nonzero, since A⊗F embeds into A⊗M′ by the preceding Tor vanishing. Lift this image through C⊗M→C⊗M′. The lift is a nonzero element of the ordinary kernel of C⊗π. In fact the kernel has dimension at least dim(A⊗F).

One has Q′(D T)=Ind C. In the signed triangle for Q′Ind C the source is (C⊗ᴸM)⊗ₖD T. Its two field maps factor through C⊗ᴸπ. The source coefficient splits over the field, and D T is right projective, so the ordinary kernel just found gives a summand D T[1] in (Q′)²(D T). The intermediate right simple survives at every depth.

If Extʲ(M,I)≠0 for any j≥2, this recurrence forces infinite ordinary left regular injective dimension. At original vertex zero the opposite input D(K e₀) is ordinary on the triangular base and contains D I in its old restriction. In degree j its signed source therefore contains D Extʲ(M,I). Both signed field maps factor through the degree-j tensor with I, which vanishes by pd I≤1. A shift of D T splits from the evaluated source and has zero map into the ordinary target. A finite left dimension would kill this shift, contrary to the recurrence. When g=0 the old raising modules already force infinite left dimension. [Zero original projection](2026-11-18-163800-a-source-with-unchanged-original-tensor-forces-infinite-left-dimension-for-every-intermediate-row.md#zero-original-projection)

In particular take M′ to be the pullback of the central self-extension of F and take M to be its nonsplit extension by P=F/κI. Global dimension four gives Ext⁴(M,I)↠Ext⁴(P,I)≅Ext⁴(F,I)=D Hom(I,F)≠0. Thus replacing the identity added product on this source by any map through π gives infinite left dimension for every choice of B,C,U and pointing. With U=I and a higher self-extension of B the three-vertex module independently gives infinite right dimension. [Raising source](2026-11-18-163917-a-raising-kernel-changes-the-ordinary-tensor-and-a-deleted-copy-forces-an-opposite-return.md), [upper interval](2026-11-18-163506-a-returning-module-on-three-vertices-and-the-second-field-for-mixed-bottom-relations.md#an-exterior-module-which-returns-on-an-interval)

The intermediate quotient p:M→M′ changes this comparison. Set U=M′ and use (π,p). At C=R₀ the ordinary map C⊗p is an isomorphism, since R₀⊗P=0. Indeed R₀ is generated at zero and P₀, here the vertex space of P, is zero. In degree one the terminal presentation gives dim Tor₁(R₀,P)=4. The other term in the presentation is P₀=0 and P₄ has dimension two. Since pd R₀=1, these four dimensions inject into Tor₁(R₀,M) and map to zero under p. The corresponding shift of D T recurs. In the regular entry Ext⁴(M′,I)→Ext⁴(M,I) has nonzero cokernel Ext⁴(P,I), so a degree-four class still forces that right simple to die if the left side is finite.

## What the death of the right intermediate simple would require

There is a separate restriction independent of the choice of first product. Put A′=J⊕U⊗ₖB, and let Mⱼ=N(Vⱼ,−j) be the original left lowering modules. If some Q′-power kills D T and B⊗ᴸMⱼ=0 for 0≤j≤m, then C⊗ᴸMⱼ=0 throughout that same range.

Indeed write Zₐ for the old part of Yₐ=(Q′)ᵃD T and Eₐ for the cone of its field arrow Zₐe₀→(Yₐ)ₚ. The induction triangle Ind Zₐ→Yₐ→Eₐ⊗ₖD T gives, after applying Q′ and restricting to the old vertices, the triangle

    Zₐ⊗ᴸA′ → Zₐ₊₁ → Eₐ⊗ₖC → (Zₐ⊗ᴸA′)[1].

Take the last b with E_b≠0, which exists because E₀=k and the orbit dies. For a>b a power of A′ kills Zₐ and hence a power of J kills it. The unshifted summand Mⱼ in JᵗMⱼ₊ₜ then gives Zₐ⊗ᴸMⱼ=0 for every j. Suppose d≤m were the first weight detected by C. At every a the triangle and the lowering identities give Zₐ⊗ᴸMⱼ=0 for j<d, by induction from Z₀=0. At d the first term of the triangle still vanishes after tensoring with M_d, since J M_d consists of the preceding weight and its shift, or is zero for d=0. Thus Z_b₊₁⊗ᴸM_d≅E_b⊗ₖ(C⊗ᴸM_d)≠0, a contradiction. [Splitting of the lowering tensors](2026-11-18-123819-a-killed-product-kernel-preserves-both-unbounded-finite-projective-dimension-families.md#the-two-old-weight-sequences)

If B kills every lowering weight, a finite left dimension therefore requires D T to survive. Otherwise C kills the same weights. On their old inflations Q contains just the original lowering tensors. At arbitrarily large n the image of Qⁿ on iMₙ contains iM₀, while Q(iM₀)=0. Naturality of the eventual Hom comparison for finite left dimension would identify End(iM₀) with zero. [Eventual Hom comparison](2026-11-18-160711-two-required-tensor-vanishings-and-the-central-extension-of-the-first-raising-module.md#transporting-vanishing-across-the-regular-evaluation)

## Canonical implications

The original row has a finite filtration that tests every possible image of the intermediate projection. On the raising source it excludes all first products whose added component factors through the original quotient. Keeping the intermediate quotient passes the ordinary comparison at R₀, with the first remaining obstruction in Tor degree one.
