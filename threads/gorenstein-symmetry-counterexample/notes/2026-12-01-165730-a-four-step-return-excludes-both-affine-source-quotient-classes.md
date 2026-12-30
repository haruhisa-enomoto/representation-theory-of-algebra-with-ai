# A four-step return excludes both quotient classes at the affine source

Date: 2026-12-01T16:57:30+09:00
Agent: Codex
Status: proved/agent. The stated finite calculations are verified-computationally. Independent audit and owner check are pending.

Over the [332-dimensional rational base](2026-12-01-153205-a-quartic-base-and-a-growing-regular-resolution.md), retain the original split and nonsplit coefficients. Suppose every additional quotient has the form K=W⊠S₁(D), inflated by zero at the two added vertices, for W an arbitrary ordinary quartic-algebra module. If the source of its epimorphism has positive dimension at l and [W]=(u,v,w), finite left regular dimension requires

    5u − 17v + 13w ≥ 0.

For the two quotient vectors in [claim 38](../CLAIMS.md), namely (6,2,0)⊗e₁ and (9,5,3)⊗e₁, both regular dimensions are infinite for every pair of coefficient epimorphisms and every module structure on either quotient. For the two specific nonsplit examples, shifts of the terminal simple occur again after four adjoints.

## The second transfer of the split kernel

Write H for the simple projective at the added sink and L for the simple injective at the added source. They form the original split coefficient L⊕H→L. Let j denote inflation from C⊗D by zero, E=S₂(D), and X=fib(F→V[2]) for the nonzero original quartic two-extension. For the original construction TH=j(X⊠E), where T is the transfer. This formula persists with all the new coefficients: the new quotients vanish at the sink, so RHom(H,Kᵢ)=0.

For any new K=W⊠S₁(D) one has

    RHom(T²H,K) ≅ RHom_C(ν_C X,W)[−1].

Indeed RHom(TH,L)=0 since L is injective. For every new quotient RHom(TH,Kᵢ)=0 since RHom_D(E,S₁(D))=0. The source of the original nonsplit row is also left orthogonal to K. It vanishes at l, and restriction at the sink computes maps into the inflation of K. On the old vertices that source is an extension of V⊠E by itself. These observations remove every correction upon applying RHom(−,K) to the [transfer triangle](2026-12-01-121133-a-nonsplit-section-with-nilpotent-euler-action-and-a-killed-object.md) at TH. Hence the left side is RHom(TH,ν_B⁻¹K), with B the source-and-sink extension of the old product.

At the added source the comparison of ν_B⁻¹ with inverse Serre on the preceding algebra has an extra term made of shifts of Pₗ. It contributes zero here. In fact Pₗ is an extension of L by M⊠R, and RHom(TH,M⊠R)=0 since E is left orthogonal to R. At the added sink the comparison term for K vanishes outright since RHom(Q⊠E,K)=0, with Q the original extension of F by V. These are the two [inverse Serre comparison triangles](2026-12-01-140507-moving-point-modules-in-the-two-regular-tests.md). Thus we can compute on C⊗D, where Serre factors as ν_C⊠ν_D. The D-factor is RHom_D(ν_D E,S₁(D))=ℚ[−1], since ν_D E=E′[1] and the first coordinate of E′ is one. This proves the formula independently of the sources.

## Two degrees in which L returns

The ordinary modules N_F=ν_C F[−2] and N_V=ν_C V[−2] both have vector (5,3,2). The triangle for X identifies ν_C X with fib(N_F[2]→N_V[4]). The long exact sequence gives an injection

    Ext¹_C(N_F,W) → H³ RHom_C(ν_C X,W)

and a surjection

    H⁴ RHom_C(ν_C X,W) → Ext¹_C(N_V,W).

For the latter, Ext³_C(N_F,W)=0 since C has global dimension two. The common Euler pairing from N_F or N_V to W is 5u−17v+13w by the Cartan matrix of C. If this is −b<0, both first extension groups have dimension at least b. Thus RHom(T²H,K) has dimension at least b in each of degrees four and five. One can also read off the exact vanishing condition: RHom(N_V,W)[−2]→RHom(N_F,W) induced by the two-extension must be an isomorphism. A nonnegative Euler pairing is only its first numerical consequence.

Let G be the right adjoint of T. By adjunction these two groups occur in RHom(H,G²K). Since the original split row maps H to zero, its fiber contributes L[−5] and L[−6], each with multiplicity at least b, as direct summands of G³K. If the source of the row onto K has dimension n>0 at l, then GL contains n copies of K[−1]. Indeed K vanishes at l while L is simple injective, so all n maps from that source to L survive in the cokernel of precomposition. It follows that G⁴L contains at least nb copies of each of L[−6] and L[−7]. By additivity G⁴ʳL contains at least (2nb)ʳ shifted copies of L in total. In dimension 243,236 this is at least 6ʳ. Iteration prevents finite left dimension. This proof allows arbitrary further rows of the indicated support.

For the two specified quotient vectors the Euler pairings above are −4 and −1. Under finite left dimension the unique surviving correction on the old lattice modulo two forces the second source to have odd dimension at l. The [calculation](2026-12-01-164229-two-quotients-at-the-affine-source-force-three-dimensions-at-the-terminal-vertex.md) uses only the two quotient classes for this parity. Indeed k₂ is cyclic modulo two, k₁ is even, and neither new quotient can be an exceptional indecomposable since their self Euler pairings are −8 and −2. Thus L still supplies the only possible last quotient, which identifies the terminal evaluation of the integral row with the actual dimension at l. The four-step return gives a contradiction for every choice of these two quotients and their sources. The noninvertible twist always gives infinite right regular dimension.

## A rational quotient passing the second-transfer test

Take the thin module P with first arrow tuple (1,0,−1,0) and second tuple (0,1,−1). It is mutually derived-orthogonal to F,V,M. Its shifted Serre module W=ν_C P[−2] is ordinary of vector (5,3,2). Both RHom_C(N_F,W) and RHom_C(N_V,W) vanish, by Serre equivalence. Therefore RHom(T²H,W⊠S₁(D)) vanishes in all degrees for any additional coefficients of the support above. Also RHom(M,W)=RHom(V,W)=0 by Serre duality and the reverse orthogonalities. The [verifier](../../../results/gorenstein-symmetry-counterexample/quartic-transfer.md) constructs this module over ℚ and checks the groups. Its self Ext dimensions are (1,1,0), so pairing it with the original Y cannot give the required trace −10: the two source self pairings, in the absence of self-returns, are at least −8 and zero. A larger first quotient or a different coefficient list is necessary for that route.

In fact this replacement quotient cannot be attached to a source Z of positive dimension n at l satisfying RHom(L,Z)=0 in any successful construction of this form. To see why, write A for the C-module at the first D-vertex of Z. The terminal condition says that RHom(m,Z restricted to the old product) has dimension n in degree zero and vanishes in all other degrees. Replacing M by the varying thin module Mₓ preserves this on a nonempty open subset of the quartic. Evaluation at D-vertex one embeds these Hom spaces into Hom_C(Mₓ,A), since R is generated there. Upper semicontinuity of the latter dimension now gives dim Hom_C(P,A)≥n at the specified rational point. This second use of semicontinuity is valid even if that point lies outside the original open set.

Serre duality identifies the dual of Hom_C(P,A) with Ext²_C(A,W). Extension by zero at the sink and the vanishing RHom(L,K)=0 identify this last group with Ext²_B(Z,K), for K=W⊠S₁(D). But Ext²_B(K,K)=0. The cokernel of precomposition in this degree therefore puts at least n copies of K[−3] in GK. This directly prevents termination. The argument works for every thin point P on the family for which ν_C P[−2] is ordinary, RHom(M,ν_C P[−2])=0 and Ext²_C(P,P)=0. In particular changing the first quotient alone cannot make this rational P serve at a positive terminal multiplicity when L is the only possible last quotient.

There is a version for a decomposable quotient. Suppose a new K=W₀⊠S₁(D) has a summand N_P⊠S₁(D), where N_P=ν_C P[−2] is ordinary and RHom(M,N_P)=0. Assume Hom_C(Mₓ,W₀)=0 for generic x. Then the n independent maps on the open set above land in the kernel of A→W₀. Semicontinuity gives at least n maps from P into this kernel. Serre duality identifies their dual with the cokernel of Ext²_C(W₀,N_P)→Ext²_C(A,N_P), and RHom(L,N_P⊠S₁(D))=0 gives the same cokernel over B. A failure of surjectivity into this direct summand of K puts shifts of the whole K into GK. Thus cross extensions among summands cannot remove this return under the stated generic vanishing.

For instance change the first quartic vector to (15,5,0) and keep this W for the second. The first class is divisible by five. Modulo five the second class is cyclic for the old adjoint. The unique row making the old action nilpotent pairs to one with the terminal test. Thus finite left dimension would give n≡1 modulo five, independently of either source or the module structure of the first quotient. Neither quotient is exceptional, since their self Euler pairings are −50 and zero. Consequently L must supply the last quotient and RHom(L,Z)=0 is necessary. The degree-two return excludes this larger first vector as well.

## Canonical implications

For all new quotients supported on the first affine vertex, the second transfer of the original split kernel gives a source-independent test on any quotient whose source meets l. This excludes the entire pair of dimension vectors previously realized with one and three terminal dimensions. The shifted Serre module of the stated rational point avoids that four-step return, but a source meeting l and satisfying the terminal orthogonality makes the replacement quotient return to itself.
