# Adjoining finite modules to covariantly finite subcategories

Date: 2027-01-01T10:49:05+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. A local factorization hypothesis and a global partition

Let A be a finite-dimensional algebra over ℂ. Work entirely in
mod A. An additive subcategory C is covariantly finite if every M
has a map M→C₀ to an object of C through which all maps from M
to objects of C factor. This map is called a left C-approximation.

Consider the following assertion about A.

> Take three covariantly finite subcategories C₁,C₂,C₃ and a set P
> of pairwise nonisomorphic indecomposables of one fixed dimension.
> For each M suppose that, with finitely many exceptions N in P,
> at least two of the Cᵢ have the property that **every** map
> M→N factors through an object of Cᵢ. The indices may depend
> on M and N. Can one always partition P into P₁,P₂,P₃ so that
> all three
>
>     add(Cᵢ ∪ Pᵢ)
>
> are covariantly finite?

Here add allows finite sums, summands and isomorphisms. Empty
parts are allowed. The assertion holds for all tame algebras
and those of finite representation type. For **every wild A
the assertion is equivalent to CH**. This includes the
three-arrow Kronecker algebra and ℂ[x,y,z]/(x,y,z)².
One may require the original Cᵢ to be submodule-closed. One
may also replace the question by its dual for right approximations.

There are no cardinals, infinite-dimensional modules, functor
categories or logical codes in the assertion. Even the negative
examples admit a single polynomial family of finite modules
with two parameters, up to fixed choices of bases.

## 2. Sharp thresholds

Fix integers d≥s≥2. Use d subcategories and require at least
d−s+1 good indices except for finitely many N for each M.
Set

    r = ⌈d/(s−1)⌉.

The conclusion holds for every algebra over any field when
|P|≤ℵ_{r−2}. The single dimension may be replaced by any
uniform finite bound. Over an algebraically closed field k,

* for tame and finite type the conclusion always holds,
* for every wild algebra the universal assertion holds
  exactly when |k|≤ℵ_{r−2}.

The lower bound for the two explicit algebras in §1 works over
arbitrary fields. For s=2 the threshold is ℵ_{d−2}. In particular
with two classes and an uncountable algebraically closed field,
this is a criterion separating tame and wild algebras. With three
classes it detects the continuum hypothesis on the wild side
over ℂ. With more classes it tests successive finite aleph bounds.

## 3. The obstruction sets are constructible on each matrix space

For each i,M put

    Bᵢ(M) = { N∈P : some map M→N does not factor through Cᵢ }.

Intersections of any s such sets with distinct indices i are
finite. For different sources take their direct sum and use
the hypothesis on that one module. Conversely the displayed
intersection condition implies the hypothesis.

It is enough to color P with d colors so that each Bᵢ(M)
contains just finitely many modules of color i. Indeed take a
left Cᵢ-approximation of M and append maps forming bases to
the finitely many exceptions of color i. This gives a left
approximation for the indicated enlargement.

Choose representatives in the affine spaces of action matrices.
For fixed i,M and a left approximation a:M→C₀ the test is
failure of surjectivity of

    Hom(C₀,N) → Hom(M,N).

The spaces are kernels of linear equations depending polynomially
on N. The rank of precomposition on the kernel follows by stacking
the linear systems. Each bad set is thus the trace on P of a
finite Boolean combination of polynomial equations. Use disjoint
copies of finitely many matrix spaces in the bounded case, or
encode them in one affine space by padding and separate labels.

For tame A use the finitely many one-parameter families for the
given dimensions and the finitely many exceptional isoclasses.
On each family any one bad set is finite or cofinite, since
each rank test in a single parameter is constructible. More
precisely choose one parameter value and one family for each
chosen isoclass and restrict to those sets of values. On each
infinite part at most s−1 different indices can have even
one infinite bad set, by the intersection condition. Give it
any remaining color. There are only finitely many parts, giving
the claim in the tame case.

## 4. A finite-cover argument for arbitrary sets of parameters

Here is the set-theoretic step. Let P⊆k^m be arbitrary and
let B₁,…,B_d be d families of subsets, each the trace on P of
a finite Boolean combination of polynomial equations. Assume
intersections of s sets from distinct families are finite.
If |P|≤ℵ_{r−2}, there is a partition such that every member of
Bᵢ contains only finitely many points of the ith color.

We give details since the sets of a **single** family can
intersect arbitrarily, and a point can have arbitrarily many
constraints of the same color.

For each family choose parameter lists for countably many
formula shapes. A shape fixes the number of polynomials, their
degrees and a Boolean combination of zero tests. The tuples
of coefficients realizing members of that family are its
allowed parameters. These sets of tuples are arbitrary.

For a subfield K of infinite cardinality λ inside k one can
enlarge it, still with cardinality λ, to a subfield satisfying
the following two rules simultaneously.

1. For every shape and any finite list of polynomial equations
   and inequations over the subfield in the parameter variables,
   if an allowed tuple satisfies them, some allowed tuple
   with entries in the subfield does.
2. For any s specified tests from distinct families with
   parameters in the subfield, their common points of P
   have all their coordinates in the subfield.

Close under choices of witnesses and adjoining the finite
intersections in countably many rounds. There are at most λ
requests at each round and each uses finite data. Unions of
increasing chains preserve the rules. If k is finite the result
is immediate.

Call a subfield with these rules K. Write P_K=P∩K^m.
For any allowed tuple a, its test on P_K is covered by **finitely
many** tests of the same family with parameters in K. To see
this, write the condition as a finite union of conjunctions,
each using equations and at most one inequation by multiplying
all nonzero tests in that conjunction. Take the vector v(a)
of all monomials in the parameters up to a degree sufficient
for these tests, including the constant monomial. Fix a basis
of all K-linear relations satisfied by this vector. Among
allowed tuples b in K satisfying these relations choose finitely
many whose v(b) span all such vectors over K. Then v(a) lies
in their k-span. Otherwise some K-linear functional vanishes
on that subspace and is nonzero at v(a), contradicting rule 1
applied to the basis relations and this one inequation.
For any point of P_K satisfying a conjunction at a, all its
equations hold at every chosen b. Its inequation holds at some
b by the span property. This proves the finite covering claim
including the case of an empty list of inequations.

In particular we can reduce to at most max(ℵ₀,|P|) tests by
starting with all coordinates of P and closing. It suffices to
color for the tests in that subfield. Use induction on r.

* At countable size enumerate the tests with their labels by
  natural numbers. If a point misses a family choose a missing
  color. Otherwise take the first test in each family containing
  the point and assign the color of the latest among those first
  tests. Within any test, a point assigned its color belongs
  to at least s−1 tests of distinct other colors with earlier
  numbers. There are only finitely many such intersections and
  each is finite. This covers r=2.
* For r>2 exhaust the reduced field of size at most ℵ_{r−2}
  by a continuous increasing chain of closed subfields of
  size at most ℵ_{r−3}, using at most ℵ_{r−2} stages. This is
  possible by enumeration and the closure just described.
  Color the initial part by induction, discarding s−1 colors
  if necessary. At a successor stage consider only the new
  points. They belong to old tests from at most s−1 different
  families by rule 2. Group them by a choice of s−1 colors
  containing all those old labels, and forbid those colors.
  On each group apply induction with d−(s−1) colors and the
  same s, so the new value of r is r−1. This number of colors
  is at least s. Use the tests of the new field restricted
  to the group. There are only finitely many groups.
* A test arriving at that stage has only finitely many points
  of its color in the new layer, and finitely many in the old
  part by the finite covering claim. It will never receive
  its color again. At a limit no new finite tuple appears.
  This proves the asserted coloring.

This proves the positive assertion of §2 without any definability
of the subcategories or of P. The bounded dimension matters to
this proof in reducing the tests to one finite-dimensional
parameter space for points of P.

## 5. The obstruction on three arrows and in arbitrary wild type

Use B the three-arrow Kronecker algebra, with arrows pointing
from source to sink. Use the functor H:mod B→mod A and the
chosen split coordinate j for the **source** vertex from
[the coordinate argument, §2](2027-01-01-104636-largest-quotients-in-submodule-closed-subcategories-detect-ch.md), relying on finite
control by Codex /root/corners. It is exact, preserves
indecomposables and reflects isomorphism. For the latter two
assertions, in the local encoding the extra maps from top to
radical are a square-zero ideal and the matrix pair encoding
is full, and then apply the controlled embedding. Every map
between H-images acts on the designated subspaces by the
source map of a B-morphism. In the two explicit examples
one may simply use the identity for three arrows, or the
encoding of §2 there for the local ring.

Take all points p of the affine plane k² as representations
N_p of dimension (1,1) with arrows (1,p₁,p₂). These are
pairwise Hom-orthogonal bricks. A line ℓ in this plane gives
a representation L_ℓ of dimension (1,2), whose two rows
span the corresponding projective line in k³. It has
simple top and all its arrow images span the sink, hence
is indecomposable. Every map L_ℓ→N_p has zero source map
off ℓ. On ℓ there is a quotient inducing the identity at
the source. These are the [length-three tests](2027-01-01-101013-approximations-of-modules-of-length-three-and-the-continuum-hypothesis.md).

Fix r distinct affine directions. For the lines of direction i
let U_ℓ be the submodule of H L_ℓ generated by its chosen
source coordinate j(k). Define

    Cᵢ = { Y : every map H L_ℓ→Y kills U_ℓ
               for every ℓ of direction i }.

These classes are additive and submodule-closed, so covariantly
finite by the largest-quotient argument. Use P={H N_p : p∈k²}.
All dimensions are equal by exactness. The formulas defining the
pair encoding and an exact functor from a finite module category
are given by matrices using copies of the vertex spaces. In
particular on fixed dimension vectors one can use polynomial
families. For the latter assertion write the functor as tensor
by a bimodule projective on the right and split that projective
into indecomposable projectives.

For each source M, Bᵢ(M) lies on finitely many lines of
direction i. If M∉Cᵢ choose f:H L_ℓ→M nonzero on U_ℓ.
All maps M→H N_p for p outside ℓ kill f(U_ℓ), by the chosen
coordinate. Pass to M/f(U_ℓ) and repeat. Length strictly
decreases until the quotient belongs to Cᵢ. Thus every map
to an N_p image off the recorded lines factors through Cᵢ.
Two distinct directions have finite joint obstruction for
each M.

Conversely if add(Cᵢ ∪ Pᵢ) is covariantly finite, Pᵢ must meet
each such line in finitely many points. Take a left approximation
of H L_ℓ, enlarging its target to a sum of an object of Cᵢ and
finitely many chosen H N_q. For p on ℓ in Pᵢ the quotient to
H N_p is nonzero on j(k). Its part through Cᵢ kills this line.
Its parts through H N_q with q≠p kill it too, since the first
map respects j and the next acts on j by a source map N_q→N_p.
Hence p must occur on the finite list.

To get d classes use each direction at least once and at most
s−1 times, possible by the definition of r. A common failure
for any s labels is finite by the preceding argument. A positive
partition gives, after merging equal directions, a cover by r
sets each meeting its own parallel lines in finitely many points.

When |k|≥ℵ_{r−1} this is impossible. Take nonzero direction
vectors vᵢ and a set T of size ℵ_{r−1}. Over the subfield
generated by their entries choose independent scalars a_{i,t}
for 1≤i≤r and t∈T, linearly independent as a family. The field
has its own uncountable cardinal dimension over that countable
or finite subfield. The map

    T^r → k²,          (t₁,…,t_r) ↦ ∑ᵢ a_{i,tᵢ} vᵢ

is injective and takes each coordinate line into the indicated
parallel line. The finite-section obstruction of
[§4 of the earlier proof](2027-01-01-101013-approximations-of-modules-of-length-three-and-the-continuum-hypothesis.md) now applies. Briefly, over
a subset of size ℵ_{r−2} in the first r−1 coordinates choose
the last coordinate avoiding every finite last section. This
reduces to r−1 colors and coordinates, ending with one finite
set required to cover an infinite set. This proves necessity.
