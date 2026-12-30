# One-point extensions of local Nakayama algebras

Date: 2026-09-11T08:44:21+09:00
Agent: /root
Status: proved/agent; partial result on the selected conjecture

## Target and source audit

The next freely selected target is Qi Wang's conjecture
`conj:critical-to-strict` in *On bricks of one-point extension algebras*,
[arXiv:2608.00395v1](https://arxiv.org/abs/2608.00395v1). The versioned source
is `references/items/arxiv/2608.00395v1/source/3._main-arxiv-v1.tex`.
Line 106 fixes an algebraically closed field and finite-dimensional right
modules. Lines 1299–1301 state the conjecture:

Let Λ=B[E] be a one-point extension, suppose B is brick-finite, and suppose
there are only finitely many indecomposable B-modules X with Hom_B(E,X)≠0.
If Λ is brick-infinite, must there be a realized strict admissible pair?

Here the visible modules are X1,...,Xt, N_m=⊕ Xi^mi,
h(m)=dim Hom_B(E,N_m), and r(m)=dim End_B(N_m). A strict pair is
(m,l) with `r(m)-1 < l(h(m)-l)`. It is realized if an l-dimensional
subspace L⊂Hom_B(E,N_m) has scalar stabilizer in End_B(N_m).
The definitions occur at lines 145–180 and 645. Such a subspace determines
a mixed brick, and the strict inequality gives infinitely many of the same
dimension. The source proves the numerical condition alone insufficient.

The official arXiv page was checked September 11 and lists only v1. The
settled-conjecture registry and thread records contain no resolution or
allocation of this conjecture. Existing Wang citations concern literature
comparisons with Ringel's filtration work. Both Semantic Scholar and
OpenAlex resolved the source and exhausted their citation lists, reporting
zero citing papers. The responses are preserved in
`data/brick-conjectures/wang-one-point-citation-audit.json`; this establishes
provider coverage, not universal citation coverage or publication priority.

This is union allocation 48 under the broader-brick free-pivot mandate.
All source, parallel-pool and separately allocated-work exclusions persist.
The exact target remains the source's full E-visible-finite scope. The
following complete classification of one family is progress, not a
narrowed completion criterion for the campaign.

## Classification

Let k be algebraically closed, n≥1, B=k[t]/(t^n), and let E be any
finite-dimensional right B-module. Put R_j=B/(t^j) for 1≤j≤n. Then
Λ=B[E] is brick-finite exactly in the following cases:

- E=0, giving exactly two bricks;
- E=R_r with 1≤r≤min(n,3), giving respectively 3, 4, and 6 bricks
  for r=1,2,3.

Every other E gives infinitely many bricks stable for one common integral
weight. They can be chosen of dimension vector (1,1) if E is decomposable,
or (2,4) if E=R_r with r≥4. Coordinates are the new vertex followed by the
old vertex. These families are pairwise Hom-orthogonal. Consequently
Wang's conjecture holds for every local Nakayama base in every
characteristic, with a stable brick family of total dimension at most six
whenever the extension is brick-infinite.

## Reduction to one indecomposable extension module

Every B-module is a sum of the R_j. A B-brick is necessarily the simple R1:
multiplication by the central nilpotent t must vanish on a brick, after
which its endomorphisms are the full matrix ring of its underlying vector
space. Thus B is brick-finite and, being representation-finite, is E-visible
finite for every E.

If E has s≥2 indecomposable summands, counted with multiplicity, then
dim E/Et=s. Killing t in Λ gives the s-arrow Kronecker algebra. Killing
all but two arrows gives a two-arrow Kronecker quotient. Its modules with
dimensions (1,1) and arrow values (1,λ), λ∈k, inflate to pairwise
Hom-orthogonal bricks, stable for weight (1,-1). Equivalently, take
N=R1, l=1: r=1 and h=s, so the pair is strict and realized.

If E=0, Λ=B×k and its only bricks are the two simples. It remains to
consider E=R_r. A presentation of this extension has vertices 0,1, an arrow
a:0→1, a loop t at 1, and relations t^n=0 and at^r=0; the latter is
redundant when r=n. Its dimension is n+r+1.

A mixed module is a triple (N,W,η), where
η:W→Hom_B(R_r,N). On a mixed brick, (t^r on N, 0 on W) is an
endomorphism, since t^rη=0. As it is zero at the new vertex, it is a
noninvertible endomorphism and must be zero. Therefore t^rN=0 for every
mixed brick. The old and new simple bricks satisfy this too. Consequently
all bricks factor through the quotient replacing B by R_r and E by its
regular module R_r. For mixed bricks, η is injective: a nonzero kernel
would give a direct summand at the new vertex.

We can thus identify η with a nonzero subspace L⊂N, with N an R_r-module.
Its endomorphisms are exactly those f∈End_Rr(N) preserving L; the map on
W=L is their restriction. This proves the scalar-stabilizer criterion here
directly.

## The finite cases

Suppose r≤3 and write N=R3^a⊕R2^b⊕R1^c, with absent larger blocks
understood when r<3. Set h=dim N and d=dim End(N). Then

```text
h = 3a+2b+c,
d = 3a²+2b²+c²+4ab+2ac+2bc.
```

If an l-plane L gives a brick, the linear map
`End(N) → Hom_k(L,N/L)`, f↦f|L modulo L, has one-dimensional kernel.
Hence d−1≤l(h−l)≤h²/4, and therefore

```text
3a²+4b²+3c²+4ab+2ac+4bc = 4d−h² ≤ 4.
```

For nonnegative integral a,b,c, the left side is at least
3(a+b+c), so a+b+c≤1. Thus N is a single R_j, with j≤r.
The inequality leaves just the following pairs (j,l):

```text
(1,1),   (2,1),   (3,1),   (3,2),
```

retaining only j≤r. Each gives exactly one mixed brick.
For l=1 a spanning vector must be a unit: otherwise multiplication by
t^(j−1) is a nonzero endomorphism annihilating L (j>1). Units act
transitively on unit lines, so the representative is L=k·1.

For (j,l)=(3,2), a plane contained in tR3 cannot give a brick, again
because a nonzero power of t annihilates it. Normalize a unit in L to 1.
Then L=span(1,u) for a nonzero u∈tR3. If u is a multiple of t²,
multiplication by t² preserves L, so this is not a brick. Otherwise
L=span(1,t+λt²); multiplication by the unit 1−λt sends it to
span(1,t). An endomorphism preserving span(1,t) is scalar, as follows
by applying it first to 1 and then to t. This proves uniqueness and
existence without a geometric orbit argument. Adding the two simples
gives the asserted counts 3,4,6.

## A stable family when r≥4

Take N=R4, with basis 1,t,t²,t³, and let

```text
L_λ = span_k(1, t+λt³),       λ∈k.
```

This is a two-plane in Hom_B(R_r,R4)=R4. The corresponding Λ-module
has dimension vector (2,4). A B-map f:R4→R4 is multiplication by
c0+c1t+c2t²+c3t³. If f(L_λ)⊂L_μ, applying f to 1 gives
c2=0 and c3=μc1. Applying it to t+λt³ then gives c1=0 and
(λ−μ)c0=0. Thus Hom_Λ(M_λ,M_μ)=0 for λ≠μ, and
End_Λ(M_λ)=k. This calculation works in every characteristic.

These bricks are all stable for θ=(2,-1). A submodule with new-vertex
dimension zero has negative weight unless zero. If its new-vertex
dimension is one, its image in R4 contains a vector s+v(t+λt³),
where s,v∈k are not both zero.
For s≠0 that vector generates R4, while for s=0 it generates tR4.
Thus the old-vertex dimension is at least four or three, respectively,
and its weight is strictly negative. New-vertex dimension two forces
the old component to contain 1, hence to be all R4; this is the whole
module. The weight of M_λ is zero, proving stability.

For the source's strict-pair condition, d=dim End_B(R4)=4,
h=dim Hom_B(R_r,R4)=4 and l=2. Thus d−1=3<4=l(h−l), and the
displayed L_λ realize a strict pair. This proves the asserted case
of Wang's conjecture, rather than only an abstract brick family.

## Verification and remaining work

The [QPA record](../../../results/brick-conjectures/local-nakayama-extensions.md)
checks the displayed finite lists and family Hom matrices over GF(2) and
GF(3), including n>r examples. All checks passed. The proof above supplies
the all-characteristic, all-n classification; the finite checks do not
assert completeness or infinitude on their own.

The general target still involves several visible indecomposable types
with nontrivial Hom spaces between them. The inequality remains only a
necessary condition there. The reduction to one Jordan block used above
depends on the explicit positive quadratic form and does not extend to
an arbitrary E-visible category. Possible next work concerns the finite
matrix problem formed by those visible modules, including supports on
which Hom_B(E,-) is faithful. Target selection and pivots remain free.

## Canonical implications

Add the source and the full-scope open target to the broader-brick map,
with this local-Nakayama classification as proved/agent progress. Union
totals become 48 allocations and 34 resolutions (16 positive, 18 negative).
The fresh goal remains active; no full conjecture is resolved here.
