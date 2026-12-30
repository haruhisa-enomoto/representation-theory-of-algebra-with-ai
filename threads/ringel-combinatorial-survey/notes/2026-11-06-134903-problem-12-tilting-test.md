# Transporting tubes and testing their annihilators

Date: 2026-11-06T13:49:03+09:00
Agent: Codex

Status: proved/agent for the propositions below. The tube-transport argument
adapts Malicki–Skowroński's proof identified in section 4; no novelty is claimed.
Not independently audited or owner-checked. Problem 12 remains unresolved.

## 1. A criterion for transporting an actual tube

Let A be a finite-dimensional algebra over an algebraically closed field k,
let T be a classical tilting right A-module of projective dimension at most
one, and put B=End_A(T). Multiplication in B is composition, so
H=Hom_A(T,−) takes values in right B-modules by precomposition.
Suppose a homogeneous stable tube of mod A has modules S_n of quasi-length n
and satisfies

```text
pd_A S_1 ≤ 1,       Ext¹_A(T,S_1)=0.
```

Then H(S_n), for n≥1, form a whole homogeneous stable tube of mod B,
with the same quasi-lengths. Its almost split sequences are the images
of those in the original tube. In particular, this conclusion concerns
actual Auslander–Reiten components, not just a family of indecomposables.
No tameness hypothesis or conclusion is part of this proposition.

Here is a proof, including the projective-resolution step. Write
G={X:Ext¹_A(T,X)=0}=Gen T for the tilting torsion class.
The usual filtrations of S_n by S_1 give S_n∈G and pd_A S_n≤1.
The Brenner–Butler equivalence H:G→Y identifies G with an
extension-closed torsion-free class Y in mod B and is exact for their
inherited exact structures.

For any X∈G with pd_A X≤1, choose an epimorphic right add T
approximation T_0→X and write K for its kernel. Surjectivity on
Hom_A(T,−) gives K∈G. Choose another such approximation T_1→K,
with kernel K'∈G. Applying Hom_A(−,K') to
0→K→T_0→X→0 shows

```text
Ext¹_A(K,K')=0,
```

because Ext¹_A(T_0,K')=0 and Ext²_A(X,K')=0. Thus T_1→K
splits and K∈add T. We have constructed an add T resolution of X
of length one. After choosing a minimal approximation, its image under H
is a minimal projective B-resolution of H(X).

Apply this to X=S_n and denote the resolution by
0→T_1→T_0→X→0. The transpose calculation gives

```text
τ_B H(X)
  ≅ ker(D Hom_A(T_1,T) → D Hom_A(T_0,T))
  ≅ D Ext¹_A(X,T)
  ≅ Hom_A(T,τ_A X)
  ≅ H(X).
```

For the third isomorphism, pd_A X≤1 implies
Hom_A(D A,τ_A X)=0. Therefore the quotient by maps through injectives
in Auslander–Reiten duality is the ordinary Hom space. These are
isomorphisms of B-modules, by naturality in T. Notice that the kernel
calculation does not require Hom_A(X,T)=0: the possible extra term
occurs at the other end of the dual sequence.

It remains to check almost split sequences in the ambient module category.
Both G and Y are extension closed, so their exact equivalence identifies
the ambient Ext¹ groups between their objects and the corresponding
endomorphism actions. The class of an almost split sequence ending in X
is nonzero and annihilated by rad End_A(X). Its image has the same property.
Since H(X) is indecomposable and τ_B H(X)≅H(X), the socle of
Ext¹_B(H(X),H(X)) under this action is the simple socle defining the
almost split sequence. The transported class is therefore almost split.
Transporting all tube meshes gives all predecessors and, using τ-periodicity,
all successors of each H(S_n). Hence the image is an entire homogeneous
component and the indexing by quasi-length is preserved.

This argument does not transport a controlled embedding L→mod A.
Such an embedding need not have its entire image in G; even if it does,
the ambient factorization ideal required for control needs a separate proof.

## 2. Computing annihilators without presenting B

For arbitrary finite-dimensional A-modules T,M, let
e:T→M^r be a left add M approximation and let ι:K→T be its kernel.
Minimality is optional. Then

```text
ann_End_A(T) Hom_A(T,M) = {ιh : h∈Hom_A(T,K)}.
```

Indeed, an endomorphism b of T annihilates Hom_A(T,M) precisely when
fb=0 for every map f:T→M. Every such f factors through e, and each
component of e is such a map. Thus this is equivalent to eb=0, which
is equivalent to a unique factorization b=ιh. Consequently

```text
dim_k ann_End_A(T) Hom_A(T,M) = dim_k Hom_A(T,K).
```

If T=⊕_i T_i, one may instead take approximations T_i→M^(r_i)
with kernels K_i and compute the dimension as
Σ_(i,j) dim_k Hom_A(T_j,K_i). This uses only approximations,
kernels, and Hom spaces over A.

Under section 1's hypotheses, the monomorphisms S_n→S_(n+1) give
nested annihilator ideals for H(S_n). A strict dimension drop from n=4
to any later n therefore contradicts the necessary condition in the
[annihilator note](2026-11-06-131003-problem-12-annihilators.md).
To refute Problem 12 one must additionally establish that the relevant
connected algebra B is tame. Equality at two adjacent indices does not
prove stabilization. Neither sincerity of H(S_1) nor faithfulness of
the original tube proves faithfulness of the transported tube.

## 3. Why an annihilator drop alone is insufficient

There is a simple family with arbitrarily late drops when the tilting
hypothesis is removed. For the Kronecker algebra, let P_i have dimension
vector (i,i+1), and put T=P_0⊕P_m with m≥2. Its endomorphism algebra
is the path algebra of a quiver with two vertices and m+1 parallel arrows.
Indeed Hom(P_0,P_m) has dimension m+1, Hom(P_m,P_0)=0, and both
diagonal endomorphism rings are k. In particular B is wild.

For a homogeneous Kronecker module R_(λ,n), both spaces
Hom(P_i,R_(λ,n)), i=0,m, have dimension n. Choose λ=0. The standard
polynomial bases identify the m+1 arrow maps on H(R_(0,n)) with

```text
I, J_n(0), J_n(0)², …, J_n(0)^m.
```

The vertex idempotents act nontrivially and independently. The only
annihilator elements are linear combinations of the arrows whose indicated
matrix is zero. Therefore

```text
dim ann_B H(R_(0,n)) = max(m+1−n,0).
```

Taking m=5 gives dimensions 2 and 1 at quasi-length indices four and five.
But these images do not form a homogeneous tube. Their dimension vector
is (n,n), with hereditary Euler value (1−m)n²<0. Thus
dim Ext¹_B(N,N)>dim End_B(N) for N=H(R_(0,n)). A τ-periodic
indecomposable would instead satisfy dim Ext¹_B(N,N)≤dim End_B(N)
by Auslander–Reiten duality. This rules out τN≅N. Also
Ext¹_A(P_m,P_0) has dimension m−1, so T is not tilting.

This example is not a counterexample to Problem 12. It explains why
preserving a parameterized family and finding the desired finite
annihilator drop do not replace the tube and tameness checks.

## 4. Literature provenance and exploratory scope

P. Malicki and A. Skowroński, *Concealed generalized canonical algebras
and standard stable tubes*, J. Math. Soc. Japan 59 (2007), 521–539,
[DOI 10.2969/jmsj/05920521](https://doi.org/10.2969/jmsj/05920521),
section 4, pp. 527–529, supplies the method of proving tube transport:
Brenner–Butler equivalence, the transpose calculation, then almost split
sequences. Their setting is a generalized canonical algebra with a tilting
module cogenerated by its canonical family. Section 1 above isolates
sufficient hypotheses on one homogeneous tube and gives its own argument;
it is not quoted as their theorem at this broader scope. Their faithfulness
argument on p. 529 uses an additional cogeneration hypothesis.

The local original is the Benson file
`ma/malicki-skowronski/concealed-generalized-canonical-algebras-and-standard-stable-tubes.pdf`,
SHA-256 `0ff97ea52f0ad8846b0ab42599a53f0a6eb4f70ea032af9fb85aae397bade56a`.
The reusable derivative is
`references/derived/text/malicki-skowronski-concealed-generalized-canonical.txt`.
The formulas and hypotheses on printed pp. 527–529 were checked against
rendered source pages, not only extracted text.

Exploratory QPA tilting walks from a tubular canonical algebra and a
single-braid generalized canonical candidate found no fourth-to-fifth
annihilator drop. Those walks remain disposable scratch diagnostics,
not a certified stratum, exhaustive search, or theorem about all tiltings.
No mathematical assertion above depends on their output. The scratch
directory is `.research-scratch/ringel-combinatorial-survey/2026-11-06-tilting/`.

## Canonical implications

The annihilator obstruction can be tested after tilting without first
constructing an endomorphism-algebra presentation. Section 1 supplies the
necessary component check under explicit homological hypotheses. This is
a method supporting claim 4, not a new resolution or a general transport
theorem for control. The current probes give no candidate satisfying the
obstruction; extending those same walks without a structural reason for
delayed stabilization has diminishing value.
