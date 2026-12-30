# A twenty-dimensional candidate for the simple-quotient boundary

Date: 2026-09-09T23:43:40+09:00
Agent: /root

Status: proved/agent for the local construction; verified-computationally
for the listed F₅ boundary sequences. The global two-middle hypothesis is
open. This is not a counterexample to AUS-047 and adds no resolution.

## Presentation and local calculation

Let k be any field. Use right modules and traversal-order path products.
There are vertices o,a,b. For t∈Z/2, write v₀=a and v₁=b, and set
(d₀,d₁,d₂)=(0,1,1). The old arrows are

    x_(j,t): v_t→v_(t+d_j),       j=0,1,2.

Impose the exterior relations, starting at each old vertex:

    x_(j,t) x_(j,t+d_j)=0,
    x_(i,t) x_(j,t+d_i) + x_(j,t) x_(i,t+d_j)=0     (i<j).

The resulting old algebra B has basis indexed by an initial vertex and
an increasing subset of {0,1,2}, so dim B=16. One can realize this basis
as the Z/2-graded cover of the exterior algebra, with these three degrees;
this also proves independence of the displayed path normal forms.
No assertion about B's entire AR quiver is required for the local argument.

Add u:o→a and w:o→b, with relations

    u x_(0,0)=w x_(1,1),
    u x_(1,0)=u x_(2,0)=w x_(0,1)=w x_(2,1)=0,
    u x_(0,0) x_(j,0)=0                    (j=0,1,2).

Write s=u x_(0,0)=w x_(1,1). Besides e_o, the new paths have basis u,w,s.
For independence, the corresponding right B-module N has basis u,s at a
and w at b, with precisely the actions

    u x_(0,0)=s,     w x_(1,1)=s.

All other arrow actions vanish. These matrices satisfy every old relation.
Thus A=B[N] has dimension 16+1+3=20, with new projective P=(k,N,id).
Its dimension vector is (1,2,1), and rad P=N has vector (0,2,1).

An endomorphism of N has the form

    u↦λu+μs,     w↦λw,     s↦λs.

Hence End_B(N)≅k[ε]/(ε²), and N is indecomposable. The quotient
S=P/rad P=(k,0,0) is simple injective and nonprojective. Its first minimal
projective term is P_a⊕P_b. By
[Claim 17](../CLAIMS.md#17-simple-injective-middle-terms-exclude-noncyclic-local-attachments),
its almost split sequence is

    0→τS→I_a⊕I_b→S→0,

with dimension vectors

    (2,8,8) → (2,4,4) ⊕ (1,4,4) → (1,0,0).

In particular α_A(S)=2, over every field. This gives the desired local
failure with an indecomposable radical. To refute AUS-047 one must still
prove α(A)≤2 for all almost split sequences. None of the finite checks
below establishes that premise.

## Finite verification

The [computation record](../../../results/auslander-questions/two-middle-graded-candidate.md)
links the generator/verifier and
`data/auslander-questions/two-middle-graded-candidate/certificate.json`.
The QPA Python binding, version 0.1.0, verifies the presentation, the
indecomposable radical, and the local almost split sequence over F₅.
It also verifies all three sequences starting at indecomposable
projectives, all three ending at indecomposable injectives, and the
sequence starting at N. Their middle counts are respectively

    (1,1,1), (2,2,2), 2.

This is exactly seven designated boundary sequences, with overlap between
the local S sequence and the injective list. It is not an AR census.
Recorded middle modules include exact arrow matrices. The verifier compares
modules up to isomorphism, rather than requiring identical decomposition
bases or summand ordering. The analytic local calculation above supplies
the all-field assertion; the boundary computations retain only F₅ scope.

The attempted rational-field decomposition was rejected by QPA's
finite-field decomposition routine before a claim was recorded. The
certificate therefore has no rational-field computation entry.

## The remaining global problem

For a one-point extension B[N], let R(Y) denote the coinduced module
(Hom_B(N,Y),Y,evaluation). The standard source formula gives

    τ_A(X)=R(τ_B X)

for a nonprojective old B-module X. Its almost split middle has old
restriction equal to the almost split middle for X over B, and its
framing is injective. Therefore it has no summand supported solely at o,
and its number of summands is at most that of the old middle. In particular,
an α(B)≤2 theorem would control all sequences ending in old modules.
This is an application of Simson–Skowroński, *Elements of the Representation
Theory of Associative Algebras*, volume 3 (2007), XV Theorem 1.6, pp. 10–12;
the existing derivative is
`references/derived/text/simson-skowronski-elements-iii-chapter-xv1.txt`,
lines 950–1099. Original PDF page 26 was visually checked. This conditional application does not supply the missing
global bound for A.

There is also an elementary restriction on the other sequences. If an
almost split sequence ends at M=(V,Y,f) with V≠0, its restriction to B
splits. Indeed the natural map (0,Y,0)→M is not a retraction, so factors
through the almost split epimorphism E→M. Restricting gives a section of
E|_B→Y. Thus the unaccounted-for sequences split on restriction, but may
still have decomposable middle terms over A. No theorem bounding those
middle terms by two has been established here.

Longer disposable translation probes were stopped as their module sizes
increased. The P₀ orbit passed its first two source sequences; the P_b
orbit passed its first two. The subsequent recorded middle dimensions
are not decomposition certificates: the outstanding calculations were
terminated. Extending those paths alone would not certify the global
hypothesis.

The most useful next decision is whether to derive a bound for the
remaining sequences or construct one of them with three middle summands.
A proof that the global hypothesis fails would close this construction
stratum while leaving allocation 43 available for another attack or pivot.

## Canonical implications

Keep the candidate, exact finite checks, and global gap together.
AUS-047 and the renewed goal remain unresolved and active. There are
still 43 allocations and 31 union resolutions. No manuscript is changed.
