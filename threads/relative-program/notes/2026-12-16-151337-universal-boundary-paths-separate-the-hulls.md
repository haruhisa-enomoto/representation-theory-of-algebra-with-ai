# Universal boundary paths separate the hulls

Date: 2026-12-16T15:13:37+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. The extra boundary relations can matter

A hull in a finite extriangulated category is determined by
the maps between projectives and injectives factoring through
it if the projective sinks are monic, by
[the boundary theorem](2026-12-16-150517-classifying-hulls-by-maps-between-the-boundaries.md). Here is what to do in the
full generality of the equidistribution problem.

First see why the issue arises. Use a cyclic quiver

    1 → 2 → 3 → 1

with paths of length three zero over a field. Use the right
projectives P₁,P₂,P₃, their factors listed from top to socle
as 123, 231, 312. Let x be the simple 1 and y the module 23.
Take the exact subcategory

    C = add(P₁,P₂,P₃,x,y).

Here the projectives are also the injectives. To check this,
the projectives of the algebra are the uniserial injectives
at the three socles, directly by path duality. The only
nonsplit extensions between the two other indecomposables,
up to endpoint automorphisms, are

    y → P₁ → x,              x → P₂ → y.

Indeed use these projective presentations and the facts that
x,y are Hom-orthogonal bricks. Each of the two identities on
the kernels gives a nonsplit extension since the corresponding
middle is indecomposable. Matrices of both sorts of extensions
reduce independently to rank form by changes on the end terms.
This proves extension closure, and identifies the two boundaries.

The hull of P₃ is just add P₃. A quotient of its sums has
only 3 on top and a submodule only 2 in the socle. Either
condition in this category leaves only sums of P₃. Nevertheless
all maps between the boundaries through x already factor
through P₃. The only relevant composite up to scalar is

    P₁ → x → P₂,

and it equals the composite through P₃ using the image 12 in
P₃ and the image 31 in P₂. Choose the path maps on cyclic
generators. Thus the actual boundary subbimodules for P₃ and
P₃ ⊕ x coincide, while their hulls differ. The argument uses
only the indicated elementary modules, with no computation or
classification of module categories.

## 2. Use only the mesh relations

Take any [graded mesh](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#2-the-data-and-the-recursion).
In particular it may be the original mesh of any category
in the categorical theorem, or an inherited mesh after any
number of steps. Use P,I for the unmatched columns and rows.

Use the auxiliary graded path category M with **only the
mesh relations** as in [the path test](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#3-a-path-interpretation-of-the-sign-test).
Thus for integral weights use the specified number of arrows.
For valuations use the biregular copies there, taking all
copies of every chosen label. Pair nonempty meshes by the
indicated cyclically equivariant arrow matchings. An empty mesh
requires no relations and we retain its original boundary marks,
even when the endpoint copy counts differ. Choose any field.
Use finite path sums. Each weight component is finite.
For a label x put

    A_x = [copies of x]_M(P,I) ⊆ M(P,I),

where P,I also denote the sums of all the respective copies.
These are graded subspaces, in fact subbimodules. Use a direct
sum of Hom spaces over the endpoints. Write H for the smallest
closure both ways, using the two positivity tests.

**Theorem.** For every subset T,

    x ∈ H(T)   ⇔   A_x ⊆ Σ_{y∈T} A_y.                               (1)

In particular hulls embed by a join-preserving map into the
lattice of subspaces of one fixed vector space. One can truncate
at a **single finite weight** simultaneously for all subsets.
For an ordinary degree-two mesh on n labels, weight 4n suffices.
The subspaces can be taken over any field, including a finite
field. In the categorical case this recovers the hulls in C
without needing monic projective sinks in C.

The numerical form is as follows. For a hull B extend
G_B = (K_{DD})⁻¹ by zeros on B, with D its complement. Then
every nested proper inclusion of hulls gives

    B ⊊ C₀   ⇒   (G_B)_{P,I} ≥ (G_{C₀})_{P,I},   with inequality
                 strict in at least one coefficient.                 (2)

The matrix on the left counts the graded dimensions left
between the boundaries after killing B in M, compressed on
normalized sums of copies. This asserts strictness on comparable
hulls. No claim that dimensions alone distinguish incomparable
hulls is needed.

## 3. Why the witness can be chosen between the old boundaries

Use L_B = −K_{BD} G_B, R_B = −G_B K_{DB} with the appropriate
rectangular blocks. Extend L_B to a matrix on B × V and R_B
to V × B with identity blocks at B. These are nonnegative
series. Write S for the Schur complement at B. It has boundaries
P_B,I_B, which need not lie in the old ones. The crucial facts
are

    (R_B)_{P,b} ≠ 0  for each b in P_B,
    (L_B)_{a,I} ≠ 0  for each a in I_B.                              (3)

For example B ∖ {b} is left closed in S. Its only omitted column
has no positive term beyond the constant one, so the mixed
inverse is nonnegative. It is therefore left closed in K by
[compatibility of restriction](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#6-why-the-recursion-is-reversible).
The boundary argument of
[§4 of the mesh theorem](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#4-why-paths-from-the-boundary-suffice)
gives a nonzero entry from some original p in P in the inverse
column at b. By block inversion this entry is
(R_B)_{p,b} (S_{bb})⁻¹. This proves the first assertion, and
transposition gives the other.

Take a smaller hull T ⊊ B and put F = B ∖ T. Then T is a hull
in S. The inverse G′ = (S_{FF})⁻¹ is nonnegative. It has a
nonzero entry from some b in P_B ∩ F to some a in I_B ∩ F.
Indeed T cannot contain I_B by right closure, and any omitted
a there has such an entry by left closure and the same boundary
argument. Apply block inversion again, extending G′ by zero
on the rest of B. We get the identity of full matrices

    G_T − G_B = R_B G′ L_B.                                          (4)

The chosen entry and (3) give a positive contribution between
old boundaries. All other contributions are nonnegative. This
proves (2).

## 4. From the inverse to the actual subspaces

By the path test, left and right closure in K are precisely
the factorization closures in M from P and to I. Thus passing to
either closure leaves Σ_{y∈T} A_y unchanged. For a hull B,
the quotient by this sum on the boundaries is exactly the
boundary block of M/[B]. We justify the dimension assertion
also for the copies.

There is no empty original pair with an endpoint outside B.
On the surviving copies the presentation is the principal
mesh presentation. Every surviving copy is reached from a
surviving projective by [the path test](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#4-why-paths-from-the-boundary-suffice).
The tagged ladder of [§3 there](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#3-a-path-interpretation-of-the-sign-test)
therefore proves nonnegativity of the full inverse series on
the copies, before compressing. Indeed each surviving target
for a relation ending off B has a matched predecessor among
the original copies, so the same split scalar maps used there
apply directly to the integral diagram with the copies.
Equivalently run the argument for the inverse alone on the
surviving copies, whose unmatched columns include the surviving
original projectives. This last observation avoids any convention
for unmatched copies of an original empty pair.

In a finite interval of heights the inverse of the occurrence
matrix is given by just the corresponding coefficients of this
series, by convolution. It is nonnegative. The
[finite acyclic calculation](2026-12-16-121503-full-subcategories-of-graded-dg-mesh-categories.md#2-when-the-inverse-is-nonnegative)
identifies this inverse with the dimensions of paths modulo
relations on that interval. All paths and relations between
the chosen endpoints stay inside. This proves the full
dimension assertion, with no need to assert detection from
the original projectives in a window cut off at its left edge.

On normalized sums of copies the principal matrix acts by K_DD,
so its inverse compresses to G_B. Thus (2) implies strict
inclusion of the boundary subspaces on every proper inclusion
of hulls. Applied to H(T) ⊆ H(T ∪ {x}), this proves (1).

Finally there are only finitely many inclusions, so a finite
bound for the weight witnesses exists. In degree two each entry
of G_B has denominator of degree at most 2n with constant one
and numerator of degree at most 2n, by cofactors. A nonzero
difference therefore has a nonzero coefficient through 4n.
The same argument with the corresponding degree bounds works
for polynomial meshes of arbitrary degree.

## Canonical implications

The first invariant of the categorical proof can always be made
complete by using the universal graded mesh. Formula (4) puts a
strict witness between the original projective and injective
labels, even as the boundaries move.
