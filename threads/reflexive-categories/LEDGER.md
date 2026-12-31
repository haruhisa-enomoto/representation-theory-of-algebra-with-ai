# Thread: Reflexive categories

Status: directed investigation of ref-rigidity (lattice–finiteness refuted, reflexive equivalence paper [`hexagon:2610.00024v1`](https://hexagonmath.org/2610.00024v1))
Active mode: directed investigation
Last updated: 2026-12-30T23:17:46+09:00 by /root
Claim catalog: [CLAIMS.md](CLAIMS.md)
Active state: none
Completed campaign: [CAMPAIGN.md](CAMPAIGN.md)

## Owner direction

The owner directs mathematical discussion of reflexive equivalence, its
representatives and extrema, recognition, and structural conditions for
ref A=proj A, with significant findings recorded. Owner direction
(2026-12-30, following the discussion of Problem 5.11):

> Okay pursue homological characterization of ref-rigidity.

> I am not interested in small cases like radical cube zero or rank <= 3 or similar things.

Interpretation (agent): pursue structural homological recognition for arbitrary
finite-dimensional algebras. This is a directed investigation.

The lattice–finiteness campaign is complete at proved/agent status. Preserve
the independent benchmark: do not read `-claude` threads, their new findings,
or indirect summaries or diffs, and do not exchange progress with that effort.
Any comparison requires explicit owner authorization.

The owner authorized the manuscript `paper/reflexive-equivalence/`, titled
**Reflexive equivalence and reflexive-minimal algebras**. Its current revision
is R47; exact checks and review adjudication are in `WRITING-STATE.md` and
`REVISION-BATCH.md`. Lead with the criterion for reflexive equivalence of
finite-dimensional k-algebras obtained by comparing their basic
reflexive-minimal algebras. The simple Hom/Ext¹ tests construct the least
corner. The functor-category and ring-with-several-objects viewpoints
(the word "ringoid" is omitted by owner decision of 2026-10-03), idempotence of ref,
and categorical and finite-type bijections remain in the main line.

The owner approved removing the standalone lattice investigation from this
paper. The orbit description now accompanies the order theory; the
module-category application and examples where minima fail are retained.
The research results on lattices remain valid at their recorded evidence
levels. The manuscript has five sections: introduction; completion and
order; minimum construction and finite-dimensional computations; module
categories, local bases and nonexistence of minima; finite reflexive type and rigidity.
The appendix proves the nilpotent-module example.

The local main theorem is stated using domdim Lambda_p >= 2 at all
nonmaximal primes with nonzero localization. Its statement explicitly
includes Artinian local bases and the one-dimensional henselian domain
case, hence finite free algebras over henselian DVRs with semisimple
generic algebra. Localization proves that the hypothesis is invariant
under R-linear reflexive equivalence. Every module-finite algebra in the
class is End_D(D plus X), where D is the basic least algebra. The DVR
corollary computes D from the two socles modulo a uniformizer. The pair
R[u]/(u²-pi*u) and End_Lambda(Lambda plus Lambda/(u)) exhibits the computation
for two algebras finite free over R with semisimple generic algebras.

Settled exposition preferences: use module-finite R-algebra and
finite-dimensional k-algebra; avoid ambiguous "classical order"; use
reflexive-minimal and reflexively dense subcategory rather than overriding
"minimal algebra" or "representative". Introduce common enlargement and
the order before corners. Keep sans-serif category names, ref C, I_ref(A),
e_min, A_min and rd(E). Minimum examples use socles of the first two
injective coresolution terms, with stacked radical layers and no routine
path-basis calculations. Preserve explicit formulas for operative conditions.
The abstract is at most 150 words; the paper's R40 writing state records
the owner's permission for light inline notation in this abstract. The main result is
an equivalence criterion rather than a claimed classification of all
algebras. Manual page-spacing and page-break adjustments require explicit
owner direction. Author and affiliation follow the owner's instructions.

R47 implements the R46 citation audit:
local credit for CRT, Isbell/AL, Hanihara and Hoshino, the flat/projective
bridge before symmetry, and precise Ringel/HQ citation scope. The audit
remains blocked as a whole: Hanihara's published locators and bibliography
update, Chen--Qu--Zhao's full text, and Huang--Qin's published historical
passage await source access. The coordinator is seeking the copies. Seven
repair clusters are implemented; two optional contextual expansions are
rejected with scope reasons; three access-dependent checks are deferred.
No owner-judgment item, new proof certification or review launch. R46's
complete 26-item writer self-audit remains historical; R47 has a bounded
context pass and exact-revision host diagnostics.

The R45 batch preserves the 2026-10-20 owner messages verbatim. Interpretation
(agent): the abstract is unlocked, semiperfectness must cover henselian bases,
and the nonsemisimple generic case needs a proper least corner. The R45
central-square-zero extension of the DVR pair remains at proved/agent status.
Thiel, Theorem A.11 and Lemma A.12(b), remains the verified henselian source;
AF supplies the Artinian flat/projective and Nakayama QF-3 locators.
All 14 examples and numbered theorem statements are unchanged in R47.
The R42 self-audit request came from the coordinator, not the owner.
Next: resolve the source-access checks before prose polish.
Historical review directions and checks follow.
The owner waived subagent reviews and requested vocabulary audit only.
R27 addresses FR-F's exposition findings under this waiver; the historical
FAIL verdict is preserved, and writer checks are not independent review or
proof audit. R28 (2026-10-03) repairs the findings of a direct writer read
of R27, again without independent review at the owner's request.
R29 applies the owner's item-by-item decisions on terms earlier treated
as locked; the manuscript no longer uses "ringoid" or "Morita rigid".
R30 (2026-10-03) answers fresh first-reader and editor reviews of R29
(both FAIL). R31 answers the fresh reviews of R30 under the owner's
concise-introduction rule. Reviews of R31 were FAIL with local findings;
R32 repairs them. Reviews of R32 were FAIL, partly from defects that R32
edits introduced; R33 (owner-directed) is a full in-order rewrite pass by
the writer, awaiting regression.
The 30-page PDF compiles with two inherited nonfatal font-expansion warnings
and no unresolved references or box warnings. The paper's citation checks
are recorded in the [priority check](notes/2026-09-26-121210-priority-check-for-a-paper.md)
and R21 citation audit.
The Ma–Sauter remark, Sumioka attribution, and prior terminology remain
explicit. Ref-rigidity is an open recognition problem with one selected
important class, not a survey of small families. The general theory using
finite injective support and a special-family survey remain outside this paper.

For questions about uniform operations, the assignment must be determined by the
algebra itself; an unspecified coefficient bimodule or arbitrary choices in
one completion do not answer that question. Prescribed Ext-degree patterns
and GP-specific classification are retained background, not current attacks.
Structural recognition must supply content beyond a transpose reformulation
or restating that a category is fixed by its completion.

## Conventions

- For finite-dimensional algebras, k is any field and modules are finite
  right modules. Equivalences are k-linear. The dual * is Hom into the
  regular module; reflexivity uses the canonical evaluation M→M**.
  D=Hom_k(−,k) is a different duality.
- **Ref-rigid**, written **reflexive-rigid** in the manuscript, means
  ref A=proj A. The stronger property that reflexive
  equivalence forces Morita equivalence is called **Morita rigidity** here.
  For an additive category C, ref-rigidity means that the canonical Yoneda
  functor C→ref C is an equivalence.
- Categories are essentially small, additive and idempotent complete.
  Hom-finiteness and k-linearity are stated when needed. Mod C denotes all
  right category modules. In the manuscript mod C means finitely presented
  modules; earlier research notes use mod₁ C for these and mod C for finitely
  generated modules. Write P_X=C(−,X), P^X=C(X,−), and Hom_C for module maps.
- The manuscript writes ref C for the completion requiring finite presentation
  of both F and its conjugate F*, as well as invertible evaluation. The
  research notes and claim catalog denote this by ref_fp C; ref_lf uses
  pointwise finite-dimensionality of both instead. Ext is computed in the
  large module categories. On general additive categories, modules are
  Ab-valued; no implicit Noetherian or coherence hypothesis is imposed.
- Representatives in P(E) carry compatible Yoneda embeddings into the fixed
  completion E. Their order is inclusion of full replete additive
  summand-closed subcategories. Abstract equivalence classes are obtained
  afterward by autoequivalence orbits. No exact structure is chosen by default.
  The manuscript calls these **reflexively dense subcategories** and writes
  rd(E); it writes A_min for the basic reflexive-minimal algebra, I_ref(A)
  for the indices denoted K(A) in the research notes and claim catalog, and
  e_min for their sum of primitive idempotents. Σ(E) denotes the objects
  detected by the simple-functor Hom/Ext¹ tests. These notation choices do
  not change the catalog's claims.

## Current theory map

### Completion and finite-dimensional minima

The finitely presented reflexive completion is an idempotent enlargement
and the greatest compatible representative of its class. Its maximality is
expressed by two-sided density and finite presentation (claims 1, 2).
Common preserving enlargements characterize reflexive equivalence; over a
coherent central base they can be realized by endomorphism algebras
(claims 3, 4, 5). Equivalences between intermediate module
categories containing projectives and lying inside ref extend to the whole
reflexive categories (claim 6).

For a basic finite-dimensional algebra A, the compulsory vertices K(A) are
detected by right or left simple Hom and Ext¹ into the regular module.
A natural corner preserves ref exactly when it retains K(A). The corner
D=e_KAe_K is the canonical basic minimum, and all algebra representatives
are End_D(D⊕X) with X reflexive (claims 7–8).
This minimum remains least among all compatible Hom-finite categorical
representatives, including infinite ones (claim 9). Autoequivalences
of ref D come from outer automorphisms of D and describe repetitions in the
unpointed algebra classification (claim 10).

### Recognition and finiteness

Finite reflexive type is equivalent to finitely many Morita classes in the
reflexive equivalence class, to bounded numbers of simple modules among its
algebras, and to the existence of a ref-rigid algebra in the class. The latter
is unique up to Morita equivalence and is the endomorphism algebra of an
additive generator of ref A (claim 10).

A Hom-finite category of finite additive type is realizable as ref A
exactly when its finitely presented reflexive functors are representable;
there is an equivalent four-term splitting test (claim 11).
For an arbitrary Hom-finite input C, an algebra representative exists in
its class exactly when the first two injective terms of representables
have common finite standard-injective support and ref_lf C=ref_fp C.
With both weak properties the support condition alone suffices; for a
dualizing category it becomes a finite simple Hom/Ext¹-support test
(claims 12–13).

Finite injective support plus fp completeness does not suffice without
the extra hypotheses (claim 14). The locally finite completion has
its own double-iteration maximum and need not preserve Hom-finiteness;
this does not affect idempotence of ref_fp (claim 15).
General categorical classes need not have minimal representatives: the
nilpotent k[t]-module class consists of unbounded sets of lengths
(claim 16). Injective copresentations and localization give a separate
reconstruction mechanism for the ambient module category (claim 17).

### Ref-rigidity and Morita rigidity

Global dimension at most two always implies ref A=proj A. Under the
first-injective bound it is also necessary, including every Nakayama algebra
(claim 19). Broader structural answers are available:

- Radical-square-zero algebras have an exact local arrow-degree test;
  ref-rigid examples have every finite global dimension (claim 20).
- Short split local algebras have numerical and solidity obstructions,
  with an exact Hilbert-type-(3,2) criterion (claim 21).
- Every finite-dimensional monomial algebra has finite reflexive type,
  with an exact finite path-annihilator test (claim 22).
- Ramras's Betti-growth mechanism gives S/(mI) families, including
  k[x₁,…,x_r]/(x₁,…,x_r)^n for r,n≥2, with arbitrary Loewy length
  and infinite global dimension (claim 23).

Explicit Kupisch tests and branching corollaries for truncated path algebras
are in the [family-criteria proof](notes/2026-09-26-094603-nakayama-and-monomial-tests-for-projective-reflexives.md)
and [sufficient-classes proof](notes/2026-09-26-104554-sufficient-classes-for-projective-reflexives.md).
Tensor products do not preserve ref-rigidity: H=k(1 -> 2) and H tensor H
are ref-rigid, but their tensor product has a five-dimensional nonprojective
reflexive. For split two-sided QF-3 factors of finite global dimension, the
exact threshold is total global dimension at most two (claim 79, proved/agent).
External products of reflexives remain reflexive, so the obstruction involves
modules beyond external products. [Proof and bounded trial handoff](notes/2026-10-02-170124-tensor-products-create-nonprojective-reflexives.md).

The general Ext¹/Ext² projectivity test is an equivalent reformulation
(claim 18). [Stable reflexive categories](notes/2026-12-30-225424-stable-reflexives-and-undecidable-recognition.md)
realize all categories of finite-dimensional modules over finitely presented
algebras (claim 80). Ref-rigidity and finite reflexive type are undecidable
over every fixed field, even among one-point extensions of a single Frobenius
algebra. These extensions have only projective 3-torsionfree modules.

[Claim 81](notes/2026-12-30-230409-ref-rigidity-from-the-first-four-regular-injectives.md) characterizes ref-rigidity
by survival of one map of perfect complexes from the regular resolution
under change of scalars to nonzero PI algebras. Equivalently use ideal
membership in one tensor algebra for all alternating degrees. There is no
computable cutoff. [Claim 82](notes/2026-12-30-230409-extension-generation-and-the-finite-restriction.md) identifies
the stronger condition of extension generation by A, DA and ΩDA on the
left. Its exact extra requirement under ref-rigidity is existence of right
approximations of the simples in that extension and summand closure.

The [first two projective covers of DA](notes/2026-12-30-231248-two-covers-and-the-missing-almost-split-sequences.md)
generate an exact structure on mod A whose projectives are ref A.
Its missing almost split sequences end at exactly the nonprojective
indecomposable reflexives (claim 83). Ref-rigidity means no omissions,
and finite type means finitely many. Generating all sequences amounts to the
stronger condition of claim 82, which is [left–right symmetric](notes/2026-12-30-231248-two-double-duals-and-left-right-symmetry.md)
and extends the lifting test to countably generated modules (claim 84).

There is a second reduction to the proper quotient acting faithfully
on J². [Extension inequalities](notes/2026-12-30-231746-ref-rigidity-over-the-quotient-acting-on-the-radical-square.md) bound
the number of distinct indecomposable types needed over the quotient,
with no computable dimension bound (claim 85). Dually, [two flags](notes/2026-12-30-231746-two-flags-and-a-hom-dimension-inequality.md)
in spaces at the simples give a criterion by Hom dimension comparisons
on the quotient (claim 86).

Morita rigidity additionally requires full compulsory support K(A).
The catalog separates its general criterion, corner-stable sufficient
classes, local case and dominant-dimension case (claims 24–27).

### Coherence and exact structures

Weak cokernels characterize finite presentation of conjugates; finite
presentation and reflexivity of F alone do not ensure finite presentation
of F* (claim 28).
Even on the Hom-finite domain, reflexivity and finite generation of both
F and F* do not ensure finite presentation (claim 28). For a module
subcategory containing projectives, being dualizing is equivalent to ambient
functorial finiteness (claim 29).
The weak properties descend along reflexive enlargements and survive finite
adjoining under the stated coherent-base hypotheses. Coherence is nevertheless
not invariant under reflexive equivalence. Every representative is coherent
exactly when the greatest representative is coherent (claims 30–31).

Ambient extension-closure has Ext/Tor criteria and weaker sufficient
injective-dimension hypotheses (claims 32–33). Intrinsic
quasi-abelianness is characterized by the two-sided (2,2)-condition
(claim 34). Additive reflexive equivalence does not preserve ambient
extension-closure, and the maximum intrinsic exact structure can differ
from the inherited one (claim 35). Submodule closure or suitable
ambient exact data can recover the Morita class (claims 36–37).

### Representative posets and the resolved lattice question

P(E) always has its greatest member and binary joins. A meet exists exactly
when the literal intersection is a representative, with finite presentation
or approximation providing the test (claim 5). In a class containing
a finite-dimensional algebra, the finite representatives always form the
lattice of finite subsets of the optional indecomposables. If the completion
is finite, the entire poset is finite Boolean (claim 9).

On algebra Morita classes, [A]≤ref[B] means that some reflexive equivalence
sends proj A into proj B. This is a partial order on semiperfect rings,
including finite algebras over complete local bases. For arbitrary rings
it is a preorder with common upper bounds inside each reflexive equivalence
class; common upper bounds can be chosen semiperfect when both input rings
are semiperfect. Antisymmetry fails for arbitrary Q-algebras (claim 78). The witness
uses endomorphism rings of infinite sums of Kronecker modules. This does
not affect the inclusion poset of subcategories of a fixed completion.

For E=mod B, the full categorical poset is a lattice exactly when B is
representation-finite. The same finiteness equivalence holds for ref A
under submodule closure (claims 38, 40). With the indicated
almost-split and coherence hypotheses, a lattice must be Boolean; the
dualizing case reduces to functorial finiteness of every additive
subcategory (claims 39–40). Radical, Gabriel–Roiter and stable-Hom
criteria constrain the still-open dualizing refinement
(claims 41–43).

The unrestricted lattice–finiteness conjecture is refuted over every field
by the seven-dimensional exterior triangular algebra: ref A has infinite
type and P(ref A) is complete Boolean (claim 47). The proof uses
stable-category approximation and a general triangular-algebra reflexivity
formula (claims 44–45). A contrasting tensor-product family
has no lattice (claim 46). These distinguish genuine mechanisms;
finite computational audits have only their recorded corroborative scope.

The commutative triangular presentation has a lattice exactly in
characteristic two (claim 48). The all-field result uses the exterior
relation xy+yx=0. The completed [campaign contract](CAMPAIGN.md) retains
the original target, witness and independence conditions.

### Rings and orders

General additive completion and common enlargement survive, but automatic
finite adjoining needs the stated finite-presentation hypotheses. For a
complete normal local domain R, minimal representatives in ref R are the
additive closures of indecomposable reflexives. Leastness is equivalent to
R being regular of dimension at most two; uniqueness of the minimal Morita
class is instead controlled by rank-one indecomposables (claim 49).

| Setting | Established boundary |
|---|---|
| General module-finite algebras over a complete DVR | Closed and generic simple tests classify passing corners; minima exist, but uniqueness can fail (claims 51, 54) |
| Henselian Noetherian local base, abelian reflexive categories at every nonmaximal localization | Canonical least categorical representative, generated by a finite algebra; includes Artin algebras and classical DVR orders (claim 52) |
| Reflexive orders over a normal domain | Height-one localization detects passing corners (claim 53) |
| Free central orders in dimension at least two | Leastness can fail with split central simple generic fiber and hereditary height-one localizations, even for isolated surface orders (claim 54) |
| Azumaya algebras over complete regular local rings | Morita rigidity within free algebra representatives (claim 55) |
| Coherent rings with torsionless modules reflexive | Projectives form the least compatible representative (claim 56) |

In claim 52 the localization hypothesis forces dim(R/ann_R Λ)≤1,
so no separate dimension bound is needed. Leastness holds among all compatible
R-linear additive representatives, including those without an additive generator.
It is vacuous over an Artinian
local base and excludes faithful examples over bases of dimension at least two.
Semiperfectness guarantees minimal existence, not uniqueness (claim 53).
The finite-dimensional simple degree-0,1 test is not a universal ring test:
constant power-series families have shifted degrees, while general DVR
algebras require both closed and generic information (claims 50–51).
For orders, isolated singularity means gl.dim Λ_p=dim R_p away from the
closed point; it does not mean semisimplicity at every nonmaximal localization.

### Higher and modified completions

The assignments Ψ_{p,q} retain idempotence, absorption, maxima and common
preserving enlargements (claims 1, 4). Arbitrary finite adjoining
of a selected object is a separate condition. Degree-tested corner-operation
relations have minima but need not describe the adjacent torsionfree
categories (claims 57–59). Transport and graph/support tests give
the current tools for TF₃; abelian classes have canonical minima, while
the general TF₃ minimum question remains open (claims 60–62).
Symmetric higher completions already have classes with no least member
(claim 65). Bimodule and GP comparisons explain further recovery
ambiguities without defining the requested algebra-only operation
(claims 63–64).

Perfection, derived generation and kernel–cokernel generation supply
other intrinsic completions. Their domains and enlargement properties
differ, and each has examples without a least representative
(claims 66–75). Fixed and conditional finite adjoining instead
give uniform intermediate equivalences with canonical extrema on all
finite-dimensional algebras. Conditional adjoining disproves necessity of
a selection depending only on the reflexive minimum
(claims 76–77). A classification of all such uniform rules is open.

## Current opportunities

These are available questions, not an assigned sequence of campaigns.

- **Ref-rigidity:** structural ways to certify generation of all almost
  split sequences in claim 83 without generation of all short exact
  sequences. The decision obstruction of claim 80 applies.
- **Lattice refinements:** decide whether dualizing or coherent reflexive
  completions of finite-dimensional algebras must have finite type when
  P(E) is a lattice. The known infinite Boolean witness lacks weak kernels;
  claims 40–43 provide concrete restrictions in the dualizing case.
- **Categorical recognition:** effective criteria for finite injective
  support and the equality ref_lf C=ref_fp C; characterize leastness in
  classes without algebra representatives, beyond the existing positive
  conditions and nilpotent-module obstruction. Whether functorial finiteness
  alone makes C⊆U⊆ref_fp C a preserving enlargement on the Hom-finite
  domain remains unresolved without the coherent-completion hypothesis;
  claim 28's finite-generation example does not refute this stronger claim.
- **Orders:** identify additional hypotheses forcing leastness beyond the
  one-dimensional theorem. The isolated-singularity condition in dimensions
  at least three is not decided by the surface-order construction.
- **TF₃:** determine whether the forced intersection in claim 62
  always detects every required Ext¹ support, or obtain a genuine unpointed
  failure of leastness. A failed corner intersection alone is insufficient.
- **Uniform operations:** characterize fixed and conditional adjoining and
  extend the finite-type derived-generation theorem. The recorded questions
  about maximal-exact restriction and independent minimum reconstruction
  remain alternatives, without separate campaign authorization.

## Evidence boundaries

The catalog gives the status and exact scope of each retained result; agent
proofs have not thereby become owner-checked, and priority in the literature
is not established by derivability or by recording a theorem. Existing dated
notes preserve proofs, examples, route history and their historical claim
numbers. Current catalog coordinates and dependencies are in [CLAIMS.md](CLAIMS.md).
