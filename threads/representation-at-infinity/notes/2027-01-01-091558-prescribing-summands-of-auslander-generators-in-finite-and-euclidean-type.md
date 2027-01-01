# Prescribing summands of Auslander generators in finite and Euclidean type

Date: 2027-01-01T09:15:58+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let A be one of the following algebras over any field k.

1. A path algebra of a finite acyclic quiver.
2. A split basic radical-square-zero algebra.
3. A split basic self-injective algebra with radical cube zero.

Use the ordinary quiver for (1) and the separated quiver
for (2),(3), with isolated vertices allowed. If every
component of the indicated quiver is Dynkin or Euclidean,
**every finite list of A-modules** belongs to add G
for some finite generator-cogenerator G with

    gl.dim End_A(G) ≤ 3.                                          (1)

In particular rep.dim A⊗ₖ k[x]/(x³) ≤ 4 by
[the cubic-variable theorem](../../corner-global-dimension/notes/2027-01-01-084605-prescribing-summands-at-representation-dimension-three-and-adjoining-a-cubic-variable.md).

If there is any other component, there is **no uniform
bound** in (1), even when prescribing just one indecomposable
and dropping the generator-cogenerator condition. These
cases include all algebras with a wild separated component
even without the square-zero or cube-zero hypothesis.

By the Igusa–Todorov corner theorem, (1) implies finite
little finitistic dimension on both sides of **every**
endomorphism algebra over A. Conversely on the other side
even a single generator-cogenerator has infinite relative
finitistic dimension, as shown below. Thus, in these three
classes, the following are all equivalent.

* The graph has only Dynkin and Euclidean components.
* Completion at (1) holds for every finite list.
* Some uniform bound holds for completing single
  indecomposables to modules of finite endomorphism global
  dimension, even without imposing generation or cogeneration.
* Every endomorphism algebra has finite right little
  finitistic dimension.
* Every finite generator has finite relative finitistic
  dimension.
* Every finite generator-cogenerator has finite relative
  finitistic dimension.

Here the relative dimension refers to proper right add G
resolutions. In fact if G is a generator, writing f_G for
the relative finitistic dimension gives

    f_G ≤ findim End_A(G) ≤ f_G+2.                                 (2)

The equality of pd for X and Hom(G,X) is relative on the
first side and ordinary on the second, by applying Hom(G,−)
to successive minimal right approximations. Every second
syzygy over End G is of this form by taking the kernel
between objects in add G representing the first differential.
This proves (2).

**Precedents.** Over algebraically closed fields the
completion in cases (1),(2) is already in
[positive_lens, self-orthogonal-pathologies Claim 86](../../self-orthogonal-pathologies/notes/2026-12-04-192033-tame-endomorphism-algebras-of-oversized-families-and-relative-euclidean-rigidity.md#finite-relative-tests-on-a-euclidean-hereditary-algebra),
proved/agent. The resulting qualitative finitistic statement
in those two cases, including descent to arbitrary fields
and the precise Igusa–Todorov and Wei references for the
corner theorem, is in
[engineered_asymmetry, the two-loop argument](../../gorenstein-symmetry-proof/notes/2026-12-05-004647-finite-finitistic-dimensions-for-all-endomorphism-rings-over-the-two-loop-base.md#the-finitistic-bounds-for-the-corner),
proved/agent. Below we make the completions themselves over
the original fields. For the passage to (3) see also
[antigravity, Lemma 2](../../cartan-determinant-counterexample/notes/2026-11-22-000500-radical-cube-zero-self-injective-endomorphism-reduction.md),
proved/agent.

## Regular subobjects over arbitrary fields

We use the elementary reflection argument of
[the hereditary dichotomy, §§1–2](2027-01-01-090908-a-decision-dichotomy-for-endomorphism-algebras-over-acyclic-quivers.md)
and recall the needed details over a nonclosed field.
In Dynkin type every indecomposable is killed by a source
reflection within a bounded number of steps, so the whole
module category has an additive generator.

In Euclidean type let ∂ be the defect and C a round of
source reflections on dimensions. The relations
Cʰv = v + b(∂v)δ with b negative and δ the positive null
root, and the killing-step and Hom-vanishing proofs, hold
verbatim. Thus the classes of indecomposables, in order of
permitted Hom direction, are

    negative,        regular,        positive.

The negative ones are ordered by time to killing under
repeated sink reflections, with no maps from later to
earlier. The positive ones are ordered by time to killing
under source reflections, with no maps from earlier to
later. Each step kills at most one isomorphism class.
The regular objects of defect zero form an abelian length
category, closed under usual kernels, cokernels and
extensions between them, as in the linked proof.

Its indecomposables are still uniserial in this category.
Here are details to cover division rings. Let T be a
regular simple object and write e(T)=dimₖ End T. The Euler
form q on its vector has value e(T) minus the dimension
of first self-Ext, which is a multiple of e(T). Consequently
q=0 or e(T). In the first case the dimension vector is
proportional to δ, so there are no first extensions
between T and any different regular simple, and first
self-Ext has rank one on both sides over End T. In the
second case T is unique among regular simples of this
vector by the Euler form, and C permutes its finite
orbit by reflection equivalences. All endomorphism rings
in this orbit are isomorphic. Pair the sum of the orbit
vectors, fixed by C and hence proportional to δ, on either
side with any regular simple. Just as in the linked proof
there is one incoming and one outgoing nonzero first Ext
within the orbit at each simple, each now of dimension e(T)
since those dimensions are multiples of e(T). There are no
first extensions to other orbits.

For uniserial U with simple top T and any regular simple S
one has

    Ext¹(S,U) ≅ Ext¹(S,T)

by projection, by the induction there. In that induction,
when the connecting map from End T is nonzero it is onto
the first Ext with the kernel by rank one. In addition
every automorphism of T lifts to U. Indeed write U as the
nonsplit extension of T by its maximal subobject U′. The
nonzero class projects isomorphically to the first Ext
with top U′. Any pullback along an automorphism of T can
therefore be matched by a pushout along an automorphism
of top U′, which lifts to U′ by induction. This gives
the desired automorphism of U. Thus when killing nonzero
extension components by quotient maps from a longest
uniserial with nonzero component, the needed changes on
the top of each target lift. The uniseriality and uniqueness
proof in §2 applies. In particular indecomposable regular
subobjects of sums of copies of any regular U belong to
a finite list, since each embeds in a single uniserial
summand by testing the simple socle.

There are also only finitely many negative indecomposables
P embedding into sums of copies of U. Indeed dim Hom(P,U)
is bounded independently of P. Reflect at sinks until
one step before P is killed. Hom is preserved, P becomes
a simple and the reflected U has bounded dimension since
C⁻ʰ fixes its vector. A monomorphism P→Uᵃ remains jointly
monic on taking a basis of its component maps, so

    dim P ≤ dim U · dim Hom(P,U).

Only finitely many negative indecomposables have bounded
dimension, since their killing step, hence their isomorphism
class, is determined by their dimension vector.

## The hereditary construction

On a Euclidean component enlarge the list to contain all
projectives and injectives and take indecomposable summands.
Include the initial segment of positives through the last
one prescribed in the source order. For the sum U of
prescribed regulars include all indecomposable regular
subobjects of sums of U. For negatives include the initial
segment in the sink order through all prescribed ones and
all those embedding in sums of U. All lists are finite as
just proved. Let G be their sum.

Every submodule of a sum of the selected negatives and
regulars belongs to add G. Indeed its indecomposable
summands cannot be positive. A regular summand maps only
to regulars and so embeds into a sum of U. A negative
summand either has a nonzero map to one of the chosen
negatives, so is already in the segment, or also embeds
into a sum of U.

For each omitted indecomposable Y the selected positives
have no maps to Y. A right add G approximation formed by
taking bases of maps from the other labels is surjective
and its kernel lies in add G by the preceding paragraph.
Thus every module has a proper add G resolution of length
at most one. This implies (1), since a second syzygy
over End G is Hom(G,K) for some module K by taking the
kernel between two terms of add G in a projective
presentation. This also works on Dynkin components by
using all indecomposables there, and components combine
by direct sum.

## The radical cases

For (2) use the diagram description of
[the separated quiver dichotomy](2027-01-01-091035-the-decision-dichotomy-at-radical-square-zero-and-a-finitistic-bound-for-split-extensions.md).
Prescribe the diagrams of all nonsimple indecomposable
summands of the list, projectives and injectives. Use
the hereditary construction there. Assemble its nonsimple
diagrams over A by taking the plus spaces as top and
minus spaces as radical and adjoining every simple A-module
to the resulting sum G.

Let Y be an omitted indecomposable with diagram D. Take
the hereditary right approximation R→D constructed above,
of kernel in the chosen hereditary category. The simple
diagram summands at sources have zero maps to D since D
has no simple summands. Discard them. The simple diagram
summands at sinks map into minus spaces, so after assembly
these are just maps from simples of A into the socle of Y.
Assemble all the other maps diagonally on plus and minus
spaces. Finally add maps from simples spanning the socle of Y.
This is a right add G approximation. Indeed a map between
the nonsimple labels and Y has diagonal blocks a diagram
map and an arbitrary extra block from top to radical. The
latter factors through simples, and the diagram factorizations
through R still give factorizations after assembly. At a
sink simple label intermediate in such a factorization one
can also note that every map to that label from a nonsimple
indecomposable diagram is zero.

The kernel of this approximation belongs to add G. More
explicitly, its plus space is the kernel on plus spaces of
the nonsimple diagrams in R, exactly the plus space of the
original diagram kernel after removing the discarded source
simples. Its minus space is the original kernel on minus
spaces plus the extra space from the added simples, since
those new maps can equivalently be included as additional
sink simples in the diagram approximation. In that diagram
each of the new simple maps lifts along the original
surjection R→D because sink simples are projective, so the
enlarged kernel is isomorphic to the old one plus these
simples. Assembly of either sign of simple gives a simple
over A, and assembly is exact on diagrams by taking vertex
sums. This proves (1) as in the hereditary case.

For (3), with radical J, every indecomposable nonprojective
is killed by J². Indeed nonzero action would give a map
from an indecomposable projective nonzero on its radical
square, necessarily its simple essential socle. This map
would be monic, hence split by self-injectivity. Apply (2)
over A/J² prescribing also the regular module of that
quotient, then add A. All maps from A to the modules being
approximated factor through A/J², so the resolutions remain
proper and this proves (1).

## The lower bound

By §4 of the hereditary dichotomy one realizes each finite
algebra B as the endomorphism algebra of one module over
a wild component. In the separated case assembly introduces
only a split square-zero kernel on passing from the actual
endomorphism algebra to B. Inflation from A/J² further to
A does not change that endomorphism algebra. For the local
algebra B on d+1 commuting square-zero variables the
[one-summand argument](../../corner-global-dimension/notes/2027-01-01-090115-one-prescribed-indecomposable-can-force-arbitrarily-high-global-dimension.md)
therefore gives an indecomposable forcing global dimension
at least d in every such completion, for each d.


## Relative dimensions over quotients

The wild side of the assertions about fixed generators
in cases (1) and (2) is proved in the hereditary and
separated dichotomies. For (3) use the following observation.
If A→R is any finite-dimensional algebra quotient and V
is an R-generator, put G=A⊕V. On R-modules X we have

    pd_{add G} X = pd_{add V} X.                                   (3)

Indeed any proper minimal resolution over R remains proper
since maps from A factor through R, and remains minimal
since right minimality is a condition on endomorphisms of
the resolution terms alone. In particular one fixed
generator has infinite relative finitistic dimension on
every A with a quotient as in the wild side of (1) or (2).
Both undecidability statements for finite relative pd pass
to such A, with G a generator. If A is self-injective then
G is automatically also a cogenerator.

In case (3) with R=A/J² all indecomposables outside mod R
are already projective. Thus by (3) and the second syzygy
argument the global dimension of End G is finite exactly
when that of End V is finite. Also X in mod R has a right
approximation by modules of finite relative pd over A
exactly when it does over R. Indeed such an approximation
over R suffices by factorization via R. Conversely, in
an approximation over A replace every source summand P
outside mod R by the projective R-module P/PJ² through
which its map factors. The resulting approximation works
on mod R by (3). Every outside indecomposable has its
identity approximation. This transfers both approximation
questions of
[the fixed-target approximation theorem](2027-01-01-091402-right-approximations-of-one-fixed-module-by-modules-of-finite-relative-projective-dimension.md).
The undecidability statements here use a presentation over
a computable field, with the relevant fixed quotient defined
there, or equivalently a fixed table of coefficients for A
with inputs obtained by the indicated effective inflations
and adjoining fixed modules.
