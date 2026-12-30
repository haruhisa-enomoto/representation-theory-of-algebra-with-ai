Date: 2026-09-07T17:39:38+09:00
Agent: Codex
Status: proved/agent

# The exact deletion-brick boundary for residual mesh models

## 1. Result

Let k have characteristic two. Normalize the nonzero scalar mesh
coefficients of a finite stable component. Say that it satisfies
deletion-brick if every nonempty quotient obtained by deleting object
identities has an object with endomorphism ring k. Composition is
left to right.

Among stable models with a nonzero positive mesh-correction cokernel,
the ones satisfying deletion-brick are exactly

```text
D_n: N=n−2, s+1≤N<2s,
     rho=id for odd s or the short-arm interchange for even s;
E6:  rho=reflection, s=4;
E7:  rho=id, s=7;
E8:  rho=id, s=13.                                     (1)
```

Each has its single positive coordinate in degree 2s+2, as before.
The period-three E7 and E8 candidates from the earlier necessary
table are excluded by a brickless quotient of type E6 at period three.
The abstract correction and integration calculations for those two
excluded models remain valid; they cannot occur as periodic deletion
quotients in the module-category problem.

There is also a sufficiency assertion which limits further use of
this condition. Every local deformation B_lambda of every model in
(1), including lambda nonzero, satisfies deletion-brick. In fact all
its leaf objects have endomorphism ring k, and deleting all leaves
gives a homogeneous type-A category all of whose objects have
endomorphism ring k. Thus no further restriction on the models in
(1), or on their parameter values, can follow from deletion-brick
alone. Module realization inside a full indecomposable category is
still a separate question.

## 2. Exact low-degree dimensions already available

For a Dynkin tree Delta let H_q(i,j) be the dimension of the
degree-q path space in Pi(Delta). Put

```text
U_0=I,     U_1=M,     U_(q+1)=M U_q−U_(q−1),            (2)
```

where M is its ordinary integer adjacency matrix. Section 3 of the
[integration note](2026-09-07-144241-all-residual-mesh-coordinates-integrate.md)
reconstructs the homogeneous Frobenius structure and shows that the
kernel of each quadratic relation map has its first generator in
degree L+2, where

```text
L=2N for D_n;       L=10,16,28 for E6,E7,E8.            (3)
```

The arrow-prefix relation presentation consequently gives

```text
H_q=U_q for 0≤q≤L+1.                                 (4)
```

Indeed its dimension-series identity is
(I−tM+t^2 I)H(t)=I+K(t), and K has no terms below L+2.
This strengthens the earlier presentation lower bound to equality
in exactly the range used below. Every U_q is an integer dimension
matrix; reductions of its integer entries in the coefficient field
are not being taken.

We also use the proved homogeneous Frobenius pairing. If nu is its
Nakayama permutation, multiplication pairs Pi(Delta)_q(i,j)
perfectly with Pi(Delta)_(L−q)(j,nu(i)). The induced permutation
is a diagram automorphism fixing the branching vertex.

## 3. E6 at translation period three has no brick

Label E6 by a center c, two arms c–x_1–x_2 and c–y_1–y_2,
and its short leaf z. We compute the diagonal of U_6 directly:

```text
U_6=M^6−5M^4+6M^2−I.                                 (5)
```

For any vertex i of a tree, write d_i for its valency and b_i for
the number of vertices at distance three from i. Counting walks gives

```text
(M^2)_(i,i)=d_i,
(M^4)_(i,i)=d_i^2+sum_(j adjacent i)(d_j−1),
(M^6)_(i,i)=sum_(j adjacent i)(d_i+d_j−1)^2+b_i.        (6)
```

For the last equality, a three-step walk ends at a neighbor or at
distance three. At a neighbor j there are d_i+d_j−1 such walks;
at distance three there is exactly one. Summing the squares counts
the six-step returns.

Substituting the four vertex types of E6 into (5)–(6) gives

| Vertex | d_i | (M^4)_(i,i) | (M^6)_(i,i) | H_6(i,i)=U_6(i,i) |
| --- | --- | --- | --- | --- |
| c | 3 | 11 | 41 | 3 |
| x_1,y_1 | 2 | 6 | 21 | 2 |
| x_2,y_2 | 1 | 2 | 6 | 1 |
| z | 1 | 3 | 11 | 1 |

The last column is positive at every vertex. A path of degree six
from i to i has sheet displacement three in the rooted repetition.
By fixed-sheet lifting, its nonzero class gives a nonzero radical
endomorphism of every object of ZE6/<tau^3>. No object is a brick.

Now delete the outermost long-arm vertex in every sheet of pure E7
at period three. This gives exactly pure E6 at the same period.
For E8 delete the outermost two long-arm vertices instead. Mesh
terms through deleted vertices vanish, leaving the smaller tree's
mesh presentation. These are therefore genuine brickless object-
deletion quotients, excluding both period-three candidates.

The same exclusion holds for every scalar value in their integrated
local deformations. Use the equivalent leaf presentation from the
[leaf-normal-form theorem](2026-09-07-162346-leaf-presentations-of-characteristic-two-marks.md).
At s=3 its correction is b x^3 a in the short-leaf row. After the
indicated deletions, the x-arm has length two; its unchanged arm
meshes give x^3=0. The correction disappears, and the quotient is
again the homogeneous ZE6/<tau^3>, independently of lambda.

## 4. Every leaf is a brick in the remaining D models

Take a D model from (1), with short leaves a,b and long-arm leaf N
as in Section 6 of the
[exact D note](2026-09-07-134233-exact-characteristic-two-type-d-mesh-obstructions.md).
Since N<2s, (3) gives L=2N<4s. A positive endomorphism in the
orbit model must have path degree 2qs for some positive integer q.
Thus the only possible degree is 2s.

The exact short-leaf block of U_(2s), using the integer formula
proved in that note, is

```text
1/2 [1+(−1)^s   1−(−1)^s]
    [1−(−1)^s   1+(−1)^s].                            (7)
```

These halves denote integer zeros and ones, not division in k.
For pure translation s is odd, so the diagonal entries are zero.
For the short-arm interchange s is even, so the off-diagonal
entries are zero. These are precisely the endpoint spaces required
for a return to a short-leaf object downstairs. By (4), both
short-leaf endomorphism rings are k in all sheets.

For the long leaf the same folded-line formula is

```text
H_(2s)(N,N)=V_(2s)(N,N)+V_(2s)(N,−N),                 (8)
```

where V is the recurrence for the line with vertices −N,...,N.
The first term vanishes in every positive degree. The second can
be nonzero only in degree 2N, since its endpoints are the opposite
ends of that line. But s<N by s+1≤N, so it too is zero. The long
leaf is fixed by either diagram action and is consequently a brick.

These statements persist for every integrated B_lambda, because
its natural associated grading is the given mesh category. A
filtered endomorphism space with associated grading k is itself k.

## 5. Every leaf is a brick in the remaining E models

For E7 and E8 the Nakayama permutation is the identity: the
branch-rooted trees have no nonidentity automorphism. At periods
7 and 13 respectively the only possible positive endomorphism
degree is

```text
2s=L−2,                                               (9)
```

since 4s>L. Frobenius duality gives

```text
H_(L−2)(i,i)=H_2(i,i)=d_i−1.                          (10)
```

This is zero at every leaf.

For E6 its Nakayama permutation is the reflection rho. We verify
this rather than importing a permutation table. In the root corner
R_3, the existing degree-four and degree-five word identities give

```text
U=x^2 yx,       W=x^2 yx^2≠0,
xU=0,          Ux=W.                                 (11)
```

Let phi be the homogeneous Frobenius functional, nonzero on W,
and eta its Nakayama automorphism. If its vertex permutation were
the identity, eta would scale each arrow and hence take x to a
nonzero scalar multiple c x. But then
phi(xU)=phi(U eta(x)) would say 0=c phi(W), a contradiction.
The only remaining diagram automorphism is rho.

At period four, a positive endomorphism again has only one possible
degree, eight=L−2. Its fixed-sheet endpoint is rho(i), because
this is the reflected orbit model. The pairing now gives

```text
H_8(i,rho(i))=H_2(rho(i),rho(i))=d_i−1.                (12)
```

All leaf objects are therefore bricks. As in D, the associated
graded comparison makes the same assertion true in B_lambda for
every scalar lambda.

## 6. Deleting the leaves proves full sufficiency

Here is the elementary general observation. If a finite category H
has a set L of objects with endomorphism ring k, and H/(identities
in L) has endomorphism ring k at every object, then H satisfies
deletion-brick. A nonempty deletion quotient that retains an object
of L has that brick. If it retains none, it is a quotient of the
second category and any surviving object is a brick.

Apply this with all leaf objects, in every sheet. In each homogeneous
model of (1), deleting them leaves the following line:

| Original model | Remaining tree | Restricted action | Top path degree |
| --- | --- | --- | --- |
| D_n | A_(N−1) | identity | N−2 |
| E6, reflected | A_3 | reflection | 2 |
| E7 | A_4 | identity | 3 |
| E8 | A_5 | identity | 4 |

The periods stay s. Every top degree in the last column is smaller
than 2s, so fixed-sheet lifting gives no positive endomorphism at
any remaining object. Their endomorphism rings are k.

The deformed case gives exactly the same quotient. Put B_lambda
in its leaf presentation: its sole modified relation is in a leaf
row. Deleting all leaves removes that row and its correction, while
all remaining meshes are homogeneous. The completed presentation
therefore gives precisely the indicated type-A model. Equivalently
one may use the finite path truncation of B_lambda; the smaller
type-A category already vanishes above the displayed bound, making
that extra truncation redundant.

Sections 4–5 and the general observation prove deletion-brick for
every scalar value of every model in (1). Together with the earlier
exact A/D/E exclusions and Section 3, this proves the exact list
in Section 1. The statement concerns the models with a nonzero
positive correction space; it is not a classification of all stable
mesh categories having deletion-brick.

## 7. The ordinary-trace condition adds no restriction here

For clarity, deletion-brick already implies that all radical
ordinary trace classes vanish, including after further object
deletions. This follows by induction on the number of objects.
Choose a brick v. Off-diagonal maps are commutators with identities.
A radical cycle factoring through v can be rotated in the ordinary
trace quotient to a radical endomorphism of v, which is zero.
Deleting v therefore leaves just its identity class in addition
to the ordinary trace of the quotient. Repeat the argument there.
The surviving identities are independent, as detected by the
semisimple quotient. Thus

```text
H/[H,H] has exactly the surviving identity classes as a basis. (13)
```

The argument works for any finite split category with deletion-brick.
Consequently all the models and deformations in (1) also pass the
ordinary-trace tests that were obtained from module-category deletion.
Those tests cannot separate the remaining abstract candidates from
ones actually occurring in a full module category.

## Canonical implications

The current exceptional candidate list shortens to reflected E6 at
period four, E7 at period seven, and E8 at period thirteen. Their
correction degrees equal their local top degrees. The period-three
E7/E8 integration results remain abstract valid constructions, now
proved incompatible with the necessary deletion-brick condition.

The remaining D and E candidates, and every local deformation of
them, satisfy the full condition, not merely its tested necessary
bounds. Any further elimination must use stronger information about
the embedding into the category of all modules and its projective
objects. The marking-surjectivity problem for the constructed
multiplicative families remains open. No old carrier or isolation
theorem, computation, or manuscript edit is used.
