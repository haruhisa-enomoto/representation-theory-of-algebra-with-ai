# AUS-036 resolution campaign

Date: 2026-09-12T08:49:02+09:00
Agent: /root
Status: resolved negatively over every field (proved/agent)

## November 26 mandate

Owner direction (2026-11-26, selecting the rigid-subcategory question from a repository survey): “Good. Attack 1. Must a functorially finite rigid subcategory have finite type? and settle completely under any suitable field assumption like k=C or k=F_2 or k=F_5(t) or char k = 0 or anything else.”

Interpretation (agent): Prove that for every finite-dimensional algebra over a specified field or field class, every full additive summand-closed functorially finite subcategory of finite modules with pairwise vanishing first Ext has finitely many indecomposable isomorphism classes, or refute the assertion by an explicit infinite rigid family satisfying both approximation properties. Use either module side, stated explicitly. The [relative-family equivalence](notes/2026-09-12-002624-relative-families-are-functorially-finite.md) identifies this target with AUS-036 over the chosen field. A class of algebras over a field or an equivalent condition is partial progress. Independent audits follow current steering. The completion and handoff conditions below apply to this renewed allocation; other pool assignments are separate.

## Resolution

The [tubular product counterexample](notes/2026-11-26-050423-infinite-functorially-finite-rigid-tubular-product-family.md) fulfills the November 26 mandate. Both approximations hold at every finite module over a fixed 256-dimensional algebra. All first extensions within the infinite subcategory vanish. It supplies infinite relative projective and injective families simultaneously. Independent audit and owner checking are pending. No numerical data were used.

The [subsequent extension](../self-orthogonal-pathologies/notes/2026-12-05-013741-one-and-two-sided-rigid-approximations-over-arbitrary-fields.md) covers every field. See the [dossier](status/AUS-036.md) for the characteristic-two construction and the commutative consequence.

## Earlier campaign

The following records document the mandate and the state before the November 26 counterexample.

On September 12 the owner replaced this fixed target with the
[Auslander pool campaign](POOL-CAMPAIGN.md), permitting free selection
and pivots. The mathematics below remains available as evidence;
none of its partial results resolved AUS-036.

The owner upgraded the directed attack to a full-resolution goal:
solve AUS-036 under any useful field assumption, explicitly allowing an
algebraically closed field, F₂ or C. There is no token or computation budget.
This is a fixed-target campaign and does not replace another session's
union allocation.

For a finite-dimensional algebra A over the chosen field, consider full
additive summand-closed extension-closed functorially finite subcategories
C of finite modules. The target asks whether both the indecomposable
Ext-projective and indecomposable Ext-injective objects of C form finite
sets. All relative conditions use ambient Ext¹. Module side must be stated
in each construction; taking the opposite algebra permits left/right
transport. The field freedom does not restrict the algebra or subcategory
to a special family for purposes of a positive resolution.

Completion requires a complete proof for every such A and C over the
chosen field, or an explicit algebra and subcategory with proved
functorial finiteness, extension closure, and an infinite relative
projective or injective family. Any numerical evidence must be supported
by the repository's certificate requirements. A finite census, a class
theorem, a reformulation, an obstruction to one construction, or a prior
literature settlement is not completion. Proofs require a full audit at
the claimed scope; no independent review is claimed without one.

The original source, incomplete forward-citation audit and first proof
checkpoint are in the [two-layer note](notes/2026-09-11-212236-relative-projective-finiteness-and-two-layer-rigidity.md).
Claim 27 settles elementary radical-square-zero algebras only.

[Claim 51](notes/2026-09-12-081134-quantum-complete-intersections-have-no-nonprojective-rigid-modules.md)
settles all quantum complete intersections over all fields:
every rigid finite module is projective. The explicit free
module has a filtration by diagonal twists, which are
isomorphic for a rigid module because the diagonal torus is
connected. The quantum binomial calculation covers arbitrary
truncation exponents, including characteristic divisibility,
without restricting the commutation parameters. Thus the two
relative counts are one for every nonzero AUS-036 subcategory
over these algebras. A free-bimodule filtration supplies the
general sufficient condition to test next. The commutative
Böhmler–Marczinzik example cannot have this filtration after
algebraic closure. This class theorem leaves the full target open.

[Claim 49](notes/2026-09-12-072949-local-hopf-extension-categories-have-only-ordinary-relative-projectives.md)
settles all local finite-dimensional Hopf algebras over every
field. Every nonzero extension-closed subcategory has exactly
one indecomposable relative object of each kind, namely the
ordinary projective, without approximation hypotheses. Either
approximation property forces the category to be proj H or
mod H. The proof uses automatic tensor closure, ordinary
projective and injective conflations, and orthogonal splitting
in the stable tensor category. It also applies to two-sided
tensor ideals over arbitrary finite Hopf algebras. This closure
is not automatic for general local self-injective algebras,
as the checked thirty-dimensional commutative F₂ example shows.
The class theorem does not complete the full goal.

[Claim 50](notes/2026-09-12-074115-betti-growth-excludes-the-commutative-rigid-syzygy-orbit.md)
closes the construction from arbitrary syzygies and cosyzygies of
the commutative thirty-one-dimensional rigid module, over every
field of characteristic two. A lower bound from the published
linear presentation starts exponential Betti growth and forces
nonzero self-Ext in every degree at least three. No pair of
distinct orbit members is mutually Ext¹-orthogonal, so each
relative family contains at most one, regardless of any added
objects. This is an all-degree proof from inequalities, not a
finite-prefix computation. The orbit is infinite and its members
are individually rigid; mutual rigidity already fails before
the approximation question arises. The full goal remains open.

[Claim 46](notes/2026-09-12-060239-socle-deletion-preserves-relative-finiteness.md)
transfers AUS-036 from A/soc P to A for an indecomposable
projective-injective P over a basic algebra, over every field.
Deleting P preserves approximations and every remaining
relative projective and injective. A smallest-dimensional basic
counterexample therefore has no projective-injective modules.
This does not settle the full target: the socle quotient in the
symmetric reduction is radical-cube-zero but need not be
self-injective. If the quotient has representation dimension
at most three, so did the original algebra by Erdmann–Holm–Iyama–Schröer;
that application is already included in Claim 40.

[Claim 47](notes/2026-09-12-062925-wide-closure-of-a-rigid-finite-category-can-lose-approximations.md)
shows that passing to wide closure can destroy both approximation
properties even for a rigid category with two indecomposables.
The explicit ambient algebra has dimension thirty and global
dimension two. The wide closure has unbounded internal Loewy
length; a finite left approximation of the regular module or
right approximation of its dual would bound that length.
The original category satisfies AUS-036, and the closure fails
its hypotheses. Finite wide-generation from the imported
two-approximation lemma therefore supplies no new CE reduction.

[Claim 48](notes/2026-09-12-064910-infinite-preprojective-subfamilies-have-no-full-approximation-realizations.md)
excludes both full approximation realizations over a
finite-dimensional algebra for every infinite full additive
summand-closed subcategory of a Buan–Iyama–Reiten–Scott
successive-quotient category. This holds for all connected
acyclic non-Dynkin quivers over algebraically closed fields;
the two-arrow case also holds over every field. Finite objects
fail to detect morphisms in either direction, by corner
endomorphisms and by the zero inverse limit of maps into
successive quotients. The checked literature family is rigid
and functorially finite in fl B for a completed infinite-dimensional
algebra B. Sparse subfamilies do not repair the full realization
approach. Nonfull constructions and completions by infinitely
many new objects remain outside this obstruction.

[Claim 43](notes/2026-11-26-044156-countable-approximation-categories-exclude-every-generic.md) excludes all generics in the definable closure of a countable functorially finite subcategory over an uncountable algebraically closed field. Every module of finite endolength there belongs to Add T for some finite T in the subcategory. Finite type is equivalent to defined Krull–Gabriel dimension for its own coherent functor category. A hypothetical infinite rigid approximation category has a nonzero Serre quotient with no simple objects. Excluding such a quotient using rigidity is unresolved.

With only contravariant finiteness, [Claim 36's coefficient theorem](notes/2026-09-12-051929-locally-pi-residue-generics-cannot-be-approximation-limits.md) gives a separate conclusion for local coefficient rings with locally PI residue division ring.

[Claim 45](notes/2026-09-12-053417-a-rigid-definable-category-with-a-non-pi-generic.md)
rules out deriving the locally PI condition from generic rigidity
alone. The five-dimensional three-arrow Kronecker algebra has a
rigid generic with free-division-ring endomorphisms. Its whole
definable closure is rigid and contains no nonzero finite modules.
It lies outside every finite-module rigid family's closure, so it
does not refute AUS-036. Any remaining generic argument must use
its connection to the finite approximation family.

[Claim 41](notes/2026-09-12-023211-exact-dimension-four-and-the-pd-two-domdim-two-reduction.md)
now reduces the complete target to functorially finite rigid
categories over connected elementary algebras Λ with twelve
simples, gl.dim Λ=4 and domdim Λ≥2, whose indecomposables
all have (pd,domdim)=(2,2). The construction first forces
representation dimension exactly four in Claim 34's symmetric
class, then takes the endomorphism algebra of the sum of its
four radical quotients. Hom preserves rigidity and both
approximation properties. Deleting the at most twelve members
of projective dimension at most one preserves those properties
as well. No infinite category satisfying them is constructed.
The remaining proof task can therefore be confined to this
exact homological stratum without weakening the full goal.

[Claim 40](notes/2026-09-12-021219-representation-dimension-three-bounds-rigid-families.md)
now settles every algebra of representation dimension at most
three, over every field. If G is a generator-cogenerator with
gl.dim End(G)≤3, any rigid family has at most |G| indecomposable
classes, even without functorial finiteness. More generally the
bound holds for a finite generator G when Hom(G,X) has projective
dimension at most one for every member X of the rigid family.
This is a proper class theorem, not campaign completion.
A counterexample must have representation dimension at least four.
The Beilinson algebra already has representation dimension four
and unbounded finite rigid families. At that dimension the same
Hom construction only gives projective dimension at most two;
Ext¹-rigidity does not supply tilting self-orthogonality.

[Claim 28's mixed-syzygy extension](notes/2026-09-12-025142-mixed-beilinson-syzygies-cannot-form-an-infinite-relative-family.md)
excludes an infinite relative family drawn from arbitrary syzygies
and cosyzygies of the line-bundle modules over the thirty-dimensional
symmetric Beilinson algebra. This holds over every field and allows
arbitrary additional objects in the approximation category. Three
stable shifts give a line-bundle twist; right and left approximations
exclude the two unbounded directions. Arbitrary rigid categories
over this algebra remain outside the theorem's scope.

[Claim 37](notes/2026-09-12-002624-relative-families-are-functorially-finite.md)
now proves that P(C) and I(C) are both functorially finite.
The full target over each field is equivalent to finite type of
every functorially finite rigid subcategory. Thus a negative answer
to either part would already give a split exact counterexample
with both relative families infinite. Their filtered-colimit closures
are definable. Neither finite type nor pure semisimplicity of those
closures is proved.

[Claim 42](notes/2026-09-12-032056-rigid-perpendiculars-and-the-two-missing-syzygies.md)
constructs B=R^⊥¹ from any rigid approximation category R
containing the projectives over a symmetric S. The enlargement
is functorially finite and extension-closed, with relative
projectives R and relative injectives add(Ω³R∪proj S).
For every nonprojective X∈R, however, ΩX and Ω²X lie outside
B while X and Ω³X lie inside. Thus neither resolving nor
coresolving closure is available, and the CE theorem applies
to this enlargement only when R=proj S. The checked purity
criterion still requires pure semisimplicity or a decomposition
condition; neither has been proved for the full target.
The [functor-category extension](notes/2026-09-12-034540-perpendicular-functors-detect-relative-projectives-in-degree-three.md)
gives gl.dim(mod B)=3 when R has a nonprojective object.
The simple functors attaining projective dimension three are
exactly those indexed by nonprojective members of R; they also
have grade three. The dual category detects I in the same way.
This identifies the relative families without bounding their
cardinalities. In the representation-dimension-four instances,
B cannot have a finite additive generator: such a generator
would force repdim S≤3. Thus finiteness of B itself cannot
serve as an intermediate result there.
The [minimal-resolution follow-up](notes/2026-09-12-040442-third-syzygies-and-a-nonsimple-third-ext-dual.md)
identifies the last projective for s_X as Hom_S(−,Ω³X)|B.
However, third Ext need not take a grade-three simple to a
simple: a six-dimensional symmetric Nakayama example gives a
length-two dual with a subobject of projective dimension two.
Thus grade-three functors are not automatically a Serre
subcategory, and the exact resolution need not be almost split
at its left end. These stronger duality properties cannot be
assumed in the remaining finiteness argument.

The current valid transfers are
[Claim 34's three-layer reduction](notes/2026-09-11-231611-three-layer-reduction-and-the-self-injective-boundary.md)
and [Claim 33's symmetric reduction](notes/2026-09-12-012813-symmetric-three-simple-reduction-preserves-relative-families.md).
The first replaces A by the upper triangular matrix algebra Γ(A)
with scalar diagonal and three copies of A above it. It has three
simples, radical cube zero and global dimension at most two. The
wide embedding M↦M³ has both finite-module adjoints, preserves
all AUS-036 hypotheses, and preserves the relative counts exactly.
For dim A≥3, the
[four-object refinement](notes/2026-09-12-083529-three-layer-reduction-with-all-but-one-projective-and-injective.md)
adjoins P₁,P₂,I₀,I₁ without changing any hypothesis and adds
four to each relative count. Thus the full question remains
even for categories containing all but one ordinary projective
and all but one ordinary injective. The
[bounded-length refinement](notes/2026-09-12-084902-bounded-length-approximations-retain-the-full-question.md)
first replaces A by M_n(A), for any prescribed n≥2, and makes
all minimal approximations through length n exactly those by
add(P₁⊕P₂⊕I₀⊕I₁), including approximations by the relative
families. This still retains the full question. For each n,
one algebra of dimension 3+45n² has arbitrarily large finite
rigid categories with identical data through length n; their
rigid infinite union first fails a right approximation at a
brick of length n+1. This excludes an algebra-independent
length test, not an algebra-dependent one. Replacing an input by
A×k×k removes the dimension restriction without changing its
relative families. The explicit remaining-projective defect
is dim Ext¹_Γ(E(M),P₀)=m(d−1)−dim Hom_A(M,A)+dim Ext¹_A(M,A),
where m=dim M and d=dim A. Already Ext¹_Γ(I₀,P₀) and
Ext¹_Γ(I₂,P₂) have dimension d−1, so simply adjoining the
two missing ordinary objects loses the relative-family property.

For the original image E(C), the independent symmetric transfer
continues as follows.
For dim A>1 the image also satisfies Hom_Γ(E(M),Γ)=0.
This kills the extra first extensions under inflation to T(Γ).
The resulting algebra is connected, elementary and symmetric,
with three simples, Loewy length four and dimension 6+6 dim A.
Adjoining its ordinary projectives adds exactly three objects to
each relative family; dim A≤1 is immediate. Both restricted
targets have the full strength of AUS-036 over each field.
The symmetric stable realization preserves Hom and Ext¹, but
syzygy or suspension closure is not asserted.

In this symmetric reduction the regular module is an ordinary
generator and cogenerator of each relative family. Claim 29's
criterion therefore uses rad_R^∞(S,S), a two-sided ideal in S.
If nonzero, it contains one of the three diagonal socle elements.
Thus the current radical question is whether rigidity and
functorial finiteness exclude each of the three simple-top-to-socle
maps σ_i:e_iS→e_iS from rad_R^∞. The new symmetric note proves
this criterion, but not the required exclusion.

The [simple-approximation construction](notes/2026-09-12-014525-fixed-simple-approximations-do-not-control-rigid-families.md)
now excludes using only approximations of the three simples for
that step. A fixed 186-dimensional symmetric algebra in this
class has rigid functorially finite R_r with counts r+6 and
identical minimal simple approximations for all r. The infinite
union retains those approximations and rigidity, and all three
socle maps enter its infinite radical. It nevertheless has no
right approximation of a specified two-dimensional extension
of two simples. Thus the full approximation condition must enter
beyond its simple-module values; the union does not refute AUS-036.

The smaller elementary self-injective radical-cube-zero class is
settled by a 3s rigid-summand bound, now included in Claim 27.
The fixed 30-dimensional ordinary trivial extension of the Beilinson
algebra is symmetric with three simples and Loewy length four.
It has projective-containing rigid functorially finite subcategories
with both relative counts r+3 for every r≥1 over every field.
Thus the reduced target cannot be settled by a bound depending
only on its ambient algebra. No infinite family satisfying all
hypotheses, or proof excluding one, is established.

The owner directed an import from `../subcat-research`. Its
[CE finiteness theorem and two-approximation method](notes/2026-09-11-221648-imported-ce-finiteness-and-two-approximation-method.md)
are checked prerequisites here, with their original proved/agent
provenance. Covariantly finite CE categories have finite full relative
projective and injective generators with equal counts over every field;
dually for contravariantly finite KE categories. The primary results
remain in that repository's ce-ke-t-structures claims 33–34 and 133.

Using right modules as in the import,
[Claim 31](notes/2026-09-11-222819-relative-projective-two-approximation-construction.md)
now chooses minimal left approximations A→G and coker(A→G)→H
with both targets relatively projective. Thus P=G⊕H is relatively
projective, evaluation is an isomorphism on C, and F=Hom_A(P,−)
is fully faithful and exact on C. This resolves the earlier exactness
qualification in the extension-closed setting. The image contains
proj End(P) and is functorially finite by
[Claim 32](notes/2026-09-11-224553-hom-images-preserve-approximations-but-not-extensions.md#hom-functors-preserve-both-approximation-properties).
However the same note gives an explicit five-dimensional algebra
and rigid C for which the actual minimal construction has image
add(B⊕S), up to Morita equivalence, with B=k[x]/(x³) and S=B/(x).
This image is not extension-closed and sends a relative projective
to a module with a nonzero self-extension. The exact sequence
0→Ext¹_A(X,Y)→Ext¹_End(P)(FX,FY)→Hom_A(Tor¹_End(P)(FX,P),Y)
→Ext²_A(X,Y) measures the discrepancy. Its Hom-from-Tor term
is nonzero in the new example, so its general vanishing is refuted.
Conditional vanishing still gives extension closure of the image.
Even Tor vanishing does not make P a full relative generator:
the existing example C=add(A⊕S₁) yields P=A. Control of the extra
relative projectives remains necessary. Naive passage to CE closure
is excluded as a preservation
argument: it destroys S₁'s relative projectivity in the existing
five-dimensional example.

The [projective-presentation route](notes/2026-09-12-011027-projective-presentation-lifts-do-not-preserve-rigidity.md)
also fails, even with arbitrary choices of nonminimal presentations.
In the morphism category of projectives, a rigid family containing
a presentation of the regular module has only projective cokernels.
For the two-approximation image of a rigid R, obtaining such a lift is therefore
equivalent to the missing assertion R=add P. The exact extra term
is measured by Hom(Ω²M,N), between the original Ext¹ and Ext²
groups. The checked τ-tilting constructions start with the stronger
τ-rigidity hypothesis and do not remove this defect. This is a
proved/agent obstruction to that reduction, with no new finite-type
conclusion.

The [Beilinson obstruction](notes/2026-09-11-213816-beilinson-rigid-approximations-and-unbounded-finite-counts.md)
rules out retaining an infinite higher-preprojective subfamily as relative
projectives in a functorially finite enlargement, including transfers by
algebra quotients, corners and fully faithful exact functors over C.
It also shows that no
bound depending only on A can establish the general finiteness assertion.

The earlier general radical route has an
[exact obstruction](notes/2026-09-11-215620-relative-projectives-and-a-fixed-infinite-radical.md):
for finite ordinary generators and cogenerators G,Q in the relative
projective subcategory P, its finiteness is equivalent to
rad_P^∞(G,Q)=0. Such G,Q always exist here. The criterion uses
contravariant finiteness of P and is valid over every field. It does
not prove vanishing. The
[kernel calculation](notes/2026-09-11-220731-kernel-ext-detectors-and-the-finite-test-gap.md)
rules out inferring the needed Ext vanishing directly: for X outside
add G, a right almost split map in P is epic with kernel K_X outside
C, and Ext¹_A(-,K_X)|_P is the simple quotient of Hom_A(-,X)|_P.
For X outside add(G⊕Q), this functor vanishes at G and Q but not
at X. Thus finite endpoint tests do not supply the missing assertion.
A kernel-based proof would need additional relations among these
detectors, not their direct vanishing. No such relation is established.
Kleiner's kernel description alone supplies no finite-support bound. The checked
radical theorem of Diyanatnezhad–Nasr-Isfahani cannot be applied
directly to P, since its additional hypotheses have not been proved.
For a counterexample, the standard Beilinson family is excluded over
every field, and its canonical finite-algebra transfers are excluded
over every uncountable algebraically closed field. The
[field-extension proof](notes/2026-09-11-220120-field-extensions-and-beilinson-obstructions.md)
uses algebraic-closure base change only on individual rigid modules
for the original algebra; it needs no transport of the subcategory.
General transfers over countable fields remain eligible, as do other
infinite rigid families. Claim 30 proves that separable algebraic
scalar extension preserves the subcategory hypotheses and preserves
and reflects relative finiteness. This includes extension from a finite
field to its algebraic closure but supplies no passage to an
uncountable field. The separate
[countable-category theorem](notes/2026-09-11-234508-countable-approximation-categories-and-geometric-limits.md)
now gives arbitrary scalar extension when the source field is
uncountable and algebraically closed and the subcategory has
countably many indecomposables. It preserves both approximation
properties and extension closure, hence the relative families for
countable C. Rigidity makes both relative families countable, so
their functorial finiteness transports even when C is uncountable,
using Claim 37.
General C does not have this transport: mod of the Kronecker
algebra loses extension closure in its additive scalar-extended
image over k(t).

Over an uncountable algebraically closed field, Claim 36 proves
that, for countable contravariantly finite R,
a finite A_K-module whose restriction lies in lim R must be
K⊗Q for Q∈R. The new note removes the former A∈R hypothesis.
Consequently neither Def P(C)=lim P(C) nor Def I(C)=lim I(C)
has an infinite-dimensional indecomposable finite over a
commutative extension field. No self-injective reduction is needed.
For an infinite rigid approximation category a proof forcing a generic in its definable closure would now give a contradiction over an uncountable algebraically closed field. The existence implication remains open.

The [filtered-colimit audit](notes/2026-09-11-221022-filtered-colimit-rigidity-gap.md)
checks Fazelpour–Nasr-Isfahani's cluster-tilting theorem as an
equivalent-strength criterion. The new
[countable-telescope construction](notes/2026-09-12-005054-infinite-rigid-families-force-nonsplit-telescopes.md)
now proves the criterion for every functorially finite rigid R:
finite type is equivalent to Ext¹(lim R,Add R)=0, and to splitting
of all countable telescopes. If R is infinite, a nonzero map in
the fixed infinite radical can be lifted along left almost split
maps to a compatible sequence. Its nonzero limit B has no finite
direct summands, and 0→S→S→B→0 is nonsplit, although
Ext¹(S,S)=0 and Ext¹(B,Y)=0 for every finite Y∈R. Claim 37
makes this construction available for both relative families
under a hypothetical failure of AUS-036. This strengthens the
earlier Beilinson-only example; it is not an actual infinite
family satisfying all hypotheses. The B so constructed is not
asserted indecomposable, endofinite, or finite over a commutative
extension field, so it does not contradict Claim 36. A positive
colimit argument must prove the specific missing splitting.

The [product refinement](notes/2026-09-12-070920-products-detect-the-rigid-finiteness-gap-over-countable-fields.md)
now restricts the first variable of this Ext test to Prod R
over countable fields, including F₂, or under right pure global
dimension at most one. The definable category C=lim R has
only pure inherited extensions, projectives Add R and
injectives Prod R. For infinite R, the non-pure-injective
countable sum S from the telescope gives a nonsplit sequence
0→S→∏X_i→W→0; the countable-field compactness theorem makes
W pure-injective, hence a member of Prod R. Consequently
Ext¹(Prod R,Add R)=0 is an equivalent finite-type criterion
in this scope. Pairwise vanishing with finite second variables
already holds and does not prove it. This supplies no new
field-wide resolution of AUS-036.

The November 26 counterexample completes the fixed-target mandate. The proof and the surviving positive classes are indexed in the [current dossier](status/AUS-036.md).
