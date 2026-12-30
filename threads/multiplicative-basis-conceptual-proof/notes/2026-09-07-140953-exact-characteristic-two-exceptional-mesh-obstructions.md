Date: 2026-09-07T14:09:53+09:00
Agent: Codex
Status: proved/agent

# Exact characteristic-two exceptional mesh obstructions

## 1. The complete correction table

Let k have characteristic two. Let C be the scalar mesh category of
ZE_n/<tau^s rho>, n=6,7,8 and s≥1, with every mesh coefficient nonzero.
For E7 and E8 the diagram action rho is trivial. For E6 it is trivial
or the reflection interchanging its two arms of length two. Write
D_(d−1) for the derivative from parallel arrow corrections of length
d−1 to mesh values of length d, with d≥3. Composition is left to right.

The following table is exact. Every listed space has dimension one;
every unlisted positive correction cokernel is zero.

| Tree and diagram action | Mesh-value degree d | Periods s |
| --- | --- | --- |
| E6, identity | 4 | 1 |
| E6, reflection | 4 | 1 |
| E6, reflection | 10 | 4 |
| E7 | 4 | 1 |
| E7 | 8 | 1,3 |
| E7 | 16 | 1,7 |
| E8 | 4 | 1 |
| E8 | 8 | 1,3 |
| E8 | 16 | 1,7 |
| E8 | 28 | 1,13 |

Here are explicit representatives after normalizing the mesh scalars.
Orient the arms away from the center. Let x,y,z be the length-two
returns along arms of lengths m−1,2,1, where m=3,4,5 for E6,E7,E8.
For E6 reflection choose the labels so that rho exchanges x and y.
A representative has just one nonzero mesh row, at a lift of the
center, whose value is the lift of the indicated word:

| Sector | d | Center word |
| --- | --- | --- |
| ordinary | 4 | yx |
| ordinary | 8 | yx^3 |
| ordinary | 16 | (yx^3)^2 |
| ordinary | 28 | (yx^3)(yx^4)^2 |
| E6 reflected | 4 | x^2 |
| E6 reflected | 10 | x^2 y x^2 |

Only rows permitted by the first table are intended. Apply the inverse
scalar gauge to obtain representatives for the supplied coefficients.

Assume now that every nonempty quotient by a set of object identities
has an object with endomorphism ring k. Call this the deletion-brick
condition. The exact table for C under that assumption reduces to:

| Tree and action | Only possible nonzero period s | Degree d |
| --- | --- | --- |
| E6, identity | none | none |
| E6, reflection | 4 | 10 |
| E7 | 3 or 7 | 8 or 16, respectively |
| E8 | 3 or 13 | 8 or 28, respectively |

Each remaining entry is one-dimensional. For a fixed component there
is at most one positive coordinate, and its degree is always 2s+2.
The table is conditional on the deletion-brick hypothesis: it neither
asserts that each listed model satisfies that hypothesis nor asserts
module realization or integration of any class.

The proof establishes, in particular, these necessary exclusions:
pure E6 has s≠1,2; reflected E6 has s≠1; E7 has s not in {1,2,4,8};
and E8 has s not in {1,2,4,7,8,14}. No characterization of all periods
satisfying deletion-brick is claimed.

## 2. Reduction to an exact trace calculation

The lift/forget proof and scalar recurrence of Section 2 of the
[exact type-D note](2026-09-07-134233-exact-characteristic-two-type-d-mesh-obstructions.md)
apply to every rooted star. They retain arbitrary nonzero coefficients
and do not average over sheets or divide by an orbit size. They give
zero correction space unless d=2j and s|(j−1). In a permitted degree,

```text
coker D_(d−1)(C) = T_theta(Pi(E_n))_d / <v−rho(v)>,
theta=rho^((1−j)/s).                                    (1)
```

The equality denotes the proved isomorphism, not a dimension bound.
The twisted trace T_theta is the quotient of the sum of path spaces
P(v,theta v) by all cuts uw−w theta(u), for u:a->b and w:b->theta a.

Section 3 of the same note proves an exact arm-elimination lemma.
Put

```text
R_m=k<x,y>/(x^m,y^3,(x+y)^2),       m=3,4,5.
```

The positive ordinary trace of Pi(E_n) is the positive part of

```text
R_m / ([R_m,R_m] + span{x^q,y^q,(x+y)^q:q≥1}).           (2)
```

For the E6 reflection replace commutators by twisted commutators for
theta(x)=y, theta(y)=x, and kill only powers of the fixed return x+y.
These are vector-space quotients; the span of arm powers is not an ideal.
Word degree in R_m is half the path degree in the mesh category.

We will prove exact dimensions of these quotients by hand. In particular,
neither a corner surjection nor a trace spanning list will stand in for
nonvanishing.

## 3. One set of algebra identities

All the following identities hold in R_5 in characteristic two:

```text
y^2   = yx+xy+x^2,
yxy   = xyx+x^3,
yx^2y = yx^3+xyx^2+x^2yx+x^3y.                          (3)
```

The first is a defining relation. Expand y^3 in the two ways using
the first to obtain the second. Reduce y^2xy as (y^2)xy and y(yxy)
to obtain the third. Comparing (yxy)x^2y with yx(yx^2y) then gives

```text
yx^3yx = yx^4y + xyx^3y + x^2yx^3 + x^3yx^2.            (4)
```

These are the characteristic-two specializations of the fully expanded
identities in Section 2 of the [elementary exceptional note](2026-09-07-113234-elementary-exceptional-mesh-calculations.md).
No division by two was used in their derivation.

For the spanning argument write

```text
c=yx^3y,   d=yx^4y,   e=dx^3y=yx^4yx^3y,
u=x^2yx^3+x^3yx^2.
```

Then (3)–(4) give

```text
cx=d+xc+u,        cy=xc+u,
dy=dx,           dxy=0,          dx^2y=dx^3.             (5)
```

For example dy=dx follows from the first identity in (3) and x^5=0;
dxy uses yxy=xyx+x^3; and dx^2y uses the last identity in (3).
Iterating cx=d+xc+u five times gives

```text
0=cx^5=sum_(r=0)^4 x^r d x^(4−r).                      (6)
```

Indeed x^5c=0, and each term of
sum_(r=0)^4 x^r u x^(4−r) contains x^5: the first summand of u
would require simultaneously r≤2 and r≥3 to avoid it, and the
second would require r≤1 and r≥2.

Multiplying (6) on the right by y and using (5) gives

```text
dx^4y=xe+x^2dx^3+x^4dx.
```

On the other hand (4), preceded by yx^4, says ex=yx^4yx^4y=dx^4y.
Expanding the final y^2 also gives ey=0. Consequently

```text
ex=xe+v,       ey=0,       v=x^2dx^3+x^4dx.              (7)
```

The identity (6) shows vx=xv, whence

```text
ex^2=x^2e,       ex^3=x^3e+x^4dx^3,       ex^4=x^4e.    (8)
```

All these are identities in the algebra, so arbitrary contexts may
be attached to them.

## 4. Finite spanning sets, with no confluence assumption

The following sixty words span R_5:

```text
x^i,                         0≤i≤4;
x^i y x^j,                   0≤i,j≤4;
x^i c,                       0≤i≤4;
x^i d x^j,                   0≤i≤4, 0≤j≤3;
x^i e,                       0≤i≤4.                    (9)
```

To prove this it suffices to check that their span contains 1 and is
closed under right multiplication by x and y. Pure powers and the
single-y words are covered by x^5=0 and (3); the cases with final
x^3y or x^4y create c or d. The c words use (5). For d words,
multiplication by x either increases j or uses (6), and multiplication
by y uses, for j=0,1,2,3 respectively,

```text
dy=dx,       dxy=0,       dx^2y=dx^3,       dx^3y=e.
```

The e words use (7). A prefix x^i is retained in every formula, and
terms whose prefix reaches x^5 vanish. This verifies closure for the
entire indexed set. It is not a computer-generated multiplication
table or an assertion of a Gröbner basis.

Passing to R_4 kills d and e and retains the following twenty-four words:

```text
x^i (0≤i≤3),
x^i y x^j (0≤i,j≤3),
x^i c (0≤i≤3).                                          (10)
```

Passing to R_3 also kills c and leaves twelve words:

```text
x^i (0≤i≤2),       x^i y x^j (0≤i,j≤2).                 (11)
```

The degree-counting polynomials of these lists, with q marking word
degree, are respectively

```text
R_3: [3]_q [4]_q,
R_4: [4]_q [6]_q,
R_5: [6]_q [10]_q,
[a]_q=1+q+...+q^(a−1).                                 (12)
```

Thus their highest possible word degrees are 5,8,14. At this point
these are upper bounds only. The next argument proves independence
of every word on the lists and, in particular, nonzero top words.
The identities in (12) can also be read directly from the indexed
lists: their counting polynomials are [3](1+q[3]),
[4](1+q[4]+q^5), and [5](1+q[5]+q^5+q^6[4]+q^10).
All coefficients in this count are ordinary integers.

## 5. A presentation lower bound proves independence

For a graph adjacency matrix M define integer matrices

```text
U_0=I,    U_1=M,    U_(a+1)=M U_a−U_(a−1).
```

Let H(t) be the path-degree dimension matrix of the preprojective
category, without assuming finite-dimensionality. The quadratic
projective presentation gives

```text
(I−tM+t^2 I)H(t)=I+K(t),
H(t)=(sum_a U_a t^a)(I+K(t)),                            (13)
```

where all coefficients of K are nonnegative integers: they are the
shifted kernels of the relation-to-arrow maps. This is the elementary
presentation argument reproduced in Section 6 of the type-D note.
For a chosen center o, if the o-th rows of U_0,...,U_b are all
nonnegative, (13) implies H_(o,o),b≥(U_b)_(o,o).

We verify exactly those rows using determinants of paths. Put q=t^2
and h_L=[L+1]_q. A line of L vertices has determinant h_L for its
matrix I−tM+t^2 I, by the tridiagonal recurrence
h_L=(1+q)h_(L−1)−q h_(L−2). For a star of lengths L_i, expansion
at the center gives determinant

```text
D=(1+q) product_i h_(L_i)
  −q sum_i h_(L_i−1) product_(j≠i) h_(L_j).              (14)
```

The center entry of the inverse is product h_(L_i)/D. The entry
from the center to distance r on arm i is

```text
t^r h_(L_i−r) product_(j≠i) h_(L_j) / D.                (15)
```

Both formulas follow by eliminating the linear arms, or by expanding
the corresponding minors along the unique path. All determinants
here are computed over the integers, not in k.

For arms (1,2,m−1), direct substitution into (14) gives

```text
m=3: D=[3]_q (1−q^2+q^4),
m=4: D=(1+q)(1−q^3+q^6),
m=5: D=1+q−q^3−q^4−q^5+q^7+q^8.
```

For the last polynomial,

```text
D (1+q^3)(1+q^5)/(1+q)=1+q^15.                         (16)
```

Using these identities in (15), the center row has the following
numerators over the indicated common denominator. Here r is the
distance on the named arm, and h_(L−r) is retained as defined above.

| m | Denominator | Center numerator | Short-arm numerator |
| --- | --- | --- | --- |
| 3 | 1+q^6 | [3]_q[4]_q | t[3]_q(1+q^2) |
| 4 | 1+q^9 | [4]_q[6]_q | t[6]_q(1+q^2) |
| 5 | 1+q^15 | [6]_q[10]_q | t[10]_q(1+q^2+q^4) |

For m=3, either length-two arm has numerator
t^r h_(2−r)[4]_q. For m=4 the medium and long numerators are
t^r h_(2−r)[4]_q(1+q^3) and t^r h_(3−r)[6]_q. For m=5 they are
t^r h_(2−r)[10]_q(1+q^3) and t^r h_(4−r)[6]_q(1+q^5).

Every displayed numerator is nonnegative. Before the first nonconstant
denominator term, the inverse series has exactly those coefficients.
Thus (13) gives center-corner lower bounds (12) through path degrees
10,16,28 respectively. The return generators give a surjection
R_m -> e_o Pi(E_(m+3)) e_o. The spanning bounds in Section 4 have
exactly these same coefficients and no higher terms. Hence the
surjection is an isomorphism and every listed word is independent.

In particular, the respective nonzero top words are

```text
R_3: W=x^2 y x^2,
R_4: Z=x^3 c,
R_5: T=x^4 e.                                           (17)
```

This proves exact bases using a spanning argument and a presentation
inequality, without checking a finite set of overlaps by computer or
importing a preprojective Hilbert-series theorem.

## 6. Complete ordinary cyclic reduction

We recall the cyclic reduction of Sections 2–3 of the elementary
exceptional note, retaining the terms that disappear only after
inverting two. This argument takes place in the vector-space quotient
(2), so cyclic classes cannot be multiplied arbitrarily.

For a cyclic word containing at least two y letters, record the x gaps
between successive y letters. A gap zero, one, or two can be reduced
by (3), and each resulting term has fewer y letters. Since x^5=0,
the remaining cyclic words use only gaps three and four. Put

```text
a=yx^3,       b=yx^4,       f=yx^2.
```

They are cyclic words in a,b. A gap two between two distinct gaps at
least three has zero class: insert the third identity in (3); in
each term an adjacent gap reaches five after a cyclic cut. This is
used only when there are at least three y letters.

Write F=cx+d+xc+x^2yx^3+x^3yx^2=0, the sum version of (4).
For every nonempty block word B in a,b, take the trace of Fx^2 B.
Its terms are [a^2B], [bfB], [xafB], and [x^3bB], with zero
terms suppressed. The last three vanish by the gap-two observation
or by moving their initial x powers to the end. Therefore

```text
[a^2B]=0 for B nonempty.                                (18)
```

For B empty, the same relation gives 2[a^2]+[bf]=0; the last class
is zero by (3) multiplied by x^4 and cyclic rotation. This supplies
no vanishing of [a^2] in characteristic two.

Similarly, Fx^3 B gives
[abB]+[baB]+[xaaB]=0. For B nonempty the last term is covered by
(18) after a cut, or by x^5=0. Hence

```text
[abB]=[baB] for B nonempty.                              (19)
```

For B empty its three terms have the same cyclic class, so
3[ab]=0 and [ab]=0 in characteristic two. Finally Fx^4 b^r,
r≥0, gives [b^(r+2)]+[xab^(r+1)]=0; the second term vanishes on
moving its initial x to the final x^4. Thus [b^j]=0 for j≥2.

These identities handle arbitrary block counts. A word with at least
three blocks and two a blocks can use (19) to make them adjacent and
then use (18). A word with just one a is [ab^r]. For r≥3 its word
degree 4+5r exceeds fourteen, so it is zero by Section 4. The only
remaining such word is [ab^2].

For one-y words t_j=[yx^j], the pure arm powers give t_0=0 and
2t_1=0. Comparing the traces of yxy=xyx+x^3 and the first identity
in (3) times x gives 3t_2=0, hence t_2=0. The third identity in
(3), multiplied by x and traced, has left side t_4 by yxy=xyx+x^3
and right side 4t_4, giving t_4=0 in characteristic two. Also
t_j=0 for j≥5. No vanishing of t_3 follows.

Thus (2) for R_5 is spanned by

```text
[yx], [yx^3], [a^2], [ab^2],
of word degrees 2,4,8,14.                               (20)
```

For R_4 the b terms vanish, leaving degrees 2,4,8. For R_3 also
x^3=0, leaving only degree two. The next section proves every
remaining class is nonzero.

## 7. Nonvanishing of all ordinary classes

In R_3 word degree two has basis x^2,xy,yx. Modulo commutators and
pure arm powers, x^2 vanishes and xy=yx, leaving a one-dimensional
space. Indeed y^2=x^2+xy+yx adds no further relation. Thus [yx] is
nonzero, and the quotient maps R_5 -> R_4 -> R_3 show it is nonzero
in all three cases.

For R_4, map x to p+q and y to p in
k<p,q>/(p^2,q^2,(p+q)^4), the type-D6 center presentation.
All defining relations hold. Pure powers of x,y,x+y map to pure
arm powers for that star, so this induces a map on the trace
quotients (2). The class [yx^3] maps to [pqpq], nonzero by the
exact alternating-word functional in Section 4 of the type-D note.
It is consequently nonzero in R_4 and R_5.

For the top class of R_4, (5) with x^4=0 gives cx^3=x^3c.
Hence a^2=cx^3=Z, the nonzero word in (17). Word degree seven has
basis

```text
v_1=x^3yx^3,       v_2=x^2c.
```

The following products follow from (3) and (5):

```text
xv_1=v_1x=0,       yv_1=v_1y=Z,
xv_2=v_2x=Z,       yv_2=v_2y=Z.                         (21)
```

Therefore every degree-eight commutator is zero: commutators in
an algebra generated by x,y are spanned, in a fixed positive degree,
by [x,w] and [y,w] with w of preceding degree, by successive cuts.
Pure arm powers in degree eight are already zero in the algebra.
Thus the top functional Z->1 descends to (2), proving [a^2]≠0.
The quotient from R_5 proves its nonvanishing there as well.

For R_5 word degree thirteen has basis

```text
w_1=x^4dx^3,       w_2=x^3e.
```

Let T=x^4e. The identities above give

```text
xw_1=w_1x=0,       yw_1=w_1y=T,
xw_2=w_2x=T,       yw_2=w_2y=0.                         (22)
```

We spell out the last less immediate equality. Iterating (5) four
times, the two surviving u terms cancel, giving

```text
cx^4=dx^3+xdx^2+x^2dx+x^3d+x^4c,
c^2=xdx^3+x^3dx.                                       (23)
```

The second follows by expanding the middle y^2 of c^2 and then
using the first formula times y. Now yw_2=cx^4c. In the first
formula of (23), multiplication by c on the right gives T from
the first term, zero from the second and third terms, T from the
fourth, and zero from the fifth by the second formula. Thus it is
zero. The other assertions in (22) follow directly from (6)–(8);
for instance yw_1=(ex)x^3=ex^4=T.

All degree-fourteen commutators therefore vanish. The pure arm powers
also vanish, and T is nonzero by Section 5. Its cyclic class is
[b a b]=[ab^2], because T=x^4yx^4yx^3y. This proves the last
nonvanishing in (20). Combined with the spanning reduction, it proves
the exact ordinary trace dimensions:

```text
E6: dimension one at path degree 4;
E7: dimension one at path degrees 4,8,16;
E8: dimension one at path degrees 4,8,16,28;
all other positive degrees: zero.                       (24)
```

## 8. The E6 reflection sector

Work in R_3, with theta exchanging x and y and fixing z=x+y.
The bases from (11), by word degree, are

```text
1: x,y;
2: x^2,xy,yx;
3: p=x^2y, q=xyx, r=yx^2;
4: U=x^2yx, V=xyx^2;
5: W=x^2yx^2;
≥6: zero.
```

In the twisted trace it suffices to impose the single-letter cuts
xw=w y and yw=w x, and to kill the powers of the fixed arm z.
In degree one the cuts identify x and y; [z]=[x+y]=0 adds nothing
in characteristic two. The result has dimension one.

In degree two the cuts identify x^2,xy,yx. The value-one functional
on these three basis vectors respects every cut. The only relevant
fixed-arm power is z^2, already zero. This gives another one-dimensional
space.

In degree three, the x cut with w=x^2 kills p; the x cut with w=xy
kills q, since xy^2=q+p. The y cut with w=x^2 kills r. Hence this
degree is zero. In degree four the x cut with w=p kills U, and
the y cut with w=r kills V.

In degree five all cuts are zero as elements of R_3. Explicitly,

```text
xU=Uy=0,       xV=Vy=W,
yU=Ux=W,       yV=Vx=0.                                 (25)
```

These follow from (3) with x^3=0. The nonzero top functional W->1
therefore descends to the twisted trace. No fixed-arm power remains
in this degree, since z^2=0. We have proved

```text
dim T_theta(Pi(E6))_d=1 for d=2,4,10,
and zero in every other positive degree.                 (26)
```

The action of theta on its own twisted trace is trivial: moving a
whole word past the empty word identifies it with its theta-image.
The residual reflection therefore does not reduce these dimensions.
It also acts trivially on the ordinary degree-four class, since it
interchanges yx and xy.

## 9. Transport to every period

For an ordinary model, (1) selects exactly the degrees in (24) with
s dividing d/2−1. These integers are respectively 1,3,7,13, so
their positive divisors give the pure rows of the first table.

For the E6 reflection, an ordinary sector in degree four would
require s=1, but then (1−d/2)/s=−1 is odd and the sector is
twisted. Thus it supplies no extra ordinary case. The twisted
degree four indeed occurs for s=1. The twisted degree ten requires
s|4 and 4/s odd, hence s=4. Degree two is below the correction
threshold. This proves every entry and exclusion in the abstract
table, including the residual-action check and the representatives.

## 10. A uniform top-return proof for E8

We prove nonzero path-degree-twenty-eight returns at every E8 vertex,
over every field. This will remove the period-seven correction.
The determinant method here is integer linear algebra and does not
use a Frobenius, socle, or classification theorem.

Let D be the E8 polynomial in Section 5 and put

```text
K=(1+q^3)(1+q^5)/(1+q)=(1−q+q^2)(1+q^5),
B(t)=(1+t^30)(I−tM+t^2 I)^(-1).
```

By (16), B is K times the adjugate matrix. Its entries can be
expanded along unique paths in the tree. The center row was already
shown nonnegative. For vertices at distances r,a in different arms
i,j, the entry is

```text
t^(r+a) h_(L_i−r) h_(L_j−a) K h_(remaining arm).
```

The three factors K h_remaining,
for pairs of arm lengths (1,2), (1,4), (2,4), are respectively

```text
(1−q+q^2)[10]_q,
(1+q^2+q^4)(1+q^5),
(1+q^3)(1+q^5).                                        (27)
```

They have nonnegative coefficients. For the first use
(1−q+q^2)[a]_q=1+q^2+...+q^(a−1)+q^(a+1), for a≥2,
with the middle sum empty when a=2.

For vertices on the same arm of length L, at distances r≤a, the
entry is

```text
t^(a−r) h_(L−a) K J_(r−1),                             (28)
```

where J_(r−1) is the determinant of the center, the other two full
arms, and the retained initial r−1 vertices of this arm. These are
again minors obtained by deleting the unique path. The factors KJ
are as follows, in order of r along each arm:

```text
L=1:
  (1−q+q^2)[8]_q(1+q^5).

L=2:
  (1−q+q^2)[7]_q(1+q^5),
  (1+q^3)(1+q^5)(1+q^6).

L=4:
  (1−q+q^2)[10]_q,
  (1+q^3)(1+q^4)(1+q^5),
  (1+q^4+q^8)(1+q^5),
  (1+q^9)(1+q^5).                                      (29)
```

For verification, the determinants J in the long-arm row are those
of A4, D5, E6, E7: [5]_q, (1+q)(1+q^4),
[3]_q(1−q^2+q^4), and (1+q)(1−q^3+q^6). In the medium row
they are A6 and D7: [7]_q and (1+q)(1+q^6). The short row is
A7, with [8]_q. These determinant identities all follow from the
path recurrence and the center expansion (14). Substitution into K
gives (29), including
(1+q^2+q^4)(1−q^2+q^4)=1+q^4+q^8.

Thus every coefficient of B is nonnegative. Its diagonal entries
are monic of path degree twenty-eight, and an off-diagonal entry
has degree twenty-eight minus the distance between its vertices,
as is also immediate from the minor formulas. Consequently

```text
U_0,...,U_28 are entrywise nonnegative,       U_28=I.
```

Indeed division by 1+t^30 does not affect those coefficients.
The presentation inequality (13) now proves
dim e_v Pi(E8)_28 e_v≥1 at every vertex v, in every field.

## 11. Deletion-brick restrictions

Nonzero homogeneous preprojective paths lift from a fixed sheet with
their contextual relations intact. Between vertices of equal root
depth, a path of degree 2h has sheet displacement h. If its endpoint
is identified with its starting vertex by the deck action, it becomes
a nonzero endomorphism of the cyclic mesh category. Positive degree
is radical: the arm reduction and the finite bases above make these
Dynkin categories, and their finite-sheet models, finite-dimensional.

For all pure E models, deleting down to the central D4 star excludes
s=1,2 by its nonzero degree-four returns. In reflected E6 the same
deletion carries the short-arm interchange on D4 and excludes s=1.
These are the explicit degree-four calculations retained in the
type-D note, not an imported classification of forbidden algebras.

For E7, the integer recurrence proof in Sections 4–5 of the elementary
exceptional note establishes a nonzero degree-sixteen return at every
vertex over every field. Its height is eight. Thus s=1,2,4,8 give
brickless models. E8 contains the induced E7 subtree, obtained by
deleting the outermost vertex of its longest arm in all sheets, so
the same four periods are excluded there.

Section 10 adds the degree-twenty-eight return at every E8 vertex.
Its height is fourteen. Hence s=1,2,7,14 are also brickless. In
particular s=7, which the abstract degree-sixteen obstruction allowed,
is excluded by a different, longer return.

All these are genuine object-deletion quotients: terms through deleted
vertices disappear from the meshes, leaving precisely the induced
subtree model. Rescaling the original meshes first preserves this
description. Applying these necessary exclusions to the abstract
correction table gives exactly the conditional table in Section 1.

## 12. Independence audit and canonical boundary

The proof gives three distinct kinds of evidence. The lift/forget
and arm-elimination maps are exact. The indexed spanning sets are
closed under both generators, and the presentation lower bound proves
their independence. Finally the trace reduction has a nonvanishing
argument for every retained degree, including the two top functionals
and the E6 twisted functional. The distinction between these steps
prevents a mere spanning bound from being promoted to an exact cokernel.

For ideas and comparison, this work consulted Travis Schedler,
*Zeroth Hochschild homology of preprojective algebras over the integers*,
[arXiv:0704.3278v3](https://arxiv.org/abs/0704.3278v3), local versioned
source `references/items/arxiv/0704.3278v3/source/theorem-a2-3.tex`.
Lines 5870–5886 give related affine word relations; lines 6105–6146
give the known ordinary torsion list. Its stated proof at 6230–6241
uses finite calculations and Magma checks, so that proof is not an
input here. All algebra identities, spanning bounds, nonvanishing
arguments, and period exclusions needed here have been proved above.
There is no newly retained specialized literature result whose proof
could silently import multiplicative bases or standardness.

This is a lead-agent proof, with a lead-agent dependency and correctness
check; it has not received a fresh independent audit or owner verification.
No computer algebra, finite computational certificate, ray-category
analysis, cleaving diagram, marked-form theorem, or covering classification
enters these proofs.

Together with type-A elimination and the exact type-D theorem, every
periodic component satisfying deletion-brick now has at most one
positive characteristic-two mesh-correction coordinate. This completes
the exact abstract type-E goal. It does not complete the characteristic-
two program: which remaining components occur in actual module categories,
which coordinates integrate, their changes under nonlinear generator
choices, and the comparison with the old intrinsic marking remain open.

## Canonical implications

The exact type-E milestone is proved/agent, including all periods, scalar
polarizations, and the E6 reflection. The necessary deletion-brick
exclusions reduce the exceptional possibilities to those in Section 1.
Together with the type-A and type-D theorems, at most one positive mesh
coordinate remains per periodic component, always in degree 2s+2.
Integration, parameter equivalence, module realization, and the intrinsic
marking comparison remain open. No manuscript is changed.
