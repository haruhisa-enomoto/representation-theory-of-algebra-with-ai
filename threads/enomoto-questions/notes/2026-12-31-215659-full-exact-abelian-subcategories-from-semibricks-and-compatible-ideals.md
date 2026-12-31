# Full exact abelian subcategories from semibricks and compatible ideals

Date: 2026-12-31T21:56:59+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

For [ENO-048](../QUESTIONS.md#eno-048) let A be an Artin algebra
over a commutative Artin ring R and L the lattice of full exact
abelian subcategories of finite left modules, with the conventions
of the [finite construction](2026-12-31-215659-generating-full-exact-abelian-subcategories-over-an-artin-algebra.md). We classify all members,
including those which need infinitely many generators, and give
the cover relation. In particular this does not require the wide
closure to be functorially finite.

The starting point is the [fixed wide closure argument of
brick-semibrick-bicompact:68](../../brick-semibrick-bicompact/notes/2026-11-27-152729-exact-abelian-subcategories-and-generating-sets-of-bricks.md#exact-abelian-subcategories-over-an-e-finite-algebra)
(proved/agent). When the wide closure is a module category that
argument gives a single radical ideal. We recover the general
case with a directed system indexed only by the simple types
and a positive depth, and construct each stage using finite
extensions and the dominion.

## Parameters and reconstruction

Choose any semibrick S, a set of pairwise Hom-orthogonal bricks
up to isomorphism, possibly empty or infinite. Write W = Filt(S).
By the semibrick correspondence W is wide and its simple types
are S. For example see the statement recalled in
[Sentieri](https://arxiv.org/abs/2607.15991v1), source
wide_subcategories_finite_bricks.tex, lines 245–249.

For each finite subset F ⊆ S and positive integer d let W(F,d)
consist of objects filtered in at most d layers from add F.
This means intrinsic Loewy length at most d with factors in F.
Use the order given by inclusion of F and increasing d.
Each stage is equivalent by restriction to the finite modules
over an Artin algebra B(F,d) under A constructed below. The
transition maps B(F′,d′) → B(F,d) from larger stages are
canonical surjections under A.

**Classification.** For this choice of S take all systems of
two-sided ideals

    J(F,d) ⊆ rad B(F,d)

such that each transition map sends the ideal of the larger
stage **onto** the ideal of the smaller one. The associated
member of L is the union of the restriction images of

    mod(B(F,d)/J(F,d)).

This is a bijection without repetitions. Its internal simple
objects are S and its wide closure is W. At fixed S the order
is reverse inclusion of ideals at every stage. The subcategory
is wide exactly when all the ideals vanish.

For inclusion of two members with possibly different semibricks,
test every regular module B(F,d)/J(F,d) of the first system for
membership in the second. A membership test on X uses just
one stage once a filtration by the second semibrick is known.
Use the finite support of the filtration and its length as
depth, and test annihilation by that stage's ideal. Without such
a filtration X is outside. The regular module test suffices by
finite presentations.

The member is compact, equivalently functorially finite by the
[finite construction](2026-12-31-215659-generating-full-exact-abelian-subcategories-over-an-artin-algebra.md#compactness-and-approximations),
iff S is finite and the internal Loewy lengths are bounded.
Equivalently its objects all occur at one stage. For finite S
this says that on the chain with F = S the quotient algebras
eventually have isomorphic transition maps.

## Building the stages

Inside W the subcategory W(F,d) is closed under finite sums,
subobjects and quotients. Intersect a filtration with a subobject
or take its image in a quotient. Every object of W belongs to
some stage. Ignore an empty F by using the zero algebra. Start
with P₁ the sum of one copy of each member of F. Having built
P_d choose an extension

    0 → U_d → P_{d+1} → P_d → 0,        U_d ∈ add F,

such that pushing out along maps U_d → T gives all extensions
of P_d by T for every T ∈ add F. To construct it take finite
R-generators of Ext¹_A(P_d,S₀) for each S₀ ∈ F and combine
these classes in the direct sum of the indicated second
arguments. All these groups have finite R-length by finite
projective presentations, and ambient extensions lie in W.

Every object of W(F,d) is a quotient inside W of a finite
sum of P_d. For the induction write an object at depth d+1
as an extension of one at depth d by T ∈ add F. Pull back
along an epimorphism from P_d^r to the depth d object. By
additivity the result is a pushout of the r-fold sum of the
chosen extension. Thus the original middle is a quotient of
P_{d+1}^r ⊕ T. Since P_{d+1} surjects onto P₁ this proves the
induction.

We use a basic fact. A full exact abelian subcategory C inside
a length category H which contains all the simples of H is
closed under subobjects and quotients in H. Indeed for Y ⊆ X
with X ∈ C, remove a simple subobject of nonzero Y from X
using cokernel closure. Inducting on Y gives X/Y ∈ C and
then Y ∈ C by kernel closure.

Take G = P_d ⊕ P₁. Its closure C(G) under kernels and cokernels
lies inside W(F,d) and contains every simple of that category.
Thus it is closed under all its quotients, so the induction
gives C(G) = W(F,d). Put B(F,d) = D(G) from the
[finite construction](2026-12-31-215659-generating-full-exact-abelian-subcategories-over-an-artin-algebra.md#finite-construction). Changing
choices gives a unique isomorphism under A by its order model.

For any Artin algebra B a subcategory of its finite modules
closed under finite sums and all subquotients is mod(B/I)
for a unique two-sided ideal I. Take the common annihilator.
It is the annihilator of a single finite sum in the subcategory
by the descending chain condition. Evaluation on finitely
many R-generators of this sum embeds B/I into a finite power
of the sum. This gives the regular module and hence every
finite B/I-module. Applied to two nested stages this proves
the transition assertion, again using uniqueness under A.

## Why the parameters are exact

Any C ∈ L is internally a length category by ambient length.
Its internal simples form a semibrick S. Their filtration
category W is its wide closure by internal composition series
and the semibrick correspondence. By the basic fact, C is
closed under **all** subquotients in W. Conversely every
subcategory in W closed under finite sums and subquotients
and containing S belongs to L and has exactly S as its simples.
Any one of its internal simples must be simple in W by this
closure, and the converse is immediate.

Intersect C with each stage. The annihilator description
above gives exactly one ideal J(F,d). The simples are all
retained, so it lies in the radical. Restriction along a
surjection takes the condition of annihilation to annihilation
by the image ideal. Hence intersecting with a smaller stage
gives the stated compatibility, including surjectivity on the
ideals. Conversely these equalities ensure that the union in
the classification restricts to the specified subcategory
at every stage. Directedness ensures closure under finite sums
and subquotients in W, proving the bijection.

If C = C(M), take any stage containing M. The stage is itself
closed under kernels and cokernels, so contains C. Conversely
if C is inside one stage its regular quotient module generates
it by cokernels. This proves the compactness criterion. Internal
Loewy lengths agree with those in W by subquotient closure.
Once S is finite and all objects lie at one depth, subsequent
quotient algebras at full support have the same category over A,
so transition maps are isomorphisms by uniqueness, and conversely.

## The fiber at one semibrick

For fixed S the corresponding members form a complete modular
interval of L with endpoints add S and W. Indeed every intermediate
member contains S and is subquotient closed in W. Intersections
give meets, and taking subquotients of finite sums of the union
gives joins. To see modularity let C ⊆ E belong to this interval,
and take X in E and in the join of C and D. A single stage
contains X and all objects of C and D used in a subquotient
presentation of X. At that stage the relevant subquotient-closed
categories form the opposite of the two-sided ideal lattice,
so are modular. Hence X belongs to the join of C and D ∩ E
already there. This gives the modular identity.

As an example take the m-arrow Kronecker quiver over a field k
with m ≥ 2 and S the singleton brick (1,0,…,0) on k,k. In W
the first arrow is invertible, and after identifying the spaces
by it the other arrows act as m−1 operators. At depth d the
operators kill every word of length d. Conversely this condition
gives the required filtration using successive images of words.
Thus the fiber is the reverse order of compatible radical ideals
of the truncated free algebras

    k⟨x₁,…,x_{m−1}⟩ / (all words of length d).

These models are equivalent to the stages by the indicated
identification of spaces and operators. They preserve restriction
between depths, so one can use their ideals directly without
changing the classification. For m = 2 the nonempty-simple fiber
is the increasing chain of all finite nilpotence bounds followed
by the full nilpotent category. For m ≥ 3 it already includes
all subspace choices in the square-zero truncation.

## All covers

Let C ⊊ D in L and work inside the abelian length category D.
There are two mutually exclusive possibilities for a cover.

1. C contains all D-simples. Describe D by its system above and
   put E(F,d) = B(F,d)/J_D(F,d). Then C is given by a compatible
   family of ideals H(F,d) ⊆ rad E(F,d) which is minimal nonzero
   under coordinatewise inclusion.
2. C misses a D-simple. It must be a maximal proper **wide**
   subcategory inside D, and the D-subquotients of finite sums
   of C and all D-simples must exhaust D.

In each case the listed conditions suffice as well. Case 1
is the fixed-fiber description, since every intermediate member
also contains all D-simples. In case 2 the wide closure of C
inside D is still proper. Indeed the missing D-simple cannot
be filtered by C-simples. Also the subquotient closure of C
and all D-simples strictly enlarges C. A cover therefore forces
both requirements. Conversely any intermediate member strictly
larger than C has wide closure D by maximality. Hence it contains
all D-simples, as seen by filtering them by its internal simples.
The second requirement then forces that member to be D.

There is a stagewise version of case 1. A nonzero family H
is minimal iff from some stage onwards its ideals are all
simple bimodules. Indeed choose a stage i with H_i ≠ 0.
On stages j ≥ i the kernels of H_j → H_i form a compatible
family, since all transition maps on H are onto. Any compatible
family on this tail extends uniquely to the whole system by
projecting down from common larger stages. Thus minimality
forces zero kernels. A proper nonzero subideal of H_i would
now pull back to one on the entire tail, again impossible.
So H_i is simple and all H_j above it are simple as well.
Conversely, a proper nonzero compatible subfamily would remain
proper and nonzero above a common stage witnessing both facts.

In particular the lower covers of the **top** of L are exactly

* mod(A/I) for a minimal nonzero two-sided ideal I contained
  in rad A,
* faithful maximal proper wide subcategories of mod A, and
* the Serre subcategories obtained by removing one semisimple
  block with a single simple type.

Indeed in case 2, if the composition factors of C include every
simple type, the subquotient test amounts to faithfulness by
the common annihilator argument. If a type is absent, maximality
forces C to be the Serre category omitting just one simple S₀.
Then the subquotient test is equivalent to S₀ being an isolated
semisimple block. To see necessity, C and add S₀ have disjoint
composition factors. Subobjects of direct sums from the two
parts split along them, since the intersection with one part
and the projection to the other differ from the corresponding
projection and intersection by isomorphic subquotients of the
two parts, necessarily zero. Quotients split as well. Thus
every object would be the sum of an object of C and copies of
S₀, precisely the stated block decomposition. Sufficiency
follows from the same decomposition.

## A noncompact lower cover of a compact member

For the two-arrow Kronecker algebra over an algebraically closed
field, let S consist of the representations R_(x:y) with spaces
k,k and arrows x,y for all points of the projective line. Distinct
points give Hom-orthogonal bricks. Then W = Filt(S) is a lower
cover of the top in L and is not compact. Indeed it has infinitely
many internal simples and omits both ambient simples, whereas
the top is generated by the regular module.

To see maximality directly, suppose a strictly larger member
contains X = (V,W′,f,g) outside W, of least positive length.
For some (x:y) the map yf − xg has a nonzero right or left
kernel. For unequal dimensions this is immediate. For equal
positive dimensions use a zero of the homogeneous determinant.
A nonzero right kernel vector gives a map R_(x:y) → X nonzero
on the source space, by writing its images under f and g as x
and y times a common vector. A nonzero left kernel vector
dually gives X → R_(x:y) nonzero on the target space.
If the former map is monic or the latter epic, the cokernel
or kernel respectively is shorter and still outside W by
extension closure, a contradiction. Otherwise the image is
an ambient simple. Kernels and cokernels give images, so
our larger member contains that simple. Taking the kernel
or cokernel with R_(x:y) gives the other simple as well.
Thus the larger member is closed under all subquotients.
The sum of R_(1:0) and R_(0:1) is faithful, so the member
is the entire module category.
