# Syzygies of a bounded complex with zero regular dual

Date: 2026-12-08T10:27:52+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent, without independent or owner review.

Let C be a finite-dimensional algebra over a field and Z a bounded complex of finite right modules. Suppose RHom_C(Z,C)=0, H⁰Z≠0 and its lowest nonzero cohomology degree is −w≤0, with no cohomology above zero. Choose a bounded-above resolution P by finite projectives with Pⁱ=0 for i>0. Put

    N_n = coker(P^(−n−1) → P^(−n)),                     n>w,
    H = RHom_C(Z,Z).

Then RHom_C(N_n,C) is concentrated in degree zero. The module N_n has infinite projective dimension. If H has no positive cohomology, every N_n is an Auslander–Reiten counterexample. Over the same C their mixed positive extensions are

    Ext_C^h(N_i,N_j) ≅ H^(h+i−j)(H),                    h>0, i,j>w.

The ordinary left dual N_n*=Hom_C(N_n,C) has projective dimension n−1 and, for 1≤j≤n−1, its j-th regular Ext is H^(j−n+1)(Z), as a right C-module. For n=1 the nonzero projective dual assertion requires N₁*≠0, which follows from H⁰Z≠0 and Z being regular-null as in the proof. The transpose of N_n has regular Ext

    Ext_(Cᵒᵖ)^j(Tr N_n,C) ≅ H^(j−n−1)(Z)              for 1≤j≤n+1.

Consequently N_n is exactly (n−w)-torsionfree in the sense of Auslander and Bridger. Here r-torsionfree means that the first r positive groups of Tr N_n into the regular module vanish. Thus ordinary self-orthogonality can hold throughout this tower even as the precise torsionfree order tends to infinity. None of these modules is totally reflexive. The terminology and the transpose agree with Auslander and Bridger, *Stable module theory*, Chapter II, and the definitions in [Dey–Takahashi, §2](https://arxiv.org/abs/2101.04465v1) (source arxiv-source.tex, lines 255–269 and 312–325).

## The two truncations

Let F_n be the subcomplex of P with terms P^(−n+1),…,P⁰ and zero to its left. The quotient is quasi-isomorphic to N_n[n], since all cohomology in degrees at most −n vanishes in P. Thus there is a triangle

    F_n → Z → N_n[n] → F_n[1].

Its dual and the zero regular dual of Z give RHom_C(N_n,C)≃F_n*[n−1]. This has no positive cohomology. There is no negative cohomology because N_n is an ordinary module. Hence

    0 → (P⁰)* → ⋯ → (P^(−n+1))* → N_n* → 0

is a finite projective resolution over Cᵒᵖ. For n=1 this just says N₁*=(P⁰)*≠0. Double duality on finite projectives identifies the positive regular Ext of this resolution with H^(j−n+1)(Z) in the asserted range. At j=n−1, for n>1, the group H⁰Z proves that the length is exact. For the presentation of N_n given by P^(−n−1)→P^(−n), its transpose is coker((P^(−n))*→(P^(−n−1))*). Exactness of the dual of P identifies this cokernel with N_(n+2)*. Applying the preceding computation at n+2 proves the transpose formula. Its first nonzero positive group is H^(−w)Z in degree n+1−w. The presentation-independent positive transpose groups therefore give the exact torsionfree order. The ordinary bidual map has cokernel H^(−n+1)Z and kernel H^(−n)Z=0, as is also seen directly by dualizing the displayed resolution at its leftmost cohomological degree. For n=w+1 it is injective with nonzero cokernel, and all later N_n are reflexive.

The image of Z is nonzero in D_sg(C). A perfect object with zero regular dual would be zero by biduality for perfect complexes. Moreover Hom from Z to every perfect object, in every degree, is zero. Localization is therefore fully faithful on maps **from** Z: applying Hom(Z,−) to an arrow with perfect cone gives an isomorphism, and the roof calculus gives the assertion. In D_sg(C) each N_n is identified with Z[−n] by the triangle, proving in particular that it is not perfect. For an ordinary X with Ext^{>0}(X,C)=0 the finite-factorization triangle compares RHom_C(X,Y) to singular Hom with fibre X*⊗ᴸ_C Y, in nonpositive degrees for an ordinary module Y. This is the [finite-support comparison](2026-11-28-145615-singular-morphisms-of-tensor-products-and-isolated-self-extensions.md). Thus positive ordinary maps from N_i to N_j equal the corresponding singular maps. Substitution of the two shifts proves the mixed formula, compatibly with composition in positive degrees whenever the composites still have positive degree.

## One finite order contains the whole tower

Take the [weighted integral exterior example](2026-12-08-094743-weighted-exterior-singular-endomorphisms-and-polynomial-self-extensions-over-the-integers.md) and use its algebra C=End_A(A⊕M), with e projecting to A and f=1−e. Take D=C/ᴸCeC, the derived quotient by e, and Z=fD restricted to C. For every field fibre the [derived quotient and coinduction theorem](2026-12-08-093821-a-simple-of-infinite-grade-and-its-koszul-dual-singular-endomorphisms.md) gives

    RHom_C(Z,C)=0,                      REnd_C(Z) ≃ fDf ≃ Λ(u₁,…,u_s),
    |u_i|=1−d_i,                         w=Σ_i(d_i−1),   H⁰Z=S.

Indeed Ze=fDe is contractible; restriction from D is fully faithful and fD is projective representable there. The mixed summand fDe also contracts in the complex Z=fDf⊕fDe. Thus the cohomology degrees and ranks of Z itself are the exterior degrees and ranks, uniformly over fields. The formulas of the first part give, over each field, the full positive extension table, the exact torsionfree order and the finite projective dimension of the regular dual. The classes of the N_n up to projective summands are pairwise distinct: an equivalence of two different shifts of Z in the singular category would make its nonzero bounded self-cohomology periodic. In the degree h=j−i for j>i the one-dimensional class represents the shifted identity of Z; composing these classes adds the distances. All positive extensions in the reverse direction vanish.

There are fixed finite integral lattices N_n and the assertions on projective dimension, regular vanishings and the ranks of the displayed positive groups persist over every nonzero commutative base ring T. To see this take the explicit right C-model for fD from the quotient triangle. Its term in degree zero is fC, and in degree −i for i≥1 it is

    fCe ⊗_ℤ (A/ℤ·1)^(⊗(i−1)) ⊗_ℤ eC.

Use normalized bar differential and multiplication into degree zero. Thus P is already bounded above with finite projective terms over C, finite free over ℤ, and commutes with arbitrary base change. The complexes after base change model precisely fD_T since the relative bar has a split augmentation over the base. The fieldwise exterior ranks are constant in all degrees. The universal coefficient theorem in every degree over every prime field shows integral cohomology is free. Consequently cycles, boundaries and terms split over ℤ degreewise, including in the exact lower tail. The cokernels defining N_n are finite free over ℤ and commute with every base change. The regular-dual calculation applies over T via the same coinduction and the contractible e-summand. The finite resolutions of N_n*, their duals and the transpose computation then commute with T. Their top groups are the character T or the base change of the bottom free group, which remain nonzero.

For ordinary mixed positive groups use the integral relative bar resolution of each lattice N_i and maps into N_j. Each term of this cochain complex is finite free abelian, because the lattices are. In every positive degree its ranks of cohomology over ℚ and the prime fields agree by the mixed formula. Hence the integral positive groups are free and commute with arbitrary base change by the universal coefficient sequence, including degree one. This proves positive self-orthogonality over T. If N_n⊗T had finite projective dimension then it would have finite projective dimension on every residue-field fibre: it and its projective terms are T-flat, so that the base-changed finite resolution stays exact. The fieldwise calculation rules this out. The proof concerning mixed groups over T gives their free-module ranks; the composition identification was made in the fieldwise singular category.
