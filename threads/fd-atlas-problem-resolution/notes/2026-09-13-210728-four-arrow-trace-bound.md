# A sharp trace bound for the two-vertex four-arrow quiver

Date: 2026-09-13T21:07:28+09:00
Agent: /root
Evidence: proved/agent

Let Q have arrows a,b:0→1 and c,d:1→0. Over every field k, every
admissible quotient A=kQ/I for which the natural map

`A/[A,A] → A/rad A ≅ k²`

is an isomorphism satisfies

`dim_k A ≤ 20` and `(rad A)^7=0`.

Both bounds are sharp under this trace hypothesis. In particular d(Q)
and g(Q) are finite in FDA23-042, allowing arbitrary inhomogeneous
relations. Sharpness is not asserted within the finite-global-dimension
subclass.

## Reduction to quadratic relation spaces

Scalar extension to an algebraic closure preserves the dimension, radical
filtration and trace hypothesis. Indeed rad(A_K)=rad(A)⊗K and
HH_0(A_K)=HH_0(A)⊗K. It is therefore enough to work over an algebraically
closed field, in arbitrary characteristic.

Identify the degree-two paths at vertex 0 with the 2×2 matrix space

`ac, ad, bc, bd`,

and identify the degree-two paths at vertex 1 with the same space by
rotation: `ca, da, cb, db`, in that order. Let R_0,R_1 be the quadratic
initial relation spaces of I, with R_1 rotated into the first space.
The trace hypothesis for A/rad³ A says exactly that R_0+R_1 is the full
four-dimensional space. Choose subspaces U⊆R_0 and V⊆R_1 which are
complementary. Then gr A is a quotient of the homogeneous quadratic
algebra B whose relation spaces are U,V. Swapping vertices allows us to
assume dim U≤2.

We first prove this dichotomy:

- either B has dimension at most 16 and B_6=0;
- or B is isomorphic to
  `B_cyc=kQ/(ac,bd,da,cb)`.

The second algebra is infinite dimensional. Its normal paths of any
positive length are the four consecutive segments of the periodic arrow
word `adbcadbc…`.

## The quadratic dichotomy

Changes of bases of {a,b} and {c,d} act by invertible row and column
operations on U. For a line, a nonzero matrix has rank one or two. For
a plane, the determinant restricted to it is a binary quadratic form.
If that form vanishes identically, the plane has a common row or column
factor. If it has two distinct roots, the two rank-one root matrices
have independent row and column factors. If it has a double root, put
its rank-one matrix into the position ac; the other matrix has nonzero
ad and bc coefficients, zero bd coefficient, and its ac coefficient can
be removed. Thus the plane normal forms are

`<ac,ad>`, `<ac,bc>`, `<ac,bd>`, `<ac,ad+bc>`.

This argument includes characteristic two.

If U=0, all reversed products vanish and B_3=0, so dim B=10.

If U=<ac>, complementarity permits the relations

`ac=0, da=αca, cb=βca, db=γca`.

All cubic paths are spanned by bca,cad; degree four is spanned by bcad;
and degree five vanishes. Hence dim B≤2+4+4+2+1=13.

If U=<ac+bd>, the space of reversed products modulo V is one dimensional.
Write `vu=C_(v,u) z` for v∈{c,d}, u∈{a,b}. Complementarity says
tr C≠0. The relation ac+bd=0, multiplied on either side by arrows,
gives C times the vectors of products uz and zv equal to zero. If C
is invertible all cubic paths vanish. Otherwise C has rank one and
nonzero trace, so a change of bases preserving ac+bd diagonalizes it.
After rescaling z the presentation is

`ac+bd=0, cb=da=db=0`.

Again B_3 is spanned by bca,cad, B_4 by bcad, and B_5=0. Its dimension
is at most 13.

If U=<ac,ad>, the two other reversed products cb,db are linear
combinations of ca,da. Every cubic path beginning at vertex 1 vanishes,
since it can be rewritten with a middle a followed by c or d. Hence
B_4=0; the other cubic paths are spanned by bca,bda, so dim B≤12.
The common-right-factor case follows by passing
to the opposite algebra.

Suppose U=<ac,ad+bc>. In the other corner x=ca and y=da+cb form a basis
modulo V. Write

```text
cb = αx+βy,
da = −αx+(1−β)y,
db = γx+δy.
```

The original relations give ax=xc=0, bx=−ay and yc=−xd. Associativity
gives

```text
β ay = 0,                 β by = (α−δ)ay,
(1−β)xd = 0,             (1−β)yd = (α+δ)xd.
```

For example the first identity is a(cb)=0, and the last is
`d(ad+bc)=0` after substitution. If β≠0, all products of {a,b} with
{x,y} vanish. If β=0, all products of {x,y} with {c,d} vanish.
In either case all quartic paths vanish. The remaining cubic corner
is spanned by two products, so dim B≤12.

Finally suppose U=<ac,bd>. Complementarity gives

```text
ac=bd=0,
da=−αca−βdb,
cb=−γca−δdb.
```

All cubic paths are spanned by adb,bca,cad,dbc. Rewriting the last three
arrows shows inductively that every longer homogeneous component is
spanned by the four segments of the periodic word adbc. The overlap
identities give

`α bca=0, β dbc=0, γ cad=0, δ adb=0`.

If any parameter is nonzero, a periodic segment of length three vanishes.
Of the four periodic segments, at most three survive in degree three,
two in degree four, one in degree five, and none in degree six. Thus

`dim B≤2+4+4+3+2+1=16`.

If all four parameters vanish, B=B_cyc. This proves the dichotomy over
an algebraic closure, hence gives the required bound for every B in
the finite alternative.

## The inhomogeneous step in the cyclic alternative

Now gr A is a quotient of B_cyc. Let K be the homogeneous kernel. We
show K_4≠0. This step uses the trace hypothesis on A itself; it does not
assume that arbitrary associated graded algebras inherit that hypothesis.

If K_2≠0, a nonzero homogeneous quadratic relation can be multiplied
by a suitable periodic continuation of length two to give a nonzero
element of K_4. Each corner of (B_cyc)_2 has two normal paths with
different continuing arrows, so a continuation can isolate either
nonzero coefficient.

Suppose K_2=0. Fix lifts of the four arrows in A. The four commutators

`[a,c], [a,d], [b,c], [b,d]`

have leading terms `−ca, ad, bc, −db`, respectively. These form a basis
of rad² A/rad³ A. Project a commutator onto the sum of the diagonal
corners, using path-basis lifts adapted to the radical filtration.
Idempotent commutators have zero diagonal part. Every other diagonal
commutator is a linear combination of these four fixed arrow
commutators and commutators whose total filtration degree is at least
four. There are no odd-length closed paths. If the resulting sum lies
in rad⁴ A, independence of the four quadratic leading terms forces all
four coefficients to vanish.

Consequently a diagonal element in `[A,A]∩rad⁴ A`, modulo rad⁵ A,
is a sum of degree-four commutators in gr A. The trace hypothesis says
that every element of rad A lies in [A,A], so the degree-four trace
quotient of gr A is zero. But (B_cyc)_4 has four closed paths, all
cyclic rotations of one another, and its commutator quotient in that
degree is one dimensional. If K_4 were zero, that trace class would
survive. Therefore K_4≠0.

Choose a nonzero element r∈K_4 in one corner. That corner contains two
periodic paths p,q, with different first and last arrows. If r is a
scalar multiple of one of them, the quotient B_cyc/(r) has graded
dimensions

`2,4,4,4,3,2,1`

in degrees zero through six and vanishes in degree seven: every segment
of length seven contains the forbidden length-four segment. Its dimension
is 20. If both coefficients of r=αp+βq are nonzero, multiplying on the
left and right by the appropriate arrows isolates and kills all four
periodic segments of length five. The dimension is then at most
`2+4+4+4+3=17`, and degree five vanishes.

Since gr A is a quotient of B_cyc/(r), in both cases dim A≤20 and
rad⁷ A=0. The finite alternative already had the stronger bounds 16
and rad⁶ A=0.

## Sharpness and the finite-global-dimension consequence

The monomial algebra

`A_sharp=kQ/(ac,bd,da,cb,adbc)`

has the displayed graded dimensions 2,4,4,4,3,2,1. Every positive closed
path has a zero cyclic rotation. For length two, its opposite rotation
is one of the quadratic zero relations. For length four, a rotation is
adbc. A surviving closed path of length six has a rotation with a
forbidden quadratic join, because six is not divisible by four. There
are no longer nonzero paths. Thus A_sharp/[A_sharp,A_sharp]≅k² over
every field, proving sharpness of 20 and seven. Its global dimension is
infinite by the longer-relation obstruction in the
[two-vertex monomial classification](2026-09-13-193543-two-vertex-monomial-fixed-quiver-bounds.md).

Keller's theorem gives the trace hypothesis for finite-global-dimension
quotients. The exact source and scalar-extension justification are in
the [earlier trace note](2026-09-13-203059-trace-bounds-for-cycles-with-limited-branching.md#trace-vanishing-and-the-base-field).
Schofield's dimension-to-global-dimension bound then makes g(Q) finite
as well as d(Q). No explicit optimal global-dimension bound is claimed.

For a larger quiver, the componentwise argument of that note also allows
these four-arrow components with radical-power bound seven. The isolated
component algebra is a quotient because no path can leave a strongly
connected component and return. Trace vanishing passes to that quotient,
and internal path lengths concatenate along the acyclic component graph.

## Verification and canonical implications

The [verification record](../../../results/fd-atlas-problem-resolution/2026-09-13-four-arrow-trace-bound.md)
checks all 802 complementary quadratic pairs over F₂, grouped into 20
orbits, and the two quartic-relation witnesses over Q. Eighteen quadratic
orbits satisfy the finite alternative. The remaining nonsplit orbit
becomes B_cyc over F₄, as the matrix-pencil proof predicts. If
ω²+ω+1=0, its relations

`ad+bc, ac+ad+bd, ca+da+cb, ca+db`

become the cyclic monomial relations after taking

`a'=a+ωb, b'=a+ω²b, c'=c+ω²d, d'=c+ωd`.

The all-field and inhomogeneous assertions rest on the proof above, not
on the finite-field census.

Claim 22 records the new sharp trace bound. FDA23-042 is still unresolved
for general quivers, and the Atlas total remains 13 of 70. The next
fixed-quiver attack must leave this four-arrow class, the monomial
classes already closed, and the trace-only route obstructed by Claim 21.
