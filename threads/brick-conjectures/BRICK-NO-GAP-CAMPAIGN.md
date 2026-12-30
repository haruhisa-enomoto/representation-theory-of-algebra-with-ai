# Campaign: no gaps in brick dimensions

Date: 2026-10-04T15:43:27+09:00
Agent: Codex (GPT-6)
Status: unrestricted target open under owner-resumed directed investigation; brick-finite special-biserial accessibility proved/agent October 18

Linked claim references in this file use the current catalogs. Unlinked
claim numbers in the prose follow the catalogs before 2026-10-07. The
[curation note](notes/2026-10-07-075737-claim-catalog-curation.md) maps them;
the brick-BT network claims formerly here, and their proof work, are now in
[brick-semibrick-bicompact](../brick-semibrick-bicompact/LEDGER.md), whose
[curation note](../brick-semibrick-bicompact/notes/2026-10-07-075737-claim-catalog-curation.md)
maps its own former numbers.

## Owner mandate

On October 4 the owner explicitly requested: “Begin campaign for this no gap
conjecture for brick dimension. Set goal by yourself”. This authorizes a
standalone full-resolution proof-or-counterexample campaign for the question
selected in the preceding conversation. The target is already recorded in
[Mousavand's inventory](MOUSAVAND-QUESTIONS.md#no-gaps-in-brick-dimensions-in-finite-representation-type).
The explicit selection includes this source-labelled Question; the generic
conjecture-label selection restriction is therefore inapplicable.

Let k be an algebraically closed field and let A be a basic connected
finite-dimensional representation-finite k-algebra. For every integer d>1,
does the existence of a brick of k-dimension d imply the existence of a
brick of k-dimension d-1? A brick is a finite-dimensional left A-module
with endomorphism ring k. This was the original unrestricted-characteristic target; the owner
subsequently relaxed field assumptions as recorded below.

Source: Mousavand's [Brick Lodge, Question 2](https://kaveh-mousavand.github.io/open-questions.html),
publicly shared in September 2026 according to the inspected inventory.
An initial search of the owning ledger, catalog, notes, and settled-target
index found no existing repository resolution.

## October 17 class-specific resumption

The owner requested: “Then try to settle rep-fin
biserial algebra no-gap conjecture!” Work was resumed for basic
representation-finite biserial algebras over algebraically closed fields,
without resuming the unrestricted campaign or authorizing manuscript edits.
The [new proof](notes/2026-10-17-231924-biserial-brick-accessibility-via-gentle-endpoints.md)
now establishes the stronger brick-accessibility theorem (Claim 52) in every
algebraically closed characteristic. This resolves that class-specific task
at `proved/agent`. The owner-requested
[October 18 independent agent audit](notes/2026-10-18-070943-biserial-brick-accessibility-independent-audit.md)
accepted the proof and its dependencies; it is not owner-checked. This does
not complete the unrestricted mandate below.

## October 18 ordinary directed continuation

The owner requested an attack beyond biserial algebras, ideally on all
representation-finite algebras, then explicitly clarified that ordinary
research should proceed without persistent harness goals. This resumes
in-scope general discovery as a directed investigation; it does not create
a new program or authorize paper edits. The historical campaign mandate
below supplies context, not a requirement to manipulate pi goals.

The [continuation](notes/2026-10-18-084202-brick-finite-special-biserial-accessibility-and-general-descent.md)
strengthens Claim 52 to brick-finite special-biserial algebras and their
central-radical extensions. It also certifies cut-and-deform descent for
[eleven explicit presentations](../../results/brick-conjectures/no-gap-continuation.md)
over the algebraic closure of F5, including the formerly unfinished R6 and
R24 cases. Five other attachment diagnostics remain incomplete. The general
coordinate/component selection problem is still open; these are partial
results, not completion of the unrestricted target.

## Field assumptions authorized by the owner

On October 4, during this campaign, the owner explicitly allowed any helpful
field hypothesis, naming algebraic closure, characteristic different from two,
characteristic five, F₂, finite fields and ℂ as examples. A positive argument
may therefore fix a convenient field or characteristic, provided its scope
is stated exactly. This changes the field requirement, not the demand for a
general result across representation-finite algebras in the chosen setting.

Over a field that is not algebraically closed, distinguish bricks with a
division endomorphism ring from absolutely split bricks with End=k. The
current matrix route retains End=k and split basic algebras; a change to
that convention must be stated rather than silently importing the
algebraically closed formulation. No field-specific proof is yet complete.

The later [characteristic-transport argument](notes/2026-10-04-170407-finite-brick-models-and-characteristic-transport.md)
now shows that proving the full question over any one algebraically closed
field suffices for all algebraically closed characteristics. Thus ℂ may be
used without narrowing the original target. This is a proved/agent reduction,
not a resolution; finite-field conventions still require the distinction above.

## Authority and completion

- Proofs, explicit constructions, relevant literature, scratch computation,
  and finite searches are authorized. Work stays in this existing thread.
- A complete proof for the full algebra class under explicitly stated,
  owner-authorized field assumptions, or a certified counterexample in its
  stated field setting, completes that precise version of the target. A
  finite-field variant must not be reported as refuting the original
  algebraically closed question unless it transports to that scope.
- A restricted theorem, finite census, or proof of indecomposable no-gap
  alone does not complete this campaign. Brickness must be established.
- If the exact question was already settled in the literature, record and
  release this allocation, then return for a new target. This mandate does
  not authorize choosing an unrelated replacement question.
- Independent mathematical audits remain deferred under standing research conventions.
  Constructing-agent arguments retain their provenance and `proved/agent`
  status; unresolved arguments remain open. No manuscript editing is part
  of this campaign.
- There is no owner-imposed time or token budget. Return on exact resolution,
  a material owner dependency, or a precise obstruction after credible routes
  have been pursued and further work has clearly diminishing expected value.
  Do not mark the goal complete for an unresolved handoff.

This campaign is distinct from the earlier finite-size semibrick allocation.
It neither settles nor silently cancels other owner-directed sessions.

## Initial work

The first strands are structural proof development, source verification, and
a counterexample search using complete indecomposable catalogs. The lead
integrates their returns and alone edits canonical records.

For a brick M, passing to A/ann(M) preserves its dimension and endomorphism
ring and preserves representation-finiteness. Thus a counterexample can be
sought among algebras with a faithful brick. This is an elementary reduction,
not evidence that the quotient is representation-directed or that submodules
and quotients of M remain bricks.

Computations use the repository QPA engine and conventions. An exhausted AR
knitting census may establish its exact finite scope. A rational or finite-field
calculation does not by itself establish the algebraically closed-field
statement. A promoted computational counterexample requires the mathematical
note, local certificate, and small verifier specified in `docs/COMPUTATIONS.md`.

## Current checkpoint

The October 18 directed continuation and its stronger theorem are recorded
above. The following older reductions remain useful for the unresolved
general target.

October 17: following the owner's class-specific resumption, Claim 52 proves
brick accessibility and no-gap for all basic representation-finite biserial
algebras over algebraically closed fields. Its
[proof](notes/2026-10-17-231924-biserial-brick-accessibility-via-gentle-endpoints.md)
uses gentle faithful quotients (Claim 55), endpoint Hom/Ext identities and
the local-cut criterion.

The unrestricted exact target remains open under the October 18 directed resumption. [Claim 44](CLAIMS.md#44-restricted-classes-of-bricks-admit-brick-simple-cuts)
proves brick accessibility for several restricted classes, including
Loewy-length-two bricks and all bricks with simple top or simple socle.
The latter result gives a complete chain of brick simple cuts.
All algebras with at most two simple modules are now included: their
bricks have simple top or simple socle and dimension at most five.
[Claim 45](CLAIMS.md#45-a-local-hom-and-ext-inequality-gives-a-brick-simple-cut)
gives a local Hom/Ext criterion, without requiring rigidity.

[Claim 48](CLAIMS.md#48-cartan-bounds-for-faithful-bricks-and-finite-ray-category-models)
gives a global restriction: every Cartan entry of any faithful-brick
quotient is at most three. Its proof uses standardness to synchronize
local socle generators and then the complete two-point classification.
In a quotient chosen minimally among those retaining a brick above a
fixed missing dimension, every brick above that dimension is faithful,
every proper quotient has all brick dimensions below the gap, and there
are at least three simple modules. This is a reduction, not a resolution.

[Claim 48](CLAIMS.md#48-cartan-bounds-for-faithful-bricks-and-finite-ray-category-models)
gives finitely many ray-category models for the faithful-brick quotients at
each fixed number r of simples, with brick dimensions at most
max{6r²,1000}. The standard models have the same brick dimension spectra
over all algebraically closed fields: the field-independent AR translation
quiver determines the complete Hom-dimension matrix by an integer inverse.
Hence the full no-gap statement is equivalent in all algebraically closed
characteristics. No bound on the number of simples in a counterexample is known.

The general covering route still lacks vanishing of Hom between distinct
translates after deleting a simple upstairs. The two-point classification now closes
the large-multiplicity simple-top case: in finite type its top-vertex
multiplicity is at most three. A remaining counterexample brick must have
both nonsimple top and nonsimple socle, and Loewy length at least three.
This residual case cannot simply be declared representation-directed:
a [nine-dimensional counterexample to that reduction](notes/2026-10-04-163806-faithful-bricks-with-nonsimple-top-and-socle.md)
has a faithful brick with nonsimple top and socle and a complete 57-module
census, but also a nonbrick indecomposable. Its brick dimensions have no gap.

[Claim 46](CLAIMS.md#46-faithful-finite-type-bricks-can-have-infinite-projective-dimension)
closes a false shortcut: a faithful brick over a representation-finite
algebra need not be τ-rigid or have projective dimension at most one.
Its exact 17-module census and certificate are preserved. The algebra's
brick dimensions still have no gap.

Broad exploratory finite searches found no counterexample. Their raw
search logs remain scratch; they are not the proof of any unrestricted
claim. The partial proofs and the computational obstruction have not
received an independent mathematical audit, as directed by the owner.

[Claim 47](CLAIMS.md#47-split-finite-type-field-transport-preserves-brick-dimensions-but-not-cuts)
transports brick spectra between finite fields and their algebraic closures
for split finite-type algebras. The stronger simple-cut property itself
fails over F₂; keep that distinction when changing fields.

The [nineteen-dimensional singular E₆ contraction](notes/2026-10-04-162803-the-singular-e6-contraction-is-representation-infinite.md)
is representation-infinite by an explicit one-parameter indecomposable
family, so its dimension-eleven brick is outside this target.

[Claim 49](CLAIMS.md#49-preprojective-quotients-of-types-a-and-d-have-no-gaps)
excludes every quotient of Π(Aₙ) and Π(Dₙ) over every field, by an explicit
hereditary quotient construction from Asai's brick matrices. The same
conclusion holds for Π(E₆) over the algebraic closure of F₅ by complete
certificates. Every brick has a thin brick on its full support with the
required annihilator inclusion. No representation-type assumption is needed.
This is stronger than root-height no-gap for Π itself, but is still a
restricted algebra family. The [E₆ example](notes/2026-10-04-174359-annihilator-descent-without-brick-simple-cuts.md)
shows that this descent need not be a brick simple cut or a forcing step;
its representation-infinite status prevents it from refuting finite-type
brick accessibility.

The [weighted presentation identities](notes/2026-10-04-181405-weighted-brick-cut-tests-and-faithfulness-obstructions.md)
give a direct discriminator. Write δ=Σdᵢ(sᵢ−tᵢ), a=dim Hom(M,τM), and
b=dim Hom(τ⁻M,M), where sᵢ and tᵢ are socle and top multiplicities.
Either δ≥a or −δ≥b gives a brick simple cut. Universal positivity of these
tests is now refuted by [Claim 50](CLAIMS.md#50-a-finite-type-brick-can-have-no-brick-simple-cut):
a faithful rigid seven-dimensional brick over a ten-dimensional finite-type
radical-cube-zero algebra has U=V=0, all local margins zero, and no brick
simple cut. This holds over every algebraically closed field. A different
faithful six-dimensional brick exists, so this is not a no-gap counterexample.

Every quotient-minimal gap algebra also satisfies Hom(DA,A)=0. Every
finite-type brick has h=dim Ext¹(M,M)≤1; failure of all local cut tests
forces Σsᵢ²≤Σdᵢtᵢ−1+h and Σtᵢ²≤Σdᵢsᵢ−1+h. The radical-cube-zero
case has Cartan entries at most two. These necessary conditions do not
force a brick simple cut, as the new example shows.

The covering route still requires control of actual deck translates.
Even equally sized Hom-orthogonal modules can form a faithful semibrick
with nonzero Ext in hereditary D₅, as the same note shows. The sincere
directed support classification supplies 24 families and finite exceptions,
but a reduction of the labeled overlaps to finitely many cases is missing.
The [radical-cube grading reduction](notes/2026-10-04-183641-radical-cube-grading-and-schurian-obstruction.md)
gives a Schurian degree cover with a precise shifted-Hom condition. A
five-vertex example refutes representation-directedness of its faithful
brick support quotient even when the cover consists of copies of the
original algebra.

The [minimal faithful subfactor argument](notes/2026-10-04-183334-minimal-faithful-subfactors-over-distributive-algebras.md)
gives multiplicity-free top and socle but does not preserve brickness.
The [restricted faithful-cut theorem](notes/2026-10-04-183811-restricted-faithful-cuts-and-decomposable-cuts.md)
does preserve brickness for faithful quotients with simple top and its dual.
It cannot be extended to arbitrary faithful indecomposable cuts.

The owner invited use of both internal representation-finite structure
papers. [Claim 51](CLAIMS.md#51-graded-companions-preserve-brick-spectra-and-degeneration-orders)
now transfers every brick vector and the complete degeneration order to
one graded standard companion, using their projective reconstruction and
Zwara's Hom-order theorem. This includes which module labels occur in
closures of brick orbits; it does not automatically transport an exact cut.
The [source application](notes/2026-10-04-192317-graded-companions-and-cleaving-boundaries-for-brick-no-gap.md)
records the precise cleaving interface and distinguishes full AR-mesh
patterns from primitive-projective configurations in the original algebra.

Replacement of a nonbrick cut remains a concrete mechanism. A direct sum
of two Hom-orthogonal bricks is a degeneration of a brick if and only if
at least one cross-extension group is nonzero. The
[deformation argument](notes/2026-10-04-192317-deforming-simple-cuts-into-bricks.md)
also supplies a connected bipartite extension construction and an
integrable first-order criterion. Finite type alone does not remove the
integration obstruction. In the example of Claim 50 the simple quotient M/S₀ admits the
two-summand replacement, realized in the grading cover by shifting one
summand and joining it. A top-cut vector admits no brick at all, so the
coordinate must be selected. Positive algebra deformations preserve
endomorphism dimensions and supply transport rather than this repair.

The [primitive-arrow connector](notes/2026-10-04-192927-primitive-arrow-connectors-and-faithful-cut-obstructions.md)
constructs the required extension from an arrow annihilated by both
summands and explicit surviving source/target spaces in a quadratic
monomial algebra. The same note gives a faithful hereditary D₅ cut whose
entire dimension vector admits no brick. The
[exact cut-stratum formulas](notes/2026-10-04-192927-generic-cut-strata-and-the-selection-gap.md)
refine the local inequality and show why compactifying a family of
endomorphism-dimension-two cuts need not produce a two-brick direct sum.

The [homological selection bounds](notes/2026-10-04-194450-homological-selection-bounds-for-faithful-bricks.md)
refine the cut criterion using the maximal pushout or pullback rank into
self-Ext and give conditional rigidity when these maps detect all
self-extensions. A faithful brick also excludes four-term almost split
middle sequences unless it is projective-injective. The proposed global
constraints a+b≤2 and a*b=0 are still unproved. The former would force
all local cut margins to vanish for an inaccessible faithful brick,
and hence every generic cut to have endomorphism dimension two.

The missing implication is that some cut or coordinate always admits a
brick-producing extension or deformation. One possible contradiction would
extract a forbidden crown or affine tree among primitive-projective rays
from universal failure, with the required natural coefficient retractions.
No such extraction or general coordinate descent has been proved.
The [affine-cover construction](notes/2026-10-04-193602-affine-cover-families-exclude-loop-branch-tails.md)
does exclude both one-arrow tail orientations at the short branch of the
inaccessible-brick algebra: each has a faithful one-parameter family of
pairwise nonisomorphic indecomposables over every algebraically closed
field. This closes those two nearby presentations without a census.
That checkpoint preceded the owner pause; the full question is still open
under the October 18 resumption.

## Owner-requested pause

Paused on 2026-10-04T20:11:02+09:00. See the [pause handoff](notes/2026-10-04-201102-brick-no-gap-paused-handoff.md) for the preserved general-target arguments and search boundary. The October 17 owner-directed biserial subproblem was subsequently resumed and resolved. The October 18 instruction now resumes ordinary directed investigation of the unrestricted question, as recorded above.
