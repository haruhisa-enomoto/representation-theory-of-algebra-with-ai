Date: 2026-09-07T21:43:52+09:00
Agent: Codex
Status: proved/agent; the general-product and full basis problems remain open

# Global endpoint normalization on primitive characters

## 1. The conclusion and its scope

Let A0=kP be the categorical companion over algebraically closed k,
in any characteristic. Fix a primitive character chi in its integer
weight dual, and take the disjoint cyclic return corners of that
character from
[the primitive-return theorem](2026-09-07-202807-primitive-returns-cyclic-corners-and-forest-reduction.md).
Every vertex of character chi with N_x>=3 belongs to one such
corner. Write d=chi(g)>0 and let A' be a positive filtered form
with grading A0.

There are compatible normed path bases on the internal cyclic
corners, with local cycle generators r_x, for which every whole
bitransit Hom space between these corners satisfies exactly

```text
f_xy r_y = r_x f_xy.                                  (1)
```

Here bitransit means cyclic under both endpoint rings. The assertion
holds for the whole original vertex sets of the corners, at every
order. It uses no choice of a single transversal detecting every
Hom at its full length. Distinct primitive characters can be treated
independently, since their return corners are disjoint.

The construction is by finite truncated-series changes with leading
coefficient one. It works over the polynomial one-parameter mesh
families, with changes equal to the identity at parameter zero.
Consequently every positive first-order characteristic-two Hochschild
class admits a representative whose products involving an endpoint
endomorphism retain their exact graded formulas. This includes the
unequal-power and one-sided actions by the earlier endpoint theorem.

We do not yet normalize products between arbitrary cross Hom spaces,
prove the nonvanishing of every middle-family marking, or construct
the full normed basis of the original algebra.

## 2. The graph at a given Hom length

Initially normalize the internal cyclic path bases. For a whole
bitransit Hom of length l write its endpoint transport as

```text
f_xy r_y = psi_xy(r_x) f_xy,
psi_xy(t)=t+sum_(2<=j<l) lambda_(xy,j) t^j mod t^l.     (2)
```

The [nested-support theorem](2026-09-07-212937-nested-supports-and-transport-between-cyclic-corners.md),
Section 6, proves that each coefficient, at the lengths detecting
it, depends only on the ordered pair of cyclic corners S,T.
Denote it lambda_(ST,j).

For h>=3 let G_h have one vertex per cyclic corner in the
chosen collection, and an edge S->T, S!=T, if some whole
bitransit Hom from S to T has length at least h. There is
at most one edge for an ordered pair; its underlying Hom may
be represented at many pairs of original vertices.

The graph has no directed cycles. Indeed, choose any high root
in every corner, meaning a vertex with N>=3. A bitransit map
f:x->y of length at least three stays nonzero after changing
both endpoints to arbitrary such roots. If a:p->x and b:x->p
are primitive internal factors, and c:y->q and e:q->y are
primitive internal factors at the other end, then

```text
b (a f c) e = rho_x f rho_y = rho_x^2 f != 0.          (3)
```

Hence a f c!=0. If an endpoint already is the chosen root,
omit that factor pair; the same argument then uses at most
one radical action. Thus every edge of G_h gives an oriented
path between its roots in the ordinary quiver of their full
corner. That quiver has one loop at every root and an oriented
forest of nonloop arrows. A directed cycle in G_h would give
a directed closed walk in the forest, which is impossible.

## 3. Additivity when a deep path passes through another corner

Fix j>=2 and put h=j+1. Suppose the coefficients of degrees
2,...,j-1 in (2) have already been made zero everywhere they
are detectable. Set lambda_ST=lambda_(ST,j) on the edges of G_h.

Retain one high root from each corner. If a whole bitransit Hom
from the root of S to that of T has length at least h, the
path normal form of
[the forest-corner theorem](2026-09-07-210501-endpoint-and-ray-normalization-in-forest-corners.md),
Section 3, represents its top generator by the unique bare
ordinary nonloop path. All arrows on that path are two-sided.
Every prefix and suffix is likewise a whole bitransit generator,
of length at least h: its (h-1)st endpoint power cannot vanish
before a nonzero such power of the whole path.

If the root of R is an intermediate vertex of this path, the
two graded whole generators therefore multiply to the whole
generator from S to T. In A' their lifts multiply to a unit
times that whole generator. The unit cancels when comparing
endpoint actions, giving, at the relevant truncation,

```text
psi_ST = psi_RT composed with psi_SR.
```

Since all lower nonlinear coefficients are zero, this implies

```text
lambda_ST = lambda_SR + lambda_RT.                    (4)
```

Changing every cycle generator in S by
r_x -> r_x+b_S r_x^j preserves its internal normed path basis.
The same source computes the compatible unit change of one
cyclic arrow. To degree j the transport coefficients change by

```text
lambda_ST -> lambda_ST+b_T-b_S.                       (5)
```

Lower coefficients stay zero. These facts are valid in every
characteristic; only addition and truncated-series substitution occur.

## 4. A source and its branches

We prove that numbers b_S can make every coefficient in G_h
zero. The proof is by induction on the number of corners, and
applies to every subcollection of them with their whole original
Hom spaces. Choose a source S of the acyclic graph G_h.

Choose its root s with largest outgoing support O_h(s).
For each other corner T choose a root t with largest incoming
support I_h(t). Such roots exist by the nested-support theorem,
Section 5. If the relevant support is empty, any high root will
do. Let Q be the ordinary oriented forest on these roots.

These choices have two useful properties.

First, for every edge S->T of G_h, the actual Hom A0(s,t)
is bitransit of length at least h. To see this, start with
an original witness x->y of that edge. The maximal incoming
support at t includes x, and then the maximal outgoing support
at s includes t.

Second, for every other edge U->V of G_h, the actual root
Hom A0(u,v) is bitransit of length at least h-1. The maximal
incoming root v receives a length-at-least-h bitransit map from
some original vertex w of U. Changing its source to u loses
at most one layer by Section 2 of the nested-support theorem.
In particular its length is at least two. Its bare path in Q
therefore has only two-sided arrows, and every prefix and suffix
is bitransit of length at least h-1.

We next show that this latter path, for U,V different from S,
cannot pass through s. Suppose it did. Its prefix A0(u,s)
is bitransit of length at least h-1>=2. Use the original
w in U with A0(w,v) bitransit of length at least h. There
is still a nonzero map w->s. If w!=u, compose the prefix
with the internal primitive factor a:w->u. Its reverse b:u->w
has b a=rho_u, whose action on the prefix is nonzero, so
the composed map cannot vanish. The case w=u is immediate.

There is also a nonzero suffix s->v. Retain just the three
high roots w,s,v. Their ordinary nonloop graph is a forest,
so the nonzero paths w->s and s->v put s on the unique
oriented path from w to v. But the whole Hom w->v is
bitransit of length at least h. Its path normal form forces
the prefix w->s to be bitransit of length at least h.
This would be an edge U->S of G_h, contrary to the source
choice. We have proved

```text
Every edge of G_h with endpoints different from S
is represented in Q by a path avoiding s.              (6)
```

It follows that different branches of Q-s which contain outgoing
neighbors of S lie in different weakly connected components of
G_h-S. Any edge path in G_h-S stays within one component of
Q-s by (6), and therefore cannot connect two of its branches.

Within one branch containing a neighbor T of S, let R be the
first ordinary vertex after s on the path to t. The first
property above and Section 3 show that S->R and, if R!=T,
R->T are edges of G_h, with

```text
lambda_ST = lambda_SR+lambda_RT.                      (7)
```

The vertex R is the same for every outgoing neighbor in that
branch. It need not have been an initially chosen witness of
any edge: its deep prefix makes it an actual vertex of G_h.

## 5. Inductive solution of all coefficients at one degree

Apply the induction hypothesis to the collection of corners other
than S. It makes every coefficient on G_h-S zero. Equations
(4) and (7) remain valid after those changes, because vertex
differences preserve them. Consequently all coefficients lambda_ST
for outgoing neighbors in one branch of Q-s are the same,
namely lambda_SR for its first vertex R.

By (6), different such branches belong to different weakly
connected components of G_h-S. Add one further common change
b=-lambda_SR at every vertex of the component containing that
branch, and take the additional b_S to be zero. There is at
most one branch to prescribe a value in each component. A common
change leaves every coefficient internal to that component zero,
and (5) now makes every coefficient on S->T zero as well.
There are no incoming edges at S. Components with no neighbor
of S require no change.

This completes the induction, including isolated vertices. It uses
neither a guessed simultaneous maximal root nor a claim that all
original Hom lengths survive a fixed transversal. The one-layer
bound and the source property are exactly what prove (6).

## 6. Finite normalization at all orders

Start with j=2. Section 5 makes the quadratic transport coefficients
zero wherever the Hom length is at least three. For j=3,4,...
repeat with h=j+1. All lower coefficients stay zero by (5).
There is a finite maximum Hom length, so the process terminates.
Every bitransit endpoint transport on the chosen corners is then
the identity series at its full annihilator length, proving (1).

The internal normed path bases remain compatible throughout: each
change is one common series h_S(t)=t+b_S t^j, truncated at the
local nilpotence lengths, applied to the cycles in S by adjusting
one internal cyclic arrow. Vertices with shorter local rings just
receive the corresponding truncation. The map h_S has a finite
compositional inverse since its leading coefficient is one.

Endpoint Hom spaces of length at most two have no nonlinear
transport term. This covers in particular any vertices of S with
N_x=2 that were not used as high roots. All bitransit spaces
between the original vertex sets of the corners are therefore
normalized, not only those used at a particular induction step.

Different primitive characters give disjoint groups of cyclic
corners. A bitransit Hom of length at least two has equal
endpoint characters, so the constructions for different characters
impose no competing bitransit transport condition. They can be
performed simultaneously. Unequal-power socle actions are unchanged
by the higher generator terms, as already proved in the
[endpoint-action restriction](2026-09-07-195534-unequal-endpoint-actions-land-in-the-socle.md),
Section 5.

## 7. Polynomial families and first-order characteristic-two classes

For the first-order application, use the free polynomial family
A_Gamma,T from
[the projective-support theorem](2026-09-07-190740-positive-hochschild-classes-and-projective-loop-support.md),
with graded fibre A0 at T=0. Every scalar fibre is an established
positive filtered form with the same whole ray chains. All the
normalizations above can be performed over k[T], equal to the
identity on the chosen graded basis at T=0. Use the compatible
weight grading of this family and homogeneous path lifts throughout.

Here are the relevant algebraic details. The internal cyclic path
lifts give free power bases over k[T] by their prescribed leading
values and the finite filtration. Their monomial zero relations
hold because the relevant endpoint filtration pieces are zero.
Each whole bitransit Hom likewise has a free endpoint-power basis:
its leading powers are its graded basis, and the next power is
in a zero filtration piece. Expanding the other endpoint action
in that basis gives its truncated transport with polynomial
coefficients. All inverses of leading-one truncated series are
polynomial finite recursions.

The zero weak actions and the transport equalities are identities
over k[T]: they hold in every scalar fibre and their coefficients
are polynomials over the infinite field k. Alternatively the
whole-generator cancellations take place directly in the free
truncated-polynomial modules. The graphs, root choices and branches
used in Sections 2–5 depend only on A0. Their coefficient changes
are sums and differences of polynomial transport coefficients.
Thus no division by T or any nonconstant polynomial is needed.
At T=0 every initial transport is already the identity, so every
chosen change specializes to the identity there.

Now work in characteristic two. The positive Hochschild theorem
identifies every positive class with a linear combination of the
individual residual mesh directions. For such a direction of
weight chi_Gamma, the endpoint-action restriction, Section 6,
had reduced all possible first-order endpoint corrections to

```text
f_xy r_y=r_x f_xy+T lambda_xy r_x^2 f_xy,
c_x=c_y=chi_Gamma,
dim A0(x,y)>=3.                                       (8)
```

The character chi_Gamma is primitive. All endpoints in (8)
belong to its cyclic return corners, so the preceding polynomial
normalization removes (8). Its derivative at T=0 is an ordinary
positive change of the ray-labelled vector-space basis, and hence
changes the Hochschild cocycle by a coboundary. Only the j=2
step can contribute to this derivative for the homogeneous residual
direction; the construction respects its parameter and ray weights.

The local rings already have exact power bases. Zero, one-sided,
and unequal-power endpoint actions have their exact formulas by
the endpoint-action restriction; rechoosing the primary power bases
with the normalized generators preserves those conclusions. We
therefore obtain a representative of each positive characteristic-two
class which vanishes on every composable pair having an endpoint
endomorphism as one factor. By linearity the same holds for any
positive class, not just one residual basis vector. Identity factors
are included through the usual vertex normalization.

This settles the endpoint part of the first-order conversion.
It does not yet say that the cocycle vanishes on every nonzero
P-product of two general cross maps, nor that its zero-P-product
coefficients are one of the integrated middle cocycles.

## Canonical implications

All nonlinear endpoint transport on equal-primitive-character cyclic
corners is simultaneously trivialized, at every order and on their
original vertex sets. The proof combines nested incoming and outgoing
supports with a source induction in a selected ordinary forest;
it does not assume that one root has both maximal properties.
The normalization works in the actual one-parameter polynomial
families and solves all positive first-order characteristic-two
endpoint actions up to Hochschild coboundary. General cross products,
middle-family nonvanishing, and the full normed-basis goal remain open.
