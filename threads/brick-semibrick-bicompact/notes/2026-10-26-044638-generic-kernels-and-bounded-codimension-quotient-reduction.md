# Generic kernels and a bounded-codimension reduction to proper quotients

Date: 2026-10-26T04:46:38+09:00
Agent: OpenAI coding assistant
Status: proved/agent; not independently audited or owner-checked

Use finite left modules over a finite-dimensional algebra A over an
algebraically closed field of arbitrary characteristic. E-finiteness has
the convention of the ledger. Projective dimensions below are measured
over A, including for modules annihilated by a nonzero ideal.

The generic-cut theorem extends to kernels of epimorphisms onto fixed
modules of projective dimension at most one. Combined with the finite
list of maximal-cut summands, it gives a uniform bounded-codimension
reduction: after removing a bounded quotient, a tau-rigid module still
has a tau-rigid kernel, and a maximal projective cut of that kernel has
its entire remainder annihilated by one nonzero ideal from a finite list.
The intermediate kernel need not be indecomposable. Neither its dimension
nor the multiplicities in the final remainder are bounded by this result.

## 1. Generic quotients with fixed kernel

Assume A is E-finite. Suppose M has an open orbit and there is an exact
sequence

```text
0 -> X -> M -> Y -> 0,       pd Y<=1.                  (1)
```

Then a generic monomorphism X -> M has a tau-rigid cokernel of projective
dimension at most one. No projective-dimension assumption on X or M is
needed for this assertion.

Choose a projective resolution 0 -> Q_1 --d--> Q_0 -> Y -> 0. Pulling
(1) back to Q_0 gives a split extension, so, after choosing its splitting,

```text
M = coker[(u,d):Q_1 -> X direct-sum Q_0]
```

for some u:Q_1 -> X. Vary d through injective maps g:Q_1 -> Q_0 while
keeping u fixed. There is an exact sequence

```text
0 -> X -> M_g -> Y_g -> 0,
M_g=coker(u,g),       Y_g=coker g.
```

These are algebraic families of constant dimension vector; the injections
have constant rank, so their cokernels are vector bundles on the parameter
space and may be locally trivialized. Openness of the orbit of M gives
a nonempty open set of g with M_g isomorphic to M. Claim 35 gives a
dense open set of injective g with Y_g tau-rigid. The intersection supplies
one monomorphism X -> M with the claimed cokernel.

Projective dimension at most one is an open condition on a fixed module
variety: it is equivalent to Ext^2(-,S)=0 for each ordinary simple S,
and these dimensions are upper semicontinuous. Ordinary rigidity is
open as well. On modules of projective dimension at most one it is
equivalent to tau-rigidity. Thus the good monomorphisms form a nonempty
open set in the irreducible monomorphism locus of Hom(X,M), proving
the generic assertion.

This contains the projective-cut theorem as a special case, but also
applies to an open brick whenever the initial quotient in (1) has
projective dimension at most one. It does not assert that arbitrary
quotients of an open brick have that projective dimension.

## 2. Generic kernels with fixed quotient

Assume A is E-finite. Let M be tau-rigid with pd M<=1, and let Y be a
fixed module of projective dimension at most one which is a quotient
of M. Then a generic epimorphism M -> Y has a tau-rigid kernel of
projective dimension at most one.

Start with 0 -> X -> M -> Y -> 0. Its kernel has pd X<=1. Choose
projective resolutions

```text
0 -> P_1 --f--> P_0 -> X -> 0,
0 -> Q_1 --d--> Q_0 -> Y -> 0.
```

Represent the extension by a map Q_1 -> X and lift it to u:Q_1 -> P_0,
using projectivity of Q_1. A horseshoe presentation of M is

```text
       [ f  u ]
P_1+Q_1 -------> P_0+Q_0 -> M -> 0.
       [ 0  d ]
```

Vary f through injective maps g:P_1 -> P_0, fixing u and d. The block
matrix remains injective, and its cokernel M_g fits into

```text
0 -> X_g -> M_g -> Y -> 0,       X_g=coker g.
```

The orbit of M is open because M is rigid. Hence M_g is isomorphic
to M on a nonempty open set containing the original f. Claim 35 makes
X_g tau-rigid on a dense open set. Intersecting the two sets gives an
epimorphism M -> Y with tau-rigid kernel.

Every epimorphism M -> Y has kernel of projective dimension at most
one. Its rigidity is open in this family, so the good epimorphisms are
dense in the irreducible epimorphism locus of Hom(M,Y).

The hypothesis pd Y<=1 is used in the block presentation: its first
syzygy is projective, so the fixed extension class lifts to P_0 and
continues across the entire variation. A general fixed quotient does
not have this property. Module duality gives the corresponding
injective-dimension statements.

## 3. Large multiplicities have a common nonzero annihilator

This elementary observation works over any field. Let D=dim A, let
F_1,...,F_s be a fixed finite list of modules, and suppose

```text
C = direct-sum_j F_j^(m_j)
```

has no nonzero projective submodule. Separate its summands into

```text
Q = direct-sum_(m_j<D) F_j^(m_j),
V = direct-sum_(m_j>=D) F_j^(m_j),
H = direct-sum_(m_j>=D) F_j.
```

Then Q belongs to a finite list and

```text
dim Q <= K := (D-1) sum_j dim F_j.                     (2)
```

If H is nonzero, its annihilator I is a nonzero proper ideal, IV=0,
and no nonzero projective embeds in any object of add H or in any
finite sum of copies of V. There are at most 2^s possibilities for I.

To prove the stronger projective assertion, suppose an indecomposable
projective P embeds in H^r. Among the r component maps P -> H, one
can choose at most dim P maps with common kernel zero: start with P
as the common kernel and choose a component reducing it at each step.
Thus P embeds in H^D. But H^D is a direct summand of C, contrary to
the hypothesis on C. The same argument applies to any finite sum of
copies of V, since it lies in add H.

If H were faithful, evaluation on a basis of H would embed A into a
finite sum of copies of H, contradicting that assertion. Therefore
I=ann H is nonzero; it is proper since H is nonzero. In fact, for
each indecomposable projective Ae_i one has I e_i!=0: otherwise the
evaluation maps Ae_i -> H would separate its points and embed it in
a finite sum of copies of H. This additional statement concerns the
chosen left-module convention.

## 4. Removing the bounded quotient while retaining rigidity

Assume now that A is E-finite and brick-discrete, and every nonzero
proper quotient is brick-finite. Let F_1,...,F_s be the finite collection
of indecomposable tau-rigid modules of projective dimension at most one
with no nonzero projective submodule from Claim 159.

There are a constant K, a finite set of modules Q, and a finite set
of nonzero proper ideals I such that every tau-rigid M with pd M<=1
has exact sequences

```text
0 -> N -> M -> Q -> 0,       dim Q<=K,
0 -> P -> N -> V -> 0,                                (3)
```

with the following properties:

- N,Q,V are tau-rigid of projective dimension at most one;
- P is a projective submodule of maximum possible dimension in both
  M and N;
- either V=0, or IV=0 for one of the listed nonzero proper ideals I;
- no nonzero projective embeds in any finite sum of copies of V.

Take a maximal projective cut 0 -> P -> M -> C -> 0 with C tau-rigid
and in add of the fixed list, as supplied by Claim 159. Apply Section 3
to C=Q direct-sum V. Each of Q and V is a summand of C, so is
tau-rigid of projective dimension at most one.

The initial composite epimorphism M -> Q may have a nonrigid kernel.
Section 2 supplies a nonempty open set of epimorphisms M -> Q with
rigid kernel. We must arrange that the full quotient C is retained.

In Hom(M,Q direct-sum V), consider the epimorphisms whose kernels are
isomorphic to P. This is a nonempty open subset: the kernels form
a vector-bundle family on the epimorphism locus, and the orbit of the
projective module P is open. Its image under the linear projection

```text
Hom(M,Q direct-sum V) -> Hom(M,Q)
```

is nonempty and open, and consists of epimorphisms. Intersect it with
the good set from Section 2. Choose an epimorphism phi:M -> Q in
the intersection, and an extension psi:M -> Q direct-sum V with
kernel isomorphic to P. Then N=ker phi is tau-rigid and the restriction
of the V-component of psi gives 0 -> P -> N -> V -> 0. This proves
(3). Maximality of P in N follows from N being a submodule of M.

The case Q=0 is included: N=M and the original maximal cut suffices.
If V=0, then N=P. The finite list of Q and bound K are given by (2),
and the nonzero ideals are annihilators of the possible nonempty H.

## 5. What an unbounded indecomposable family must retain

For indecomposable M, the case V=0 in (3) has bounded dimension.
More generally, fix Q and suppose an exact sequence has form

```text
0 -> direct-sum_j Z_j^(a_j) -> M -> Q -> 0,
```

where the Z_j are pairwise nonisomorphic indecomposables. If M is
indecomposable and is not Z_j itself, then

```text
a_j <= dim_k Ext^1_A(Q,Z_j).                           (4)
```

Indeed, the components of its extension class in Ext^1(Q,Z_j)^(a_j)
must be linearly independent over k. Otherwise an invertible scalar
change of basis among those copies makes one component zero. The
extension then has Z_j as a direct summand of M, a contradiction.
If M=Z_j, its dimension is already bounded when Z_j is fixed.

Apply (4) first to the finitely many indecomposable projectives and
the finite set of Q. If V=0, it bounds dim M. Thus all sufficiently
large indecomposable M in (3) have V!=0 and a nonzero annihilator I.
Their V are modules over a fixed finite list of brick-finite proper
quotients A/I.

Also, an infinite family of pairwise nonisomorphic indecomposable M
in (3) cannot have all the indecomposable summands of N in a fixed
finite list. Formula (4) would bound all their multiplicities, hence
dim M; there are only finitely many tau-rigid modules of bounded
dimension, since their open orbits occupy distinct irreducible
components of finitely many module varieties. Consequently unbounded
indecomposable summands persist in these tau-rigid kernels.

This is not yet an iteration giving a dimension bound. A kernel N
can be decomposable, and (4) grows with the varying summand Z_j.
Nor has the maximal projective submodule P been made invariant under
the projections onto the summands of N. Therefore the condition IV=0
has not been transferred to maximal cuts of each large summand.
Brick-finiteness of A/I does not bound arbitrary modules V over it.
These are the remaining obligations for using (3) in the full proof.

## Canonical implications

Strengthen Claim 159 with generic kernels and quotients and the
bounded-codimension reduction (3). The earlier fixed finite collection
and elementary-cut criterion remain inputs at their recorded provenance.
No other catalog claim is subsumed, and finite-size uniqueness remains
open. No module computation, data output, new literature source, or
manuscript edit is used in this proof.
