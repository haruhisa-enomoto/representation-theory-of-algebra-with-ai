# Thread: residual-cambrian

Status: parked
Active mode: none
Last updated: 2026-07-20T11:23:59+09:00 by codex
Claim catalog: CLAIMS.md
Active state: none

## Owner direction

Parked by the owner on 2026-07-10 20:57 JST. The completed core laws,
intersection theorem, serial copoint theorem, and branching counterexample
remain useful examples, but the radical-square-zero/one-internal-vertex
cluster theorem is too narrow for a main target unless it becomes an immediate
lemma in a general construction. Do not resume without owner direction, and
do not extend the closed Nakayama or radical-square-zero sweeps.

## Conventions
- Right modules over an algebraically closed field; exact machine checks over GF(2)/GF(3) via QPA.
- For quotient-closed additive `C`: `partial(C) = add{X/Tr_C(X) : X in mod A}`. For submodule-closed `D`: `nabla(D) = add{r_D(X)}`, `r_D(X) = intersection of kernels of all maps X -> D`. Both are computable from one additive generator G: `partial(C)=add(G/t_C(G))`, `nabla(D)=add(r_D(G))`.
- Core maps: `P = nabla ∘ partial` (on quotient-closed classes), `Q = partial ∘ nabla` (on submodule-closed classes). "Deflation" = `P(C) ⊆ C`, `Q(D) ⊆ D`; "idempotence" = `P²=P`, `Q²=Q`; "absorption" = the stronger (refuted) `partial∘P = partial`, `nabla∘Q = nabla`.
- ORT dictionary (Oppermann–Reiten–Thomas, `references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/arxiv_2014-01-10.tex`): `C_w` = quotient-closed class of `w` in the Weyl group, sink-first compatible Coxeter element `c`, RIGHT weak order (left weak order produces fake failures), `F_v` = the inversion-module set of the c-sortable `v` (NOT Hom-perp of `C_v`).
- Nakayama interval coordinates: indecomposable = half-open interval `[i,e)`; class reach `R(i)=i+a_i`; projective cap `p(i)=i+c_i` (Kupisch).
- Separated quiver `Q^s` for `A=kQ/J²`: source copy `v+`, sink copy `v-`, arrow `u+ -> v-` per arrow `u -> v`; `B=kQ^s` hereditary Dynkin when A rep-finite; `Sat` = pair-saturation of the two simple copies.
- Legacy memo numbers 306--325 are forked in `archive/2026-07-11-structural-reset/agents/codex/CODEX.md` and collide with another lineage. Never resolve or cite them by number; the relevant sources are cited by full filename in the durable rows below.
- Hybrid computation convention (owner-requested, in force from the copoint work onward): QPA certifies module/Hom/Ext/Fac/residual primitives once and emits cached payloads; Python/Rust does closure and copoint processing. Earlier scripts in this thread predate the convention and are QPA- or pure-Python-exact as noted per row.

## Current theory map

For hereditary simply-laced Dynkin algebras, the trace/reject residuals realize
the Cambrian projection and its paired fiber reciprocity. Beyond hereditary
type, absorption fails, but the weaker core laws are proved for all split
Nakayama and all representation-finite radical-square-zero algebras. Their
fixed cores form intersection-closed skeletons with exact serial enumerators;
the persistent-witness criterion is the reusable mechanism. General core
idempotence and general intersection closure remain open. Residual fiber data
do not refine OP, and nonclassical stable residual pairs are not pretorsion
theories.

## Durable claims

Exact statements, statuses, and evidence for 21 stable claim IDs are in
[`CLAIMS.md`](CLAIMS.md). Historical references to a ledger row mean the
claim with that ID in the catalog.

## Current opportunities

Thread is parked. These are re-entry coordinates only, not an active queue.

| ID | Parked question | Current leverage | Re-entry discriminator |
|---|---|---|---|
| P1 | General residual core conjecture (row 18) | Persistent witnesses (row 11) and projective-overlap descent (row 13). | A proof beyond Nakayama/rad²-zero or a certified counterexample. |
| P2 | General intersection closure (row 20) | Proven in the two main families and positive in completed audits. | A structural closure argument independent of monotonicity. |
| P3 | Stable-skeleton structure | Exact type-A enumerators/copoints and the D4 branching counterexample. | A replacement for accessibility and anti-exchange. |
| P4 | Root-cluster hypergraph (row 19) | Ext-protection transversals explain two examples. | Owner approval and a genuinely general construction. |
| P5 | Hereditary extensions | Cambrian projection is proved in simply-laced Dynkin type. | A species/non-simply-laced proof or a general torsion-free-image theorem. |

## Corrections and durable obstructions

- Absorption identities `partial nabla partial = partial`, `nabla partial nabla = nabla`: refuted; five-object cyclic Nakayama + infinite family + rad²-zero transitive triangle. `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1036-residual-absorption-counterexample.md`, `archive/2026-07-11-structural-reset/scripts/gap/residual_bridge_absorption_counterexample.g`, `results/residual_core_and_absorption.md`. Any general idempotence proof must NOT try to cancel the middle pair (`cec=c`, `ece=e` are false).
- Residual sizes as an OP refinement: the lollipop `k(1->2, x:2->2)/(ax,x³)` refutes paired residual-fiber equality, all core-size/excess aggregate refinements, and all six rank-preserving coordinate symmetries of the four-step residual square, although OP holds there. Do not force the residual theory and OP together outside hereditary type. `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1200-alternating-rejective-normalization.md`, `archive/2026-07-11-structural-reset/scripts/gap/residual_bridge_fiber_excess_test.g`, `data/residual_bridge_fiber_excess_test.txt`.
- Uniform positive-root copoint count beyond serial type A: refuted by the rad²-zero D4 outfork (9 ≠ 12). `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1930-rad2-copoint-root-counterexample.md`, `data/rad2_core_copoint_qpa.json`.
- Classifying fixed cores as pair-saturations of (admissible) hereditary torsion classes: false already for rad²-zero A2 (all 6 saturations arise, only 5 cores), even with the source-to-sink/admissibility condition; classification must retain extension support (Ext-protection). `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1600-rad2-residual-core-theorem.md` (final section "First convex-geometric follow-up: a false shortcut"), `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1545-rad2-paired-separated-reduction.md` (unrestricted-saturation overcount, 6 vs 5 for A2 and 18 vs 13 for rad²-zero A3).
- `Phi` = pair-saturation of the ordinary hereditary Cambrian projection: false already for A2 through its separated algebra. `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1545-rad2-paired-separated-reduction.md`.
- Monotone/Galois-connection picture of (partial, nabla): no monotonicity, no Galois connection (fails in A2); double residual is NOT the Cambrian projection w.r.t. subcategory inclusion (nonmonotone in A2; inclusion fibers of linear A3 not intervals). Use ORT Weyl coordinates. `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-0917-residual-cambrian-projection.md`.
- Torsion-lattice-meet or antitone-map proofs of intersection closure: canonical unsaturated torsion representatives and residual classes do not commute with/reverse intersection (exact rad²-zero A3 failures). `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1908-rad2-core-closure-system.md`.
- Individual Cambrian-fiber palindromy: false (alternating A3, profiles (1,1,2,1) vs (1,2,1,1)); the true statement is paired reciprocity (row 4). `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1010-residual-fiber-reciprocity.md`.
- Convention traps (reimplementation): naive intersection-truncation of the c-factorization is NOT `pi_down` (explicit failure at w=(2,4,3,1)); pairing left-descent scans with LEFT weak order produces fake failures; `F_v` is not Hom-perp of `C_v`. `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-cambrian-confirmed.md`, `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-0917-residual-cambrian-projection.md`.
- Interpreting nonclassical stable residual pairs as pretorsion theories: refuted by the residual-rigidity theorem (row 21) — fixed-point identities force ordinary torsion pairs; also the stable lollipop pair is not closed under extensions by its overlap. `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-2223-pretorsion-residual-rigidity.md`, `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-0917-residual-cambrian-projection.md`.
- Owner-declined sweeps: do not extend the bounded Nakayama sweep, run more rad²-zero sweeps, or replace the copoint target by more torsion-saturation counts — those scopes are closed (steering notes inside the "Independent residual/Cambrian track" section of `archive/2026-07-11-structural-reset/agents/codex/CURRENT-RESEARCH-DIRECTIONS.md`).
- Whole rad²-zero track: PARKED by owner 2026-07-10 20:57 JST; completed results stay as examples (same source).
