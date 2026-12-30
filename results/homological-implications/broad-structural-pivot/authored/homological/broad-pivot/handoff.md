# Bounded broad-target screen after the owner's DFI pivot

Author: /root/homological_candidates, 2026-09-27.
No canonical edits, no mathematical audit, no new external target source.
DFI work stopped immediately at the owner's pivot. Its last authored note is
`../cn-no-incoming-odd-core.md`; the opposite-reflector composition was still
assigned separately and is not presumed complete.

## Eligible-looking recorded questions, neither resolved here

1. **AUS-010, representation dimension of corners.** Exact record:
   `threads/auslander-questions/QUESTIONS.md`, AUS-010; status dossier
   `status/AUS-010.md`. Original question: for projective or injective M,
   must repdim End_A(M) <= repdim A? Original locator AUS-F093, PDF p.69,
   question(a). The dossier reports the representation-finite case proved
   and no general settlement checked. The separate Auslander pool currently
   owns AUS-014; its ledger does not allocate AUS-010. No new current
   literature query was run in this bounded pass, so freshness remains to
   be checked before a serious allocation.

   Concrete negative route considered: take a Dynkin preprojective algebra
   of representation dimension three and find an idempotent corner with a
   proven representation-dimension lower bound at least four. This would
   resolve the exact general corner question with one finite-dimensional
   example. A lower-bound device such as an Oppermann lattice is required;
   a large module family or large global dimension alone is insufficient.

   The smallest symbolic test does not work. For the central idempotent of
   the D4 preprojective algebra, the three length-two return paths x,y,z
   satisfy x+y+z=0 and x^2=y^2=z^2=0. Eliminating z gives the two-generator
   exterior algebra (in characteristic two, the square-zero commutative
   complete intersection). Its representation dimension is three, hence
   it gives equality rather than a violation. Larger Dynkin stars still
   have only two minimal central return generators after the preprojective
   relation, so they do not immediately yield a codimension-three exterior
   algebra. This is a route obstruction, not a theorem excluding larger
   or multi-idempotent corners. No QPA census was launched.

2. **FDA23-045, bounded finite global dimensions in a fixed derived class.**
   Exact record: `threads/fd-atlas-problem-resolution/QUESTIONS.md`,
   FDA23-045; status dossier `status/FDA23-045.md`. For a fixed
   finite-global-dimension algebra A, is the set of finite global
   dimensions in its derived-equivalence class bounded? The owning
   standalone Atlas campaign currently has FDA23-061, not FDA23-045.
   Prior union diagnostics include 851 mutation nodes and a separate
   incomplete two-term beam. These finite searches cannot prove boundedness
   and were not repeated.

   A negative construction would require one fixed derived class and an
   explicit unbounded family of ordinary endomorphism algebras of tilting
   complexes. Changing the initial algebra or merely increasing tilting
   amplitude does not answer the question. The recorded quadratic monomial
   bound rules out that subclass. Directed n-simple algebras also have
   global dimension at most n-1, so a viable family must leave that class
   as well. No new growing mutation recurrence was found in this pass.

## Important excluded source alias

The broad Auslander--Gorenstein survey conjecture at
`references/items/arxiv/2508.19079v1/source/main.tex`, lines409--413,
label `conj::AGiffARbijwelldef`, is NOT an eligible new target.
It asks whether a well-defined bijective last-projective-term map on
indecomposable injectives characterizes Auslander--Gorenstein algebras.
Root identified its exact existing full literature closure in
`threads/ar-map-characterization-paper-review/LEDGER.md`, R1, by
arXiv2608.03856v1 over arbitrary fields. The settled-conjecture index lists
that later-paper identifier. The survey identifier must be treated as an
alias of the same closed conjecture. No proof of the closing paper was
inspected or rechecked, and no computational search on this target began.

## Computation / repository state

The QPA preflight passed: `uv run python tools/research_preflight.py --profile qpa`,
qpa-rust0.1.0, exact GF(5) smoke fixture. It was preparatory only; there is
no new algebra/module computation or certificate in this pivot. All files
produced here are scratch, and no new data/ output or commit was made.

Neither question is claimed solved, nor is either current literature status
certified by this bounded internal screen. The most concrete unused attack
is AUS-010 through a higher-complexity preprojective corner, but there is not
yet a candidate with the required lower bound.
