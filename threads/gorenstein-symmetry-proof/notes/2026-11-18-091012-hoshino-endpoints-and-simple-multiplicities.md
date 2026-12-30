# Hoshino's endpoint criterion and simple multiplicities in regular Ext

Date: 2026-11-18T09:10:12+09:00
Agent: Codex /root
Status: proved/agent from Hoshino's published endpoint criterion.

Let A be finite-dimensional over any field k, let J=rad A, and let
0→_A A→I⁰→⋯→Iⁿ→0 be a minimal left injective resolution with n≥2.
Suppose id(A_A) is infinite. Among the left simple modules occurring
in the socles of I⁰ through I^(n−2), there is a simple S whose left
injective envelope has infinite projective dimension. For n=2 one
can choose two distinct such simples, one in soc I⁰ and one in soc I².
For each chosen S, its composition multiplicity in the target-left
module Ext^j_right-A(A/J²,A) tends to infinity. Its multiplicity in
Ext^j_right-A(A/J³,A) is positive in every sufficiently large degree.
Consequently, at n=2, an algebra with at most one isomorphism type
of indecomposable left injective of infinite projective dimension
satisfies Gorenstein symmetry.

## The published criterion and the choice of simples

Mitsuo Hoshino, *On self-injective dimensions of artinian rings*,
Tsukuba J. Math. 18 (1994), 1–8, Theorems A and B and the remark
between them, p. 2. The published statements were checked against
the page image in the Benson holding. The original uses left modules
for mod R and starts from id(R_R)≤n. Apply it with R=A^op.
[Journal repository](https://tsukuba.repo.nii.ac.jp/records/16259).
Local derivative: `references/derived/text/hoshino-on-self-injective-dimensions-of-artinian-rings-1994.txt`.

Theorem A says in this orientation that id(A_A) is finite if there
is an m≥1 for which Ext^i_left-A(Ext^m_right-A(−,A),A) vanishes on
all finite right modules for 0≤i≤n−2. By the following remark,
pd I^i<m for all these i is sufficient. Thus under asymmetry at least
one of I⁰ through I^(n−2) has infinite pd. Theorem B says that when
n=2 either pd I⁰<∞ or pd I²<∞ separately suffices for symmetry.
Thus both terms have summands of infinite pd in a counterexample.

Each indecomposable left injective is the envelope I(S) of its
simple socle S. No simple occurs in both soc I⁰ and soc Iⁿ:
soc I⁰=soc(_A A) by essentiality. If S embeds into A, dimension
shifting in 0→S→A→A/S→0 gives Ext^n_left-A(S,A)=0. In a minimal
injective resolution the differentials kill the socles of the
terms, so Hom_left-A(S,Iⁿ)=Ext^n_left-A(S,A). This proves that
the two choices for n=2 are distinct.

## Passing from an individual injective to a multiplicity

Choose a primitive idempotent e with D(eA)=I(S) and put P=eA.
The right projective P has infinite injective dimension by duality.
Let 0→Z_i→U^i→Z_(i+1)→0 be its minimal right injective-envelope
sequences, starting with Z_0=P. Every U^i has right pd at most n
since pd(DA_A)=n, so all Z_i have finite right pd. In fact

    pd Z_i ≥ i      for every i≥1.

Dimension shifting gives Ext^i_right-A(Z_i,P)=Ext¹_right-A(Z_i,Z_(i−1)).
The last group contains the nonsplit envelope sequence in degree i−1.
It cannot split because Z_(i−1) is essential in U^(i−1) and Z_i≠0.

Apply the socle-layer argument of
[claim 80](2026-11-18-084145-the-third-socle-layer-and-regular-ext.md)
to the minimal injective resolution of P. The cokernel formula (1)
and dimension bound (2) there apply to any target. For clarity,
if Ext^i_right-A(A/J³,P)=0, then Z_i is annihilated by J².
All finite-pd modules of this Loewy length have pd bounded by
the constant b in claim 80, so vanishing is impossible for i>b.
For the growth assertion choose an indecomposable summand C_i of
Z_i with pd C_i=pd Z_i. Its dimension tends to infinity by the
[bounded-dimension lemma](2026-09-05-135327-cosyzygy-growth-over-arbitrary-fields.md).
Eventually C_i is nonsimple, and its socle lies in its radical.
Thus dim C_i≤(dim A) dim(C_i/soc C_i). Formula (2) there bounds
dim(C_i/soc C_i) by (dim A) dim Ext^i_right-A(A/J²,P).
This proves the asserted divergence for the individual target P.

For any finite right N the subspace e Ext^i_right-A(N,A) is
Ext^i_right-A(N,eA), since left multiplication by e is a split
projection of right modules. For every finite left module X the
exact functor X↦eX gives dim(eX)=[X:S] dim(eS), because S is
the unique simple type on which e acts nontrivially. This remains
valid over a nonsplitting field: dim(eS) may exceed one.
Taking N=A/J² and A/J³ proves both multiplicity assertions.

## Canonical implications

Claim 82 records the two distinct injectives required at dimension
two and the fixed simple multiplicities forced by their projective
duals. If A has exactly two simple types and any nonzero left
injective has finite projective dimension, the implication
id(_A A)=2 ⇒ id(A_A)=2 follows. For a general algebra neither
endpoint is presently known to have finite projective dimension.
