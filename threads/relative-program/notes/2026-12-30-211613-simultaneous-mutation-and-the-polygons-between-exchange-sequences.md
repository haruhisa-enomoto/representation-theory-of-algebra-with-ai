# Simultaneous mutation and the polygons between exchange sequences

Date: 2026-12-30T21:16:13+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. What can be done at once?

Work in the finite-type extriangulated setting of the
[lattice theorem](2026-12-30-211004-a-lattice-over-every-component-of-the-hereditary-graph.md). Write O(A) for the local
lattice of outgoing arrows from A, or equivalently the interval
[a,s(a)] above any lift a. Write L(A,B) for the interval of
one arrow. Its atoms are individual outgoing mutations. Label
each by the indecomposable removed from A.

Suppose that several summands of A can **each** be mutated
forwards. Choose any subset D of these summands and keep
R = A ∖ D fixed. For every x in D take a minimal right
R-approximation rₓ → x. Then all are deflations, with
conflations

    yₓ → rₓ → x.                                                 (1)

**Simultaneous mutation theorem.** The join of the chosen
individual mutations replaces the x in D by the corresponding
yₓ of (1), keeping R fixed. The new summands are distinct.
These are all the distinct minimal nonsplit rows of that
one arrow. Write B for its target. The interval L(A,B) is
canonically isomorphic to

    tors mod(A/[R]),

the lattice of torsion classes of finite contravariant modules
on the additive quotient. Its algebra, the endomorphisms of
the sum of D modulo maps through R, is representation-finite.
The middle terms in (1) use only R. This is generally a
different approximation from freezing every summand except x.

Here is a version starting instead with **any** arrow A → B.
Let R = A ∩ B and m = |A ∖ R|. The following conditions are
equivalent, with joins and meets taken in L(A,B).

* There are exactly m distinct minimal nonsplit rows.
* B is the join of the atoms.
* A is the meet of the coatoms.
* Every one of the m summands of A outside R labels an atom.

Thus the number of rows detects precisely when a given arrow
is a simultaneous mutation. For instance in 1 → 2 → 3 the
arrow from all injectives to all projectives has m = 2. Its
two rows are 23 → 13 → 1 and 3 → 13 → 12. The
[other example with m = 2](2026-12-30-210808-one-exchange-as-a-relative-syzygy.md#3-three-small-examples-over-any-field)
has three rows. In the former case the interval is a pentagon,
in the latter a three-element chain. At the opposite extreme,
for 1 → 2 ← 3 take all injectives and all projectives. The
two boundaries are disjoint. In this hereditary module category
no nonzero object can be the middle term of a common row, so
all 2m = 6 rows are distinct.

## 2. A direct description by defects

Here is a proof in finite type which works at every vertex
without assuming a matched component. Let H be any finite
hereditary category with injectives A and projectives P.
Let E denote its extensions. Use either H = H⁺(A) or the
category H(A,B) of one arrow. Put

    Δz = E(−,z)|A,                   N = {Δz | z in H}.

Recall the short [defect calculation](2026-12-29-122346-the-two-parts-of-a-defect-and-one-sided-ar-translation.md#1-separating-the-parts).
An injective copresentation z → a₀ → a₁ presents Δz as
the cokernel of A(−,a₀) → A(−,a₁). A module with a given
projective presentation belongs to N exactly when its
differential is a deflation in H. Indeed minimization removes
identity arrows and zero components from the source, and such
changes preserve and reflect deflations by cancellation. This
also handles a zero presentation target. The image N is a
torsion class. An epimorphism of defects lifts to a square
of presentations, and the target differential together with
the map on target projectives is split epic. Hence a deflation
on the source side forces one on the target side by cancellation.
Extensions have triangular presentations with deflations on the
diagonal, again deflations. Also Δ induces an additive equivalence
H/[A] → N by completing squares of presentations. A map kills the
defect if and only if it factors through the first map of an
injective copresentation. In particular N has finite type.

For a full-size rigid family X the class

    V_X = {Δz | E(X,z) = 0}

is a torsion class in mod A contained in N. Indeed for an
injective copresentation x → a₀ → a₁ in H,

    E(x,z) = coker(Δz(a₁) → Δz(a₀))

by heredity. The test is therefore preserved under quotients
and extensions. It also shows that membership depends only on
the defect. Conversely the inverse image under Δ of any torsion
class contained in N contains A and is closed under extensions
and deflation targets in H, by the extension sequence and
heredity. By the dual of the
[local lattice argument](2026-12-30-211004-a-lattice-over-every-component-of-the-hereditary-graph.md#2-the-lattice-at-one-vertex)
these inverse images are exactly H(A,X) = {z | E(X,z)=0},
with projectives X. Thus

    X ↦ V_X

identifies the local lattice with all torsion classes in mod A
contained in N. The indecomposable types of A outside X are
exactly the support of V_X. Indeed a in A belongs to X iff
it is projective in H(A,X), precisely the condition Δz(a)=0
for all z there.

In particular the atoms are indexed by the simple A-modules
Sₓ in N. The corresponding torsion class consists of all modules
supported at x, by composition series and quotient closure.
The join for D is therefore exactly mod(A/[R]), since this
is the Serre subcategory on the indicated simples. All its
torsion classes are torsion classes in mod A. This proves
the asserted lattice isomorphism and representation finiteness,
and shows A ∩ B = R. The argument also shows in H(A,B) that
the join of the atoms equals B precisely when all m simples
on A ∖ R occur in N, equivalently N = mod(A/[R]).

## 3. Which rows coincide?

For any arrow take H = H(A,B), R = A ∩ B as above. Its
projectives are B. The two minimal lists are the injective
copresentations of the projectives and the projective
presentations of the injectives. They are the original minimal
lists in C by fullness and the two tests for the arrow.

For x in A ∖ R write Pₓ = (A/[R])(−,x). The number of rows is

    2m − #{x in A ∖ R | Pₓ belongs to N}.                         (2)

Indeed a common row ending at x has its middle term in R, and
its deflation is a minimal right R-approximation. It therefore
presents Pₓ. Conversely take such a minimal approximation in
the additive category A. It presents Pₓ. If Pₓ belongs to N
it is a deflation in H by §2. In (1) the first term is then
projective, since it inflates into a projective in a hereditary
category. It has no injective summand by right minimality.
Its defect Pₓ is indecomposable, so yₓ is indecomposable by
the defect equivalence. The same equivalence separates the
different yₓ. The first map of (1) is a left A-approximation
by injectivity and is minimal since x is indecomposable and
the row nonsplit. The deflation is a right B-approximation by
projectivity. Thus (1) is common to the two lists.

This proves (2). Since the Pₓ generate mod(A/[R]) by quotients,
the number is m precisely in the case identified in §2.
Taking opposites gives the coatom condition. The same proof
applied to the join constructed in H⁺(A) gives (1) and all
of §1. In addition (1) induces an equivalence A/[R] → B/[R],
x ↦ yₓ, by applying the extension sequences with R projective-
injective, just as in the [one-summand case](2026-12-30-210808-one-exchange-as-a-relative-syzygy.md#2-fix-n1-summands).
Explicitly lift x → x′ to the middle terms by right approximation
and complete to a map of conflations. Both quotient Hom groups
identify with E(x,yₓ′), so the resulting map on first terms is
well defined modulo [R]. Composition of the diagrams proves
functoriality.

## 4. Relations among the mutations

Call a finite interval a polygon if it consists of two maximal
chains with just their endpoints in common and no other
comparisons across the chains. Thus squares and pentagons are
examples.

**Polygon theorem.** Upstairs in the lattice of lifts, the
interval from any vertex to the join of any two of its covers
is a polygon. It keeps all but two summands fixed. Any two
directed paths of covers between given lifts can be related by
successively replacing one side of a polygon by the other.
Consequently this holds literally between given vertices in
every acyclic component. In the cyclic case these moves present
precisely the path equivalence of the lattice theorem, after
each arrow is subdivided into exchanges.

For the proof the two covers lie in the outgoing interval, so
their join there is also their global join. By §1 its category
H has n−2 projective-injectives R, which belong to every
full-size rigid family in H. Work in this hereditary category.
At a rigid family X in the interval each free summand x can
label at most one outgoing cover by the mutation rule and at
most one incoming cover by its dual. It **cannot label both**.
Indeed the corresponding rows would have the form

    y → v → x,                  x → w → z,

where v and w belong to X with x removed. The first is nonsplit,
so E(x,y) is nonzero. Heredity makes E(w,y) → E(x,y) onto, but
E(w,y) vanishes by rigidity of the family after the outgoing
move. This is a contradiction.

Every interior vertex therefore has exactly one incoming and
one outgoing cover in this interval, since it must have at
least one of each. At the bottom there are the two given covers.
This gives the polygon, by finiteness. More generally the same
argument bounds the total number of incident covers at any
vertex **inside one arrow interval** by the number of types
changed between its ends.

For the path assertion use induction on the number of elements
of the interval between the two endpoints, which is finite
even upstairs. If the first covers agree, apply induction to
the tails. Otherwise their join lies below the common target.
Fix a path from the join to the target. Apply induction above
each first cover to reach the paths that follow its side of the
polygon and then this fixed path. One polygon move now connects
them. The converse follows since both sides are subdivisions
of the same arrow.

For a concrete pentagon in linear A₃ keep 13 throughout. From
the injectives to the projectives the two routes on the remaining
pair are

    {1,12} → {12,2} → {2,23} → {23,3},
    {1,12} → {1,3}  → {23,3}.

The Hom rule for intervals verifies the rows. The first moves
replace 1 and 12. The quotient on those two types is the path
algebra of one arrow, whose torsion lattice has five members.
In particular a mutation path need not have length equal to the
number of summands replaced, even when both minimal lists coincide.

## 5. Every representation-finite algebra occurs in this way

Let Λ be a representation-finite Artin algebra. Take the
category of maps between finitely generated projective right
Λ-modules with commutative squares and the termwise split exact
structure. Its indecomposables are the identities on indecomposable
projectives, the maps from them to zero, and the minimal
projective presentations of the indecomposable modules. Indeed
split off a projective cover of the cokernel from the target,
remove identity summands and then minimize the surjection to its
kernel. Thus the category is of finite type.

Write R for the identities. The projectives are generated by R
and the maps 0 → P, and the injectives by R and P → 0.
This follows by evaluating at the two terms and using, for
f:U → V, the rows

    (0 → U) → (U → U) ⊕ (0 → V) → (U → V),
    (U → V) → (V → V) ⊕ (U → 0) → (V → 0).

Here the map out of U ⊕ V on the target side in the first row
is (f,1), and the map into V ⊕ U on the source side in the
second row is (f,1)ᵗ. The category is therefore hereditary.
From its injectives A to its projectives B every nonsplit
minimal row is of the form

    (0 → P) → (P → P) → (P → 0)

for P indecomposable projective. Thus §1 applies and A/[R] is
the category of finitely generated projective right Λ-modules.
Indeed every square (P → 0) → (Q → Q) is zero. The interval
is tors(mod Λ). This is the entire component since the arrow
joins the closed ends. This realization uses an exact category,
and does not assert representation finiteness of the whole
module category of the triangular matrix algebra.

## Canonical implications

The join of any collection of available outgoing mutations has
a simultaneous construction using the frozen family. Its interval
is a full torsion-class lattice. Two mutations give a polygon,
and these polygon moves suffice for all directed path relations
upstairs. Every representation-finite Artin algebra supplies an
example through its category of maps of projectives.
