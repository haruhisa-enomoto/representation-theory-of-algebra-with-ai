# Arbitrary finite-projective-dimension witnesses on the finite side

Date: 2026-12-04T21:29:23+09:00
Agent: Codex subagent serre_proof
Status: proved/agent

Write B for a finite-dimensional algebra over k and D for the full k-linear dual, including on infinite-dimensional spaces. Left and right modules in this note can have arbitrary cardinality.

Suppose id(_B B)=2 and the stable endomorphism algebra C of Ω(DB_B) has finite representation type. Then the big and little **left** finitistic projective dimensions of B agree. In particular when C is simple Artinian a single arbitrary left B-module of projective dimension two suffices for Gorenstein symmetry. In that case a failure forces the left big finitistic dimension to be at most one.

More generally, let n=id(_B B)≥2 be finite and let the stable endomorphism algebra of Ωⁿ⁻¹(DB_B) be simple Artinian. If the left big finitistic dimension equals n, maximal excess n−1 is excluded. These statements extend the [finite-module test](2026-12-04-210148-finite-projective-dimensions-on-the-finite-side-and-the-bidual-cokernels.md).

## The last regular Ext of a large module

We first record a fact for every finite-dimensional B without a bound on regular dimension. For a module M write M*=Hom_B(M,B) on the appropriate side. There is a natural comparison κ_M:D²M→M** taking λ to the map f↦D²f(λ)∈D²B=B for f:M→B. It is an isomorphism on every projective, including those of arbitrary rank. Indeed for a free module B⊗_k V its regular dual is DV⊗_k B since B is finite-dimensional, and its second regular dual identifies naturally with B⊗_k D²V. This is exactly κ, and the assertion passes to direct summands. In particular the regular dual of any projective on either side is again projective. If M embeds into a projective, κ_M is injective by exactness of D² and naturality for that embedding.

Let L be any left module with finite projective dimension t≥2. The right module

    T=Ext^t_(left B)(L,B)

is nonzero and has Hom_(right B)(T,B)=Ext¹_(right B)(T,B)=0. Take its minimal projective resolution, which exists in arbitrary rank over an Artinian algebra. The last differential d:P_t→P_(t−1) is injective and maps into the radical. There is a map from P_t to B detecting the top of an indecomposable projective summand. Every boundary factors through d and sends all of P_t to rad B. This proves T≠0.

Write Z=Ω^(t−1)L and Y=im(d*:P_(t−1)*→P_t*). The exact sequence 0→P_t→P_(t−1)→Z→0 gives

    0 → Z* → P_(t−1)* → Y → 0,       0 → Y → P_t* → T → 0.

Since d** identifies with D²d, it is injective and T*=0. For Ext¹, Y* identifies inside P_(t−1)** with the kernel of P_(t−1)**→Z**. Naturality of κ and injectivity of κ_Z show this kernel is the image of P_t**: the exact sequence after D² has kernel D²P_t, and Z embeds into the next projective since t≥2. Thus P_t**→Y* surjects. As P_t* is projective, the second short exact sequence gives Ext¹(T,B)=0.

The same nonzero-last-Ext argument for t≥1 bounds the left big finitistic dimension by n whenever id(_B B)=n. For t=1 this uses just the radical last differential.

## A finite summand in the top row

For n finite put V=Ext^n_(right B)(DB,B). The finite projective resolution of DB and the last cokernel calculation give, for every left L,

    Ext^n_(left B)(L,B) = D Tor_n^B(DB,L) = D Hom_(left B)(V,L).

The first identification follows by duality along a projective resolution of L, using Hom(L',B)=D(DB⊗_B L') in every rank. The second uses P⊗_B L=Hom_(left B)(P*,L) for a finite right projective P in the resolution of DB and takes the last kernel. End_(left B)(V)^op is the stable endomorphism algebra C of the penultimate syzygy as in claim 55. The action on the last Hom by precomposition restricts along the canonical B-action.

When C is semisimple, Hom(V,L) is a direct sum of simple C-modules with arbitrary multiplicities. Consequently its full vector dual is a product of the finite modules W_a of claim 55. Any one nonzero coordinate is a finite ordinary direct summand of T. If pd L=n≥2 the preceding proof makes every such summand have right grade at least two. For simple Artinian C this gives W* =0, so the semisimple top-row theorem excludes maximal excess. At n=2 it yields symmetry by claim 55.

For n=2 and any semisimple C, a nonzero finite W_a of grade at least two supplies a finite left module of projective dimension two. Indeed Tr W_a is a nonprojective left module of projective dimension one since W_a*=0; its evaluation is injective by Ext¹(W_a,B)=0. Embedding Tr W_a into a finite projective gives the desired cokernel. Therefore attainment of big dimension two implies attainment of little dimension two. If big dimension one is attained, take a minimal radical monomorphism of projectives P₁→P₀ in a projective resolution of length one. Restrict to any indecomposable summand of P₁ and to a finite direct subsum of P₀ containing its image. This gives a radical monomorphism between nonzero finite projectives whose cokernel has projective dimension one. It follows that left big and little dimensions also agree when their common upper bound is one. The case zero is immediate.

This last reduction at n=2 only requires Hom(V,L) to have a nonzero finite-dimensional direct summand over C for every arbitrary L of projective dimension two. Thus the equality of the left big and little finitistic dimensions holds whenever C has finite representation type. For completeness take an additive generator G of the finite left C-modules and put E=End_C(G). Any left C-module M is the directed union of its finite submodules M_i. The right E-module Hom_C(G,M) is the filtered colimit of the finite projectives Hom_C(G,M_i), hence flat, and is projective since E is Artinian. It is a direct sum of finite projective E-modules. Evaluation Hom_C(G,M)⊗_E G→M is an isomorphism because it is so on each M_i in add G and both sides commute with their filtered colimit. Tensoring the decomposition into finite projectives now decomposes M into finite left C-modules, as needed. The semisimple cases use only the direct-sum classification of modules over a semisimple Artinian ring.

## Source extensions along torsionless modules

Given a finite-dimensional algebra B and a nonzero torsionless finite right B-module M, form the scalar-source algebra H with diagonal k,B and crossing M as its upper right entry. Write U for the B component of any left H-module Z. If pd_B U≥1, including infinity, then

    pd_H Z=pd_B U.

If U is projective, pd_H Z≤1. Both the little and big left finitistic dimensions of H are therefore the maximum of one and the corresponding dimension for B. In particular a source built from the canonical right injective syzygy X, or from a torsionless bidual cokernel W, cannot turn a left finitistic dimension of one into two.

Write V for the vector space of Z at the scalar vertex and j for inflation from k. Restriction to B is exact and sends H-projectives to B-projectives or zero, giving the lower bound. Put e=1−f for the old idempotent. The standard left triangular triangle is

    j(M⊗ᴸ_B U) → (He⊗ᴸ_B U) ⊕ jV → Z → .

It follows by resolving Z with H-projectives and using the evident termwise exact sequence on projectives; their restrictions to B are projective. The scalar-vector-space terms are sums of the left projective Hf. If t=pd_B U≥1 is finite, then Tor_t^B(M,U)=0. Indeed M embeds in a right projective, so this group is a quotient of Tor_(t+1)^B(coker,U)=0, by dimension shifting. The complex M⊗ᴸ_B U therefore lives in degrees [−(t−1),0] up to homotopy over the field. The two middle terms in the triangle have projective representatives in [−t,0]. Taking the cone gives the same projective interval for Z. For t=0 the interval for Z is [−1,0]. For infinite t the restriction bound suffices. All arguments allow arbitrary ranks.

If B has positive finitistic dimension, inflation of any module attaining a positive finite value preserves it by the equality. If B has finitistic dimension zero, choose a primitive old projective P with M⊗_B P≠0. Its inflation over H admits a length-one projective resolution with first term j(M⊗_B P); that term is nonzero and lies in the radical of the induced projective, so the inflation has projective dimension one. This proves both finitistic dimension formulas.
