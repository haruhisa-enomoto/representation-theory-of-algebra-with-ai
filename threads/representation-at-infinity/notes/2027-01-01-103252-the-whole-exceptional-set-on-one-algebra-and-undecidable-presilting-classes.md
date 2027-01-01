# The whole exceptional set on one algebra and undecidability of presilting class membership

Date: 2027-01-01T10:32:52+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## 1. The theorem

Let S⊂ℕ be any computably enumerable set, allowing
0. Work over an arbitrary field k, with finite left
modules and per A=Kᵇ(proj A). Write

    m(n) = (1,n,n²,n³,n⁴,n⁵,n⁶).

**Theorem.** There exist a split basic connected
ordinary finite-dimensional algebra A, a split
embedding of abelian groups

    ι : ℤ⁷ → K₀(per A),

and exceptional objects E_n for n∈S with the
following properties.

* The **entire set** of exceptional objects of
  per A up to shift consists of the E_n, without
  repetitions. We have [E_n]=ι m(n), and for
  distinct n,l∈S,

      Hom(E_n,E_l[i]) = k for i=12, zero otherwise.

* A nonzero presilting object of per A whose class
  lies in the image of ι is precisely a sum of
  copies of a **single common shift of one E_n**.
* In Dᵇ(A-mod) the exceptional objects up to shift
  consist of these objects and one further distinct
  coperfect object for each n∈S. Here coperfect
  means of finite injective dimension.

All E_n can be taken in one fixed interval of
projective degrees. The algebra and ι are fixed
over each prime field and work over all its
extensions. The construction is effective for
a universal indexed enumeration of the sets S,
with fixed numbers of vertices and bounded
Loewy lengths. Choices of fixed finite data
can be made separately for the prime fields.

**Consequences.** On one fixed algebra the
membership question for a given **whole** class
in K₀(per A) is undecidable for exceptional,
pretilting and presilting objects, even if the
witness must be indecomposable or must lie in
a fixed interval of projective degrees. Each
test on the curve ι m(n) can be Σ⁰₁-complete.
The objects are specified by a class only. There
is no input orthogonality or support condition.
For the same curve there is no computable upper
bound, in terms of the class, on the least
total cohomology dimension when a witness exists.

For varying algebra alone, finiteness of the
set of exceptional objects modulo shifts can be
Σ⁰₂-complete, both in per A and in Dᵇ(A-mod).

We prove the result by first forcing arbitrary
complexes into a category with a very simple
graded Hom calculation. The coordinate n is read
from the Grothendieck group before stabilization
by a class-zero object. Full counter operations
are used only after stabilization.

## 2. Exceptional objects with one common crossing degree

We use a rigidity observation about a dg enhanced
idempotent-complete triangulated category. Suppose
objects Q_i indexed by any set satisfy

    H^* Hom(Q_i,Q_i) = k in degree 0,
    H^* Hom(Q_i,Q_j) = k in degree d           if i≠j,                  (1)

for a fixed d≥2. Here and below we use derived Hom
complexes and tensor products.

**Lemma.** Every nonzero presilting object of
thick{Q_i} is a direct sum of copies of one
Q_i in one common shift.

It suffices to work with a finite index set by
finite constructions. We give a formality argument
to justify the use of matrices. The graded category
in (1) has identities and one arrow of degree d
in each direction between distinct vertices, with
all products of two arrows zero. A common free dg
resolution has a generator u_γ for each nonempty
path γ of r arrows before imposing the zero products.
Give it degree r(d−1)+1 and differential

    ∂u_γ = ∑_{γ=β α} (−1)^{length(β)(d−1)} u_β u_α,

using all splits into two nonempty parts. Each
three-part split cancels in the square by the
Leibniz rule. Projection to (1) is a quasi-isomorphism.
For a fixed underlying path, products are indexed
by subsets of the possible cuts and the differential
adds cuts with unit coefficients. If length≥2,
fix one cut. From a cycle eliminate all terms
containing it by subtracting boundaries of the
terms with that cut removed. The remaining cycle
has no terms because the projection of its differential
onto terms containing the cut is injective. The
same free category maps to the dg category on the
Q_i by choosing arrow representatives and then
primitives for the prescribed differentials, which
are cycles of degree >d on longer generators.
This too is a quasi-isomorphism on every Hom
complex. By dg Yoneda and finite cones and summands
we may compute in the perfect category of (1).

Use a minimal finite twisted complex of the shifted
generators. For details, in a finite cell complex
split off contractible pairs on the graded free
terms whenever a differential entry is a nonzero
scalar identity. The remaining differential has
entries in the square-zero arrow ideal. A homotopy
idempotent then lifts to a closed idempotent
matrix, since null-homotopic degree-zero maps
have entries in that ideal. For a closed lift p
one can use p+(1−2p)(p²−p). Its image is graded
projective, hence a sum of shifted vertex projectives
by lifting bases modulo the arrow ideal. Its
differential is again in the ideal. This accounts
for retracts as well. In these minimal matrices
a differential entry from Q_i[a] to Q_j[b]
requires i≠j and

    b = a + d − 1.

All matrices with only arrow entries are cycles.

Consider an indecomposable summand with smallest
and largest shifts l,h. If some types at the two
ends differ, a map by the corresponding arrow from
the high shift to the low one has degree d+h−l.
It cannot be a boundary since matrices with
identity entries have degree at most h−l, and
the other entries have zero differential. This
contradicts presilting. Thus both ends have just
one type i, the same at both.

Suppose h>l and set s=d−1. Denote the multiplicity
spaces at l,h by V_l,V_h. Let B be the sum of
the multiplicity spaces of all other types at
l+s and C the corresponding sum at h−s. The
end differentials are ordinary matrices

    a : V_l → B,           b : C → V_h

after choosing the arrow bases. Both are nonzero
by indecomposability, since a zero map at either
end splits off a shifted generator. In degree
h−l+1 the space of arrow cycles includes independent
arbitrary maps

    x : V_h → B,           y : C → V_l.

Boundaries projected to these two slots have the
form (a p, ±p b) from the sole possible identity
block p:V_h→V_l of degree h−l. They satisfy a
fixed relation x b=±a y and cannot give every
pair. Again we have a positive self-map. This
proves h=l. Finally different types in any shifts
have a positive map in at least one direction by
(1), and different shifts of one type do also.
This proves the lemma.

## 3. The two forms of a counter label

Use the following proved/agent inputs.

* The [signed orbit construction](../../auslander-reiten-counterexample/notes/2026-12-12-123127-a-direct-finite-field-refutation-by-comparing-two-shifts.md),
  §§3–6, specifically the full and common
  nonpositive dg categories and the square
  before changing the sign.
* The [counter operations](2027-01-01-092251-a-finite-directed-category-implementing-both-directions-and-both-tests-of-a-counter.md),
  including the proof of the lift in §§2–4.
* The [class-zero auxiliary](../../auslander-reiten-counterexample/notes/2026-12-12-120644-an-eleven-vertex-auxiliary-removes-class-tests-from-the-returning-lift.md)
  W with mark Z_* and bimodule J.

We describe the portion of the data we use.
Write A₀⊂A₁ for the common and full directed
dg categories. They are finite, nonpositive,
and have the same scalar vertices and degree-zero
arrows. The full category adds a degree −1
relation symbol. The finite heart modules P_n
of A₁ have one-dimensional root coordinates and
state coordinates of dimension n, repeated over
fixed layers. Their derived Hom from P_i to P_j
has just k, in degree zero at equality and in
degree two otherwise.

Let C be the nonpositive square with blocks

    A₁⊗A₀  ←  A₀⊗A₀  →  A₀⊗A₁.

Use h:per(A₁⊗A₁)→per C given by restriction
to the blocks with identity transitions. Put
N_n=h(P_n⊠P_n), where ⊠ denotes exterior
tensor product. The N_n are mutually orthogonal
in all degrees, with self-maps k in degrees 0
and 3 only. All these are proper modules on
finite directed dg categories, so are perfect.
For example the finite normalized bar over the
vertices resolves the diagonal, with nonidentity
strings strictly increasing.

The functor h is exact for the standard
t-structures and fully faithful on the hearts,
and the same holds for its tensor powers.
Indeed cohomology is computed at the vertices.
For the Hom assertion a map of ordinary diagrams
must be the same at the blocks under the identity
transitions. It commutes with every degree-zero
arrow of both full coordinates. Conversely this
suffices, since the degree-zero algebras on
cohomology for the full coordinates are quotients
of the common ones. This argument works in each
coordinate with other actions retained. We do
not use full faithfulness on higher maps.

Define

    D = A₁^{⊗6},                 Q_n = P_n^{⊠6},
    B = C^{⊗3}⊗W,                X_n = N_n^{⊠3}⊠Z_*,
    L(V) = h^{⊗3}(V) ⊠ Z_*            for V∈per D.

In particular L(Q_n)=X_n. The Q_n satisfy (1)
with d=12 by the exterior Hom formula. Their
vertex Euler characteristics are monomials
n^j, 0≤j≤6, according to the number of state
coordinates. Every one of these seven powers
occurs, since one can independently take a root
or state in each factor. In particular there is
a split lattice injection ℤ⁷→K₀(per D) sending
m(n) to [Q_n]. Indeed the evaluation by vertex
Euler characteristics gives integral coordinates
by directedness (the vertex projectives give a
triangular matrix with unit diagonal). On the
other hand [L(V)]=0 for all V by [Z_*]=0.

We use the deletion functor F on per B from the
counter operations and its left adjoint G, so

    F X₀=0,     F X_{m+1}=X_m,      G X_m=X_{m+1},

up to isomorphism, and the counit GF X_{m+1}→X_{m+1}
is invertible. We need the following further
consequence of the same construction, on objects
with arbitrary auxiliary coefficients:

    G(N_m^{⊠3} ⊠ U) ≃ N_{m+1}^{⊠3} ⊠ (J⊗_W U)     for U∈per W.       (2)

Indeed in the row D of §4 of the counter operations
the two inclusions are a=v (positive) and b=u
(preimage by insertion). The restriction of the
lifted coefficient on the desired input side
is the restriction of (a bᴸ)^{⊠3}⊠J by §3 there.
The three N_m belong to the b chart, so tensoring
uses this very restriction. Since bᴸb is the
identity, each factor becomes N_{m+1}. No
localization acts on the W factor. This proves
(2) with no requirement on U.

## 4. A finite test and iteration detect genuine labels

Define subcategories of per B by

    B_m = thick{ N_m^{⊠3} ⊠ U : U∈per W }.

By (2) G maps B_m into B_{m+1}.

**The subcategory B₀ is detected by a fixed finite
list of perfect tests.** Use the zero chart of §2
of the counter operations in each C coordinate,
at every vertex of the other factors. On C it
requires cohomology modules to be sums of N₀:
all state coordinates vanish, and the roots,
links and transitions are as specified in that
chart. The tests are cones of finite matrices
and evaluations. To check the product assertion,
first fix a W vertex. The resulting C^{⊗3}-complex
has cohomology which in each C coordinate at every
pair of other vertices is a sum of copies of N₀.
Consequently each cohomology module is a sum of
N₀^{⊠3}. In detail, as a module in the first
coordinate it is a sum of N₀, and evaluation from
N₀ tensored with the multiplicity space is an
isomorphism since End(N₀)=k. This space retains
the commuting actions. It may also be read at
the one-dimensional root of N₀, so the other
conditions hold on it. Repeat twice. By truncation
each such W vertex therefore belongs to
thick(N₀^{⊠3}). The finite diagonal resolution
of W now puts the full object in B₀, using the
exterior products of these vertex complexes with
W-projectives. Conversely all generators of B₀
pass the tests, which proves the assertion.

For V∈per D suppose the following two conditions hold.

1. F^j L(V)=0 for all sufficiently large j.
2. For every j≥0 the cone of the counit on
   F^j L(V) lies in B₀.

Then

    V ∈ thick{Q_n : n≥0}.                                               (3)

Indeed descend on j in the counit triangles.
Using G B_i⊂B_{i+1} gives

    L(V) ∈ thick{ B_m : m≥0 }.

Forget the auxiliary W action. Because the
underlying complex of Z_* is nonzero and splits
over k into shifts of k, this implies

    h^{⊗3}(V) ∈ thick{ N_m^{⊠3} : m≥0 }.

The N_m^{⊠3} form a rigid semibrick in the heart:
their endomorphisms are k, distinct terms are
orthogonal in all degrees and all degree-one maps
vanish. Thus cohomology of every object in this
thick closure is in their additive closure. Indeed
that additive closure is closed under kernels
and cokernels of its maps by the scalar matrix
description, and under extensions by rigidity.
Now h^{⊗3} is exact and fully faithful on hearts
as checked in §3, taking Q_m to N_m^{⊠3}. Hence
the cohomologies of V are sums of Q_m. Truncation
proves (3).

For V=Q_n both conditions hold by the deletion
and counit formulas, including at X₀ where the
cone is X₀. The point of (3) is the converse
inclusion even for an arbitrary complex V
satisfying the two conditions. Neither condition
requires knowing in advance which n are present.

## 5. A finite diagram for an enumerable set

Take a fixed deterministic counter program halting
on (n,p) exactly when n∈S_p, where S_p is a
universal enumeration of the computably enumerable
sets. We may take a fixed finite number of registers,
starting with n,p and zeros elsewhere, as in
[the counter simulation](2026-12-24-140937-one-counter-instruction-per-syzygy-and-undecidable-projective-dimension.md#3-a-fixed-program-and-two-registers).
Choose p with S=S_p. Use the operation bimodules
on B from the counter operations. By taking an
exterior tensor product over the registers and
a direct product over control states, we get a
finite directed dg algebra B′ and a perfect
bimodule functor P implementing one step. At a
mark for a configuration, exactly one summand
of this functor sends it to the next mark and
all others vanish, or all vanish at halt. Write

    L_p(V) = L(V) ⊠ X_p ⊠ X₀ ⊠ … ⊠ X₀

in the starting state. Thus P^j L_p(Q_n) is
eventually zero exactly when n∈S. All marks in
this computation have cohomology in a common
fixed interval.

Use the [diagram construction with a kernel](2027-01-01-101209-presilting-and-exceptional-objects-in-the-thick-closure-of-a-rigid-semibrick.md#2-an-orthogonal-containing-only-one-exceptional-direction)
twice, with shared initial endpoint V. To give
the details, take a finite directed triangular
dg category T with first block D and two pairs
of further blocks. The pairs use B and B′ respectively.
For each of

    (L₁,F₁) = (L,F),             (L₂,F₂) = (L_p,P)

the corresponding pair of endpoints Y_i,Z_i has
two arrow requirements

    f_i : Y_i → Z_i,         g_i : L_i(V) ⊕ F_i(Y_i)^{⊕2} → Z_i.

The crossings are the representing bimodules
of the displayed functors, including the
diagonal for each f_i. Use finite cell models.
Take as test the sum of the following complexes
over k:

* The cones of the four arrows, forgetting
  the actions.
* The finite tests for B₀ of §4 applied to
  cone(GF Y₁→Y₁) using the counit.

This is a perfect right T-module acting by
tensor product. Endpoint restrictions and all
the indicated functors are given by bimodules,
the arrow maps are their action maps, and the
counit is evaluation. Use finite models and
cones on the bimodules. Over the finite directed
category proper objects are perfect. Let K be
the full kernel in per T.

**Projection to V is fully faithful on K.**
Indeed there we have

    Y_i ≅ L_i(V) ⊕ F_i(Y_i)^{⊕2}.

Iterating gives 2^j copies of F_i^j(Y_i)
as a summand of Y_i. Finite dimension of its
total cohomology forces F_i^j(Y_i)=0 for large
j. Thus

    Y_i ≅ ⊕_{j≥0} ( F_i^j L_i(V) )^{⊕ 2^j},                          (4)

a finite sum, and each of the iterates on the
right is a summand. For maps between two diagrams
use the fiber of the map from the direct sum of
endpoint Hom complexes to the sum of crossing
Hom complexes given by the arrow differences.
This follows by the presentation by endpoint
inductions with kernel the induced extra crossing
sources, as in the cited diagram construction.
Using f_i to cancel the duplicate Hom at Z_i,
the two diagonal blocks on the Hom complexes
from Y_i to Y′_i are, up to signs, 1 minus the
operators taking b to

    g′_i (0 ⊕ F_i(b)^{⊕2}) g_i^{−1}

with targets identified by f_i. These operators
are nilpotent on all cohomology: their j-th
powers use F_i^j b, eventually zero. There are
no crossings between the pairs. This leaves
exactly the Hom complex on V under projection.

It follows from (4) for i=1 and the counit
test on Y₁ that the two conditions of §4 hold
for V. For the second condition use that the
cone of the natural counit is a bimodule
functor and preserves summands. Hence the
image of projection is in thick{Q_n}. If an
object in K is nonzero presilting, its projection
is therefore a sum of one common shift of one
Q_n by §2. Formula (4) for i=2 then forces
n∈S. Conversely if n∈S use V=Q_n and (4) for
both pairs. With Z_i=Y_i the direct sums give
the required isomorphisms. The counit condition
holds on the deletion marks by §4. This gives
an exceptional object in K over Q_n by full
faithfulness.

The image of projection is thick, since K
is idempotent complete. Thus the kernel has
exactly the stated nonzero presilting objects
and in particular (1) with d=12 on the
exceptional objects over the Q_n, n∈S.

## 6. Ordinary realization and classes

Apply §§5–6 of the [realization by marked simples](2027-01-01-101209-presilting-and-exceptional-objects-in-the-thick-closure-of-a-rigid-semibrick.md#5-realizing-a-directed-dg-category-on-ordinary-simples)
at proved/agent status to T and the single test
of §5. Recall the two steps. The first embeds
per T fully faithfully into the derived category
of an ordinary directed algebra, taking vertex
projectives to distinct marked simples σ_i
up to fixed shifts. The second uses two lines
of complexes, one three-vertex path and a single
additional vertex. It gives an ordinary algebra
B₁ of finite global dimension with the marked
simples still distinguished. There is a fully
faithful functor from K to per B₁ supported
on the marked vertices. Every presilting
object supported on these vertices is obtained
this way. Its class in the basis of simples
is that of the first step, with zeros on all
other vertices. In fact the later line embeddings
send simples to simples and the final induction
on the kernel has zero cohomology at its added
vertex, by (12)–(13) of that proof.

Add the fresh source and apply the [two-copy
square-zero extension](2027-01-01-103252-undecidable-existence-of-exceptional-objects-and-recognition-of-whole-presilting-classes.md)
of §§2–4 there, with the sum of the unmarked
idempotents. Call the resulting ordinary algebra
A. The assertions proved there give precisely
what we need.

1. The kernel K maps fully faithfully to per A
   by the above embedding followed by inflation.
   Every exceptional object of per A and every
   presilting object of per A whose ordinary
   Grothendieck class in K₀(Dᵇ(A-mod)) is supported
   on the marked vertices arises this way.
2. There is exactly one additional exceptional
   up to shift in Dᵇ(A-mod) for each exceptional
   up to shift in per A, obtained from the Serre
   translate over the finite-global-dimension
   algebra by inflation. The fresh source ensures
   the two lists are disjoint.
3. Each marked simple is perfect over A, and
   its image class in K₀(Dᵇ(A-mod)) is still
   the corresponding ordinary simple class.

This proves the exceptional classification,
including the higher Hom assertion. We check
the precise lattice map. In K₀(per T) endpoint
restrictions give the direct sum of the five
block lattices. This follows either by the
endpoint presentation or the triangular
vertex Euler calculation. In (4) for V=Q_n
the classes of all Y_i and Z_i vanish, since
[L(V)]=[L_p(V)]=0 by the auxiliary factor.
Thus the class of the object over Q_n in K
is exactly

    ([Q_n],0,0,0,0)

when read in K₀(per T). Use this inclusion
of the first lattice on the split injection
of §3. Express its values in the projective
basis of T, and send those basis elements
to the corresponding marked simple classes
in K₀(per A) with the signs of the shifts
in the first ordinary realization. This defines
ι. To check it on the objects themselves, note
that any complex in the marked subcategory over
the intermediate algebra has a class computed
by its cohomologies in the marked simples. Its
inflation has the same signed sum in K₀(per A),
by exactness and perfection of each such simple.
Thus [E_n]=ι m(n). The final marked-simple
sublattice is split by passing to K₀(Dᵇ(A-mod))
and reading off the marked coordinates. All
steps in ι are split injections, whether or not
the particular n halts. Since the image of ι
has ordinary class supported on the marked
vertices, assertion 1 above and §5 give the
stated classification of presiltings with those
classes.

### Effectivity and bounds

The only input dependence on p before ordinary
realization is the explicit X_p in L_p. All other
models including the operation bimodules, chart
tests and counit are fixed once over the prime
field. The degrees of all these data and of
finite directed bar models can be bounded
independently of p. The ordinary constructions
therefore use fixed vertex numbers and bounded
Loewy lengths by the uniformity arguments in the
cited proofs. Every operation and the proof of
classification have the same effect after
scalar extension.

Cohomologies in (4) live in a fixed interval
for the labels Q_n. The same holds for the
projective degrees of the E_n by the bounded
length argument of [§7 of the marked-simple proof](2027-01-01-101209-presilting-and-exceptional-objects-in-the-thick-closure-of-a-rigid-semibrick.md#7-a-bounded-length-version-and-a-prescribed-class).
In particular the unshifted E_n have a common
degree bound. For the second pair in (4) the
total cohomology dimension is at least 2^t
if the program on (n,p) takes t steps to halt.
This bound survives up to a fixed multiplicative
constant on each fixed output algebra. Indeed
the first fully faithful embedding has right
adjoint computed by Hom from a fixed bounded
projective complex, bounding the total cohomology
of its input by a constant times that of its
image. Subsequent embeddings keep the old
cohomologies on their vertices. A presilting
of class ι m(n) must be one even shift of E_n,
by the first two coordinates of m(n). A computable
bound on the size of some such witness would
therefore bound the successful halting times
computably and decide S.

The same class test works using the image of
ι in K₀(Dᵇ(A-mod)) for objects in per A.
For the asserted complexity of finiteness, the
predicate that S_p be finite is Σ⁰₂-complete.
To recall the reduction, given an existential
witness followed by a universal decidable test,
at stage s enumerate the least candidate ≤s
passing the tests through s, or s+1 if none.
The resulting set is finite exactly when a
witness exists. The upper bound follows by
asking for a bound on all enumerated numbers.
The classification gives finiteness of the two
sets of exceptionals up to shift precisely for
finite S_p. As usual the completeness assertions
refer to the chosen computable families.

## 7. What a derived equivalence can do to the labels

Suppose two outputs have infinite sets S,S′.
Any k-linear triangle equivalence of their perfect
categories must send the exceptional labels to
one another by an **integer translation** and
one common shift. Thus if both sets contain 0,
derived equivalence forces S=S′. In particular
within a single such category every autoequivalence
fixes all the exceptional labels up to a common
shift. The same necessary condition applies to
bounded derived equivalences. Indeed the perfect
subcategory is intrinsically detected by bounded
total graded Hom out to every bounded object:
a nonperfect complex has nonzero maps in arbitrarily
high degrees to some fixed simple, by minimality
of its bounded-above projective resolution.

To prove the statement let E_n map to E′_{σ(n)}[a_n].
The Hom in degree 12 between any two distinct
objects forces a_n constant. Remove this common
shift. The integral isomorphism on Grothendieck
groups takes ι m(n) to ι′ m(σ(n)). Seven distinct
labels already span the rational subspace
ι(ℚ⁷), by the Vandermonde determinant. The
integral lattice in that subspace is exactly
ι(ℤ⁷), since the inclusion splits. In particular
we have M∈GL₇(ℤ) with

    M m(n) = m(σ(n))          for every n∈S.

The second coordinate on the left is an integral
polynomial f(n) of degree at most six. Reading
also the last coordinate gives a polynomial of
degree at most six which agrees with f(n)^6 on
an infinite set of integers, hence identically
over ℚ. Therefore f is affine, and the inverse
transformation gives an affine integral inverse.
The slope is +1 since S and S′ are unbounded
subsets of ℕ. This proves the claim.

This argument gives a necessary condition on
the output algebras. It makes no claim that two
different program presentations of the same
set must produce derived equivalent algebras.
