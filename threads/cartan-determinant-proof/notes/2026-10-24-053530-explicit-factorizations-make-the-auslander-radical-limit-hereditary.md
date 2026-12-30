# Explicit q1 factorizations make the A4 radical limit hereditary

Date: 2026-10-24T05:35:30+09:00
Agent: /root/field_reductions; /root (hereditary-limit deduction), using /root/graded_realization's j2 result
Status: proved/agent; not independently audited or owner-checked.

Let A=Aus(k[t]/(t^4)), over any field k. We construct pairwise
nonisomorphic indecomposables Y(n), n>=1, through each of which the
fixed map q1:P2->P1 factors. Consequently q1 belongs to the ambient
infinite radical. Together with the already constructed infinite-
radical maps j2 and q3, this proves that the ambient graded projective
corner B_infinity is hereditary, of global dimension exactly one.

This resolves the global-dimension question for this candidate. It
does not determine whether j1 and q2 have finite or infinite radical
depth, which decides the exact subquiver of its hereditary limit.

## 1. Conventions and the factorization lemma

Use right modules over the doubled-line presentation

    ai:i->i+1,       bi:i+1->i,       1<=i<=3,

with relations in traversal order

    a1 b1=0,       b1 a1=a2 b2,       b2 a2=a3 b3.

Write Pi=ei A. The projective P1 has dimension vector (1,1,1,1),
each ai acts as the identity, and every bi acts as zero. Under
Hom(P2,P1)=P1 e2, the map q1 corresponds to a1, the basis vector
at vertex 2. The maps ji:Pi->P_(i+1) and qi:P_(i+1)->Pi agree with
the usual inclusion and quotient maps between k[t]/(t^i).

We use the following elementary criterion. Suppose a fixed morphism
f:M->N, with M indecomposable, factors through each of infinitely
many pairwise nonisomorphic indecomposable modules X. Then f lies in
rad_modA^infinity(M,N).

Indeed, for every r only finitely many indecomposables X satisfy
Hom(M,X) != rad^r(M,X). Starting with a left almost split map out of
M, and repeating at its finitely many indecomposable target summands,
produces the required finite list of possible endpoints before step r.
If X lies outside this list, every map M->X successively factors
through r radical maps. Choose such an X from the infinite family.
A factorization M->X->N then puts f in rad^r(M,N). Since r was
arbitrary, the criterion follows. For an indecomposable injective,
its quotient by its socle serves as the left almost split map, so
the endpoint construction also covers injective sources.

## 2. A new family of dimension 7n

Let U=k^n, let J be a single nilpotent Jordan block, and put R=J-I.
For example take a basis e1,...,en with J(ei)=e_(i+1) for i<n and
J(en)=0. Define Y=Y(n) by

    Y1=U,
    Y2=U_C direct_sum U_G,
    Y3=U_V direct_sum U_W,
    Y4=U_E direct_sum U_H.

The arrow maps are

    a1(u)       = (0,u),
    b1(c,g)     = c,
    a2(c,g)     = (c,0),
    b2(u,w)     = (0,u),
    a3(u,w)     = (0,u+R w),
    b3(e,h)     = (e,e).

The composite a1 b1 is zero. Both composites b1 a1 and a2 b2
send (c,g) to (0,c). Both composites b2 a2 and a3 b3 are zero.
Thus Y is an A-module, with

    dim Y=(n,2n,2n,2n),       dim_k Y=7n.

### Indecomposability

Give A the grading deg ai=0, deg bi=1, and give the summands of Y
the degrees

    Y1: degree 3;
    Y2: C in degree 2, G in degree 3;
    Y3: V and W both in degree 2;
    Y4: E in degree 1, H in degree 2.

All arrow maps have the required degrees. Decompose End_A(Y) by
homogeneous degree.

There is no negative-degree endomorphism. In degree -1 the only
possible components are G->C at vertex 2 and H->E at vertex 4.
The first vanishes by commuting with a1. The second vanishes by
commuting with a3, since a3 maps Y3 onto H and there is no degree
-1 component at vertex 3. Smaller degrees have no possible component.

For a degree-zero endomorphism, commuting with a1 and b1 makes
the components on Y1,C,G a common T. Commuting with a2 and b2
then makes its component on Y3 equal to diag(T,S). The equation
for b3, whose image is the diagonal {(e,e)}, forces S=T and the
component on E to equal T. The equation for a3 forces the
component on H to equal T and gives TR=RT. Conversely these
conditions suffice. Hence

    End_A(Y)_0 ~= {T:TR=RT} = k[J] ~= k[t]/(t^n).

The positive-degree part is a nilpotent ideal, and the quotient by
this ideal is the displayed local algebra. Therefore End_A(Y) is
local and Y is indecomposable. Its strictly increasing total
dimension makes the family pairwise nonisomorphic. This proof works
over every field, with no restriction on characteristic.

## 3. The exact factorization of q1

Choose a nonzero functional ell:U->k satisfying ell J=0, and choose
c0 in U with ell(c0)=1. For the displayed Jordan basis one may take
ell(e1)=1, ell(ei)=0 for i>1, and c0=e1. Then ell R=-ell.

Define g:Y(n)->P1 by its four vertex components

    g1(u)       = 0,
    g2(c,g)     = ell(c),
    g3(u,w)     = ell(u-w),
    g4(e,h)     = ell(h).

These commute with every arrow. For a1,b1 and b2 this follows
from the zero components in their displayed formulas. For a2 it
is ell(c)=ell(c-0). For a3 the needed equality is

    ell(u+Rw)=ell(u-w).

For b3 it is ell(e-e)=0. Thus g is an A-module homomorphism.

Let f:P2->Y(n) be the projective evaluation map determined by

    f(e2)=(c0,0) in Y2.

Then g f sends e2 to the basis vector 1 of P1 e2, since
g2(c0,0)=1. Consequently

    g f=q1.

This is a factorization through Y(n) for every n. The criterion in
Section 1 now gives

    q1 in rad_modA^infinity(P2,P1).                 (1)

The previous X(n) family was used to determine the P4 endomorphism
corner. The present Y(n) is a different family; its role is the
fixed q1 factorization. The assertion (1) is independent of any
bounded computation or representation-type classification.

## 4. The ambient graded corner has global dimension one

Let I be the full ambient infinite-radical ideal on the projectives.
The preceding constructing arguments established

    q3 in I,       j2 in I.

Here q3 is from /root/field_reductions' explicit X(n) family, and
j2 is from /root/graded_realization's mixed-Hom argument with its
duality transform. Adding (1) gives

    (q1,j2,q3) subset I.                            (2)

All maps between the Pi are generated by the ji and qi. Quotienting
by the ideal in (2) leaves, besides the four identity maps, only

    j1:P1->P2,       q2:P3->P2,       j3:P3->P4.

There are no composable pairs among these three off-diagonal maps.
The diagonal endomorphism rings in this quotient are k: their
nontrivial powers of t are killed by (2). A further quotient by I
can only remove j1 or q2, or hypothetically j3; it cannot introduce
another Peirce block or a new multiplication.

The map j3 survives, and has degree one in the ambient radical
filtration. Indeed rad P4=P3 and j3 is the radical inclusion,
which is right almost split. Thus

    rad^2(P3,P4)=j3 rad(P3,P3).

If j3 belonged to this space, cancellation of the injective j3
would put 1 in rad End(P3), a contradiction.

Taking the associated graded for the ambient radical preserves
the four diagonal copies of k and every surviving one-dimensional
off-diagonal block, each placed in its finite radical degree. Its
radical still has square zero, and its surviving arrows have no
composable pairs. Therefore, as an ungraded algebra, B_infinity is
the path algebra of a subquiver of

    1 -> 2 <- 3 -> 4,

with the arrow 3->4 always present. An opposite convention reverses
all arrows and has the same conclusion. Hence

    gldim B_infinity=1.

This last deduction was supplied by /root after (1), using the
already recorded j2 and q3 conclusions. In particular this candidate
does not provide a singular ambient limit. The exact status and
finite degrees of j1 and q2 are not required for its global dimension.

## 5. Provenance and retained scope

The two preceding constructing notes are

- [Explicit X(n) family](2026-10-24-053139-explicit-family-determines-an-infinite-radical-corner.md);
- [Mixed-Hom support and j2](2026-10-24-053139-mixed-hom-support-and-a-two-map-radical-limit-test.md), by /root/graded_realization.

The explicit family and q1 factorization above are new arguments by
/root/field_reductions; the hereditary-limit deduction is /root's
contribution. Their proofs are retained with those provenances, with
independent audits deferred. No computation or data output is used.

## Canonical implications

This settles the ambient-limit global dimension for Aus(k[t]/(t^4)) over every field and strengthens Claim 84. The limit loses at least twenty-three of the original thirty projective Hom dimensions, so it does not retain the original Cartan matrix. Its hereditary structure supplies no converse to Claim 82 and does not prove that any sufficiently large finite corner has finite global dimension. The unrestricted CDC goal remains open.
