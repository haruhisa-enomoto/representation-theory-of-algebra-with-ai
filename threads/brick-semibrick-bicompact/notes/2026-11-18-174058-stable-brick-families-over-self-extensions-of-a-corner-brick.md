# Stable brick families over self-extensions of a corner brick

Date: 2026-11-18T17:40:58+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be basic over an algebraically closed field k, let i be any
vertex and put e=1−eᵢ, B=eAe. Write I(D) for the intermediate
extension of a B-module D. For a corner brick D let Filt_B(D)
consist of the modules having a finite filtration with all factors
isomorphic to D.

**Theorem.** Suppose infinitely many pairwise nonisomorphic A-bricks
restrict to Filt_B(D) for a single B-brick D. If D is stable for
an integral B-weight, A has infinitely many bricks of one ordinary
vector stable for one integral A-weight. If Filt_B(D) is functorially
finite, A has an infinite fixed-vector semibrick inside the inverse
image of Filt_B(D); it can be chosen stable there for one ambient
weight whenever D is stable. Without either hypothesis A must have
a wide subcategory that is not functorially finite. Arbitrary
self-extensions, varying corner isomorphism types, ordinary loops
at i and both orientations of a brick are allowed.

In particular the stable conclusion holds when the corner is
brick-finite and infinitely many bricks restrict to iterated
self-extensions of one brick each, even when the label is allowed
to vary. There are then only finitely many labels and all corner
bricks are stable for integral weights. [Stability over a
brick-finite algebra](../../brick-conjectures/notes/2026-09-10-223204-stability-from-brick-finite-annihilator-quotients.md).

## The two simple objects

Let W be the full subcategory of modules X with eX∈Filt_B(D).
The [corner approximation and simple-object formulas](2026-09-22-223901-idempotent-corners-and-wide-approximation.md#the-simple-objects-of-the-inverse-image)
give W=Filt_A(Sᵢ,I(D)), with these two simple objects, and W
is functorially finite exactly when Filt_B(D) is. A functorially
finite wide subcategory in mod A is equivalent, by an exact full
embedding, to the module category of a finite-dimensional algebra.
Thus in this case W has a two-simple algebra model. Brick-infinitude
of W gives a stable family of fixed internal dimension vector by
the [two-simple theorem](2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md#consequences-for-the-network-in-rank-two).
Members have zero Hom at distinct parameters also in A, by fullness,
and the class in A is constant by exactness.

Suppose D is stable for an integral B-weight θ. Extend it to an
A-weight η by giving i weight zero. More generally for any vertex
corner and any weight, semistability at the extended weight is
exactly semistability of the restriction. Indeed η(X)=θ(eX),
and every B-submodule L⊆eX occurs as e(AL). Conversely the
restriction of each ordinary submodule of X is a B-submodule
of eX. Furthermore I(D) is η-stable: its nonzero proper
submodules restrict to nonzero proper submodules of D since
I(D) has no subobject or quotient killed by e. Sᵢ is η-stable
as well. Therefore W is the Serre subcategory on these two
simples inside the abelian category of η-semistable modules.

If η is covered by the two-term silting fan, that semistable
category is the module category of its finite-dimensional Jasso
reduction. W is then the module category of the algebra quotient
retaining the two indicated simples, so the rank-two result applies
without an approximation assumption on Filt_B(D). If η is missing,
there is already a fixed-vector stable family over A by the
[missing integral weight theorem](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md).
In that case this argument makes no assertion about the restriction
of the resulting family unless Filt_B(D) is functorially finite.

Whenever the rank-two argument gives the family, its internal
weight extends to a rational A-weight ψ because the classes of
Sᵢ and I(D) are independent: restriction kills the first and
sends the second to the nonzero class of D. Clear denominators.
For family members, every ambient submodule of η-weight zero
belongs to W, by the Serre property in the semistable category.
It thus has strictly negative ψ-weight whenever nonzero and
proper. All other nonzero proper submodules have negative η-weight.
The ordinary vector is fixed, so a single sufficiently large
N makes Nη+ψ strictly negative on every such submodule across
the family. This proves ambient stability.

Finally, if every wide subcategory of mod A were functorially
finite, W would have its two-simple algebra model. Its fixed-vector
infinite semibrick gives a wide filtration closure with infinitely
many simple objects in A. Such a wide category cannot be functorially
finite in mod A, since a finite-dimensional algebra model has only
finitely many simple objects. This proves the last statement for
an arbitrary corner brick.

## Restrictions in a minimum-rank Demonet counterexample

If A is a brick-infinite E-finite algebra of minimum rank over k,
then for all but finitely many A-bricks X, and simultaneously for
every nonzero proper vertex corner B=eAe, the wide closure of eX
is all of mod B. Equivalently at these restrictions the only real
weight making eX semistable is zero. Thus [eX] is in the ordinary
interior in the full corner class space of the cone generated by
the dimension vectors of its B-submodules.

Indeed every proper vertex corner is E-finite and has smaller
rank, hence is brick-finite. It has finitely many wide categories,
each generated by its subfamily of the finite brick set. Any
proper wide category over a brick-finite algebra is a τ-perpendicular
category and is the semistable category of a nonzero integral
weight, obtained in the relative interior of its defining
nonzero presilting cone. [The τ-tilting-finite direction and
its approximation inputs](2026-09-23-172844-wide-perpendicular-converse-and-projectivity-audit.md),
[semistability for presilting cones](../../brick-conjectures/notes/2026-09-29-052403-stability-certificates-for-maximal-semibricks.md).

Extend such a weight at a corner by zero on the deleted vertices.
Its inverse image is the extended-weight semistable category by
the submodule argument above. The integral weight is covered by
E-finiteness of A. Its Jasso reduction is E-finite, of rank
strictly less than that of A since the weight is nonzero, so
minimality makes this inverse image brick-finite. [Integral
completeness in Jasso reductions](2026-09-23-183733-pairwise-g-convexity-and-integral-completeness.md#integral-completeness-passes-to-jasso-reduction),
[corner descent](../CLAIMS.md#44-e-finiteness-descends-to-quotients-corners-and-jasso-reductions-with-two-sided-socle-rigidity-governed-by-a-twisted-derivation).
The finite union over all proper wide categories and proper
vertex corners is the claimed exceptional set. A nonzero real
semistabilizing weight would itself define a proper wide category,
since some ordinary corner simple has nonzero weight. Finally,
a supporting functional nonpositive on the submodule-vector
cone and zero on [eX] is precisely a semistabilizing weight.
The cone is finitely generated and contains [eX]; the absence
of a nonzero supporting functional gives the stated full interior.

The earlier [wide-interval theorem](2026-09-23-155035-wide-intervals-and-generation-with-an-ordinary-simple.md)
obtains wide generation for the all-wide hypothesis. Here it follows
under integral coverage alone at minimum rank, by extending a
corner weight and applying descent to its Jasso reduction.
