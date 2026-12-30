Date: 2026-09-07T13:42:33+09:00
Agent: Codex
Status: proved/agent

# Exact characteristic-two mesh obstructions in type D

## 1. Statement

Let k be a field of characteristic two. Put N=n−2 for n≥4, and let C be
the scalar mesh category of ZD_n/<tau^s rho>, s≥1, oriented away from the
branching vertex. The diagram automorphism rho fixes that vertex. For n>4
it is either the identity or the interchange of the two short arms; for
n=4 it may be any permutation of the three arms. All supplied mesh
coefficients are nonzero. Composition is left to right.

Write D_(d−1) for the derivative of the quadratic mesh relations, from
parallel arrow corrections of length d−1 to mesh values of length d,
where d≥3. The following is an exact dimension statement.

- If rho is the identity and s is odd, coker D_(d−1) is one-dimensional
  precisely when d=2j and j=1+(2t+1)s≤N for some integer t≥0.
- If rho interchanges two short arms and s is even, the same formula holds.
- In every other case and degree the cokernel is zero. In particular,
  a three-cycle on D4 has zero positive correction cokernels for all s.

Here and below the positive degree threshold d≥3 is retained. In the
first family j is even; in the second it is odd and at least three.
Choose x,y for the returns along the two interchanged or designated short
arms. A generator is the class of a single mesh row at the center whose
value lifts the alternating word of length j starting with x. The other
mesh rows are zero. This description is made after the scalar gauge of
Section 2; its inverse gives a representative for the original coefficients.

Assume in addition that every nonempty object-deletion quotient of C has
an object with endomorphism ring k. Then the only possible nonzero case is

```text
s+1 ≤ N < 2s,
rho=id with s odd, or rho=short-arm interchange with s even.
```

In that case exactly one positive correction cokernel is nonzero: it has
dimension one at d=2s+2. This is a conditional statement about C under the
stated deletion hypothesis. It does not assert that every pair in the
displayed range satisfies that hypothesis or is realized by modules.

The proof also establishes uniform necessary period bounds under the
deletion hypothesis:

| Diagram action | Parity of s | Necessary inequality |
| --- | --- | --- |
| identity | even | s>N |
| identity | odd | 2s>N |
| short-arm interchange | odd | s>N |
| short-arm interchange | even | 2s>N |

A three-cycle on D4 requires s≥2. The inequalities are necessary, not a
claimed characterization of the deletion hypothesis.

## 2. Scalar gauges and exact passage to a twisted trace

We first recall and strengthen the path argument from Sections 2–3 of
the [Dynkin orbit note](2026-09-07-104547-dynkin-orbit-mesh-vanishing.md).
No cohomology calculation is being imported.

For each vertex orbit v under rho let N_v=s times its orbit size. The
orbit graph rooted at the center is a tree. If u is the parent of v,
then N_u divides N_v. With compatible residue labels an edge orbit has
arrows

```text
a_j:(u,j mod N_u) -> (v,j),
b_j:(v,j) -> (u,j+1 mod N_u).
```

Rescale arrows by mu and whole mesh relations by nu. Prescribing the
canonical preprojective coefficients gives equations

```text
mu_(a,j) mu_(b,j−1) = t_(v,j) nu_(v,j),
mu_(a,j−1) mu_(b,j−1) = t_(u,j) nu_(u,j mod N_u),
```

where each t is a specified nonzero coefficient ratio, with the parent
ratio indexed by its incidence. The recurrence for mu_a closes exactly
when

```text
product_j nu_(v,j) = c_(u,v) (product_j nu_(u,j))^(N_v/N_u)
```

for a specified nonzero c. Choose a root product and assign child products
recursively. Choose all but one factor in each product to be one. Each
edge recurrence now solves the arrow scalings after one initial choice.
This works without roots, averaging, or division by a period, including
the orbit sizes two and three. Arrow and relation gauges act by invertible
changes on the correction map. Hence assume canonical preprojective meshes.

Let P=Pi(D_n) be the preprojective category. For a diagram automorphism
theta preserving the outward orientation define its twisted trace by

```text
T_theta(P) = (direct sum_v P(v,theta v)) /
             span{uw−w theta(u): u:a->b, w:b->theta a}.
```

The notation means all indicated composable paths and their linear combinations.
It is graded by path length. Diagram automorphisms commuting with theta
act on it; subscript <rho> denotes the quotient by all z−rho(z).

There are no row paths of degree d unless

```text
d is even,     s divides d/2−1.
```

In a permitted degree put ell=(1−d/2)/s and theta=rho^ell. Then

```text
coker D_(d−1)(C) ≅ T_theta(P)_d / <z−rho(z)>.              (1)
```

Here is the exactness check, including both directions. Lift a row path
from tau(v,j)=(v,j−1) to a deck translate of (v,j). Its lifted endpoint is
(rho^ell v,j−s ell). The endpoints have the same root depth. Forward and
backward steps are therefore equally numerous, and the sheet displacement
is d/2=1−s ell. This proves the congruence and the twisted endpoint.

Before imposing path relations, a correction column identifies a row
path wa with (tau a)w. In characteristic two both coefficients are one;
with signed meshes over other fields they are opposite. After d such
rotations the whole row has translated by tau. Thus row classes do not
depend on the chosen integer sheet. The deck relation tau^s rho then
also identifies simultaneous rho-images.

Moving an initial path u to the end of a lifted row gives the cut
uw=w theta(u). The complement is a parallel correction of the mate of
the cut arrow; longer cuts are successive one-arrow cuts. Consequently
a twisted path gives a well-defined row class, independently of sheet,
twisted cut, and residual rho-action.

Conversely lift any row and forget sheets, taking its class in the
right side of (1). A different representative of its starting vertex
changes the underlying path by a power of rho. Each correction column
maps to a twisted cut. Thus this reverse assignment is well-defined on
the free rotation quotient. The two assignments are inverse on paths.

Finally every quadratic mesh insertion lifts term by term with common
endpoints and height. Forgetting gives exactly the corresponding
preprojective insertion. Conversely each insertion into a twisted path
of this degree has such a lift. Hence the further relation subspaces
correspond in both directions. Relations in the correction domain
already map to zero in the row quotient. This proves (1), rather than
merely a surjection onto the desired cokernel. No group average occurs.

## 3. Exact elimination of the arms at the trace level

We use an elementary lemma for a star with center o and linear arms of
lengths L_i≥1. Work in characteristic two and write x_i for the return
of path length two along arm i. Suppose theta permutes equal-length arms.
Set

```text
R = k<x_i> / (sum_i x_i, x_i^(L_i+1) for every i).
```

Give each x_i degree two. Let S_theta be the positive-degree vector space
quotient of R by twisted commutators uv−v theta(u) and by the classes of
x_i^q for q≥1 on each arm fixed by theta. The last quotient is by their
linear span, not by the ideal they generate. Then

```text
T_theta(P)_positive ≅ S_theta.                            (2)
```

First, the corner returns satisfy the displayed relations. An interior
arm mesh replaces a backtrack away from the center by the backtrack
toward it. Reducing peaks expresses every center return as a word in
the x_i. Moving a pure power down its arm proves x_i^(L_i+1)=0. A
positive twisted path either meets the center or is a closed path in
a fixed arm; the latter can also be moved to the center. On a fixed
arm cyclic rotation transports [x_i^q] to its far endpoint, where it is
zero. This gives a surjection S_theta -> T_theta(P)_positive.

For injectivity define the reverse map on literal twisted paths. If a
path meets the center, cut it there using twisted rotation. Decompose
the resulting center path into successive excursions along arms.
An excursion of length 2q on arm i is assigned x_i^q. Multiply these
assignments in order and take the class in S_theta. Different center
cuts give precisely twisted cyclic cuts; making a full cut gives theta
of the word, also identified by the twisted commutator with 1. If the
path never meets the center, assign zero. Such a path stays in a fixed
arm. This assignment respects a cut made at an arbitrary vertex: either
the path stays in that arm, or further rotation reaches a center cut.

It remains to check every contextual mesh relation, which is where an
unjustified corner-presentation assertion could otherwise enter.

- At the center, an inserted mesh becomes a contextual sum of the x_i.
- At an interior arm vertex, the two terms have the same excursion
  length. At depth one the inward term may split one excursion into
  two consecutive excursions on the same arm; the assigned product is
  still x_i^(q_1+q_2). If the rest of the twisted path never meets the
  center, the term that does meet it is a pure power on a fixed arm,
  whose assigned class is zero.
- At the far endpoint, an excursion containing the sole zero backtrack
  has length at least 2(L_i+1); its assignment contains x_i^(L_i+1).
  If there is no other center occurrence, the preceding fixed-arm
  observation also applies.

These cover every insertion with arbitrary left and right contexts.
The assignment therefore descends through the path ideal and twisted
cuts. On a word in the returns it is the identity. This proves (2).
In particular, no unproved assertion that R is the full center corner
is needed for exact trace dimensions.

## 4. The two trace sectors for D_n

The arm lengths are 1,1,N−1. Write x,y for the two short returns and
z for the long return. The algebra in (2) is

```text
R_N = k<x,y>/(x^2,y^2,(x+y)^N),     z=x+y.                (3)
```

Use word length in x,y temporarily; it is half the path degree. Let A_j
and B_j be the alternating words of length j beginning with x and y.
For 1≤j<N they form a basis of (R_N)_j. In degree N the sole remaining
relation is A_N+B_N=0. Multiplying that relation on the left by x and
by y kills the two alternating words of length N+1, so every higher
degree is zero. These assertions follow directly from the homogeneous
generators in (3).

For theta=id, the length-one trace classes are zero along their arms.
An odd alternating word of length at least three rotates to a square
and is zero. In even degree j, cyclic rotation identifies A_j with B_j.
The relation at degree N, when applicable, adds nothing in characteristic
two. A fixed-arm power z^j is A_j+B_j and likewise adds nothing. Powers
of x and y beyond length one already vanish. Consequently

```text
dim T_id(P)_(2j) = 1 for even j with 2≤j≤N,
dim T_id(P)_d    = 0 in all other positive degrees.        (4)
```

For clarity, nonvanishing here does not follow just from the list of
spanning words. In an even degree j≤N assign value one to each of A_j
and B_j and zero to nonalternating words. Cyclic cuts preserve this
assignment. It kills the degree-N relation and the fixed-arm powers in
characteristic two. It therefore defines a functional on S_id taking
the proposed generator to one. The inverse in (2) certifies nonvanishing
in the full preprojective trace.

Now let iota interchange x and y and fix z. An even alternating word
twisted-rotates to a word containing a square and vanishes. For odd j,
twisted rotation and iota identify A_j and B_j; every one-letter twisted
rotation preserves alternation. Only the fixed long-arm powers need
be killed, and their two summands again cancel in characteristic two.
The degree-N relation behaves in the same way. The same value-one
functional, now in odd degree, respects all twisted cuts and fixed-arm
powers. Therefore

```text
dim T_iota(P)_(2j) = 1 for odd j with 1≤j≤N,
dim T_iota(P)_d    = 0 in all other positive degrees.      (5)
```

Both iota-actions on the one-dimensional spaces in (4) and (5) are
trivial: they interchange the equal alternating classes. Thus taking
residual iota-coinvariants does not reduce these dimensions.

## 5. Periods and triality

Put d=2j. For rho=id, (1) and (4) require j even and s|(j−1).
Thus s is odd, and (j−1)/s is positive and odd. This gives exactly
j=1+(2t+1)s≤N.

For rho=iota, write k=(j−1)/s. If k is even, theta=id, but an even j
would make j−1 odd, incompatible with k even. Hence that sector gives
nothing. If k is odd, theta=iota; (5) requires j odd, so s is even.
Again j=1+(2t+1)s≤N. In either family the alternating center word lifts
to a row because the center is fixed and s divides j−1. Its class is
nonzero by (1), (4), and (5).

For D4, N=2 and R_2 has basis 1,x,y,xy with yx=xy and all words of
length three zero. If rho cycles x,y,z, then in T_rho one has
[xy]=[y rho(x)]=[y^2]=0. In T_(rho^2), [yx]=[x rho^2(y)]=[x^2]=0.
So neither nontrivial triality sector has a positive correction degree.
The ordinary sector could only contribute at d=4. Its period congruence
forces s=1, when ell=−1 and theta=rho^(-1) is nontrivial. Thus it also
contributes nothing. This completes the exact abstract cokernel table.

## 6. Uniform nonzero top paths in type D

To obtain period exclusions we need genuine return nonvanishing at every
vertex, not just a center trace. The following path-space bound is valid
over every field and uses only a quadratic presentation.

For a graph with adjacency matrix M set U_0=I, U_1=M, and
U_(d+1)=M U_d−U_(d−1). If U_0,...,U_q are entrywise nonnegative, then
the degree-q dimension matrix H_q of its preprojective category satisfies

```text
H_q ≥ U_q entrywise.                                    (6)
```

Here the matrices are integer dimension matrices, not matrices over k.
For completeness, the arrow-prefix presentation of each right projective
gives an exact sequence

```text
P_i shifted by 2 -> sum_(j adjacent i) P_j shifted by 1
                 -> P_i -> S_i -> 0.
```

The kernel of the arrow map is generated by the defining relation at i:
stripping the initial arrow from a relation with a nonempty initial
context leaves an element of the path ideal, whereas empty initial
context gives that generator. No left injectivity is asserted. If K(t)
records the shifted kernels on the left, all its coefficients are
nonnegative and

```text
(I−tM+t^2 I) H(t)=I+K(t),
H(t)=(sum_d U_d t^d)(I+K(t)).
```

This proves (6). It is also the presentation bound proved in Section 4
of the [elementary exceptional note](2026-09-07-113234-elementary-exceptional-mesh-calculations.md).

We now calculate the needed U_d for all D_n without a rank-by-rank table.
Take the line A_(2N+1), with vertices −N,...,N, and let V_d be its
corresponding recurrence matrices. For a line with M vertices numbered
1,...,M, the recurrence has, for 0≤d≤M−1, the formula

```text
(V_d)_(i,j) = 1 if |i−j|≤d≤min(i+j−2,2M−i−j)
                   and d≡i−j (mod 2),
              0 otherwise.                              (7)
```

One can verify (7) directly in V_(d+1)=M_A V_d−V_(d−1): at each endpoint
the missing neighboring indicator removes the reflected interval, and
in the interior the two neighboring interval indicators have their
overlap removed by the preceding-degree indicator. The initial cases
are I and M_A. Equivalently, begin with the infinite-line indicator
1_(d≥|i−j|, d≡i−j mod 2) and subtract its reflections at 0 and M+1.
For d≤M−1 the two reflected supports cannot overlap, since their
thresholds i+j and 2M+2−i−j sum to 2M+2. This gives exactly (7) and
verifies the boundary recurrence. In particular every such V_d is
nonnegative and V_(M−1) is the reflection permutation matrix.

Label the D_n vertices by two short leaves a,b, the center 1, and the
long arm 2,...,N. On the subspace with equal coordinates at a and b,
the D adjacency matrix, in coordinates (short pair,1,...,N), is the
transpose of the A_(2N+1) adjacency matrix restricted to reflection-
invariant vectors, in coordinates (0,{±1},...,{±N}). Indeed the only
unequal edge entries in those restrictions are 1 and 2 at the first
edge, in opposite orders. On the antisymmetric vector e_a−e_b the
D adjacency matrix is zero.

It follows, working over the rationals for these integer identities,
that for r,t≥1

```text
(U_d)_(r,t) = (V_d)_(r,t)+(V_d)_(r,−t),
(U_d)_(a,r) = (U_d)_(b,r) = (V_d)_(0,r),
```

with the symmetric entries obtained by transpose. For odd d the short-
leaf 2-by-2 block is zero. For d=2q≤2N it is

```text
1/2 [ 1+(−1)^q  1−(−1)^q ] .
    [ 1−(−1)^q  1+(−1)^q ]
```

Indeed (V_(2q))_(0,0)=1 by (7), and the antisymmetric eigenvalue is
U_(2q)(0)=(−1)^q. These displayed halves are integer zeros and ones;
no division in k is involved. Thus U_0,...,U_(2N) are nonnegative, and

```text
U_(2N)=nu,
nu=id when N is even,
nu=the short-arm interchange when N is odd.               (8)
```

Apply (6). At every vertex v there is a nonzero length-2N path
v -> nu(v) in Pi(D_n), over every field. This asserts only the
nonvanishing required below, without importing a socle or Hilbert-series
theorem.

## 7. Brickless deletions and the surviving range

The categories used here are finite-dimensional. For the preprojective
category, arm meshes reduce any path to a bounded initial arm segment,
a word in center returns, and a bounded terminal arm segment, or to a
path in an arm that avoids the center. The latter belongs to a finite
type-A path spanning set. The center words are spanned by the finite
algebra (3). Finitely many sheets preserve this finiteness. Thus the
positive-degree ideal is nilpotent in each cyclic model and its deletions.

In a rooted repetition, a length-2h path between vertices of equal depth
has sheet displacement h. With its starting lift fixed, homogeneous
path spaces and their contextual mesh relations lift uniquely to the
appropriate sheet and endpoint. Thus a nonzero preprojective path
v -> rho^q(v) of length 2qs gives a nonzero endomorphism downstairs in
ZD_n/<tau^s rho>. In a finite-dimensional positive grading that
endomorphism is radical and rules out a brick at that object.

Deleting a terminal segment of the long arm, in all sheets, gives exactly
the model of the smaller induced D tree with the same s and rho: the
deleted terms in each mesh disappear. The scalar gauge can be performed
before this deletion. We use (8) for that smaller tree.

For rho=id and s even with s≤N, retain D_(s+2). Its new value of N is
s, which is even; the nonzero top paths have height s and return to
their original vertices. Every object is therefore nonbrick. For s odd
with 2s≤N, instead retain D_(2s+2); height 2s and nu=id again give an
endomorphism at every object.

For rho=iota and s odd with 3≤s≤N, retain D_(s+2). Now nu=iota and
the top height is s, so the deck identification again makes every path
an endomorphism. When s=1, retain only the center and the two short
leaves. This is the reflected A3 model with period one. Its length-two
paths from each vertex to its reflection are nonzero: at a leaf the
cross path has no relation, and at the center the two returns have one
relation. It too has no brick. For s even with 2s≤N, retain D_(2s+2);
here nu=id agrees with rho^2 and the top height is 2s.

These are exactly the four necessary inequalities in Section 1. For
triality on D4 with s=1, each leaf has a nonzero length-two path to its
rho-image, and the center has a nonzero length-two return. Again there
is no brick. This proves its stated necessary bound as well.

In either family that actually has a positive cokernel, the applicable
bound is N<2s. In the list j=1+(2t+1)s≤N this allows only t=0. Such a
term occurs exactly when s+1≤N. Its path degree is 2s+2. This proves
all assertions in Section 1.

## 8. Scope, proof audit, and next question

The exactness claims were checked at three separate levels: the two
inverse lift/forget maps in (1), the explicit arm-elimination inverse in
(2), and the value-one functionals in (4)–(5). Thus a spanning set,
corner surjection, or trace upper bound has not been substituted for a
dimension theorem. The scalar argument retains every incidence and
works when the characteristic divides an orbit size or period. The
return-path bound is an integer recurrence argument valid in all fields.

All arguments here are hand proofs. The cited prior notes supply path
conventions and elementary lemmas reproduced in the proof; no new
specialized literature theorem, computer calculation, multiplicative-
basis theorem, standardness theorem, or covering classification is used.
This is a lead-agent proof audit, not a fresh independent verification.

For example the surviving range first permits (D6,s=3,rho=id), at
defect degree eight, and (D5,s=2,rho=iota), at defect degree six.
These are abstract mesh-cokernel statements. They do not assert a
module-category realization, an integrable deformation, or a new
nonstandard representation-finite algebra. Even the deletion-brick
hypothesis has only been used to prove necessary exclusions here.

The new conclusion is that a type-D periodic component satisfying that
hypothesis has at most one characteristic-two obstruction coordinate.
Which such coordinates can arise in an actual filtered module category,
their nonlinear compatibility, and their relation to the old intrinsic
marked ray folds remain open. Type E remains to be analyzed.

## Canonical implications

The exact type-D obstruction milestone is proved/agent for every rank,
period, and diagram automorphism in characteristic two, with arbitrary
nonzero scalar mesh coefficients. Under the deletion-brick condition,
each such component has at most one positive correction coordinate, in
the precise range in Section 1. Type E, realization, integration, and the
marked-form comparison remain open; no manuscript is changed.
