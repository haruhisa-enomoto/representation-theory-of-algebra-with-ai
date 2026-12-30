# Stable brick families from equal composition classes and one-way zero Hom

Date: 2026-11-18T18:27:58+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a finite-dimensional algebra over an algebraically closed
field. Write [X] for the ordinary composition-factor vector of a finite
A-module. A semibrick is a set of pairwise Hom-orthogonal bricks, taken
up to isomorphism. A minimally dependent set of vectors will be called
a circuit. A weight θ stabilizes B if θ[B]=0 and θ[N]<0 for each
proper nonzero submodule N of B.

**Theorem.** If nonzero modules M,N have [M]=[N] and Hom_A(M,N)=0,
there is a semibrick whose classes form a circuit and whose members
are stable for one integral weight outside the two-term silting fan.
Each member is a subquotient of an indecomposable summand of M or N.
In particular A has infinitely many bricks of some one ordinary
dimension vector stable at some one integral weight. This applies
also when M and N belong to different irreducible components.

The extraction of the stable circuit works in a length abelian
category with finitely many simple classes, over any field. The
conclusion about an infinite family uses the algebraically closed
field hypothesis and Mousavand–Paquette's theorem.

## Cancel images and split summands

We first extract a dependent semibrick while retaining the permitted
subquotients. Allow a pair of sums of indecomposable subquotients of
the original summands, of the same nonzero class, with Hom zero in at
least one direction. Choose such a pair X,Y minimizing first its common
length and then the sum of the squares of the lengths of its summands
on both sides, counted with multiplicities. Orient it so Hom(X,Y)=0.

In fact Hom(Y,X)=0. Otherwise take a nonzero component g:C→B of
a map in this direction, with C a summand of Y and B a summand of
X. On the X side replace B by coker g, and on the Y side replace C
by ker g. These replacements are a quotient of X and a subobject of
Y, so zero Hom persists. Both vectors decrease by [im g]. If the
new common class were zero, both original modules would have been
the single summands B,C and g an isomorphism, contradicting the
original vanishing. We have therefore decreased the common length.

Now work on either side, using the mutual vanishing. A nonzero
noninvertible endomorphism of a summand B replaces B by its image
and cokernel. Both are quotients of B, so the Hom to the other side
still vanishes. Both have positive smaller length, giving a strict
decrease in the sum of squares even if they decompose further.
Thus each summand is a brick.

Suppose there is a nonzero map f:B→B′ between distinct summand types
on one side. If f is not onto, replace B′ by im f and coker f. They
are quotients of B and B′, respectively. This preserves zero Hom
from that side and strictly decreases the sum of squares. If f is
onto, replace B by ker f and B′. Both receive zero Hom from the
other side, by the inclusion ker f⊆B and the presence of B′ on
the original side. The nonisomorphism makes both lengths positive
and smaller than that of B. This again contradicts the choice.
Consequently the distinct types across the two sides form a single
semibrick, and the equality of their two positive sums gives a
nontrivial dependence. Every replacement used only subquotients of
individual summands. This part also gives mutually orthogonal sums
at a common length at most the starting length.

In the opposite direction any dependent semibrick gives such a pair.
Take a nonzero rational relation among the dimension vectors, clear
denominators and place the positive and negative terms on opposite
sides. Both occur since length is positive. In particular the
nonexistence of one-way zero-Hom pairs of equal nonzero class is
equivalent to linear independence for every finite semibrick. This
holds locally as well if the allowed summands are restricted to any
subquotient-closed collection.

## Choose a circuit that has a common stability weight

In the same collection of permitted subquotients, choose a finite
dependent semibrick minimizing the largest length d of a member and,
subject to this, the number of members of length d. Take a minimally
dependent subset S. This preserves the minimal choice, and S has
at most n+1 members if A has n simple classes. Select B∗ in S of
length d. The classes of the members of S other than B∗ still span
the classes of all of S.

Suppose S has no common stability weight. In the real vector space
of classes modulo the span of S, the convex hull of the images of
the proper nonzero submodule classes of its members contains zero.
Otherwise strict separation gives the desired weight. There are
only finitely many such vectors. The convex relation can be chosen
rational, and we can express its lift using the spanning members
other than B∗. After clearing denominators we obtain

    Σⱼ mⱼ[Uⱼ] = Σ_{B∈S, B≠B∗} a_B[B],      mⱼ > 0,  a_B ∈ ℤ,

where every Uⱼ is a proper nonzero submodule of some member of S.
The left side is nonzero in ordinary classes, so some a_B is positive.
Let X be the sum of the positive a_B copies. Let Y be the sum of
the Uⱼ with multiplicities mⱼ and of the negative a_B copies with
their signs reversed. Then [X]=[Y]≠0 and Hom(X,Y)=0. Indeed a map
from a member of S into a proper submodule of another member,
or of itself, is zero by composing with the inclusion and using
orthogonality or the brick property.

Apply the first part to this pair. Every resulting brick of length d
must be isomorphic to an original member of length d other than B∗.
All the Uⱼ are shorter, and a subquotient of full length of an
indecomposable is isomorphic to that indecomposable. Hence the new
dependent semibrick reduces either d or the number of length-d
members. This contradicts minimality. Thus S admits a common real
weight, and rational strict separation and clearing denominators
give an integral one. The relation among S itself persists.

## Why the integral weight misses the fan

If θ lies in the relative interior of the cone of a two-term
presilting object U, its semistable category is the τ-perpendicular
category of U. Indeed the two numerical torsion pairs identify it
with the intersection of the right perpendicular of H⁰(U) and
the left perpendicular of H⁻¹(νU). An indecomposable projective
shift in U supplies the usual projective perpendicular condition.
[Asai, arXiv:2604.04505v2, source lines 265–271, 593–598 and 696–709](https://arxiv.org/abs/2604.04505v2).

By Buan–Hanson, every such category is a Serre subcategory of a
left finite wide subcategory. Its simple objects therefore belong
to the simple set of that left finite wide category. This set is a
left finite semibrick, so it extends, in degree zero, to a two-term
simple-minded collection. The classes of that collection form an
integral basis of the ambient derived Grothendieck group, identified
with the ordinary module Grothendieck group. Thus the classes of
any set of θ-stable modules are independent at a covered weight.
This contradicts the dependence of S and proves that its integral
weight is outside the fan. [Buan–Hanson, Theorem A, version 3,
source lines 143–152](https://arxiv.org/abs/2107.01141v3), [Asai,
Semibricks, version 5, source lines 321–333 and 458–471](https://arxiv.org/abs/1610.05860v5).

An integral point outside the fan makes A E-infinite. Mousavand and
Paquette's Theorem A gives infinitely many finite bricks of one
ordinary vector stable at one integral weight, over every algebraically
closed field. The theorem chooses its output vector and weight. The
starting common vector and the weight stabilizing the circuit need
not be used for that family. [Mousavand–Paquette, arXiv:2609.31417v2,
source lines 78–80 and 138–145](https://arxiv.org/abs/2609.31417v2).

There is an explicit bound in terms of b, the maximum composition
length of an indecomposable summand in the input pair. In coordinates
dual to the ordinary simples one can take the missing integral
weight with sup norm at most n bⁿ⁻¹. To see this, impose the class
equalities for S and replace the finitely many strict inequalities
on its proper nonzero submodule classes by upper bounds −1. Scaling
a stabilizing weight gives feasibility. If the matrix of all these
rows has rank r, retain r independent columns spanning its column
space and set the other coordinates to zero. The resulting nonempty
polyhedron has zero lineality and admits a vertex. At a vertex r
independent tight rows have right sides 0 or −1. Clear the absolute
determinant of this system. Expansion along the replaced column in
Cramer's rule bounds each resulting integer by r bʳ⁻¹, since every
row has Euclidean norm at most b and each cofactor has at most r−1
such rows. Here r≥1 since the circuit is nonempty.

Pass to a basic Morita representative A₀. In the minimum-image
construction for a missing g-vector the bricks of the stable family
are quotients of the projective on its positive coordinates. Its
composition length is at most ‖θ‖∞ ℓ(A₀), since A₀ has one copy of
each indecomposable projective. Thus an output common length at most
n bⁿ⁻¹ ℓ(A₀) suffices. [Stability and the projective quotient bound](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md).

## Consequences for the campaign

* The Chindriș–Kinser–Weyman stable-brick conjecture holds. Infinitely
  many bricks of one vector supply two distinct Hom-orthogonal bricks
  of one common vector by Mousavand–Paquette's fixed-dimension
  semibrick theorem. Apply the present result. Finiteness in each
  vector is therefore equivalent to stable discreteness. In the
  characteristic-zero setting of the original Multiplicity Free
  Conjecture, this gives precisely Schur-representation-finiteness
  if and only if the algebra is multiplicity-free. The stronger
  stable second brick Brauer–Thrall conjecture starts with infinitely
  many bricks in total and remains open. [Chindriș–Kinser–Weyman,
  Conjecture 5.4, source dense-orbits.tex lines 151, 336–349 and 672–674](https://arxiv.org/abs/1201.6422v3),
  [Mousavand–Paquette's two conjectures and the orthogonal family,
  source lines 435–450 and 580–607](https://arxiv.org/abs/2407.20877v2),
  [stable discreteness and multiplicity-freeness, Theorem B](https://arxiv.org/abs/2609.31417v2).
* For a fixed algebra, every wide subcategory is functorially finite
  if and only if its integral weights all lie in the fan. Indeed the
  former condition is equivalent to absence of equal-class one-way
  zero-Hom pairs, and two distinct stable bricks in the family given
  by Theorem A supply such a pair in the E-infinite case. Equivalently,
  for every wide W the map K₀(W)→K₀(mod A) is injective. Its domain
  is free on the simple objects of W, which form a semibrick, and
  every semibrick occurs this way. [The equal-class characterization](2026-11-18-120607-equal-composition-classes-characterize-all-wide-approximation.md).
* Already the failure of simultaneous stability for any finite
  semibrick supplies such a family. Without assuming any dependence
  among its members, strict separation gives a nonempty positive
  combination of proper submodule classes in their linear span.
  Moving negative coefficients to the submodule side gives exactly
  the one-way zero-Hom pair used above. In particular a single brick
  stable at no weight suffices, and the same length bound uses its
  own composition length.
* Any generic brick gives a common-vector, common-weight stable
  family, with unrestricted opposite endomorphism division algebra
  and no homological dimension assumption. The finite submodule and
  quotient theorem supplies the equal-class zero-Hom pair. Conversely
  a fixed-vector infinite brick family supplies a generic brick,
  even one with commutative endomorphism field. The remaining
  generic-brick conjecture asks for such an object from brick-infinitude
  alone. [Finite submodules and quotients of a generic brick](2026-11-18-094502-finite-submodules-detect-the-generic-presentation-weight.md#dimension-cones-and-matching-finite-submodules-and-quotients), [commutative generic bricks from a fixed-vector family](../../brick-conjectures/notes/2026-09-10-210944-commutative-generic-bricks-and-exact-endolength.md).

The unresolved step in the owner’s algebraically closed goal is to
produce an equal-class zero-Hom pair, or equivalently a finite
dependent semibrick, from infinitely many bricks of unbounded
dimensions alone. A proof of the stable-brick conjecture with a
fixed-vector input settles the neighboring published question.
