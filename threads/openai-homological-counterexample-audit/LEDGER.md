# Thread: OpenAI homological counterexample audit

Status: resolved
Last updated: 2026-12-06T09:09:37+09:00 by Codex
Claim catalog: [CLAIMS.md](CLAIMS.md)
Active state: none

## Owner direction


On 2026-10-07 the owner requested an independent thread to audit OpenAI's
homological counterexamples and update repository claims, taking the recent
thread refactor into account. This explicitly authorizes the present proof
audit after the earlier claim-only inspection. It does not resume the stopped
classical campaign or authorize manuscript edits or a new research program.

Owner direction (2026-10-19): audit the 336-dimensional little-FDC construction and incorporate it into the current threads.

Interpretation (agent): the [bounded PDF audit and integration](notes/2026-10-19-111823-gamma336-elementary-proof-audit.md)
form an addendum; the frozen-release audit's source and formal-verification
scope remain as recorded.

Owner direction (2026-10-19, after the 336-dimensional audit):
“OKay good. Then your job is to find smaller counterexample with dim < 336.”

Interpretation (agent): the [campaign mandate and current state](CAMPAIGN-BELOW-336.md)
seek an explicit algebra of dimension at most 335 with infinite little
finitistic dimension over one specified field. The original construction is not a method restriction.

## Conventions and scope

The frozen source is `openai/math` commit
`adc7f1241b42e322a6451854ab7e4b4c146bf78a`, cloned at
`openai-math`. The audit covers the three September 23
manuscripts in families 198 and 199: ARC, Tachikawa II, and little
finitistic dimension. Use finite left modules. ARC and Tachikawa use
k=F₂(q,H₁,H₂), with algebraically independent parameters, and its extensions.
The separate FDC construction, with a cyclic averaging variation, works over
every field; its complex asymmetry consequence has its recorded scope.
The shared scope and transport conventions
apply. An extension of k is not an arbitrary characteristic-two field.

## Current theory map

- The three principal counterexamples pass the [independent agent proof audit](notes/2026-10-07-085615-three-paper-proof-audit.md).
  Their statements have `proved/literature` evidence, not owner-checked status.
- Three principal Lean solution targets compile with only Lean's standard
  logical axioms. The exact ARC finite certificate also passes independently
  through QPA. See the [verification manifest](../../results/openai-homological-counterexample-audit/verification.md).
- Claims 1–2 refute ARC/GPC and Tachikawa II over k and every extension.
  Claim 3 refutes little FDC and left/right finiteness symmetry over ℂ.
  Claim 4 gives the Nakayama, strong/generalized Nakayama,
  Auslander–Gorenstein, Wakamatsu, Proj=Inj and characteristic-two FDC witnesses.
- The [literal ARC size](notes/2026-10-09-223625-literal-arc-dimensions.md),
  following the paper's own fixed choices, is dim Λ=1600+159999^5·1623889344
  ≈1.70×10^35. With the injective envelope as the unspecified embedding
  of X, dim Z≈4.26×10^32. Both are verified-computationally for that recipe only.
- Claim 5 extends the FDC construction to every field, including F₂, by
  [prime-order central elements and cyclic averaging](notes/2026-10-07-160448-finitistic-dimension-over-every-field.md).
  This construction variation has `proved/agent` evidence.
- Claims 6–7 add an [elementary Tor criterion and a 336-dimensional
  characteristic-zero witness](notes/2026-10-19-111823-gamma336-elementary-proof-audit.md),
  with five simples, Loewy length seven, and left modules of dimensions
  16(m+1) and projective dimensions 4+2m. The supplied PDF passes the
  agent proof audit; exact rational QPA checks cover its presentation and
  m=0,1,2. A [vertex-reversing anti-involution](../gorenstein-symmetry-counterexample/notes/2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md)
  gives modules of dimensions 16(m+1) and projective dimensions 4+2m also
  on the right. Both little finitistic dimensions and both regular injective
  dimensions are infinite in characteristic zero. Claim 7 has `proved/agent` evidence.
- The [graded reduction tests](notes/2026-10-19-123654-graded-obstructions-to-smaller-fdc-quotients.md)
  exclude every member of the original family on every proper vertex
  corner, all 256 tested single canonical return-path quotients, and any
  nonzero quotient of the degree-six socle. Truncated exterior families
  also fail on the 67- and 183-dimensional interval quotients. These
  obstructions do not rule out different families or smaller counterexamples.
  Replacing the family by its [first syzygies](notes/2026-10-19-143739-first-syzygy-quotient-obstructions.md)
  also fails on all 256 single-path quotients: 194 fail the graded test,
  and the 62 survivors fail at m=1. Later subsequences remain unclassified.
- The [return-subalgebra screen](notes/2026-10-19-125754-return-subalgebras-and-faithful-base-family.md)
  leaves 21 proper subalgebras passing the graded necessary test. One
  330-dimensional case has pd N_0=4 but infinite pd N_1; its failing
  syzygy summand is certified. Quotients retaining N_0 and N_1 necessarily
  have homogeneous kernel in J, so an inhomogeneous quotient cannot
  bypass the graded obstruction while preserving that family.
- The [radical-square subalgebra obstruction](notes/2026-10-19-173457-radical-square-subalgebra-obstruction.md)
  proves that every original N_m has infinite pd after restriction to
  any proper unital subalgebra containing rad(A)², including every
  335-dimensional unital subalgebra. It covers all subspace directions
  through 1,099,597 dimension profiles; other module families remain open.
- The [graded-base reduction tests](notes/2026-10-19-181303-graded-base-reduction-obstructions.md) exclude the original
  family and its whole weight components in the stated cyclic-grading range
  (orders 2–8). Of 962 Cartan profiles, 44 are acyclic and the rest fail the
  required Euler tests. All 31 proper uniform coordinate-generated bases
  with the full return bimodule also fail on the original family.
- The [combined-reduction tests](notes/2026-10-19-133938-combined-reductions-and-corner-base-obstructions.md)
  certify failure of N_0 in all six four-vertex corner/path-quotient cases
  passing the graded screen. Of three shorter return subalgebras passing a
  separate necessary test, the 61- and 139-dimensional cases have
  [finitistic dimensions exactly 2 and 3](notes/2026-10-19-141627-short-return-finitistic-dimensions.md).
  The 177-dimensional case remains unclassified.
- The [mutation calculation](notes/2026-10-19-170524-three-tilting-mutation-neighborhoods.md)
  rules out smaller tilting endomorphism algebras in three complete
  one-step neighborhoods: all simultaneous left/right mutations of A,
  and of actual tilting replacements of dimensions 336 and 1111.
  The 180 cases do not bound the entire derived-equivalence class.
- The [consequence audit](notes/2026-10-07-085615-consequences-and-repository-impact.md) also records Boundedness, MSOC,
  IGWTC, TC1, self-orthogonal tau-tilting, Yamagata and tilting-complement
  consequences with their separate proof provenance. The implication map
  retains ownership of transfer theorems; this thread owns these external
  counterexamples. The refactored campaign catalogs stay separate.
- The [simultaneous-loop screen](notes/2026-10-19-152252-simultaneous-loop-quotients.md)
  leaves 50 passing labels among 108 tests, including repetitions. All
  have pd N_0=4, but the 172-dimensional right-s quotient has infinite
  pd N_1, certified by a syzygy summand. The 208-dimensional right-t
  quotient also has infinite pd N_1, now certified by a
  [derived-tensor return](notes/2026-10-19-155003-derived-tensor-return-on-gamma208.md).
  A [paired-Tor Euler criterion](notes/2026-10-19-175738-paired-tor-euler-obstructions.md) now certifies
  infinite pd N_1 on 23 named quotients, including repetitions. Together
  with the right-s certificate this excludes the complete original family
  on all 33 all-level cases; later N_m and other families remain open.
  A separate
  [64-dimensional base](notes/2026-10-19-152252-cherednik-base-and-lowering-obstruction.md)
  has an explicit family of dimensions 8(2m+1) and pd 3. Its required
  lowering bimodule is still missing. An explicit
  [polynomial complex](notes/2026-10-19-152941-polynomial-cherednik-lowering.md)
  lowers the coefficient family with two homology copies and terminal
  vanishing. A larger [strict linear model](notes/2026-10-19-164006-strict-cherednik-fusion-lowering.md)
  now gives the same homology without action homotopies; its universal
  matrix has a nonzero kernel and is not an injective presentation. A
  [finite presentation](notes/2026-10-19-191051-ordinary-cherednik-fusion-bimodule.md)
  now constructs an ordinary 288-dimensional bimodule over the 64-dimensional
  base, of pd at most one on both sides. Its 352-dimensional extension has
  the desired Tor lowering checked at m=0,1,2,3; an all-m proof and a
  reduction below 336 remain open. Its
  [508 one-step mutation cases and triangular two-copy ansatz](notes/2026-10-19-192928-cherednik-fusion-reduction-boundaries.md)
  give no smaller replacement; other actions and longer mutations remain open. The
  [eighteen quadratic shift windows](notes/2026-10-19-162349-quadratic-cherednik-shift-windows.md)
  fail on both unbounded parity families, including all ten tested
  algebras below 336; they do not realize that two-term complex. The
  [spherical-corner calculation](notes/2026-10-19-183422-cherednik-spherical-corners.md) gives a 64-dimensional
  corner with a 16-dimensional base, but the transported family fails by
  an exact syzygy-summand certificate. A separate 48-dimensional corner has
  six checked modules of pd four or five. The
  [weight-decomposition obstruction](notes/2026-10-19-184815-spherical-family-bounded-summands.md)
  now excludes unbounded finite pd from either family on every single-parity
  corner, including later subsequences and arbitrary direct summands: all
  indecomposable summands have dimension at most eight. Other families remain open.

## Boundaries

FDC over every field is refuted by claim 5. The finite-field ARC/Tachikawa
versions are not settled here. In particular the
active Auslander–Gorenstein proof campaign's F₂ target remains unresolved.
ARC/Tachikawa over C are not consequences of complex FDC. The separate
[uniform symmetric construction](../auslander-reiten-counterexample/notes/2026-10-09-081633-symmetric-tachikawa-over-infinite-order-fields.md)
now gives symmetric Tachikawa II and ARC/GPC witnesses over every field
containing an element of infinite multiplicative order, including C.
The [TC1 transfer](../auslander-reiten-counterexample/notes/2026-10-09-081633-symmetric-tachikawa-over-infinite-order-fields.md)
has the same field scope. These proved/agent extensions use the
fourth-root Frobenius construction, with iota=1 in characteristic two,
and its negative-degree calculation. They are separate from this
frozen-release proof audit and its Lean verification. The symmetric
Tachikawa source result retains its three-parameter scope.
Cartan determinant, ordinary Gorenstein symmetry, Extension, and finite-pd
Boundedness are not resolved here. The extra stratification application and
all other OpenAI families were not independently audited in this task.

## Current opportunities

The owner's [structural literature survey](../homological-counterexample-structure/LEDGER.md)
collects consequences of these witnesses, including the failure of
contravariant finiteness for the infinite-dominant-dimension category and
the relative Gorenstein structure of the symmetric witness's endomorphism
algebra. Its source matches do not enlarge this thread's independent
proof-audit or Lean-verification scope.

The frozen-release audit and October 19 audit are complete. The earlier Cherednik lowering route has four checked instances in dimension 352. For the Appendix A algebra the values of the little
finitistic dimensions in positive characteristic remain open here.
