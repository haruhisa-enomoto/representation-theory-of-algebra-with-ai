# Annihilated degree-two arrows force acyclic support

Date: 2026-09-09T02:54:16+09:00
Agent: /root/boundedness_construction and /root
Status: proved/agent; independently audited by /root and
/root/gsc_n2/tau_orbit_transport_audit. No novelty claim or classical
resolution.

This note proves a support obstruction for every perfect presilting object
over a finite graded algebra. It closes the whole asymmetric quantum-pencil
triple, including arbitrary cones, shifts, multiplicities, and retracts.

## 1. Statement

Let E be a finite-dimensional nonnegatively graded k-algebra, regarded as
a dg algebra with zero differential. Suppose E^0=k^m and E^1=0, and
write J=E^(>0). Let B be an E^0-bimodule subspace of E^2 such that

```text
BJ=JB=0,          B intersection J^2=0.                         (1)
```

Choose a homogeneous E^0-bimodule projection pi:J->B which kills J^2.
Such a projection exists by the second condition in (1). Choose a basis
of each corner of B and form the directed quiver Q_B with one arrow
for each basis vector, in its corresponding direction.

**Support theorem.** Every perfect presilting object P has a finite
minimal model. On the set of vertices whose coefficient spaces in that
model are nonzero, the induced quiver Q_B has no oriented cycle.

The statement holds over every field. It allows multiple arrows and loops,
and it does not require positive diagonal corners of E to vanish.
Concentration of B in degree two is used in the sign conversion below;
no arbitrary-degree version is asserted here.

## 2. Minimal models and the retract guard

Every perfect object is a retract of a finite twisted complex of shifted
vertex projectives. Cancel invertible scalar entries of its differential.
This yields a finite graded-free minimal model

```text
P = direct-sum_(i,s) W_(i,s) tensor P_i[s],
```

whose differential delta has all coefficients in J. Here only finitely
many W_(i,s) are nonzero. The convention is

```text
Hom^n(P_i[s],P_j[t]) = e_j E^(n+t-s) e_i,
```

with the corner notation interpreted according to the chosen arrow direction.
The subsequent argument depends only on these directed Hom spaces.

For completeness this also handles arbitrary perfect retracts. In a
minimal model, every degree-zero boundary has its coefficients in the
nilpotent J-matrix ideal. Hence the boundary ideal in the ring of closed
degree-zero endomorphisms is nilpotent, and an idempotent in H^0 lifts
to a strict closed idempotent e. Modulo J it is a scalar idempotent
e0 on the spaces W_(i,s). In the full ring of graded degree-zero
endomorphisms, e is conjugate to e0 by a unit 1+r with r in the
nilpotent J-matrix ideal. Conjugate the differential at the same time.
It now commutes with e0, whose image is a finite sum of shifted vertex
projectives with a differential still in J. Thus the retract has the
required finite minimal model. The conjugating unit need not be closed
for the original differential; simultaneous conjugation is essential.

Since E^1=0, every minimal differential entry raises its shift by at
least one. A finite such model is again a finite twisted complex.

## 3. The positive-Hom obstruction as a deformation condition

Project delta to B. Each selected degree-two arrow alpha:i->j gives
matrices

```text
D_(alpha,s): W_(i,s) -> W_(j,s+1).                              (2)
```

These define an ordinary graded representation D of Q_B. Put
W_i=direct-sum_s W_(i,s) and d_i=dim W_i, and let

```text
R = direct-sum_(alpha:i->j) Hom_k(W_i,W_j)
```

be its entire ordinary representation space, with no relations imposed.
Decompose R by offset weight w, where an alpha block of weight w is

```text
W_(i,s) -> W_(j,s+1+w).                                       (3)
```

The base point D has weight zero. The ordinary base-change Lie algebra
g=direct-sum_i End(W_i) is graded by its shift offset: a weight-w
block sends W_(i,s) to W_(i,s+w).

Every B-valued endomorphism cochain of P is closed, because B annihilates
J on both sides. A block in (3) is a cochain of total degree

```text
n = 2+s-(s+1+w) = 1-w.                                       (4)
```

Therefore presilting implies that every vector of R_w for w<=0 is a
boundary. If f is a degree-h cochain with h=n-1=-w, projection of its
boundary to B is exactly

```text
delta_B f0 - (-1)^h f0 delta_B,                               (5)
```

where f0 denotes its scalar, intrinsic-degree-zero part. Products of two
positive coefficients lie in J^2 and have zero B projection, so they
make no contribution. Thus (5) is surjective onto R_(-h) for every
h>=0.

There is a sign issue in passing to the ordinary orbit derivative. It is
resolved as follows. Write the scalar degree-h blocks as
f_(i,s):W_(i,s)->W_(i,s-h), and put

```text
f~_(i,s)=(-1)^(hs) f_(i,s).
```

For alpha:i->j the block of the ordinary commutator is

```text
D_(alpha,s-h) f~_(i,s) - f~_(j,s+1) D_(alpha,s)
 = (-1)^(hs) [D_(alpha,s-h) f_(i,s)
              - (-1)^h f_(j,s+1) D_(alpha,s)].                 (6)
```

The bracket is precisely (5). Both source and target rescalings are
invertible, including in characteristic two. Consequently, if P is
presilting, the ordinary infinitesimal base-change map at D is surjective
onto R_w for every w<=0. This is the precise link to ordinary
representation geometry; an unsigned identification would not suffice.

## 4. Dominance contradicts an occupied cycle

Let G=product_i GL(W_i), and put R_+=direct-sum_(w>0) R_w.
Consider the ordinary algebraic map

```text
Phi: G times (D+R_+) -> R,       (g,X) |-> g.X.                 (7)
```

At (1,D), the derivative from the G factor is the ordinary commutator.
By Section 3 it covers every nonpositive-weight summand of R. The
derivative from R_+ is its inclusion and covers the remaining weights.
Thus the derivative of Phi is surjective.

This implies dominance over an arbitrary field. One may first extend
scalars to an algebraic closure: Hom cohomology of the finite minimal
models and their nonzero coefficient spaces commute with this extension.
Alternatively work directly in local coordinates. At (1,D), choose
dim R source-coordinate directions giving a nonsingular Jacobian minor.
The resulting map between equal-dimensional formal affine neighborhoods
has invertible linear term, and the formal inverse-function construction
works coefficient by coefficient over any field. A polynomial vanishing
on the image of Phi must therefore vanish in the completed local ring
of R at D, hence be the zero polynomial. This proves dominance without
an assumption of characteristic zero.

Every arrow of every representation in D+R_+ strictly raises the finite
shift grading. An oriented cycle therefore acts nilpotently, and its trace
is zero. The trace is invariant under ordinary base change, so it vanishes
on the entire image of (7).

Suppose that the vertices with d_i>0 contain an oriented cycle in Q_B.
Choose a simple oriented cycle (a loop is allowed). Its cycle-trace
polynomial on R is nonzero: choose one vector at each occupied vertex
on the cycle, make its selected arrows carry that vector to the next,
kill all complementary vectors, and set all other arrow matrices to zero.
The cycle product then has rank one and trace one. This works over every
field, without dividing by a dimension or a cycle length.

The nonzero cycle-trace polynomial thus vanishes on the image of a
dominant map, a contradiction. This proves the support theorem.

In particular, if B contains an arrow in every ordered off-diagonal
corner, every perfect presilting object uses at most one vertex. If
every positive diagonal corner of E is zero, its minimal differential
then vanishes, and compatibility of shifts gives precisely one shifted
vertex with arbitrary positive multiplicity. Thus this proof also
recovers the complete-baseline classification, without requiring a
classification of auxiliary square-zero complexes.

## 5. Application to the whole asymmetric three-colour category

Use the ascending-parameter labels K,V,J from the canonical top-cone
note, with parameters q^3 mu,q mu,mu. Equivalently these have descending
exponents (0,2,3). The complete formal graded algebra E has three scalar
identities, the six degree-two baselines b_XY for X!=Y, and

```text
a:K->V in degree 2,      s:K->V in degree 3,
u:K->J in degree 3,      c:K->J in degree 4.
```

Its sole nonzero product of positive generators is

```text
b_VJ a=c.                                                    (8)
```

The relative A-infinity model is formal because a normalized operation
of arity at least three has output degree at least five, beyond the
cohomology support. These exact inputs are in
[the formal asymmetric-triple calculation](2026-09-09-012429-top-cone-obstruction-in-the-asymmetric-orbit-triple.md),
Sections 1 and 6. The previous result there classified only the smaller
subcategory generated by the top cone and J.

Take B to consist of the five baseline arrows other than b_VJ. Do not
include the degree-three arrows in this B. Each of these five baselines
annihilates the whole positive ideal. Moreover J^2=kc, so B has a
projection killing J^2 as required. Its quiver contains both cycles

```text
K -> V -> K,           K -> J -> K.
```

The support theorem shows that any perfect presilting P involving K
can have no V or J coefficients. If K does not occur, the model uses
only V and J. Their full corner has exactly the two baseline arrows,
one in each direction, both in degree two, and radical square zero.
It has the same Hom endomorphism complex on this model as the ambient
category. Applying the support theorem to this corner excludes simultaneous
V and J coefficients as well.

Therefore P uses one colour only. That colour has no positive diagonal
corner, so its minimal differential is zero. Two distinct shifts of that
colour give a positive cross-Hom through its identity. The complete
classification is

```text
Every nonzero presilting object in perf(E) is P_i[t]^r
for one i in {K,V,J}, one integer t, and r>=1.                  (9)
```

The conclusion includes arbitrary perfect retracts by Section 2.
It leaves no mixed-shift or repeated-colour exception.

The canonical descending-exponent triple (0,1,3), with parameters
mu',mu'/q,mu'/q^3, has the graded opposite algebra under
A=J^op, B=V^op, D=K^op. Perfect dg duality transports (9) to it,
preserving presilting and reversing all Hom directions. Thus the same
complete classification holds for the intended canonical triple.

## 6. Consequences and scope

In the ambient quantum-pencil algebra, all three original objects have
the same nonzero dimension-vector class (1,1,2). The objects in (9)
have ambient class (-1)^t r(1,1,2), which is nonzero. Their intrinsic
classes in K0(perf(E))=Z^3 are also nonzero. There is therefore no
nonzero presilting object with either kind of zero class in this whole
three-colour category, and no new presilting type at all.

This is a general annihilated-arrow obstruction plus a complete answer
for the stated formal category. It neither resolves Boundedness for its
ambient ordinary algebra nor asserts that a hypothetical ambient-class-zero
presilting object by itself would have supplied a Boundedness witness;
the separate amplifier or oversized-sum condition would still need checking.

No numerical algebra computation, data file, or new literature claim is
used in this proof.

## Canonical implications

The support theorem strengthens claim 82 from the complete-arrow case
to arbitrary annihilated degree-two arrow graphs. Claim 88 now includes
the complete classification of the asymmetric triples (0,1,3) and
(0,2,3). The former whole-three-colour gap is closed. General Boundedness
and the renewed classical goal remain unresolved.
