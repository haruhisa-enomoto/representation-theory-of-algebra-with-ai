Date: 2026-09-07T13:19:59+09:00
Agent: Codex

# Type-A periodic mesh obstructions vanish under the deletion-brick condition

Status: proved/agent

The model statements below hold over every field. In particular they remove the type-A periodic components
from the characteristic-two correction problem.

Write C for a finite-dimensional scalar mesh category and D_m for the
derivative of its quadratic meshes, from arrow corrections of path length m
to mesh values of length m+1. Assume that every nonempty quotient by a set
of object identities has an object with endomorphism ring k. Call this the
deletion-brick condition. Scalars in mesh relations are nonzero.

## 1. Exact result

For each connected periodic component of tree type A, coker D_m=0 for
every m>=2. More precisely:

1. In a pure translation model ZA_N/<tau^s>, s>=1, vanishing holds in
   every characteristic without the deletion-brick condition.
2. In the reflected model ZA_(2L+1)/<tau^s rho>, where rho exchanges the
   two arms and L>=1, the deletion-brick condition forces s>L. Its entire
   mesh-value space in path degrees d>=3 is then zero.
3. In the odd fold ZA_(2n)/<eta^r>, where eta is the half-translation,
   eta^2=tau^(-1), and r is positive and odd, the deletion-brick condition
   forces r>2n-1. Again every mesh-value space in degrees d>=3 is zero.

The scalar normalization and periodic-localization arguments used below
are the characteristic-free proofs in the existing conceptual argument.
No multiplicative-basis, standard-form, or characteristic-two marked-form
theorem is used.

## 2. A rectangular path basis for the preprojective algebra of A_N

Number the vertices 1,...,N along a line. An R step moves from v to v+1;
an L step moves from v to v-1. Normalize the preprojective relations as

    RL=LR at interior vertices,
    RL=0 at vertex 1,   LR=0 at vertex N.

This is the signed preprojective presentation in the increasing orientation.
Changing orientations or nonzero mesh signs along a tree rescales arrows,
so it does not change the path assertions being proved.

For a path starting at i, let a be its number of R steps and b its number
of L steps. Adjacent opposite steps can be interchanged at an interior
vertex. If a required interchange takes place at an endpoint, the path
is zero by the endpoint relation. Sorting all R steps before all L steps
therefore expresses every nonzero class as R^a L^b. Sorting the opposite
way shows that it is zero unless

    0<=a<=N-i,       0<=b<=i-1.                         (1)

Here is a direct verification of independence and nonvanishing. Make a
representation with basis v_(a,b) for the rectangle in (1), putting
v_(a,b) at vertex i+a-b. An R arrow increases a by one when that remains
in the rectangle, and acts by zero otherwise. An L arrow similarly
increases b. The two increments commute, including when a rectangle
boundary is reached. At vertex 1 the b increment is already blocked,
and at vertex N the a increment is blocked. Thus all preprojective
relations hold over every field.

Acting on v_(0,0), the paths R^a L^b reach the distinct vectors v_(a,b).
They are therefore linearly independent. This proves the asserted path
basis of the projective at i, not just a spanning bound.

Two consequences will be used:

    every path of length >=N is zero;
    for each i there is a nonzero path of length N-1
    from i to N+1-i.                                   (2)

For the second statement take R^(N-i)L^(i-1). More generally the
degree-d endpoint space from i to j is at most one-dimensional, since
a+b=d and i+a-b=j determine a,b.

## 3. Lifting and deletion preserve the paths used here

For a repetition quiver of a tree, a directed path has a unique lift from
a prescribed starting vertex. A contextual mesh relation lifts to exactly
one contextual mesh relation with common endpoints. At fixed path degree,
the endpoint's integer coordinate is determined by its underlying tree
vertex and the starting vertex: the number of reverse repetition steps
is determined by the path length and the change in the orientation height
of that tree vertex. Consequently the homogeneous path spaces in (2)
are identified with the corresponding spaces in the repetition category.

Passing to an orbit category retains these spaces injectively. Indeed,
literal paths starting at a chosen lift split by their lifted endpoints,
and the mesh relations respect that splitting. In particular a nonzero
path from (2) becomes a nonzero endomorphism whenever the deck action
identifies its two endpoints. It is radical, since positive path degrees
form a nilpotent ideal and the degree-zero endomorphisms are scalar.

Deleting all sheets of vertices outside a symmetry-invariant subtree gives
exactly the mesh category of the remaining subtree with the same period
and restricted symmetry. Mesh terms passing through deleted vertices
vanish; the remaining terms are the subtree's meshes. This is a genuine
object-deletion quotient, so it must still contain a brick.

Nonzero scalar coefficients cause no exception. For a rooted tree quotient,
write an arrow-rescaling recurrence on each edge orbit. Its cyclic product
condition assigns the child mesh-scaling product from the parent product.
The quotient rooted graph is a tree, so choose these products recursively
and then solve every edge recurrence. For an odd fold, start with the loop
coefficient and run the arm recurrence in sheet increments of two; the odd
period makes this one cycle. These procedures divide only by nonzero
coefficients, not by two or by the period. The full formulas are in
[the complete proof](../COMPLETE-PROOF.md), Part C.2. Thus the following nonvanishing and degree
arguments apply to arbitrary scalar polarizations.

## 4. Reflected odd A

Suppose s<=L in ZA_(2L+1)/<tau^s rho>. Keep the central vertex and the
first s vertices of each arm in every sheet. The resulting quotient is

    ZA_(2s+1)/<tau^s rho>.

By (2), from every tree vertex there is a nonzero path of length 2s to
its reflected vertex. In the orientation away from the center, its two
endpoints have equal depth, so exactly s of its arrows are reverse
repetition arrows. A lift from (v,j) ends at (rho v,j+s), which is
(tau^s rho)^(-1)(v,j). It therefore becomes a nonzero radical endomorphism
at every object of the quotient. The quotient has no brick, a contradiction.
Hence s>L.

Now consider a mesh-value path w:tau x->x of degree d in the original
reflected model. A lift has tree endpoints v and rho^ell v, of equal
depth. Thus d=2q and its repetition shift is q. Matching the endpoints
in the quotient gives

    s divides q-1.                                    (3)

By (2) every nonzero path has d<=2L, so q<=L<s. The only nonnegative
q in this range satisfying (3) is q=1 (q=0 cannot give d>=3).
Thus no mesh-value path has d>=3. This proves the reflected assertion,
including characteristic two, without a twisted-trace calculation.

## 5. Odd folds of even A

Use the quotient presentation with vertices (i,j), 1<=i<=n, j modulo r:

    epsilon_j:(1,j)->(1,j+1),
    a_(i,j):(i,j)->(i+1,j),
    b_(i,j):(i+1,j)->(i,j+2),    tau(i,j)=(i,j-2).

Suppose r<=2n-1. Since r is odd, n'=(r+1)/2 is an integer with n'<=n.
Delete every level i>n'. The quotient is the odd fold of A_(2n') with
the same period r. The paths in (2), now of length 2n'-1=r, connect
each tree vertex to its reflection. On collapsing the two halves of the
tree, such a path begins and ends at the same level i. The numbers of
a and b arrows are equal, so its sheet displacement is

    2(number of b arrows)+(number of epsilon arrows)=r.

Its endpoints therefore agree modulo r. The lifted nonvanishing in
Section 3 gives a nonzero radical endomorphism at every quotient object,
contradicting the deletion-brick condition. Thus r>2n-1. This also
excludes r=1: the retained two-vertex tree folds to the one-loop algebra
with relation epsilon^2=0.

Any mesh-value path of degree d in the original fold starts two sheets
before its endpoint and at the same level. The same count gives
d=2 modulo r. But (2) bounds every nonzero degree by 2n-1<r.
Only d=2 can occur in that range. Hence the positive correction values
in degrees d>=3 are zero.

## 6. Pure translation models

For ZA_N/<tau^s>, signed path rotation gives a surjection from the
ordinary positive trace of Pi(A_N) onto each correction cokernel in a
permitted degree. The literal-path proof is Part C.3 of [the complete proof](../COMPLETE-PROOF.md)
with trivial diagram automorphism; it uses no division by two.

That positive trace is zero in every characteristic. A closed path has
equal numbers q>=1 of R and L steps. The path-sorting argument identifies
it with (RL)^q at its base vertex whenever this path exists. Cyclicity
identifies the latter with (LR)^q at the next vertex. The interior mesh
replaces LR by RL there, transporting the class towards vertex N. At N
the relation LR=0 kills it. If any intermediate path is already zero,
the same conclusion holds sooner. Thus all positive closed path classes
vanish without dividing by q or any field integer.

This proves pure-translation vanishing and completes the theorem.

## 7. Consequence and exact boundary

For the associated graded category of indecomposable modules of a
representation-finite algebra in characteristic two, the audited Iyama
realization and least-length argument give the deletion-brick condition.
The characteristic-free structural theorem gives the cyclic Dynkin models,
and periodic localization removes the nonperiodic part. The present theorem
therefore removes every type-A component from its positive correction
obstructions. Any remaining obstruction is supported in types D or E.

This is a necessary localization result, not a classification of realizable
D/E classes or a characteristic-two normalization theorem. In particular,
an abstract nonzero correction cokernel is not being declared integrable,
and no correspondence with the old marked ray folds has been proved here.
The exclusion of the type-A folds also shows why the shared word 'fold'
does not identify a mesh-quotient model with an old marked ray configuration.

## Canonical implications

The first precise characteristic-two milestone is proved/agent. Type-A
periodic components contribute no positive mesh obstruction under the
deletion-brick condition, in every characteristic. The next obstruction
problem can be confined to D and E. This does not complete the broader
realizable-obstruction goal or the characteristic-two marked-form program.
