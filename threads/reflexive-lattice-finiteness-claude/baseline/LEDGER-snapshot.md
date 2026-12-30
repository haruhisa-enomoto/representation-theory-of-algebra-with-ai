# Thread: Reflexive categories

Status: active; positive minimum classes over rings and orders
Active mode: directed investigation (reflexive recognition and completion theory)
Last updated: 2026-09-25T10:00:03+09:00 by /root
Claim catalog: [CLAIMS.md](CLAIMS.md)
Active state: none

## Owner direction

On 23 September 2026 the owner requests frank mathematical discussion and
recording of new findings, first revisiting recognition of finite additive
categories as reflexive categories, then asking for structural, homological,
or combinatorial criteria for ref A=proj A and their literature. In this
conversation the owner uses "ref-rigid" for that equation; older records
use the term for the stronger Morita-rigidity property. Use the explicit
equation in new records to distinguish them. This is a bounded continuation
of the directed investigation, not a new campaign.

The owner then asks whether minima exist in general Hom-finite categorical
reflexive-equivalence classes, and whether existence requires a finite
algebra representative. Claim 81 supplies the distinction: algebra classes
have a finite least representative even among infinite categories, while
some classes without algebra representatives have an infinite least
representative and others have no minimal representative at all.

The owner next asks for algorithmic or homological recognition of whether
a given C has any finite-dimensional algebra in its reflexive-equivalence
class. The target is ref_fp C≃ref A, rather than C≃ref A. Claim 82
gives a direct input-category criterion, with a simple degree-0,1 finite
support test when C is dualizing; no general decision algorithm is claimed.

The owner then considers restricting to two-sided coherent categories,
meaning categories with weak kernels and weak cokernels, and asks whether
this condition is invariant under reflexive equivalence. Claim 83 answers
negatively, while establishing descent and coherent finite and common
enlargements: every representative is coherent exactly when the maximum
is coherent. The discussion remains in the Hom-finite domain; no separate
general-ring investigation is presumed from the mention of future
generalization.

The owner next explicitly asks to extend from finite-dimensional algebras
to rings and idempotent-complete additive categories, identifying which
results survive. The bounded extension audit proves general additive
completion and common-enlargement theorems, sufficient coherent hypotheses
for finite adjoining, and a Noetherian local-ring obstruction to the
unique minimum. This continues the existing investigation; it does not
start a separate thread or campaign.

The owner then asks how the Ext criterion and minimum theory depend on
dimension, beginning with complete DVRs and then dimensions two and higher.
The bounded follow-up distinguishes the class containing a commutative
normal local R itself from arbitrary algebras finite over R. Claims 85–86
classify the former's minimal representatives and leastness, and establish
the shifted simple Ext corner criterion for constant families over regular
power series bases. That step did not settle the general DVR-algebra
minimum question.

The owner clarifies that the intended domain is module-finite algebras
over complete local rings and explicitly asks to investigate the complete
DVR case. Claims 87–89 give an exact corner criterion, establish minimal
existence, prove the canonical minimum theorem for semisimple generic
fiber, and refute general uniqueness with finite free examples having
hereditary generic fiber. The investigation includes algebras with DVR
torsion; it does not silently restrict to orders in semisimple algebras.

The owner next asks about R-orders explicitly free over a complete regular
local base of arbitrary dimension, with generic or localized semisimplicity
conditions. Claims 90–92 keep freeness in the scope: height-one tests
replace the single DVR test, minimal representatives exist, and uniqueness
fails in every dimension at least two even for central free orders with
split central simple generic fiber and hereditary height-one localizations.
Azumaya algebras give a positive Morita-rigidity boundary among free orders.
The older dimension-three nonfree endomorphism example does not answer
this restricted question and is not used as its counterexample.

The owner then asks whether Auslander's isolated-singularity condition
eliminates this counterexample. Claim 91 is strengthened in dimension two:
both orders are singular at the closed point and nonsingular everywhere
else. Isolated means gl.dim Λ_p=dim R_p away from the maximal ideal;
it does not require semisimple residue algebras there.

The owner next asks for positive minimum hypotheses for Noetherian
R-algebras and general rings. The bounded investigation extends claim 88
to one-dimensional henselian Noetherian local bases with
abelian generic reflexive categories, proves
the submodule-closure minimum theorem in claim 93, and separates these
leastness results from semiperfect minimal existence and stronger Morita
rigidity. It does not initiate a general classification campaign.

On 24 September 2026 the owner requests a proposed paper scope, principal
theorems and examples, and technical points to check. The
[paper proposal](notes/2026-09-24-105510-paper-scope-and-theorem-proposal.md)
recommends the canonical finite-dimensional minimum, the one-dimensional
extension, and the isolated surface-order counterexample as the main results.
This is a recommendation for discussion, not an adopted manuscript plan;
no proof status or publication-priority claim is changed.

The owner next asks for the poset structure and classification of
representatives inside a fixed reflexive-equivalence class, explicitly
confirming that scope. The bounded follow-up gives the compatible-poset
formulation, finite-subset classification for algebra representatives,
and claim 94's approximation criterion when the completion is mod B.
It does not initiate a classification campaign for all possible poset shapes.

The owner then asks specifically about meets and the lattice property
when a finite-dimensional algebra has infinite reflexive completion,
and for general Hom-finite Krull–Schmidt categories. The follow-up
separates finite algebra representatives, which form a distributive
lattice, from all categorical representatives, whose binary meets can fail.
It proves this failure explicitly in the Kronecker module-category class.

The owner clarifies that the intended question is global: which input
algebras or categories have a representative poset that is a lattice.
Pairwise intersection tests alone do not answer that question. Claims
94–95 give an exact criterion for module-category completions, a Booleanity
theorem under almost split hypotheses, and a connected infinite categorical
positive example. The unrestricted finite-dimensional algebra and
Hom-finite category classifications remain unproved.

The owner then authorizes investigating whether a finite-dimensional
algebra can have infinite reflexive completion with a lattice of all
categorical representatives. Claim 96 excludes this when every
torsionless module is reflexive, and gives a reduction and a bounded-length
obstruction for dualizing completions. The owner then authorizes attacking
the remaining dualizing implication. Claim 97 gives countable witnesses
and radical obstructions; the unrestricted existence question remains
unresolved. This is a continuation of the directed investigation.

On 25 September 2026 the owner asks to prove or disprove that P(ref A)
is a lattice exactly when ref A has finitely many indecomposables.
Claims 98–99 give Gabriel–Roiter obstructions for every dualizing
representative and decide the first nondualizing class negatively;
the general implication remains open. This continues the same bounded
directed investigation.

On 15 September 2026 the owner authorizes recording the
[uniform-completion research questions](notes/2026-09-15-213625-uniform-completion-research-questions.md)
and attacking their Question 1: whether finite output, idempotence, preservation
by selected enlargement, and canonical least representatives force the fixed
adjoining form. Questions 2 (maximal-exact restriction) and 3 (direct homological
minimum reconstruction) are recorded but not independently activated. This
Question 1 is distinct from the already resolved original reflexive-minimum
question in the 13 September list.

Current clarification (14 September 2026): the owner is not interested in
GP categories themselves as the next target. The question is why reflexive
equivalence admits its simple completion and extremal theory, how mod and
Auslander correspondence fit, and whether natural higher extensions retain
these properties. GP-specific classification is not the current task.
The owner then explicitly authorizes proceeding in this direction. This
continues the directed investigation within the thread; it does not start
a separate campaign or manuscript project.

The owner next authorizes attacking the minimum question for the higher
completion, beginning with TF₃ and the finite corner reduction.
After the abelian special case, the owner explicitly rejects that
restriction as too narrow and authorizes the general TF₃ minimum
question. The current target is a general theorem or a counterexample
to a least algebra representative, without assuming TF₃ abelian.
The owner then broadens the attack explicitly: TF₃ and higher categories
remain interesting, but other natural assignments are allowed if they
retain the simple completion and minimum theory. Do not pursue TF₃
exclusively. This continues the existing directed investigation.

The owner then clarifies that the operation must start from the algebra
alone. Replacing A by a pair (A,U) with an unspecified coefficient module
does not answer the question. Canonical minimum bimodules presenting ref A
do not define a new completion. The owner authorizes continuing with
algebra-only idempotent assignments and their unpointed equivalences.

After identifying the standard terminology, the owner authorizes studying
the higher symmetric assignments R_s=Ψ_{s−1,s−1}, including R_3
(modules whose module and dual are both 4-torsionfree). This remains
directed investigation, with the minimum question as the immediate attack.

The owner then asks for narrower operations between proj C and ref_fp C,
viewing proj as the identity and its algebra equivalence as Morita equivalence.
This extends the comparison to intrinsic intermediate assignments, without
restricting them to the preceding higher Ext-vanishing hierarchy.

The owner next asks for a meta theory classifying naturally homological
idempotent operations between proj and ref, including whether ref is the
largest. This authorizes the bounded structural comparison recorded in
claims 62–63; a complete classification or separate program is not presumed.

After clarifying that two-sided density expresses a reflexivity restriction
and does not encompass ordinary module completion, the owner explicitly
authorizes exploring homological conditions for idempotence between proj
and ref. That stage tested finite Ext-degree patterns and
finite-resolution conditions; it did not seek an upper bound for all
module-category constructions.

The owner subsequently says they are not interested in that construction
and asks to explore other natural constructions. The active investigation
therefore moves away from prescribed Ext-degree sets to structurally different
intrinsic completions. The degree-pattern results are retained as established
evidence, not as the current attack. Claim 69 starts a derived-generation
construction inside the canonical reflexive maximum, with idempotence proved
in finite reflexive type and the unrestricted extension left open.

The owner further clarifies that the target is a uniform operation working
for all algebras or a specified category domain. The variety of closures one
can choose separately in a fixed category is not evidence against this
classification problem. The owner authorizes continuing on that uniform
question. Claims 71–72 now give kernel–cokernel generation on the full
Hom-finite domain, rather than restricting to finite reflexive type.

After the comparison of composition and intersection mechanisms, the owner
authorizes proceeding with that investigation. The bounded next result is
claim 73's classification of the minimum property for elementary generation
rules; it is not a full classification of uniform natural operations.

The owner then authorizes continuing beyond this elementary-generation
family. The next bounded test concerns the finite-resolution operation Θ
and its minimum reconstruction; claims 74–75 record its outcome without
starting a new program or returning to Ext-degree-pattern classification.

On 13 September 2026 the owner explicitly authorized creating a thread on the
theory of reflexive categories and recording the proof of reflexive
enlargement and the common-enlargement characterization.

The owner is interested in general categorical and representation-theoretic
structure, particularly Auslander-correspondence viewpoints and criteria for
equivalence expressed through algebra operations or interactions of modules.
The discussion also raised extension-closure and the distinction between
additive equivalence and equivalence for chosen exact structures. A finite-type
rephrasing through an additive generator's endomorphism algebra did not address
the desired classification question. Hall algebras and classification within
special algebra families are not the intended direction of this inquiry.

This authorization establishes the thread and preserves the proof; it does
not initiate a full-resolution campaign or manuscript project.

The owner subsequently asked whether all algebras reflexively equivalent to
a fixed small algebra could be obtained. The agent selected the dual numbers
as the first example and derived a general finite corner test when ref has
finite additive type.

The owner then requested the path-algebra case and the specific bound
quiver algebra k(1 → 2 → 3)/J², followed by structural criteria and broader
classes for which reflexive equivalence forces Morita equivalence.

The owner's current focus is specifically: when ref A = proj A; when A is
ref-rigid; and when ref A is extension-closed inside mod A. The owner is
not currently interested in general Auslander or Morita–Tachikawa
correspondences in this setting. Existing correspondence results remain
recorded, but are not a current research direction.

The owner pointed out that the E₂ projectivity criterion is a formal
Auslander–Bridger reformulation and does not answer the request for a better
characterization. The agent accepts this correction of its significance:
the statement remains valid, but is not structural progress. Replacing
reflexivity by Ext vanishing through transpose or duality does not by
itself satisfy the current question.

The owner also asks what intrinsic structure ref A carries as an additive
category, including when it is not extension-closed in mod A.

The owner then approved recording [three research questions](notes/2026-09-13-174122-research-questions.md)
and explicitly directed an attack on Question 1: uniqueness of minimal
representatives, beginning with intersection closure of the passing corners
in finite additive type. Questions 2 (realizable inherited exact structures)
and 3 (achieving extension-closure by changing representatives) are recorded
but not independently activated.

The owner next asks which algebras are already minimal and whether this
has a simpler homological characterization.

The owner now asks what retaining degree 0 alone, or degrees 0,1,2,
means, and whether these conditions characterize minima for other
equivalences. This is a bounded generalization of the existing criterion.

The owner clarified that these must be natural equivalences such as
equivalence of categories attached to the algebras. Defining a relation
from the degree-tested corner operations and proving it has minima does
not answer the question. The task is to identify an independently defined
category whose equivalence classes have the proposed minimality criterion.

The owner explicitly authorized proceeding with this search. Its outcome
must distinguish a positive categorical interpretation from obstructions
to particular candidates; a corner-operation reformulation is insufficient.

The owner subsequently asked to explore higher reflexive or torsionless
equivalences by adjusting the homological condition. The current task
therefore starts with natural module categories and allows their criteria
to differ from the earlier degree-truncated simple tests. Those tests are
not imposed as the target of this broader directed investigation.

The owner then returned to the original numerical criterion and asked for
a relation between Morita and reflexive equivalence, followed by the
right-only degree-0,1 version. Distinguish a higher torsionfree refinement
from the operation relation that retains the numerical minimum theorem;
these need not coincide. Removing one side is also distinct from adding
a higher degree on one side.

The owner disputes treating derivability from known lemmas as evidence
against novelty of the assembled theorem, and asks for further interesting
phenomena and a proposed next direction. Preserve the distinction between
the explicitly classical double-centralizer test and prior recognition of
the reflexive-category theorem. No new campaign or separate attack on
Questions 2 or 3 has been authorized by the request for recommendations.

After the comparison with Hanihara and the two-sided presentation
criterion, the owner explicitly authorized proceeding with intrinsic
recognition of reflexive categories. The immediate attack concerns the
missing categorical completeness condition and recognition of the minimum
object. It does not activate a separate full-resolution campaign or the
ambient extension-closure repair question.

The owner finds the recognition theorem based on a distinguished object
G artificial and asks for a condition on C or mod C alone. Retain the
pointed theorem as a valid technical result, but do not present it as
fulfilling this stronger request or merely rename G in a new criterion.

The owner welcomes the category-as-algebra formulation ref C=proj C
and asks what additional finiteness makes C realizable over a
finite-dimensional algebra. The current recognition task allows this
language, with the functor finiteness conventions made explicit.
The owner next asks whether ref A is dualizing and how recognition
changes if C is assumed to be a dualizing k-variety.
The owner then describes a completion theory whose equivalence classes
contain both algebras and categories, with canonical smallest and largest
representatives, and asks what survives for arbitrary Hom-finite,
idempotent-complete categories. This extends the current investigation
beyond finite injective support; no new standalone program is initiated.
The owner questions whether ref_lf is the right construction and asks
for comparison with infinite module duality, triple duals and purity.
Do not treat the locally finite convention as an owner-selected final
definition or its two-cycle as unavoidable for every reflexive completion.
The owner now explicitly prefers the finitely presented construction and
asks for an example where a finitely presented functor has a conjugate
that is not finitely presented. Both finite-presentation conditions are
retained in Ψ; claim 39 now proves their independence even under reflexivity.

The owner requests the functor-category notation of their own papers:
module Hom rather than Nat, representables P_X and P^X, and duality
Hom_C(−,C). Use the exact-structures paper's mod₁ C for finite presentation
as specified below. The owner requests a summary of the theory with ref_fp
as the preferred completion; this is a presentation task, not a manuscript
project or a new research campaign.

The owner then asks how far enlargement and minimum classification extend
to all Hom-finite idempotent-complete additive categories under equivalence
of ref_fp completions. This authorizes the bounded categorical extension
and minimum test recorded below.
The owner next asks which categorical equivalence classes have a
finite-dimensional algebra representative, seeking a finiteness condition
on the canonical maximum. The current bounded task tests finite injective
support and distinguishes the general answer from the dualizing case.
The owner points out that ref_fp E=proj E is automatic for a canonical
maximum and asks for a simpler criterion than inspecting ref_lf E.
The current bounded search seeks ordinary categorical or homological
tests; do not present automatic fp completeness as additional content,
or an equivalent-strength reformulation as a numerical classification.
The owner next asks how the construction of End_E(⊕Σ) relates to
classical recovery of an algebra from its Auslander algebra and to
the first two injective terms. This is a bounded conceptual comparison,
not a new general correspondence program.
The owner clarifies that the requested comparison is a common
reconstruction mechanism explaining both recovery from mod(mod A)
and recovery from ref A, rather than a comparison of the two resulting
algebras for E=mod A.
The owner next asks for axioms on the assignment A↦C(A) itself and
whether Sub, syzygy and GP categories admit analogous recovery.
The bounded comparison distinguishes the common reconstruction with
the regular object specified from intrinsic Morita or minimum recovery.
The owner explicitly rejects another presentation of the Sub or marked
recovery observations as an answer: the target is a homological rule
that reconstructs within the GP or syzygy equivalence class itself.

## Conventions

For the finite-dimensional part, k is any field and algebras and modules
are finite-dimensional over k. Modules are right modules unless a side
change is explicit. Reflexivity means that
Z → Hom_{Aᵒᵖ}(Hom_A(Z,A),A) is an isomorphism. Endomorphism rings multiply by
composition, and equivalences and algebra isomorphisms are k-linear.
The category ref A carries no chosen exact structure by default.
For category modules, follow Enomoto, *Classifications of exact structures
and Cohen–Macaulay-finite algebras*, arXiv:1705.02163v4, Section 2.1
(local TeX lines 519–524). Mod C denotes all right C-modules, mod C the
finitely generated ones, and mod₁ C the finitely presented ones. Put
P_X=C(−,X), P^X=C(X,−), and write Hom_C(F,G) for module morphisms.
Write F*=Hom_C(F,C), meaning F*(X)=Hom_C(F,P_X), with the opposite-side
definition for left modules. In the k-linear setting modules take values
in k-vector spaces. The notation ref_fp C requires F∈mod₁ C,
F*∈mod₁(Cᵒᵖ), and invertible evaluation F→F**. The notation ref_lf C
instead requires F and F* to be pointwise finite-dimensional and the same
evaluation isomorphism. D=Hom_k(−,k) is distinct from (−)*.
Neither finite-presentation category need be abelian. Historical notes
before this notation change use mod C for finitely presented modules,
h_X/h^X for representables, and F∨ for F*; read them with their stated
conventions. For finite-dimensional algebras the finiteness conventions
agree, and mod A retains its usual meaning.

For the ring extension, rings are unital and categories essentially small,
additive and idempotent complete; modules over a category are additive
Ab-valued functors. No Hom-finiteness or Krull–Schmidt hypothesis is implicit.
The notation ref_fp A requires a finitely presented module, a finitely
presented regular-module dual, and invertible evaluation. Over two-sided
coherent rings the dual condition is automatic; over two-sided Noetherian
rings this agrees with the usual finitely generated reflexive category.
The symbol k₀ denotes a commutative coherent scalar ring when used for
the sufficient finite-adjoining hypothesis. Older finite-dimensional
theorems retain their stated scope unless explicitly extended.

## Current theory map

The [Gabriel–Roiter note](notes/2026-09-25-100003-gabriel-roiter-obstructions-and-a-noncoherent-nonlattice.md)
adds claims 98–99. If P(ref A) is a lattice, every representative that is
functorially finite in mod D has all subcategories functorially finite.
Gabriel's main property, for any length function, then excludes infinite
ascending measure or comeasure sequences, infinite chains of proper
monomorphisms, and infinite backward chains of proper epimorphisms. In the
nondualizing class of claim 33, functorially finite subcategories of mod B
embed as representatives for every two-generated algebra B, so the poset is
not a lattice. There, deleting one indecomposable can already destroy
representativity. The literature finiteness criterion of Diyanatnezhad and
Nasr-Isfahani would finish the dualizing case under their Condition 3.8.
Its standard sufficient forms are equivalent to image or submodule closure
for ref A, so they do not extend claim 96 by themselves.

The [global lattice theorem](notes/2026-09-24-210132-global-lattice-property.md)
strengthens claim 94: P(mod B) is a lattice exactly when B is
representation-finite, over any field. The proof expresses every additive
subcategory of a category with almost split morphisms as an intersection
of two functorially finite ones, then applies classical finite-deletion
and representation-finiteness criteria. Claim 95 shows that for a coherent
completion with almost split morphisms and a least representative,
the lattice property forces the entire Boolean interval above that least
representative. Bounded complexes of finite-dimensional vector spaces
give a connected infinite example with representative lattice 2^ℤ.
The [submodule-closure extension](notes/2026-09-24-220942-lattice-finiteness-under-submodule-closure.md)
in claim 96 proves the same finite-type criterion when every torsionless
right A-module is reflexive, including inj.dim(_A A)≤1. For a dualizing
ref A, the lattice property is equivalent to every additive summand-closed
subcategory being functorially finite in mod A; it forces finitely many
indecomposables of every bounded length. The classical partition obstruction
used for the stronger conclusion requires closure under images. Necessity
of finite reflexive type for arbitrary finite-dimensional A remains unproved.
The [subsequent attack](notes/2026-09-24-225616-countable-witnesses-and-radical-obstructions.md)
gives claim 97: every failure in a dualizing algebra class has a countable
increasing chain of finite representatives without a supremum. It also
proves finite type iff vanishing infinite radical for any functorially
finite module subcategory, using finite covers and cocovers in place of
containment of the regular module or its dual. Consequently every infinite
subcategory of a hypothetical lattice example must have nonzero intrinsic
infinite radical. Neither the radical nor the partition route has yet
removed the additional closure hypothesis from the finiteness conclusion.

The [join and meet criteria](notes/2026-09-24-203925-criteria-for-joins-and-meets.md)
make the intersection test explicit using finite presentations on both
sides. In a coherent completion, an intermediate category containing a
representative is admissible exactly when it is functorially finite,
equivalently two-sided coherent. Binary joins always exist, but the
Kronecker pair also produces a directed family with no join. Arbitrary
joins exist exactly when the intersection of all common upper
representatives is admissible.

The [meet clarification](notes/2026-09-24-193249-meets-and-a-kronecker-nonlattice.md)
strengthens claims 40 and 94: finite adjoining forces every existing meet
of Hom-finite compatible representatives to be their literal intersection.
The even and odd preinjective constructions in the Kronecker module
category give two representatives whose intersection fails approximation,
hence has no replacement as a greatest lower bound. Thus even a class
containing a finite-dimensional algebra and having a least categorical
representative need not form a lattice when infinite representatives are
allowed. Claim 81's finite algebra representatives always form a
distributive lattice; infinite completion only removes its greatest element.
The earlier directed-union obstruction alone did not prove failure of a
binary meet; the new construction supplies that additional conclusion.

The [representative-poset note](notes/2026-09-24-132515-posets-and-classification-inside-a-reflexive-class.md)
makes claim 40's greatest element and finite joins explicit. In a class
with finite-dimensional minimum D, finite representatives correspond to
finite subsets of ind(ref D) containing ind(proj D); infinite representatives
additionally require two-sided finite presentation of restricted Hom functors.
Claim 94 classifies representatives of mod B as functorially finite
subcategories containing all projectives and injectives. Its Kronecker
example proves that arbitrary intermediate subcategories and directed unions
can fail, even when the class has a finite least representative. The poset
uses compatible embeddings; abstract representatives are its autoequivalence
orbits. A general classification of possible lower-end configurations is
not established.

For E=ref R with R a Noetherian normal domain, claim 85 now gives an
exact categorical description: all nonzero full additive summand-closed
subcategories with weak kernels and weak cokernels. Over complete local R,
the finite representatives are all nonempty finite subsets of ind(ref R).
Thus finite reflexive type in this domain gives a Boolean lattice with
its bottom removed, complementing the Boolean interval in the
finite-dimensional algebra setting.

The [positive-classes note](notes/2026-09-24-103113-positive-minimum-classes-over-rings.md)
strengthens claim 88: henselian Noetherian local bases of dimension one
need not be regular, reduced or Cohen–Macaulay. Generic semisimplicity
can be weakened to dominant dimension at least two, equivalently an
abelian generic reflexive category. The two-sided closed simple Hom/Ext¹
test is then sufficient and gives a canonical least module-finite
representative, also allowing self-injective generic algebras. Dimension-zero
bases require no generic condition. A regular parameter on the algebra
gives the two-socle formula.

Claim 93 gives an independent positive mechanism over two-sided coherent
rings: if all finitely presented torsionless modules are reflexive,
proj A is already the least categorical representative. The bound
inj.dim(_A A)≤1 suffices, in particular the two-sided self-injective
dimension bound of one. This covers one-dimensional Gorenstein rings
with nonsemisimple generic algebra as well. Two-sided semihereditary
rings have the stronger Morita-rigidity conclusion. Claim 7's local
ref_fp=proj sufficiency also extends to arbitrary local rings. Minimal
existence alone holds for every semiperfect ring, as recorded in claim 90.

The [free-order note](notes/2026-09-24-081502-free-orders-height-one-corners-and-minima.md)
adds claims 90–92, proved/agent. Natural corner equivalence for an
R-reflexive algebra is detected at height-one primes of a normal base.
For semisimple generic fiber the tests are the local two-sided socle
conditions over DVRs. Different primes impose different intersection
requirements on the global primitive labels; a least corner need not
exist. Minimal representatives still exist by finite corner reduction,
and their corners remain free over the complete local base.

For every complete regular local R of dimension at least two, claim 91
gives rank-4 and rank-9 free orders with center R and split central simple
generic fibers. They are reflexively equivalent, minimal, and not Morita
equivalent, with two and three simples respectively. Their disjoint
representatives in a rank-64 common tensor order rule out leastness.
All height-one localizations are hereditary. Thus generic central
simplicity and heredity in codimension one do not restore the DVR minimum.

The [isolated-order note](notes/2026-09-24-083012-isolated-order-singularities-and-nonunique-minima.md)
strengthens claim 91 in dimension two: both orders are isolated
singularities, their intrinsic reflexive modules are exactly their R-free
modules, and Auslander's almost split sequence theorem applies. Thus
isolated singularities still admit non-Morita-equivalent minimal
representatives and no least representative. The same construction in
higher dimension is singular along the nonmaximal prime (x,y), so this
does not settle the isolated question separately in dimensions at least
three. Its height-one residue algebras are not semisimple.

Claim 92 gives the positive boundary: an Azumaya algebra is Morita-rigid
among R-free order representatives in every dimension. For free central
orders, being Azumaya at every height-one prime already implies Azumaya
over R. The restriction to free representatives is essential; arbitrary
module-finite representatives in dimension at least three still exhibit
claim 84's failure. The regular-module and base-ring dualities are kept
distinct in the height-one proof, which uses canonical centralizers.

The [DVR-algebra note](notes/2026-09-23-225720-module-finite-dvr-algebras-and-minima.md)
adds claims 87–89, proved/agent. For every module-finite algebra over a
complete DVR, a natural corner preserves reflexivity exactly when the
omitted closed simples have zero Hom and Ext¹ into the regular module
on both sides and its generic corner passes the finite-dimensional test.
Passing corners therefore satisfy finitely many intersection requirements;
minimal representatives exist, but intersection closure can fail.

With semisimple generic fiber, the closed simple test alone suffices and
the canonical least representative and unique minimal Morita class survive
among module-finite algebra representatives. If the algebra is R-free,
the required labels are precisely those in the right and left socles of
Λ/πΛ. In contrast, claim 89 gives two rank-17 finite free algebras over
every complete DVR that are reflexively equivalent, minimal, and not
Morita equivalent. Their generic fibers are the same hereditary path
algebra. Thus general DVR-algebra uniqueness fails without any DVR-torsion.
The rank-25 common algebra has exactly two minimal passing corners whose
intersection fails the generic condition. This settles the earlier general
DVR minimum question negatively while identifying the semisimple boundary.

The [dimension note](notes/2026-09-23-223726-dimension-and-minima-over-complete-local-domains.md)
adds claims 85–86, proved/agent. For a complete Noetherian normal local R,
the minimal compatible representatives inside ref R are exactly add M
for indecomposable reflexive M. A least representative exists exactly
when R is regular of dimension at most two. Unique minimal Morita type
is weaker: it holds exactly when all indecomposable reflexives have rank
one. Cyclic surface quotients have several minimal representatives but
one minimal Morita class; the Q₈ surface quotient has two minimal Morita
classes. Every representative in these classes is coherent. Claim 84's
explicit obstruction now extends to every regular local ring of dimension
at least three, including mixed characteristic.

For Λ=k[[t₁,...,t_d]]⊗_k B with B finite-dimensional, the simple Ext
groups shift by d. Its natural passing corners are detected in degrees
d,d+1 and form the same interval as those of B. The unshifted degree-0,1
recipe already fails for the line quiver 1→2→3 over a DVR. The shifted
corner criterion does not yield a least representative of the whole
unpointed class: commutative regular rings in dimension at least three
already obstruct that conclusion.

The [ring-extension audit](notes/2026-09-23-215946-ring-extension-and-failure-of-least-representatives.md)
extends claims 38 and 40's completion, higher absorption, restriction and
common-enlargement arguments to all essentially small additive
idempotent-complete categories. Coherent intermediate categories always
preserve the completion; coherence descends and coherent common enlargements
exist in this generality. Finite adjoining is established when Hom modules
are finitely presented over a commutative coherent base. Claims 1 and 2
therefore extend to algebras finitely presented over such a base, including
algebras finite over a central commutative Noetherian ring. Automatic finite
adjoining for completely arbitrary rings is not settled by this audit.

Claim 84 gives a genuine failure of the minimum theory: in its original
example R=k[[x,y,z]], M=Ω²_R(k), the local ring End_R(M) is reflexively equivalent
to R but not Morita equivalent. In ref R the coherent representatives
add R and add M are distinct minimal representatives with zero intersection,
so there is no least representative despite ring realizability. In fact
every representative in this class is coherent, since its maximum has
kernels and cokernels. The normal-domain literature uses base-ring duality;
the symmetric-algebra
property has been checked to identify it with our regular-module duality.
The simple Hom/Ext¹ recipe also fails for R, whose sole simple has both
groups zero. These failures occur already for two-sided Noetherian rings.

The [coherent-representative note](notes/2026-09-23-214405-coherent-representatives-and-reflexive-completion.md)
adds claim 83, proved/agent. Weak kernels and weak cokernels descend
separately from U to C whenever C⊂U⊂ref_fp C. Thus every representative
is coherent exactly when the canonical maximum is coherent. Each weak
property is also preserved in the Hom-finite domain by finite reflexive
adjoining and by the common enlargement of two representatives having it.
Neither property is invariant
under reflexive equivalence: claim 33's six-dimensional commutative R has
coherent proj R but noncoherent ref R. In a Hom-finite class containing a coherent
representative, a maximal coherent representative exists exactly when
the canonical maximum itself is coherent. Otherwise every coherent
representative admits a proper coherent enlargement. The nilpotent-module
class retains its failure of minima after coherent restriction, since all
its representatives are coherent. Thus coherent inputs support the
recognition theorem below but their completions need not be coherent.

The [input-category recognition theorem](notes/2026-09-23-212936-algebra-representatives-from-the-input-category.md)
adds claim 82, proved/agent. C has an algebra in its ref_fp-equivalence
class exactly when C itself has finite injective support and
ref_lf C=ref_fp C. Weak kernels and weak cokernels make the latter
condition automatic under finite support. For dualizing C the criterion
is simply finiteness of its two-sided simple-functor Hom/Ext¹ support;
the endomorphism algebra of the support sum is the canonical minimum.
This removes the completeness hypothesis needed when asking C itself
to be a reflexive category, and avoids constructing its maximum first.
For C of finite additive type, existence is automatic. For arbitrary
infinite C these are homological tests, not a terminating algorithm.

The [categorical minimum note](notes/2026-09-23-211850-least-categorical-representatives-and-algebra-minima.md)
adds claim 81, proved/agent. The simple-functor Hom/Ext¹ support on both
sides of a canonical completion is compulsory in every representative.
For an algebra-realizable completion it is exactly proj D for the basic
reflexive minimum D, proving that this finite minimum is least among all
categorical representatives. Algebra representability is equivalent to
having a finite additive least representative, not to existence of a least
representative without a finiteness restriction. Infinite semisimple
categories give least representatives without an algebra in the class;
claim 41's nilpotent-module class has no minimal representative. Leastness
is understood through embeddings compatible with completion, as in the
enlargement theory, not arbitrary abstract subcategory identifications.

The [structural recognition note](notes/2026-09-23-202800-structural-criteria-for-projective-reflexives.md)
adds claims 79–80. For A=kQ/J² over any field, the only nonprojective
indecomposable reflexives are simples S_v at arrows u→v with
d⁻(u)>0, d⁺(u)=1, d⁻(v)=1, d⁺(v)>0, counting multiplicity. Thus
absence of those arrows exactly characterizes ref A=proj A. Doubled-arrow
lines give such algebras of every finite global dimension, proved/agent;
the property has no global- or finitistic-dimension bound. Ringel–Zhang's
short-local obstruction and Ringel's exact Hilbert-type-(3,2) classification
are recorded at proved/literature. Claim 32 supplies the finite-category
recognition reduction; these are structural answers in specified families,
not a general classification or a claim of literature novelty.

[Conditional simple adjoining](notes/2026-09-15-213826-conditional-simple-adjoining-refutes-fixed-selection.md)
answers Question 1 of the 15 September list negatively, at proved/agent
(claim 78). Normalize A=End_D(M) over its canonical reflexive minimum D;
adjoin the nonprojective reflexive simple quotients of nonsimple
nonprojective summands of M. This is one uniform rule on all finite-dimensional
algebras, with finite output, Yoneda idempotence, selected-enlargement
preservation, and canonical least and greatest representatives for unpointed
equivalence. The selected simples can be simultaneously deleted to recover
the least representative. The optional set depends on the compulsory
nonsimple summands, rather than only on D. Since the rule fixes every
minimum D but acts nontrivially at End_D(D⊕D/(t²)) for D=k[t]/(t³), it
cannot have fixed adjoining form. This refutes that necessity claim, not
the possibility of classifying uniform operations. Questions 2 and 3 of
the new list remain recorded and unresolved.

The [uniform adjoining construction](notes/2026-09-14-185115-uniform-adjoining-completions-with-minima.md)
gives claims 76–77, proved/agent. The canonical reflexive minimum D permits
a uniform finite selection of reflexive modules to be transported across
its entire class. Adjoining that selection gives an idempotent operation on
all finite-dimensional algebras, with both minimum and maximum algebra
representatives, regardless of finite reflexive type. The minimum deletes
the selected nonprojective summands; the marked representatives form a
Boolean interval. Selecting reflexive simples gives an explicit further
corner test after the original degree-0,1 reduction. Selecting reflexive
summands of the first m syzygies of simples gives infinitely many distinct
uniform operations J_m and a strictly increasing chain of equivalence
relations between Morita and ref. Both category inclusions are strict on
the connected algebra k[x,y]/(x²,y²). This supplies positive theories with
minima, using the canonical minimum as input to the construction. It does
not yet give a classification or an extension to all Hom-finite categories.

The [perfect-reflexive minimum investigation](notes/2026-09-14-184225-perfect-reflexive-minima-and-enlargement-failure.md)
gives claims 74–75, proved/agent. The representatives of mod R under Θ,
or either one-sided perfection variant, are precisely endomorphism algebras
of generator-cogenerators with finite global dimension. This holds for any
finite-dimensional R. For R=k(0→1→0)/J³, the class has exactly two
minimal Morita representatives of dimensions 9 and 11, each with three
simples and global dimension four. Thus the general Θ minimum question
is answered negatively, including the one-sided variants. Adjoining a
selected perfect reflexive object can also shrink the completion from six
indecomposables to four, through a new periodic relative resolution.
Idempotence and (R) survive; preservation by arbitrary selected finite
enlargement is a stronger property. The all-field proof has a QPA check
over GF(5) for the three specified generators.

The [elementary-generation minimum theorem](notes/2026-09-14-180452-minima-obstruction-for-elementary-generation.md)
gives claim 73, proved/agent. Each nonempty subset of extension, kernel and
cokernel generation through categorical kernel–cokernel pairs has a class
with exactly three basic representatives and two incomparable minima.
The same k[t]/(t³) example works for all seven prescriptions, with explicit
short exact sequences proving that each individual rule permits alternative
starting objects. Adding unrestricted existing kernels or cokernels instead
gives all of ref_fp in one step. Thus proj and ref_fp are exactly the
operations with a general algebra minimum theorem within this five-rule
language. This does not classify arbitrary uniform intermediate operations.

The [kernel–cokernel completion](notes/2026-09-14-171638-uniform-kernel-cokernel-completion.md)
gives claims 71–72, proved/agent. Close the original representables inside
ref_fp C under summands and two-out-of-three for all categorical
kernel–cokernel pairs. This defines a uniform idempotent κ on the entire
Hom-finite domain: two-sided density makes these pairs agree between
intermediate categories, so restriction preserves generation. No exact
structure or essential surjectivity of reflexive restriction is required.
Finite enlargements by objects in κ(A) preserve κ-equivalence, and every
algebra equivalence admits a common permitted finite enlargement. Both
inclusions proj⊆κ⊆ref can be strict on a connected algebra. Claims 70 and 73
give three-representative classes and two incomparable minima for Δ and all
nonempty pair-rule selections. Any fixed subset of the three pair-completion implications gives
a uniform idempotent rule; their distinctness is not classified. This does
not resolve unrestricted idempotence of the original derived construction Δ.

The [dimension-bound classification and Ext-degree obstruction](notes/2026-09-14-154338-projective-dimension-bounds-and-ext-degree-gaps.md)
give claims 64–65, proved/agent. Rectangular projective-dimension bounds
define universal idempotent operations exactly when one bound is zero
(proj) or both allow arbitrary finite lengths (Θ). Every positive finite
cutoff fails, including (1,1); its symbolic seven-to-nine counterexample
has a checked QPA certificate over GF(5). For finite right/dual Ext-degree
sets, coherence requires that each complement in N_{≥0} be closed under
addition. This is sufficient on all radical-square-zero line
generator-cogenerator test examples, but global sufficiency is open.
The symmetric degree pattern {1,3} passes this necessary test and remains
an unresolved candidate. Coherence and bare idempotence remain distinct.

The [coherent-rule framework](notes/2026-09-14-150315-coherent-intermediate-completion-rules.md)
gives claims 62–63, proved/agent. Conditions preserved by restriction along
intermediate allowed enlargements give idempotent operations; equivalently,
allowed enlargements compose. This class is closed under intersections,
with proj and ref_fp as endpoints, and includes Ψ and the perfection rules.
Claim 49's largest enlargement property of ref_fp has an intrinsic formulation by
two-sided dense and codense embeddings with finitely presented Hom modules,
adapting Isbell adequacy. Isolated Ext-degree conditions d≥2 on both sides
fail idempotence in uniform symbolic examples. This is a structural framework
and obstruction, not a classification of all idempotent homological formulas;
the restriction axiom is not claimed necessary for bare idempotence.

The [finite-resolution intermediate construction](notes/2026-09-14-140521-perfect-reflexive-intermediate-completions.md)
gives claim 61, proved/agent. Requiring a reflexive module and its dual to
admit finite resolutions by finitely generated projectives defines an
idempotent operation Θ on the full Hom-finite domain. Its algebra equivalence
lies strictly between Morita and reflexive equivalence. It equals ref for
finite-global-dimension algebras and proj for self-injective algebras.
Intersecting Θ with any Ψ_{p,q} remains idempotent, and the intersection
over all symmetric levels is proj. Canonical maxima and the finite-type
corner reduction hold. Claim 75 now refutes general existence of a least
representative for Θ and its one-sided variants; intersections Θ_{p,q}
with positive Ext conditions remain a separate minimum question.

The [symmetric nonexistence theorem](notes/2026-09-14-133944-no-least-symmetric-higher-representatives.md)
gives claim 60, proved/agent: for every s≥2, some R_s-equivalence
classes have no least algebra representative. A complete unpointed
classification gives exactly three Morita classes with 3s+3, 3s+3,
and 3s+4 simples. The two smallest are not Morita equivalent. A larger
family identifies representatives with vertex covers of a finite path,
giving arbitrarily many Morita classes attaining the smallest number
of simples. The completed categories are nonabelian and have only the
split exact structure, so an exact structure does not remove the ambiguity.
The proof is symbolic over every field; a recorded QPA certificate checks
16 specified algebras over GF(5). Idempotence and maxima remain valid.
The one-sided TF₃ minimum problem is still open; R_3 is not TF₃.

The [terminology check](notes/2026-09-14-113318-literature-names-for-higher-completions.md)
identifies Ψ_{p,q}(A) with Araya–Takahashi's G_{p,q+2}(A), the
(p,q+2)-torsionfree modules, in their full two-sided noetherian scope.
Thus Φ=Ψ_{1,1}=G_{1,3}=TF₃∩{X:Ext¹_A(X,A)=0}; equivalently
both X and X* are 3-torsionfree. Its symmetric formula is also Ile's
2-stably reflexive condition, in his commutative setting. These are
established module classes; attribution of the completion and extremal
theorems remains a separate question.

The [symmetric completion and gap theorem](notes/2026-09-14-111421-symmetric-completions-and-unbounded-gaps.md)
gives claims 58–59. Ψ_{p,q} is extension-closed for p≥1; when both
parameters are positive its algebra duality is exact on both inherited
exact structures. For every p,q≥1 there are nonabelian Ψ_{p,q} classes
with exactly two Morita classes, a minimum and maximum whose numbers of
simples differ by an arbitrarily large amount. For Ψ_{1,1} and
A=k(1→⋯→7)/J², these have seven and nine simples; neither eight-simple
candidate, nor any abstractly equivalent eight-simple algebra, passes.
Thus symmetry and extension-closure do not restore arbitrary enlargement,
even where both extrema exist. Claim 60 now refutes existence of a least
representative in other classes at every higher symmetric level.
The inherited exact structures are not part of the equivalence relation.

The [bimodule reflexivity extension](notes/2026-09-14-095217-bimodule-reflexivity-and-independent-minima.md)
gives claims 55–57. The classical assignment ref_U(A), for a finite
faithfully balanced bimodule _B U_A, has independent degree-0,1 corner
tests and a one-step canonical minimum. The separate intrinsic right
and left injective supports give two objects P₀,I₀; all representatives
arise by independent finite enlargements. Ordinary reflexive algebras
impose P=I, recovering the union-support minimum. The coefficient DA
gives mod A and recovers its projective and injective generators separately.
An explicit nonabelian example has different minimum algebras on the two
sides. Every such completed category is still an ordinary ref Γ, so
this enlarges the permitted representatives, not the collection of maximum
categories or an algebra-only hierarchy. The unrestricted TF₃ minimum
problem remains open. Remembering the full ambient Ext¹ bifunctor of
ref A instead recovers proj A and forces Morita equivalence.

The [general higher enlargement and corner theorem](notes/2026-09-14-092626-general-higher-enlargements-and-third-torsionfree-corners.md)
gives claims 53–54. Any two algebras with equivalent Ψ_{p,q} categories
have a common finite enlargement preserving that category, including
when it has infinite additive type. For TF₃, natural passing corners
are exactly the sets containing the reflexive minimum support, closed
under the directed simple-Ext² graph, and meeting every nonempty
Ext¹_{Γᵒᵖ}(U,Γ) support for U∈ref(Γᵒᵖ). The graph condition
alone ensures retention of existing objects; intersections can fail
only at the support-detection condition. Claim 54 also gives the exact
forced-vertex set. No algebra violating intersection closure, and no
general minimum theorem, has been established. Failure of a least
naturally embedded corner would still require further work to refute
a least unpointed Morita class. A smallest number of simples is attained
in every algebra equivalence class, independently of finite additive type.

The [abelian TF₃ minimum theorem](notes/2026-09-14-090041-abelian-third-torsionfree-minima.md)
resolves every abelian algebra-realizable class, without a finite-type
assumption on its maximum. Claim 51 identifies transported TF₃ objects
by Hom_R(X,τM)/[M](X,τM) for generator-cogenerators M. Claim 52 gives
all representatives of mod R and their unique minimum: close the
projectives and injectives under τ, then take the endomorphism algebra
of a basic generator. Realizability is exactly finiteness of this closure.
This identifies the known smallest 1-precluster tilting category with
the minimum of the unpointed TF₃ class. Abelian TF₃(B) is equivalent
to domdim B≥2 and both injective dimensions at most two. The general
nonabelian minimum remains open; the common summands of two generators
with the same transported TF₃ category retain its objects, but may
admit additional ones.

The [higher completion theorem](notes/2026-09-14-081316-higher-reflexive-completions-and-finite-maxima.md)
strengthens claim 38: impose any finite initial ranges of Ext vanishing
from F and F* to the respective representables inside ref_fp C. Each
resulting Ψ_{p,q} is Hom-finite and idempotent on the full category domain.
For p'≥p,q'≥q, Ψ_{p',q'}(Ψ_{p,q}(C))≃Ψ_{p,q}(C). The usual
n-torsionfree category is Ψ_{0,n−2}(proj A). Claim 50 gives a finite
algebra maximum whenever the completed category has finite additive type,
and all algebra representatives are corners of it. Claim 60 refutes a
general minimum theorem for the symmetric higher family; the one-sided
minimum questions beyond claim 52 remain open. Failure of arbitrary
finite enlargement does not obstruct this idempotence theorem.

The [two-sided density comparison](notes/2026-09-14-075242-two-sided-density-and-the-auslander-comparison.md)
gives claim 49: Ψ(C) is the largest extension of C for which both
restricted Yoneda functors are fully faithful and their values finitely
presented. This is the finite-presentation k-linear form of the Isbell
completion mechanism, with an independent proof and checked literature
scope. It does not make the finite algebra minimum formal. Module categories
already occur as ref End_A(A⊕DA); higher Auslander correspondence changes
the distinguished cluster-tilting subcategory within the same mod A maximum.

The [non-IG extension](notes/2026-09-14-074325-non-ig-gp-transport-and-syzygy-obstruction.md)
proves claim 48: a GP generator M preserves the full GP category under
Hom(M,−) exactly when GP A has a smaller Frobenius structure with
projective-injectives add M. Kong–Zhang supplies the full-category
transport and makes the GP-Auslander algebra CM-free without IG.
In finite GP type this gives a canonical maximum and all cycle
operations below the inherited Frobenius structure. It does not yet
justify selecting additional cycles to obtain a minimum: density of
that realization remains to be shown. Claim 20 is also strengthened:
the degree-0,1,2 cutoff fails for ordinary Ω³, using the recorded
seven-dimensional algebra of global dimension three and its
self-injective corner.

[Claim 47](notes/2026-09-14-073043-gp-minimum-from-two-regular-cycles.md)
gives a positive GP-preserving reconstruction in finite additive type
with finite-global-dimension endomorphism algebra Γ. Enomoto's checked
classification identifies GP realizations with unions of cycles of
S↦D Ext²_Γ(S,Γ) on 2-regular simples. Selecting all cycles gives
the canonical minimum corner. Every finite-dimensional GP realization
in this class is automatically Iwanaga-Gorenstein. For n≥2 this also
gives minimum Ωⁿ recovery within the GP-finite Iwanaga-Gorenstein
algebras of self-injective dimension at most n. The unrestricted GP
and syzygy minimum problems remain unresolved here; this construction
uses degree-two defect structure and cycles in addition to grade ≥2.

The [injective-support assignment theorem](notes/2026-09-14-072402-injective-support-for-sub-and-intermediate-categories.md)
answers the first-two-terms question for Sub (claim 46): right support
is exactly ind(proj A), already under the weaker hypothesis that E
contains projectives and their radicals. In finite additive type,
Γ=End_A(M) recovers A as End_Γ(J), where J is a basic generator of
add(I⁰_Γ⊕I¹_Γ). For every proj A⊆E⊆ref A the union of right and
left degree-0,1 supports equals the reflexive minimum labels. Thus
applying that union recipe to GP or higher torsionfree categories
recovers the reflexive minimum, which need not preserve the assignment.

The [assignment comparison](notes/2026-09-14-001351-assignments-submodules-syzygies-and-gp.md)
shows that every full module-subcategory assignment containing
projectives admits claim 43's copresentation recovery with A specified.
Claim 23 is strengthened: submodule closure makes ordinary projectives
intrinsically recognizable, giving Morita recovery for both mod and Sub.
Claim 45 gives non-Morita-equivalent algebras with equivalent additive
GP and nth-syzygy categories for all n≥2. Additive GP equivalence
implies reflexive equivalence, but the reflexive minimum need not
preserve GP. Outside claim 47's finite-Gorenstein scope, a canonical
minimum theorem has not been established; with the inherited exact structure, GP recovers
the Morita class through its projective-injectives.

The [localization formulation](notes/2026-09-14-000357-localization-preserving-representables.md)
identifies copres(I) as the finite part of the section of a Gabriel
quotient. Claim 44 constructs, for every essentially small additive
E, the largest localizing subcategory of Mod E whose quotient preserves
the representables fully faithfully. It is determined by the first
two minimal injective terms of all P_X. Finite right support makes
this quotient a module category. For E=mod A it is Auslander's
formula. Reflexive minimum recovery coordinates this construction on
both sides, using the union of their support labels; the right maximal
quotient alone need not give the reflexive minimum.

The [injective-copresentation reconstruction](notes/2026-09-13-235008-injective-copresentation-reconstruction.md)
provides that common mechanism (claim 43): in a k-linear abelian
category, two-term copresentations by an injective I with finite
endomorphism algebra form a category equivalent to mod End(I).
For E=mod A, choose the projective-injective generator I=P_{DA}
in Mod E; these copresented objects are exactly proj E. For E=ref A,
the injective selected by canonical finite support reconstructs the
whole module category of the minimum algebra, with representables
corresponding to its reflexive modules. This is a relative double-dual
reconstruction; I need not be projective or finitely presented in
the reflexive case.

The [Auslander-recovery comparison](notes/2026-09-13-232550-auslander-recovery-and-reflexive-minima.md)
identifies the shared mechanism as recovery from a two-term injective
copresentation, equivalently degree-0,1 localization and double centralizers.
Claim 34 now records the exact specialization for E=mod R: right-side
support is ind(proj R), left-side support is ind(inj R), already in
degree zero. The reflexive minimum is the basic algebra of End_R(R⊕DR).
Classical recovery from an Auslander algebra instead gives R using its
projective-injective summand. These outputs need not coincide; they are
Morita equivalent exactly when R is self-injective. In reading injective
resolution terms, distinguish their projective-summand labels from their
simple-socle labels, related here by the Nakayama functor. The one-sided
degree tests and the two-sided union must not be conflated.

[Claim 34](CLAIMS.md) now also gives an exact selected-kernel criterion
that avoids ref_lf in the statement. Under finite injective support, form
the canonical finite subcategory add Σ. Every four-term complex there
whose Hom sequences are exact at both middle terms on both sides when
tested on Σ must have a categorical kernel of its last map in E.
This condition is necessary and sufficient for algebra realization;
categorical cokernels of the first maps give an equivalent alternative.
For each diagram the Hom tests are finite linear algebra, but matrix sizes
are unbounded and kernel existence remains a universal property in E.
This is a canonical specialization of the earlier four-term theorem,
not a new numerical classification or a finite decision algorithm.
The [finite-support diagram note](notes/2026-09-13-230717-recognition-by-kernels-of-finite-support-diagrams.md)
proves it, exhibits the failed kernel in the Kronecker obstruction,
and distinguishes stronger sufficient all-kernel/weak-kernel conditions.

[Claim 42](CLAIMS.md), proved/agent, refutes the previously open
replacement of ref_lf completeness by ref_fp completeness under finite
injective support alone. For the Kronecker algebra R, let U⊆mod R be
generated by all preprojectives and the injectives. Its canonical
maximum V=ref_fp U embeds properly into mod R, has finite injective
support, but has no finite-dimensional algebra representative. The
restricted Hom module of Z=(k⇉k;1,0) is not finitely generated on U,
which supplies the missing object. The algebra-intermediate extension
theorem excludes any other finite algebra realization. Nevertheless
ref_lf V≃mod R, so the two completion equivalences differ even here.

The [algebra-representative and finite-support obstruction note](notes/2026-09-13-225050-algebra-representatives-and-finite-injective-support-obstruction.md)
also strengthens claim 39: over C=Uᵒᵖ the module Hom_R(Z,−)|U is
finitely presented, reflexive, and of projective dimension one, but its
dual is not even finitely generated. Thus the second fp condition in Ψ
is independently necessary under reflexivity; that question is no longer open.

For E=ref_fp C, finite injective support together with ref_lf E=proj E
is the equivalent functor formulation of the selected-kernel criterion.
If E is dualizing, the sole additional condition is finiteness of its
two-sided simple Hom/Ext¹ support; that support recovers the minimum
algebra. A general numerical or uniform homological criterion avoiding
both locally finite modules and the selected-kernel tests remains open.

[Claims 40–41](CLAIMS.md), proved/agent, extend the enlargement theorem
and refute a general categorical minimum theorem. For C⊆U⊆E=ref_fp C,
restriction identifies ref_fp U with the objects Y∈E for which both
restricted Hom modules E(−,Y)|U and E(Y,−)|U are finitely presented.
Adjoining finitely many objects of E preserves the completion. Any two
equivalent categories have the common enlargement add(C∪D) inside their
common completion. This does not assert that every intermediate U passes
the finite-presentation criterion or that finite object adjunctions alone
connect every pair of infinite categories.

For E the finite-dimensional nilpotent k[t]-modules, all representatives
are exactly C_S=add{k[t]/(t^s):s∈S} for unbounded sets S of positive
integers. Every one has a proper natural reduction with the same completion.
Thus the class has no minimal representative, and the decreasing tails
C_{≥n} have zero intersection despite sharing completion E. The
[categorical enlargement and minimum obstruction note](notes/2026-09-13-222231-categorical-enlargements-and-failure-of-minima.md)
contains direct proofs. The finite-algebra minimum theorem remains valid;
its extension to all Hom-finite categories is now refuted, not open.

The [theory summary and checked notation sources](notes/2026-09-13-220424-reflexive-equivalence-summary.md)
give a standalone account of the minimum algebra, the preferred ref_fp
completion, realization criteria, and unresolved questions. This summary
does not upgrade the evidence status of the underlying claims.

[Claim 39](CLAIMS.md), proved/agent, also characterizes when duality
sends every finitely presented right module to a finitely presented left
module: exactly when C has weak cokernels. The earlier
[infinite-quiver example and criterion proof](notes/2026-09-13-215616-finitely-presented-functor-with-nonfinite-conjugate.md)
remain evidence for this criterion; the stronger reflexive example above
now establishes independence of the second fp condition.

[Claim 38](CLAIMS.md), proved/agent, returns to the two-sided finitely
presented convention Ψ(C)=ref_fp C. It preserves Hom-finiteness and is
idempotent under Yoneda on every essentially small Hom-finite additive
idempotent-complete category, without (FI) or weak kernels/cokernels.
It agrees with ref A on proj A and supplies a canonical largest member
for its own completion equivalence classes. The
[finite-presentation and duality note](notes/2026-09-13-213135-finitely-presented-completion-and-duality-analogies.md)
proves this by restricting finite presentations on both sides. The
inclusion ref_fp C⊆ref_lf C can be strict. This makes Ψ a suitable
one-step Hom-finite completion candidate, independently of the minimum
obstruction in claim 41 or finite-algebra realization. The same note distinguishes
the split map M*→M***, pure-injective character duals, continuous
Lefschetz duality, and the finite-Hom polarity behind claim 37.

[Claim 37](CLAIMS.md), proved/agent, treats all essentially small
Hom-finite inputs. With Φ=ref_lf and E=Φ(C), Φ²(C) is the full
subcategory B⊆E of objects having finite-dimensional Homs in both
directions against every object of E. It contains C, satisfies Φ(B)≃E,
and is the canonical largest Hom-finite representative under compatible
Yoneda embeddings into E. Thus Φ³≃Φ and T=Φ² is idempotent on
Hom-finite inputs up to equivalence. One application need not preserve
Hom-finiteness: finite-support families of finite vector spaces complete
to arbitrary families, whose endomorphism spaces can be infinite; a
second application returns the finite-support category. The
[general iteration note](notes/2026-09-13-211653-locally-finite-reflexivity-without-finite-support.md)
proves this directly without importing Set-valued Isbell idempotence.
If Φ(C) is Hom-finite, ordinary idempotence does hold; (FI) ensures
this. General possibly infinite minima for the locally finite relation
and functoriality on arbitrary k-linear functors remain unproved.
Claim 41's failure of minima concerns ref_fp; it is not silently
transferred to the locally finite relation.

[Claims 35–36](CLAIMS.md), proved/agent, describe the dualizing subclass.
A full additive summand-closed subcategory of mod A containing proj A
is dualizing precisely when it is functorially finite; this applies to
ref A. The six-dimensional counterexample is therefore not dualizing.
For dualizing C, recognition simplifies to ref_fp C=proj C together
with finiteness of the simple-functor Ext support in degrees zero and
one on both sides. That support again reconstructs the minimum.
The [dualizing note](notes/2026-09-13-205415-dualizing-varieties-and-finite-presentation-recognition.md)
checks the classical inputs, proves the approximation converse, and
closes the finite-presentation gap under (FI) and both weak properties.
Dualizing alone does not make the support finite: the category of finite
support families of finite-dimensional vector spaces is a counterexample
even with ref_fp C=proj C.

[Claim 34](CLAIMS.md), proved/agent, gives an unpointed recognition
theorem in the locally finite functor convention. C is ref A for a
finite-dimensional algebra precisely when ref_lf C=proj C and the
first two minimal injective terms of all representables, on both sides,
are finite sums of standard dual representables with a common finite
set of indecomposable labels. Those canonical labels recover the
minimum object and its endomorphism algebra. The
[finite-support recognition note](notes/2026-09-13-203841-finite-injective-support-and-realization.md)
proves the restriction and conjugacy formulas, and identifies the labels
by simple-functor Ext in degrees zero and one. The injective resolutions
are in the large abelian functor categories; abelianity of mod₁ C is
unnecessary. Claim 42 refutes replacing locally finite completeness by
finite-presentation completeness without additional hypotheses; claim 36
establishes the replacement when both weak properties hold.

[Claim 33](CLAIMS.md), proved/agent using Takahashi's checked Theorem 37,
answers the weak-kernel and weak-cokernel question negatively. For
R=k[x,y,z]/(x²,y²,yz,z²), ref R equals Gproj R and is extension-closed
and Frobenius, but has neither all weak kernels nor all weak cokernels.
Neither finitely presented functor category is abelian. The
[counterexample note](notes/2026-09-13-202907-reflexive-category-without-weak-kernels.md)
proves the identifications symbolically and records the literature input.
Thus abelianity of mod₁ C cannot be a necessary axiom for recognizing
all finite-dimensional-algebra reflexive categories. Finite additive type,
functorial finiteness, or the two-sided (2,2) condition still gives both
weak properties. Failure of actual kernels in the earlier three-dimensional
radical-square-zero example did not refute the weak properties.

[Claim 32](CLAIMS.md), proved/agent, supplies an unpointed condition:
every finitely presented functor whose conjugate is finitely presented
and whose double-conjugacy evaluation is invertible is representable.
Equivalently, all four-term complexes Hom-exact in both directions on
every object split at the middle map. Every reflexive category has
this property, and in finite additive type it characterizes those
categories that occur as ref A for finite-dimensional A. The
[unpointed recognition note](notes/2026-09-13-201444-unpointed-functor-recognition.md)
also shows it is insufficient in general: finite-dimensional nilpotent
k[t]-modules satisfy it but have no such realization. Claim 34 supplies
a general recognition theorem with a stronger completeness convention
and a canonical injective-support finiteness condition.

[Claims 29–31](CLAIMS.md), proved/agent, give an intrinsic finite-diagram
recognition theorem and a diagram characterization of the minimum object.
Two-sided finite presentations relative to G first identify C with a
full category proj A⊆C⊆ref A, A=End_C(G). Requiring middle image
factorizations for four-term complexes in add G that are Hom-exact in
both directions at the two middle positions forces C=ref A. The
[four-term recognition note](notes/2026-09-13-200238-four-term-recognition-and-the-intrinsic-minimum.md)
proves this criterion and tests it against both the missing simple over
the dual numbers and a reflexive category without all kernels. In a
known reflexive category, the two presentation conditions alone recognize
all regular-module realizations; their unique least basic object has
endomorphism algebra A_min. This description no longer quantifies over
algebra realizations, but it still quantifies over presentations of all
objects. Claim 34 now describes the minimum through the first two
injective terms of representables. A structural package for the partial
images has not been established.

The [literature check](notes/2026-09-13-192934-literature-for-the-degree-zero-one-criterion.md)
identifies the simple degree-0,1 double-centralizer test in
Cunningham–Rutter–Turnidge (1972), Theorem 2.6, and derives the unrestricted
reflexive enlargement from Ma–Sauter (2019), Lemmas 2.9 and 3.3 with their
faithfully balanced preliminaries. Combining them gives our reflexive
corner criterion in full finite-dimensional scope. This criterion should
be distinguished from its explicitly classical double-centralizer
ingredients: derivability does not establish prior recognition of the
assembled reflexive-category theorem. An exact reference for that
formulation or for the canonical-minimum and independence-of-realization
theorem remains unidentified; neither novelty nor lack of novelty has
been established for the assembled results. Claims 1 and 16
retain proved/agent for their assembled statements, with the checked
literature derivations added to their evidence.

[Claim 28](CLAIMS.md), proved/agent, reconstructs categorical symmetries
from the minimum D: Aut_k(ref D)≅Pic_k(D)≅Out_k(D) for basic D.
Basic algebra realizations End_D(M) are isomorphic precisely when their
reflexive generators lie in the same automorphism orbit. In finite type
this resolves repetitions among passing corners as orbits on subsets of
the nonprojective indecomposables. The
[symmetry and next-questions note](notes/2026-09-13-194110-symmetries-realizations-and-next-questions.md)
proposes finite repair of extension-closure, which remains an unactivated
opportunity. Its second question, intrinsic recognition of the minimum
object, now has the presentation-based answer in claim 31 and the
canonical injective-support description in claim 34.

[Claim 27](CLAIMS.md), proved/agent, identifies right-only degree-0,1
corners with arbitrary generator enlargements B↝End_B(B⊕X). The left
degree-0,1 condition is precisely what additionally forces the generator
to be reflexive. The right-only operation relation is strictly coarser
than reflexive equivalence and has a unique minimum by repeated cuts
to the right-detected vertices. The
[one-sided note](notes/2026-09-13-192007-one-sided-degree-conditions.md)
gives the localization category at a specified corner and the strict
example k(1→2→3)/J²→k(2→3). No independently attached category realizing
these operation classes has been established. Keeping both degree-0,1
conditions and adding only right degree 2 instead imposes self-Ext¹
vanishing on the reflexive generator, an asymmetric refinement.

[Claims 23–26](CLAIMS.md), proved/agent, provide positive structure for
natural torsionfree equivalences. TF_1(A) determines A up to Morita
equivalence: categorical cokernels recover ordinary surjections and
projectives. Every equivalence between full additive subcategories
proj A⊆C_A⊆ref A and proj B⊆C_B⊆ref B extends to ref. In particular,
TF_n-equivalence implies reflexive equivalence for every n≥2.

For a reflexive generator M containing A, the
[transport note](notes/2026-09-13-190728-torsionfree-equivalences-and-extension-detection.md)
gives an unrestricted test for Hom_A(M,X) to be 3-torsionfree over End_A(M):
extensions of X* by M* must be detected by pullback along maps M*→X*.
If M* has zero self-Ext through degree n−2, higher torsionfree modules
transport as the subcategory defined by Ext^{1,…,n−2}(X*,M*)=0 in ref A.
The self-Ext hypothesis is sufficient, not necessary; the unrestricted
degree-three test also covers the nonrigid dual-numbers enlargement.
Higher minima and a complete operation characterization remain unresolved.
Auslander–Bridger n-reflexivity is a distinct stable-homological notion;
it must not be identified with n-torsionfreeness.

[Claims 21–22](CLAIMS.md), proved/agent, give direct obstructions to two
broad candidate constructions. Every full module subcategory assignment
between proj and torsionless makes acyclic path algebras Morita-rigid;
since k(1→2→3) fails full K_0, no such assignment gives the degree-zero
minimum criterion. Remembering all ambient short exact sequences in a
full additive module subcategory with categorical kernels recovers its
ordinary projectives, hence the algebra up to Morita equivalence. Applied
to the seven-dimensional example with K_2={1,2} and abelian ref, this
rules out the ambient exact structure on ref as the degree-two answer.

The [categorical obstruction note](notes/2026-09-13-185347-obstructions-to-categorical-degree-generalizations.md)
also checks the identification of ref A with the finite-dimensional part
of the Vect_k-enriched Isbell reflexive completion of proj A. This explains
the existing degree-one category but supplies no higher analogue. The
source's enriched scope is recorded explicitly. No positive category for
either missing degree row has been established.

[The owner's categorical degree-truncation question remains unresolved](notes/2026-09-13-183714-categorical-minimality-question-correction.md).
No natural category realizing the proposed minima has been established for
degree 0 or degrees 0,1,2. The 3-torsionfree candidate fails even as a
characterization of minima: the Auslander algebra C of the dual numbers R
has K_2(C)=all vertices, but TF_3(C)≃TF_3(R), with R having fewer simples.
The same obstruction applies to the literal higher torsionfree analogues.

[Claims 18–20](CLAIMS.md), proved/agent, establish separate results about
degree-truncated corner operations. Degree 0 means faithful action
maps on both sides. Degrees 0,1,2 mean a reflexive corner equivalence
whose two corner bimodules have zero self-Ext¹; equivalently restriction
preserves Hom and Ext¹ between projectives on both sides. These are
two-sided 1-covers in Cruz's checked terminology. The inverse operations
adjoin a reflexive generator M with both Ext¹(M,M) and Ext¹(M*,M*) zero.

For each of the three truncations, the equivalence generated by passing
corners has a unique minimum, computed by repeated cuts to the detected
vertices. The proof uses intersection diamonds and termination. The
[degree-truncation note](notes/2026-09-13-181451-degree-truncations-and-cover-minima.md)
does not assert a one-step cut theorem for degrees 0 or 0,1,2, nor identify
their operation relations with equivalence of an intrinsic module category.
Explicit symbolic examples show that the prescribed corners need not
preserve the torsionless or 3-torsionfree categories; this observation alone
does not refute a characterization of categorical minima. Degree-0 equivalence is strictly
coarser than reflexive equivalence; degree-0,1,2 equivalence is strictly
finer, but still strictly coarser than Morita equivalence. Exact attribution
of the new minimum theorem remains unresolved.

[Claims 16–17](CLAIMS.md), proved/agent, answer Question 1 for arbitrary
finite-dimensional algebras, without assuming finite reflexive type.
For a basic algebra A, retain the vertices K(A) where Hom or Ext¹ of
the corresponding simple into A is nonzero on at least one side. Then:

- The natural corners preserving ref are exactly the vertex subsets
  containing K(A); hence they are closed under intersection.
- A_min=e_K A e_K is the unique minimal basic representative, independent
  of all reductions and of the algebra realization.
- ref A≃ref B if and only if A_min≅B_min for basic A and B.
- All algebras in the class of its minimum D are End_D(D⊕X), X reflexive.

The [minimal-representative proof](notes/2026-09-13-174422-minimal-reflexive-representative.md)
derives the simple-module test from idempotent localization, identifies
two-sided double centralizers with the required reflexivity, and uses a
common finite enlargement to prove independence of the realization. It
requires neither enumerating reflexives nor quasi-abelianity. The proof
has not been owner-checked. The corner-test ingredients have now been
identified in the literature; exact attribution of the canonical-minimum
theorem remains unresolved.

The [homological characterization note](notes/2026-09-13-180112-homological-characterization-of-minimal-algebras.md)
expresses K(A) as the simples in soc(I⁰⊕I¹)⊕top(P₀⊕P₁), using the
minimal injective resolution of A_A and projective resolution of DA.
Minimality says this semisimple module contains all simples. This is an
equivalent practical reformulation, not a new classification. Right or
left Kasch algebras are minimal, including all local, commutative, and
self-injective finite-dimensional algebras; hereditary algebras are also
minimal. Local examples have infinite global and injective dimensions,
so minimality does not require a finite dimension bound or a Gorenstein
condition.

[Claims 1 and 2](CLAIMS.md) establish, at proved/agent:

- Adjoining a reflexive summand through A ↝ End_A(A ⊕ X) preserves ref.
- Any two algebras with equivalent ref categories admit a common enlargement
  End_A(A ⊕ X) ≅ End_B(B ⊕ Y), with X and Y reflexive.

The proof works for arbitrary finite-dimensional algebras. It does not assume
(2,2), extension-closure, or categorical kernels in ref. Its decisive identity
commutes Hom_A(A ⊕ X,−) with algebra double duals on all modules and respects
evaluation maps. The full argument is in the [proof note](notes/2026-09-13-161838-reflexive-enlargements-and-common-endomorphism-algebras.md).

The owner has not checked the proof. The unrestricted enlargement now has
a checked derivation from Ma–Sauter's dualizing-summand results. Hanihara
explicitly gives the enlargement under (2,2); related normal-domain results
in Iyama–Wemyss use base-ring reflexivity. The literature note distinguishes
these scopes and does not assert earliest attribution or novelty.

[Claims 3 and 4](CLAIMS.md) classify all representatives in finite reflexive
type: put Γ=End_A(T), and take the corners whose vertex sets contain K(Γ).
For n indecomposables there are exactly 2^(n−|K(Γ)|) passing subsets,
possibly yielding repetitions of Morita classes. The earlier reflexivity
and double-centralizer tests are equivalent to this simple-module test.
For A = k[ε]/(ε²), this gives exactly
two Morita classes, represented by A and its five-dimensional Auslander
algebra. All isomorphism classes are End_A(A^a ⊕ k^b), a ≥ 1, b ≥ 0.
The [classification note](notes/2026-09-13-162603-finite-corner-criterion-and-dual-numbers.md) contains the complete proof, the three
corner checks, and the distinction between passing a specific corner test
and occurring at some passing corner.

The [path-algebra calculation](notes/2026-09-13-163155-path-algebra-rigidity.md)
and the [k(1 → 2 → 3)/J² calculation](notes/2026-09-13-163944-radical-square-zero-line-three.md)
give complete single-Morita-class examples, now covered by the structural
criteria below. The latter is the Auslander algebra of R=k(1→2), with
ref A ≃ mod R but ref A not equivalent to ref R.

[Claims 5–9](CLAIMS.md), proved/agent, give the current rigidity picture:

- Rigidity is equivalent to ref A=proj A and K(A) being the full vertex
  set. The latter is a finite test on right and left simples.
- All quasi-tilted algebras are rigid, since their corners have global
  dimension at most two.
- For local algebras, products of local algebras, and commutative algebras,
  rigidity is equivalent to ref = proj. The algebras k[x₁,...,x_r]/(x_i x_j),
  r≥2, are rigid examples of infinite global dimension.
- Under the two-sided (2,2)-condition, rigidity forces global dimension
  at most two. Global dimension at most two alone is insufficient.

The [structural proof note](notes/2026-09-13-164721-rigidity-criteria-and-auslander-correspondence.md)
contains the proofs and precise literature inputs. The corner sufficiency
and Morita–Tachikawa arguments do not depend on the unrestricted enlargement
lemma; the general obstruction from a nonprojective reflexive does.

[Claims 10–13](CLAIMS.md) give the homological formulation for the current
three questions. Put E₂(A)={N : Ext¹_A(N,A)=Ext²_A(N,A)=0}.

- ref A=proj A iff E₂(A)=proj A is a formal Auslander–Bridger reformulation,
  recorded by Ringel–Zhang for arbitrary artin algebras. It does not
  classify the algebras or reduce the unrestricted module quantifier.
- Extension-closure of ref A is equivalent to strong grade at least two
  for Ext³_A(N,A), for every N∈E₂(A). The direct proof is proved/agent.
- Hoshino's one-sided (3,2)-condition, or id(A_A)≤2, suffices for
  extension-closure; neither is asserted necessary.
- Ref-rigidity adds the simple-module condition K(A)=all vertices to
  ref=proj. The implications ref-rigid ⇒ ref=proj ⇒ extension-closed are strict.
- Ambient extension-closure is not preserved by abstract k-linear ref
  equivalence, as Ringel's eight-dimensional example and its finite
  reflexive enlargement show.

The [Ext and extension-closure note](notes/2026-09-13-170407-ext-tests-and-extension-closure.md)
contains the proofs, checked literature scope, and the distinction from
Hoshino's stronger conjunction involving torsionless modules. These are
exact homological reformulations, not a finite algorithm or a quiver
classification for arbitrary A. In particular the E₂ reformulation must
not be presented again as resolving the owner's structural question.

[Claims 14–15](CLAIMS.md) and the [intrinsic structure note](notes/2026-09-13-172352-intrinsic-exact-structure.md)
distinguish intrinsic exactness from the ambient exact structure. Every ref A
has a canonical maximum exact structure, by the general theorem for
idempotent complete additive categories. Hanihara characterizes
quasi-abelianity precisely by the two-sided (2,2)-condition. Even for
k(1→2→3)/J², where ref=proj, intrinsic exactness has nonsplit sequences
although ambient exactness is split. Without further hypotheses ref A
need not have categorical kernels, as k[x,y]/(x,y)² shows.

## Current opportunities

The remaining finite-dimensional lattice question is whether infinite
ref A can have a lattice P(ref A). Claims 96–98 reduce the dualizing case
to a core question. Let U be functorially finite in mod D, contain D, lie
in ref D, and have every additive summand-closed subcategory functorially
finite. Must U have finite type? Any infinite such U has finitely many
indecomposables of each length and nonzero intrinsic infinite radical on
infinite subcategories. It also has no ascending Gabriel–Roiter measure or
comeasure sequence and no infinite proper monomorphism chain. A relative
take-off theorem producing such a sequence, or Condition 3.8 of
Diyanatnezhad and Nasr-Isfahani, would finish it. The separate
nondualizing gap concerns infinite classes whose only infinite
representative is E itself. Such a class would have a lattice P(E) and
would be a counterexample. Claim 99 shows that the noncoherent algebra of
claim 33 is not of this kind.

Claims 88 and 93 give two distinct sufficient mechanisms for leastness:
abelian generic reflexive categories over a one-dimensional henselian base, and
submodule closure of intrinsic reflexives over a coherent ring. Neither
is claimed necessary. General Noetherianity or semiperfectness does not
restore uniqueness; semiperfectness supplies minimal existence only.

Claims 90–92 settle minimal existence and refute general leastness for
free orders over complete regular local bases, even with split central
simple generic fiber and hereditary height-one localizations. Azumaya
orders have a single Morita class among free representatives. Claim 91
also refutes uniqueness among isolated singular orders in dimension two;
the imposed isolated condition in each dimension at least three remains
unsettled by this construction. The local
socle conditions describe passing corners; deciding when their intersection
requirements force a canonical choice in further ramified classes remains
additional structure, not a consequence of generic semisimplicity alone.

Claims 85–86 separate leastness, minimal Morita uniqueness and the degree
of the simple Ext test. The complete normal local class is classified
in terms of its indecomposable reflexive modules and their ranks; deciding
those ranks for a specified singularity is additional representation theory.
For arbitrary algebras finite over a complete DVR, claims 87–89 now settle
minimal existence and refute uniqueness, with a canonical minimum when
the generic fiber is semisimple. Claim 87 characterizes all passing corners
of a specified algebra; a classification of every minimal Morita class in
a general nonsemisimple-generic equivalence class is additional work. The
constant-family Ext shift must not replace the closed-plus-generic test
for general deformations.

The ring extension has a general completion theorem and a concrete failure
of unique minima. The remaining issue for automatic finite adjoining over
arbitrary rings is finite presentation of the two restricted Hom functors;
the exact criterion is claim 40, with coherent intermediates and coherent
central-base finiteness giving sufficient hypotheses. A counterexample to
unrestricted finite adjoining has not been supplied. General ring recognition
cannot simply reuse the finite-dimensional simple or injective-support
recipes. These are boundaries of the current audit, not a new campaign.

Claim 83 settles the coherence-invariance question negatively and identifies
what the coherent restriction retains: descent, finite and common
enlargements, but neither universal maxima nor universal minima. Requiring
the canonical completion itself to be coherent is equivalent to coherence
of every representative and is stronger than existence of a coherent
representative. Classification of these classes remains open.

Claim 82 answers algebra-class recognition directly on C, particularly
cleanly for dualizing varieties. Making its support and finite-presentation
tests effective for specified infinite categories is a further question;
finite observations alone do not certify uniform support. Claim 42 already
excludes dropping the finite-presentation condition in full generality.

Claim 81 settles categorical leastness for Hom-finite classes containing
finite-dimensional algebras and separates that sufficient condition from
necessity. A general criterion
for existence of a least categorical representative remains unestablished.
The compulsory degree-0,1 support gives a least representative whenever
its additive closure itself completes to the given maximum; no assertion
that this happens in every class, or in every class with a least member,
is made.

For the current structural-recognition discussion, claim 79 completely
settles split radical-square-zero algebras. Claim 80 supplies literature
conditions for short local algebras, including an exact answer in Hilbert
type (3,2). A general structural characterization of ref A=proj A remains
unestablished here. Global-dimension bounds cannot characterize the full
class; the degree-0,1 corner criterion controls the separate minimum
property. Further families are possible directions, not an assigned queue.

Question 1 of the 15 September list is resolved negatively by claim 78;
fixed-adjoining necessity is no longer an open target under those hypotheses.
Conditional selection from compulsory objects is a further sufficient
mechanism. A classification encompassing both mechanisms remains open.
Questions 2 (maximal-exact restriction) and 3 (independent homological
minimum reconstruction) remain recorded alternatives, not an automatic queue.

The current direction is to understand uniform canonical constructions other
than prescribed Ext-degree sets. Claims 71–72 supply a full-domain mechanism:
generation by kernel–cokernel pairs, whose universal properties survive
two-sided dense restriction. Claim 73 now rules out a general minimum theorem
for every nonempty choice of those three implications. Their mutual
distinctness remains open, but none supplies the desired new theory with
minima in every class. Claims 74–75 show that Θ and both one-sided
perfection variants also fail a general minimum theorem, through
finite-global-dimension generator-cogenerators. Claims 76–77 now give a
positive alternative: uniform canonical adjoining has both extrema and
includes an infinite strict syzygy family. Existence of a strictly
intermediate theory with minima on all finite-dimensional algebras is
therefore settled positively. Remaining structural questions include how
to characterize the scope of fixed and conditional adjoining, whether their
definition admits a useful test directly over A, and extension beyond the
finite additive domain. The infinite family consists of rules defined
uniformly for all algebras; arbitrary choices inside one fixed maximum
remain irrelevant to the owner's classification question. Its existence
does not by itself show that classification is hopeless.

Claim 69 retains Δ(C), the module part generated by C in the bounded derived
category of ref_fp C with its intrinsic maximal exact structure. Its general
idempotence remains open beyond the proved finite-type theorem. Exactness
of reflexive restriction for the maximal structures would suffice for its
restriction property; essential surjectivity would be stronger than needed.
The all-pairs transport lemma for κ does not itself prove this stability
condition. The
[construction note](notes/2026-09-14-164951-derived-generation-inside-reflexive-completion.md)
also checks the distinct exact-category resolving completions of
Lawson–Letz–Sauter (2026), without identifying those operations with Δ.

The earlier Ext-pattern investigation is not the current attack. Its remaining
questions concern which right/dual Ext-degree patterns,
with optional perfection on either side, satisfy claim 62's composition and
restriction condition, and which give idempotence without that condition.
Initial intervals and their combinations with perfection pass; isolated
degrees d≥2 fail. Claim 65 restricts finite coherent patterns to gap sets
of numerical semigroups and proves sufficiency on the line test family.
Claim 66 gives a finite decision test for bare idempotence of all finite
degree patterns on that entire family, and a complete one-sided block-length
criterion there. Symmetric {1,d} is idempotent throughout that family for
every d, but fails restriction compatibility for d≥4. Thus coherence
must not be presumed necessary for the owner's broader classification.
Claim 67 now rules out global idempotence for symmetric {1,4}, including
its intersections with either perfection condition. Symmetric {1,3} fails
restriction compatibility, so the numerical-semigroup criterion is not
globally sufficient without perfection. Claim 68 classifies all finite
coherent Ext-pattern rules with degree two unrestricted on both sides:
only I,J⊆{1} pass. Bare idempotence of symmetric {1,3} remains open;
its coherence with perfection is also unresolved because the new periodic
witness has infinite projective dimension after the intermediate enlargement.
Beyond this classified sector, symmetric {1,2,4} is a next small
semigroup pattern whose global behavior has not been established. Rectangular
projective-dimension cutoffs are completely classified by claim 64;
their negative cases need no further classification search.

The owner allows alternatives to higher torsionfree categories, determined
by the algebra alone. The general symmetric minimum question is now
answered negatively by claim 60. Remaining directions include intrinsic
descriptions of the family of minimal representatives and hypotheses that
force a least representative. The path-cover examples distinguish required
alternative choices from the simultaneous inclusions in claim 59's gap
examples. Claims 55–56 remain a bimodule-level explanation of reconstruction,
not a new algebra-only assignment. Claim 57 rules out full ambient Ext¹
enrichment of ref as a nontrivial intermediate equivalence; it does not
apply to the smaller R_s categories, whose inherited exact structures
are split in the new counterexamples.

The higher family Ψ_{p,q} now supplies intrinsic idempotence and maxima.
The remaining extremal question is whether, for Γ with TF_3(Γ)=proj Γ,
the corners B satisfying TF_3(B)≃proj Γ have a unique minimum up to
isomorphism. Claim 50 makes this a finite family of algebra candidates.
Claim 52 resolves the abelian case, which the owner excludes as the
scope of the current attack. Claim 53 gives a pairwise common finite
algebra even when the maximum has infinite additive type. Claim 54
reduces natural passing corners to graph closure and Ext¹-support
detection. Determine whether its forced-vertex set always detects every
nonempty support, or exhibit a failure. A failed intersection alone is
not yet an unpointed counterexample: distinguish corner isomorphisms
and equivalences moving the selected objects. Preserve the distinction
between common preserving enlargement and arbitrary finite enlargement.

For the all-Hom-finite completion picture, a largest Hom-finite
representative is supplied by claim 37 for the locally finite equivalence,
and by claim 38 for the finitely presented equivalence. The latter already
gives one-step Hom-finite idempotence. Claim 41 rules out minimum
representatives for all ref_fp classes. Remaining questions concern which
classes do admit least representatives, the relation of the two completion
equivalences, and appropriate morphisms. Claim 49 supplies the universal
property for two-sided dense embeddings with finitely presented restricted
modules; functoriality for a broader class of morphisms is not asserted.
Criteria for ref_lf itself to stay Hom-finite remain a
separate question; its strict two-cycle is not an obstruction to Ψ.

The unpointed recognition task has the locally finite answer in claim 34.
Claim 42 shows that its injective-support condition plus only finitely
presented completeness is insufficient. Claim 34's selected-kernel test
is an exact alternative with finite-support diagrams. Seek simpler
numerical or homological conditions implying or characterizing that test,
beyond finite injective support alone.
Claim 36 remains the positive result with both weak properties, and for
dualizing varieties reduces recognition to finite simple Ext support.

Seek an independent categorical interpretation of the one-sided and
mixed-degree corner criteria. Their operation minima and localization
descriptions are established, but do not by themselves answer this target.
Claim 55 now interprets independent degree-0,1 cuts while changing the
coefficient bimodule. It does not identify the earlier operation relation
between ordinary algebras with an algebra-only categorical invariant.

Investigate higher torsionfree equivalence using extension detection and
the higher transport theorem, allowing the homological criterion to change.
Beyond claims 51–54, seek an effective determination of the Ext¹-support
family in the general corner criterion, and determine whether nonabelian
TF_3-equivalence classes have unique least representatives. The extension
theorem places these questions inside the already classified reflexive
equivalence classes. Common preserving enlargements are now proved;
successive higher torsionfree equivalences are not shown to form a
nested hierarchy.

The earlier prescribed degree-zero and degree-0,1,2 categorical-minimum
question remains unanswered. Its candidate obstructions do not exclude the
current investigation with adjusted homological conditions.

Question 1 of the original 13 September list is answered positively at
proved/agent in the full finite-dimensional scope;
intersection closure and uniqueness no longer remain open targets.

Questions 2 and 3 of the original list remain recorded opportunities. Exact attribution for the
minimal-representative theorem remains unresolved; none of these is an
automatic campaign queue.
