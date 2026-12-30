# Unfaithful quotients with a bounded nonprojective part in the kernel

Date: 2026-10-26T05:39:37+09:00
Agent: OpenAI coding assistant (/root)
Status: proved/agent; not independently audited or owner-checked

Use finite left modules over an algebraically closed field of arbitrary
characteristic. Assume A is E-finite and brick-discrete, and every nonzero
proper quotient of A is brick-finite. These are the hypotheses available
in a minimal counterexample to finite-size uniqueness. All projective
dimensions, presentations and syzygies below are over A.

For every indecomposable projective P_i there are a finite collection
of modules E and a constant L such that every tau-rigid M with pd M<=1
has an exact sequence

```text
0 -> P_i^a direct-sum E -> M -> V -> 0,               (1)
```

where the kernel and V are tau-rigid of projective dimension at most
one, E belongs to the fixed collection, and V is unfaithful or zero.
The quotient V belongs to the additive closure of the finite collection
of unfaithful indecomposable tau-rigid modules of projective dimension
at most one. If m is the maximum integer with P_i^m embedding in M,
then

```text
0 <= a <= m,       m-a <= L.                          (2)
```

In particular, every sufficiently large indecomposable M in this class
has a nonzero quotient V over one of finitely many proper quotients of A,
while the nonprojective part of the kernel in (1) is uniformly bounded.
This applies separately for each P_i. It does not bound a or the
multiplicities in V.

## 1. One copy beyond a maximal projective embedding

Fix P_i and M, and put r=m+1. There are monomorphisms P_i^m -> M but
no monomorphism P_i^r -> M. By Claim 160, a generic map

```text
f:P_i^r -> M
```

has tau-rigid cokernel Y, and the projective presentation formed by
adding P_i^r to the degree -1 term of a minimal presentation of M is
presilting. Choose f also to have maximum vector-space rank.
Extending an injection P_i^m -> M by zero on one copy shows that

```text
0 < dim K <= dim P_i,       K=ker f.                  (3)
```

Because pd M<=1, the presentation argument in Claim 160 gives

```text
K is isomorphic to Omega^2 Y direct-sum R,
R projective,       Hom_A(R,Y)=0.                     (4)
```

The module Y cannot be faithful. A faithful tau-rigid module has
projective dimension at most one, so its second syzygy in (4) would
vanish; faithfulness would also force R=0. This contradicts (3).
The faithful-tau-rigid assertion is the input already used in
[the original generic-cut note](2026-10-26-033642-generic-projective-cuts-and-finite-quotient-summands.md#4-application-to-the-tau-rigid-module-associated-with-a-large-brick).
It also follows directly by applying the surjectivity of Hom(d,Y)
to a minimal presentation d and an embedding of its projective domain
into a finite sum of copies of the faithful module Y.

Let G_1,...,G_t be the finite collection of unfaithful indecomposable
tau-rigid modules from Claim 160. Thus Y belongs to add G. Decompose

```text
Y=V direct-sum H,
pd V<=1,
H in add {G_j : pd G_j>1}.                            (5)
```

Every G_j in the latter list has nonzero second syzygy. By (3)--(4)
its multiplicity in H is at most dim P_i / dim Omega^2 G_j. Hence H
belongs to a fixed finite list. The projective R also belongs to a
fixed finite list, because dim R<=dim P_i. In particular K itself
has only finitely many possible isomorphism types, though its embedding
in P_i^r is not fixed.

We have proved a four-term presentation

```text
0 -> K -> P_i^r -> M -> V direct-sum H -> 0,          (6)
```

with K nonzero and bounded, H from a fixed finite list, and V
unfaithful tau-rigid of projective dimension at most one. The whole
cokernel is unfaithful; its projective-dimension-at-most-one summand V
therefore is unfaithful as well, unless it is zero.

## 2. A finite offset from a projective ray

We use a general observation, valid without E-finiteness. Let P_i be
an indecomposable projective and let C be a finite subset of K_0(proj A).
For tau-rigid modules N satisfying

```text
g(N)=r[P_i]+c,       r>=0,       c in C,               (7)
```

there is a fixed finite collection of modules E such that

```text
N is isomorphic to P_i^a direct-sum E,
E has no P_i summand.                                (8)
```

Moreover r-a takes only finitely many values. The assertion remains
true if the modules under consideration are restricted to pd N<=1,
in which case all E have that projective-dimension bound.

Here g(N) is the difference of the terms in a minimal projective
presentation. For a tau-rigid module those terms have disjoint
indecomposable projective supports. One can see this directly from
presilting: if an indecomposable projective occurred in both terms,
the map identifying those two summands could not be written as a sum
of maps factoring on either side of the radical differential. This
would give a nonzero positive self-Hom of the two-term complex.

Thus (7) determines the two projective terms by its positive and
negative coordinates. For all sufficiently large r, the degree -1
term Q_1 is fixed for each c, and the degree-zero term has the form

```text
P_i^b direct-sum Q_0',
```

where Q_0' is fixed and b grows with r. The component maps
Q_1 -> P_i span a vector space of dimension at most
h=dim Hom_A(Q_1,P_i). An invertible scalar change of basis among the
b copies of P_i makes all but at most h components of the differential
zero. Its cokernel therefore splits off P_i^(b-h) when b>=h, leaving
a module of uniformly bounded dimension. Remove any further P_i
summands from that remainder to obtain E in (8). The finitely many
smaller r have bounded projective terms and cause no problem.

All the remaining E are tau-rigid. There are finitely many tau-rigid
modules of any bounded dimension: they have open orbits, and each
irreducible component of each of the finitely many relevant module
varieties contains at most one such orbit. Hence the E form a finite
list. Finally

```text
g(E)=c+(r-a)[P_i]
```

shows that r-a takes only finitely many values.

## 3. Removing the part of the quotient of projective dimension at most one

Return to (6). The composite epimorphism M -> Y -> V exists and
pd V<=1. The generic-kernel theorem in Claim 159 allows it to be
replaced by an epimorphism with tau-rigid kernel N. Necessarily
pd N<=1.

Write g for the class of a minimal projective presentation. The
presilting presentation used for f has class g(M)-r[P_i]. Splitting
it into the minimal presentation of Y, its degree -1 projective
summand R[1], and contractible summands gives

```text
g(M)-r[P_i]=g(Y)-[R]=g(V)+g(H)-[R].                  (9)
```

Since N,M,V all have projective dimension at most one, the short
exact sequence 0 -> N -> M -> V -> 0 gives

```text
g(N)=g(M)-g(V)=r[P_i]+g(H)-[R].                      (10)
```

The last two terms range over a finite set, by Section 1. Section 2
therefore gives N=P_i^a direct-sum E for E in a fixed finite list,
proving (1). Since N embeds in M, a<=m=r-1. The finite set of
possible r-a then yields the uniform bound (2).

This step does not require lifting a deformation through H, whose
projective dimension may be infinite. We use H only for its fixed
finite list of presentation classes in (10). The generic-kernel
theorem is applied to V, which has the required projective dimension.

There are finitely many possible nonzero annihilators of nonzero V:
each is the intersection of the annihilators of a subset of the fixed
finite list {G_j : pd G_j<=1}. These intersections are nonzero for
the V arising here, because V is a summand of the unfaithful Y.
Thus these V live over a fixed finite list of brick-finite proper
quotients of A.

If V=0, then M=N=P_i^a direct-sum E. An indecomposable such M is
P_i or an indecomposable member of the fixed list. Its dimension is
bounded. Therefore V!=0 for all sufficiently large indecomposable M.

## 4. Remaining multiplicities

The projective part P_i^a in (1) may still be arbitrarily large, as
may the multiplicities in V. The elementary indecomposable-extension
bound from Claim 159 gives, for an indecomposable M distinct from P_i,

```text
a <= dim Ext^1_A(V,P_i).                             (11)
```

The right side is additive in the still-unbounded multiplicities of
the fixed modules occurring in V. Thus it is not a uniform bound.
Likewise, the finite list of E does not make every extension in (1)
split or place M over a proper quotient. This is the remaining
problem for using the reduction to prove finiteness.

The advantage over the earlier bounded-codimension reduction is that
(1) starts with M itself and controls every nonprojective summand of
its kernel. There is no intervening arbitrary decomposition of a large
submodule. Comparing these reductions for different P_i, or exploiting
generic rigidity within this finite set of extension types, remains
available without asserting that either comparison already gives a bound.

## Canonical implications

Add the direct proper-quotient reduction (1)--(2) as Claim 161 and
replace the current decomposition obstruction in the active route by
the remaining multiplicity problem in (11). Claim 160 remains useful
for arbitrary summand projections and is not subsumed by this reduction;
Claim 159 retains its fixed-quotient kernel theorem and maximal cuts.
Finite-size uniqueness remains open. No module computation, source
download, data output or manuscript edit is used in this proof.
