# E-tame generic grains yield bounded-dimension brick families

Date: 2026-09-23T21:08:46+09:00
Agent: /root
Status: proved/agent

## Statement

Let A be a finite-dimensional algebra over an algebraically closed field
of arbitrary characteristic. A is E-tame if the generic two-presentation
invariant E(theta,theta) vanishes for every integral projective
Grothendieck class theta. This does not require every such theta to have
a rigid representative; the latter condition is E-finiteness.

**Theorem.** If A is E-tame and admits a generic grain N, then mod A
contains infinitely many pairwise Hom-orthogonal bricks of one fixed
dimension. No commutativity or central-finiteness assumption on End_A N
is required. It is enough that the faithful quotient A/Ann_A N be E-tame.

For basic A put B=A/Ann_A N, D=dim_k B and m=length_(End_A N) N.
The common dimension can be chosen at most D^2 m.

The existence conclusion also holds if A is E-tame and has an infinite
grain with no dense chain of pp-definable subgroups, by the
[generic-extraction extension](2026-09-23-205335-scattered-pp-subgroups-in-a-grain-force-generic-extraction.md).
This includes an infinite Sigma-pure-injective grain.

## Proof

The [Euler-functional theorem](2026-09-23-203811-endofinite-cogen-rigidity-produces-an-integral-missing-weight.md)
provides an integral nonrigid weight theta over B. E-tameness passes to
quotients, so B is E-tame whenever A is. Pfeifer's theorem says that an
E-tame algebra which is not E-finite has infinitely many bricks of one
fixed dimension, indeed stable modules for a common integral weight.
Inflation from B to A preserves dimensions and Hom spaces. This proves
the existence conclusion.

Here is the quantitative argument, also making the use of Pfeifer's
proof explicit. Let S_i and P_i be the simple B-modules and their
indecomposable projective covers. Write P_1(i) for the projective cover
of rad P_i. In the integral weight supplied by the Euler theorem,

```text
theta_i = length_E Ext^1_B(S_i,N) - length_E Hom_B(S_i,N),
E = End_B N.
```

The first Ext group is a subquotient of Hom_B(P_1(i),N). Since B is
basic, the total number of indecomposable summands of all P_1(i),
counting multiplicities, is at most dim_k(rad B). Moreover
length_E Hom_B(P_j,N)=length_E e_j N <= m. Therefore

```text
sum_i max(theta_i,0) <= m dim_k(rad B).                         (1)
```

For the presentation space of theta, take positive projective term
P_0(theta)=sum_i P_i^(max(theta_i,0)). The cokernels of general
presentations give a generically tau-reduced irreducible component Z.
As theta is nonrigid, its parameter count c_B(Z) is positive. E-tameness
gives generic Hom_B(V,tau W)=0 for independently general V,W in Z.
These are precisely the hypotheses of Pfeifer's final lemma.

That lemma constructs infinitely many pairwise Hom-orthogonal stable
modules X_i, each a quotient of a module V_i in Z. Hence

```text
dim_k X_i <= dim_k V_i <= dim_k P_0(theta)
          <= (max_j dim_k P_j) m dim_k(rad B) <= D^2 m.         (2)
```

There are only finitely many dimension vectors within this bound, so an
infinite subfamily has one fixed dimension vector. This proves the
stated bound. The argument uses lengths over the possibly noncommutative
ring E only in (1); it does not specialize a representation over E to k.

## Source audit

Calvin Pfeifer, *Remarks on tau-tilted versions of the second
Brauer--Thrall Conjecture*, arXiv:2308.09576v1, source
`taubrauerthrall.tex`:

- Lines 209--216 fix algebraically closed fields and left modules with
  no characteristic restriction.
- Lines 154--173 state the main theorem, including the E-tame implication.
- Lines 597--656 identify nonrigid integral classes with generically
  tau-reduced components having a positive parameter count, using the
  cokernel construction of Plamondon.
- Lines 778--823 identify E-tameness with generic two-module tau-Hom
  vanishing on these components.
- Lines 984--1092, especially the final lemma and its proof, construct
  the pairwise Hom-orthogonal stable quotients and give the needed
  bound by the dimensions of modules in Z.

The current arXiv history was checked on September 23; v1 is its only
listed version. The published paper is Bulletin of the London
Mathematical Society 57 (2025), 1568--1583,
DOI [10.1112/blms.70048](https://doi.org/10.1112/blms.70048).
The argument above was checked against the versioned TeX source.

E-tameness passing to B is Asai--Iyama, *Semistable torsion classes and
canonical decompositions in Grothendieck groups*, arXiv:2112.14908v3,
`arxiv-source.tex`, lines 2197--2217.

## Canonical implications

The generic-grain route now reaches the non-stable fixed-dimension
brick conclusion under E-tameness. The extra hypothesis is on A or the
faithful quotient, not on the endomorphism division ring of the grain.
The unrestricted theorem still supplies only a missing integral weight
and an infinite semibrick. Existence of an appropriate infinite grain
under the residual hypotheses remains open, so this is not a complete
resolution of brick BT2 or of the full generic-brick conjecture.
