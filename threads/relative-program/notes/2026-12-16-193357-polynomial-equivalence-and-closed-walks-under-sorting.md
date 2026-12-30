# Polynomial equivalence and closed walks under sorting

Date: 2026-12-16T19:33:57+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. The complete linear recurrence

Let K(z) be a polynomial [graded mesh](2026-12-16-183934-equidistribution-for-arbitrary-finite-translation-quivers.md), with
valuation allowed and no realization assumption. Start with a
left greedy omission mask D and let E be its right greedy
answer by [middle sorting](2026-12-16-193002-the-matching-in-a-long-window.md). Let U be the largest
submask of D greedy on both sides, equivalently the complement
of its [sign hull](2026-12-16-192601-paths-from-the-boundary-and-paths-from-infinity.md). As usual use one height as
period, or take the residue copies of a longer period.

**Theorem.** By invertible polynomial operations,

    K_DD  ∼  K_UU ⊕ 1_{D∖U},          K_EE  ∼  K_UU ⊕ 1_{E∖U}.         (1)

There is no stabilization. All operations have polynomial
inverses and are identity in degree zero with the indicated
orderings. The extra identity blocks have the same size. In
particular the whole polynomial cokernel is preserved, with
its elementary divisors at multiple roots. The outer matrix
is common, and a canonical isomorphism of cokernels is given
below.

In fact (1) holds over the **positive walk category** of
[the groupoid theorem](2026-12-16-184605-the-homotopy-class-of-a-match.md), before evaluating any
walks. Thus it holds simultaneously on covers, for arbitrary
finite-dimensional local systems and with several grading
variables. For split integral meshes all operations can be
taken with integral coefficients. On scalar specialization
one can use any commutative base ring in that case.

For [ordinary boundary matching](2026-12-16-183934-equidistribution-for-arbitrary-finite-translation-quivers.md) the situation
is different. It still preserves the logarithmic determinant
in **each free homotopy class** of closed walks, and hence
all twisted determinants. But the Jordan blocks can change,
as can the growth order of the path spaces.

## 2. Elimination on just one side

First work over scalar polynomials. Put F = D ∖ U. Order D
as U,F and write

    K_DD = [ A B ] ,     L = −C A⁻¹,      H = J + L B.
           [ C J ]

Compute these expressions initially as series. The first
important fact is that L is polynomial. Indeed every f in
F starts a pair in the mesh obtained by eliminating U, by
[the full hull condition](2026-12-16-192601-paths-from-the-boundary-and-paths-from-infinity.md#4-the-determinant-and-the-full-hull).
Its full eliminating row is supported between the ends of
that new pair by [rigidity](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#5-rigidity-of-a-positive-coefficient).
Thus the span of row f of L is at most that pair degree.
The second fact is that H⁻¹ is polynomial, since H is the
principal matrix on F after elimination and det H = 1 by
the same full hull condition.

Consequently all three operations

    [ 1 −BH⁻¹ ] [ 1 0 ] [ A B ] = [ A 0 ] ,     then scale H to 1,
    [ 0    1  ] [ L 1 ] [ C J ]   [ 0 H ]

are polynomial, as are their inverses. This proves the left
part of (1). On the right the columns on the extra omissions
are paired, and the dual operations on columns apply. The
maps on cokernels need no ordering of the extra identities.
For K_DD the projection and section through A are

    [ 1 − BH⁻¹L ,  −BH⁻¹ ]      and      [  1 ].
                                         [ −L ]

For K_EE they are just coordinate projection to U and
inclusion. These last assertions follow directly from the
column operations putting K_EE in diagonal form.

The proof uses the asymmetry of the two ends. There is no
reason for both off-diagonal eliminating blocks to have
finite support.

## 3. Positive walks

Let Π be the groupoid on the original arrows and translation
arrows with the mesh identifications, using the conventions
of [the groupoid theorem, §2](2026-12-16-184605-the-homotopy-class-of-a-match.md#2-the-groupoid).
Use finite sums of classes represented by forward walks, and
form matrices with entry at x,y supported on walks x to y.
Equivalence in (1) means invertible operations in these
spaces on the separately specified label sets.

The conclusions of [classwise elimination](2026-12-16-184605-the-homotopy-class-of-a-match.md#4-why-there-is-no-hidden-cancellation)
apply unchanged to a sign hull. Here is the only additional
detail needed for its proof. Before compression in the valued
case the inverse on U and both one-endpoint inverses must be
nonnegative. On a finite height interval the signs are exactly
the ordinary boundary tests **there**. The tagged ladder on
the copies in that interval gives the required nonnegativity
before compression. Empty marks cause no issue by
[the valuation convention](2026-12-16-183934-equidistribution-for-arbitrary-finite-translation-quivers.md#6-valuations).
As the intervals exhaust the lift this proves the assertion.
The same argument for the inverse on any left or right greedy
mask gives nonnegativity before compression. The finite
homogeneous path argument of the cited proof now gives
nonnegativity on every walk class separately.

Hence L and H⁻¹, the latter a subblock of the full inverse on
D, have nonnegative coefficients at all classes. Their finite
support in degree after specialization therefore gives actual
finite support. The same holds on the other side. This proves
(1) in the stated category, using only addition, multiplication
and inverses at constant term one. At integral weights the
coefficients are integral by formal inversion. The identities
survive substitution. For a local system, for example, replace
each entry g by z to the power of its length times the transport
matrix in traversal order, either using row vectors or the
opposite convention on fibres. Matched labels have equal fibre
dimensions since their matched walks connect them.

This also gives the extension of the matching classes to sign
sorting. Indeed the sign tests are unchanged under regrading
by any other positive weights on the original finite mesh
consistent with Π, by nonnegativity class by class and the
converse by summation. After the first elimination use the
ordinary recursion with its class labels. Full lifts of masks
to finite covers have the same sign tests in both directions
by nonnegativity and by compression, and sign hulls lift by
the path criterion with the two unbounded ends. For the latter
lift a witness through any chosen sheet, or project it back.
The path spaces split by walk class, so a nonzero path stays
nonzero in both directions. The same argument works with
the cyclic copies for valuations. Thus the sign matching
classes too determine the individual matches on all finite
covers.

## 4. Closed walks for both problems

For a square matrix Z with constant term one, take the sum
of the diagonal entries of its formal logarithm, writing
each closed walk in its conjugacy class in Π. Denote this
by λ(Z). The result is an element of the product over positive
lengths of the real vector spaces with bases the corresponding
free homotopy classes. Each coefficient has finite support.

For both the ordinary and sign matchings we have

    λ(K_DD) = λ(K_EE).                                                (2)

To prove this, λ is additive on products. Indeed multiply
each term of length m by a scalar t^m. The trace in classes
is cyclic since xy and yx are conjugate whenever defined as
closed walks. Formal differentiation gives

    (Tr log Z)′ = Tr(Z⁻¹ Z′),

which is additive on products by the same cyclic identity.
All constant terms of the logarithms are zero. In particular
block unitriangular operations do not affect λ.

At the first step of either recursion this gives

    λ(K_DD) = λ(K_UU) + λ(H),

using **its own** stationary submask U and working with
series throughout. The other side has the same first term.
Use induction in the principal problem. Transporting by
successors conjugates each x,y entry by the inverse of
the translation walk at x on the left and the translation
walk at y on the right, by
[rotation in the groupoid](2026-12-16-184605-the-homotopy-class-of-a-match.md#3-the-statement-before-specializing-length).
In a cyclic word these cancel except for a conjugation at
the base point. This proves (2), with the terminal case
immediate. This proof also permits locally finite series of
arrows from I to P, keeping the initial grading fixed.

Applying traces in any finite-dimensional local system and
exponentiating gives equality of the two twisted determinants
with their grading variables. The scalar determinant of
[the earlier comparison](2026-12-16-192601-paths-from-the-boundary-and-paths-from-infinity.md#4-the-determinant-and-the-full-hull)
is the trivial local system. One may also use a further
abelian grading on Π to record individual loop weights.

## 5. A Jordan block that ordinary matching separates

Use labels t,p,i with one pair p to i of degree two, loops
of degree one at all three vertices, and arrows

    t → p → i

of degree one. The middle of the pair is p plus i. Rotation
holds. Here P = {t,p}, I = {t,i}. Omit D = {t,p} on the
left. The ordinary hull of {i} is {p,i}. Indeed p must
be added on the right as every path from p to I goes to i,
and t stays out by its identity. Thus t is stationary, and
the next step gives E = {t,i}. In the displayed orders

    K_DD = [ 1−z  −z  ] ,             K_EE = [ 1−z   0  ].
           [  0   1−z ]                      [  0   1−z ]

The first cokernel is a single block of length two at z = 1,
the second a sum of two simples there. In the first inverse
the coefficient of degree j in the off-diagonal entry is j,
whereas the second inverse has constant dimensions on the
diagonal and zero elsewhere off it.

For sorting the same D already passes the right sign test.
The additional column of the right test has entries z²/(1−z)
and z. Thus this time both vertices stay fixed. This example
isolates the obstruction in the polynomial argument. In the
ordinary recursion H = 1−z on p, and its inverse is infinite.

## Canonical implications

The sign bijection preserves the full polynomial presentation
up to equivalence through the stationary omissions. Both
bijections preserve the cyclic trace in each conjugacy class.
The ordinary recursion can alter extensions between equal
primary factors.
