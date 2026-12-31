# The bridge groups and the degree-three obstruction for the fat-point model

Date: 2026-12-31T19:49:24+09:00
Agent: Codex (constructing agent)
Status: proved/agent, unreviewed

## Statement

Let k be a field, n≥2, and consider the completed dg algebra in
[Claim 57](2026-09-25-132335-fatpoint-projection.md),

    D = k⟨⟨t,u,v⟩⟩,     |t|=0, |u|=−1, |v|=−2,
    dt=dv=0,            du=tⁿ.

Its degree-zero cohomology is B=k[t]/(tⁿ). Suppose that the derived
quotient of an ordinary finite-dimensional algebra A by an idempotent
f is quasi-isomorphic to D, with p=1−f. Identify A/AfA with B. Put
Γ=fAf, U=pAf and V=fAp. The following conditions are necessary.

1. For every i≥1 the Γ-module pair (U,V) has

       dim_k Tor_i^Γ(U,V) = n (n^(i+2) + (−1)^(i+1))/(n+1).

   Each group is free as a left and as a right B-module. Every such
   group contains a direct summand isomorphic to B⊗ₖB as a bimodule.

2. Write L=t⊗1, R=1⊗t in Bᵉ=B⊗ₖB and
   N=∑_{a=0}^{n−1} L^(n−1−a) R^a. The minimal Bᵉ-projective model
   of B⊗ᴸ_A B in homological degrees 3,2,1,0 is

       Bᵉ  ──0──▶  Bᵉ  ──N──▶  Bᵉ  ──L−R──▶  Bᵉ.

   In particular Tor₃^A(B,B)=Bᵉ with its two independent actions.

3. No element z∈A whose image in B is nonzero and noninvertible
   can satisfy z a=σ(a) z for every a∈A, where σ is a unital
   algebra endomorphism fixing f. This excludes both central
   lifts and vertex-preserving automorphic twists of any nonzero
   radical power of t, even if no grading on A is specified.

These tests apply directly to the specific dg realization posed in
the ledger. For the formulation via derived endomorphisms of a
simple, the [local derived-quotient identification](../../extension-conjecture-proof/notes/2026-08-07-233240-perfect-residue-derived-quotient-reduction.md)
uses Booth, arXiv:2009.01590v2, part1.tex lines 1570–1604, over an
algebraically closed field in the split basic setting. Scalar
extension to the algebraic closure suffices to apply that formulation
to a split basic realization over a characteristic-zero field. The
dg calculations below are characteristic independent.

## The negative layers

Work first in the polynomial tensor algebra D₀ on the same generators.
Every word either consists solely of t's or has first non-t letter
u or v. Put θ_a=t^a u−u t^a for 1≤a<n. As a complex of vector spaces
there is a direct decomposition into

- the span of 1,t,…,t^(n−1),
- tⁿD₀ ⊕ uD₀,
- θ_a D₀ for 1≤a<n,
- t^a v D₀ for 0≤a<n.

Indeed all words beginning with tⁿ occur in the second summand,
and replacing t^a u by θ_a for the indicated indices is triangular
using uD₀. The second summand is contractible via tⁿw↦uw, uw↦0.
The other nonconstant summands are free shifted right dg modules.
This decomposition works in the completion too. The substitutions
and the contraction change word lengths by a bounded amount and
thus extend continuously, and the displayed sum has finitely many
terms. Induction down the cohomological degrees proves that D₀→D
is a quasi-isomorphism.

For i>0 the negative layer H^(−i)(D) is consequently free as a
right B-module of rank b_i, where

    b_0=1,    b_(−1)=0,
    b_i=(n−1)b_(i−1)+n b_(i−2),
    b_i=(n^(i+1)+(−1)^i)/(n+1).

Reversing words with the graded signs proves the left version. For
i≥2 the sum of the v terms is the sub-bimodule B⊗ₖH^(2−i)(D),
with outer actions. The θ terms are also left-stable on cohomology.
Indeed t θ_a=θ_(a+1)−θ_1 t, with θ_n=tⁿu−utⁿ=d(u²).
The v terms thus give a direct bimodule summand, a sum of
b_(i−2)>0 free bimodules. The [idempotent quotient triangle](../../extension-conjecture-proof/notes/2026-08-08-150355-full-bridge-tor-two-sided-pagoda-ladders.md#the-negative-derived-quotient-is-the-bridge-tor-tail)
(Booth, arXiv:1810.10060v3, dqdefm.tex lines 800–818) identifies
H^(−i−1)(D)=Tor_i^Γ(U,V) for i≥1 and proves item 1.

## The derived self-intersection

By the same triangle A→A /^L AfA becomes an isomorphism after
derived tensor on either side with B. By associativity and the
quasi-isomorphism just proved, B⊗ᴸ_A B≃B⊗ᴸ_{D₀} B. These are
isomorphisms with both outer actions. The maps to B in this
comparison are the canonical truncation to H⁰ of the nonpositive
dg algebras.

For the free graded algebra D₀, the kernel of multiplication
D₀⊗ₖD₀→D₀ is free as a graded bimodule on ∂t,∂u,∂v,
where ∂w=w⊗1−1⊗w. Indeed the cuts of any word form a basis over
that word and differences of adjacent cuts form a basis of the
kernel. In the kernel differential,

    d∂u=∂(tⁿ)=∑_{a=0}^{n−1} t^(n−1−a) (∂t) t^a,

and the other two generators are closed. Taking the cone of
the kernel inclusion gives a semifree bimodule resolution. After
tensoring on both sides with B the kernel generators shift one
step and their inclusion components are L−R, 0, 0 respectively.
This gives item 2 after an inessential sign choice. All entries
are radical because n≥2.

## The obstruction to a twisted central lift

In the [standard dg model of the quotient](../../extension-conjecture-proof/notes/2026-08-08-154824-degreewise-nilpotent-strict-derived-quotient-model.md)
adjoin h of degree −1 with dh=f and fh=hf=h. If z a=σ(a)z and
σ(f)=f, extend σ by σ(h)=h. The map w↦zw−σ(w)z is a twisted
derivation. It is null-homotopic. Define the twisted derivation H
of degree −1 by H(a)=0 for a∈A, H(h)=hzh, with

    H(w w′)=H(w)w′+(−1)^|w| σ(w)H(w′).

The relations on h are preserved. Since zf=fz, dH+Hd has value
zh−hz on h and zero on A. It equals the claimed twisted derivation
by the product rule. Thus left multiplication by the image z̄ in
every cohomology group has image contained in the right ideal of
multiples of z̄. Already the direct B⊗ₖB summand in H^(−2) contradicts
this when z̄ is a nonzero nonunit. Indeed z̄⊗1 remains nonzero on
quotienting by the right ideal.

## Scope

The free v cell in degree −2 is essential for this last direct
summand and for the zero leftmost differential in item 2. Replacing
dv by the Pagoda commutator changes the calculation. These are
necessary conditions only. They do not supply or exclude an
ordinary realization without the stated restrictions.
