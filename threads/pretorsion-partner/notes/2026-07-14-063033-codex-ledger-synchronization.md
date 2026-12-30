Date: 2026-07-14T06:30:33+09:00
Agent: codex
Type: synthesis
Strand: canonical theory map
Related strands: partner forcing; global PT lattice; congruences; quotient functoriality; linear and Nakayama models

# Pretorsion-partner ledger synchronization

## Coverage and mandate

This migration covers the complete legacy ledger, all eighteen notes after the
legacy cutoff `2026-07-12-1353-codex-lattice-architecture-paper-handoff.md`,
and two durable linear-`A` theorems from the earlier scoped-update interval
which were never admitted to the ledger:
`2026-07-11-1850-claude-pair-criterion-genocchi.md` and
`2026-07-11-1920-claude-genocchi-identity-proof.md`.

The owner mandate is the active theory-development program recorded in
`2026-07-11-1548-claude-program-mandate.md` and standing research conventions.  The standing
exclusions remain binding: do not revive `phi psi phi = phi`, do not extend
the radical-square-zero enumeration merely for evidence, and do not pursue
the quiver-free CFY distributivity route.  Structural realization theory
stays here; class-wide counting questions now belong to `enumeration`, and
the structural theory of `L_I(A)` belongs to `image-closed`.

## Consolidated post-cutoff packages

1. **Global irreducibles.**  The boundary/section join-density theorem gives
   all completely join- and meet-irreducibles of `PT(A)`, and in finite type
   identifies them through point closures and copoints.  This is consolidated
   from `2026-07-12-1900-claude-global-irreducibles-theorem.md`.
2. **Intrinsic minimum partners.**  `phi(T)` and dually `psi(F)` are least
   fixpoints of trace-transfer plus relative-criticality forcing; the based
   version computes constrained minimum partners.  This consolidates
   `2026-07-12-1910-claude-intrinsic-phi-theorem.md` and the based-forcing
   refinement in `2026-07-12-2300-claude-global-semidistributivity.md`.
3. **Relative brick labels.**  The computational conjecture and its failed
   naive bijections in `2026-07-12-1930-claude-relative-brick-labels.md` are
   superseded by the proved unique minimal-length relative-brick label theorem
   in `2026-07-12-2010-claude-relative-brick-label-theorem.md`.  The converse
   “every relative brick labels a surviving class” remains refuted.
4. **Covers and congruences.**  Covers change exactly one coordinate and one
   middle indecomposable; their principal congruence is the canonical signed
   boundary congruence of that module.  Thus all join-irreducible congruences
   occur among `{theta_{+,M},theta_{-,M}}`, while injectivity and the general
   signed forcing order remain open.  This is the final lineage of the
   computation in `2026-07-12-2040-claude-pt-congruence-data.md`, Theorems
   C--E in `2026-07-12-2110-claude-cover-theory-congruence-anchoring.md`,
   Theorem F in `2026-07-12-2140-claude-canonical-prime-selection.md`, and
   the decoded data/conjectures in the 22:00 and 22:15 notes.
5. **Semidistributivity.**  The 23:00 and 23:30 partial results are superseded
   by `2026-07-13-0010-claude-sd-theorem-complete.md`: simple tops imply
   meet-semidistributivity and meet-semidistributivity forces `L_Q`
   distributive; dually for socles/joins.  Turning this into an equivalence
   with simple tops/socles uses the still-unchecked CFY distributivity leg and
   must retain that literature caveat.
6. **Quotient functoriality.**  The program fragments of the 00:40 note are
   superseded by Theorem Q in
   `2026-07-13-0110-claude-quotient-functoriality-theorem.md`: restriction to
   `A/I` is a surjective lattice homomorphism and gives annihilator, hence
   Loewy-length, monotonicity of signed forcing.  Equal-annihilator labels and
   the opposite-sign faithful pair remain the exact injectivity residue.
7. **Linear and Nakayama models.**  Self-duality, same-sign separation, and
   faithful reduction organize the conjectural congruence-uniform Genocchi
   lattice `PT(kA_n)`.  The pure-Python Nakayama model and its exact censuses
   verify the stated finite scopes; the radical-square-zero recurrence is
   verified through linear `n<=7` and cyclic `n<=5`, not proved.  The Coxeter
   dictionary has proved height monotonicity, bounded computational shoulder
   data, and unchecked ORT/Gabriel attribution legs.
8. **Recovered linear-`A` package.**  The explicit alpha/beta pair criterion
   is proved from the box theorem.  Its ORT permutation dictionary is only
   computationally verified in the stated finite scope.  The weighted sum
   formula and Gandhi recursion prove `#PT(kA_n)=B_{n+1}(1)`; identifying this
   with the unsigned Genocchi number uses classical literature which has not
   been exact-source checked locally.

## Intentionally note-only material

- Full decoded forcing tables, individual census tables, and solver-scale
  diagnostics remain in their notes and paired artifacts.
- The failed relative-brick bijections, naive shoulder rule outside linear
  type, and old `phi psi phi` identity are retained only as durable warnings,
  not parallel live claims.
- The Nakayama recurrence, affine-permutation model, general
  congruence-uniformity, and a slick inversion-pattern formulation are open
  opportunities, not theorems.
- Paper-writing suggestions in the notes do not authorize paper changes.

## Status conflicts and evidence debt

- CFY Theorems 4.4/4.7 remain unverified under the repo's exact-source rule;
  no claim is upgraded to `proved/literature` through them.
- ORT/Gabriel attributions in the Coxeter dictionary remain literature
  pointers pending exact source checks.
- The classical pistol/Gandhi-to-Genocchi identification is a literature
  pointer; the internal sum/Gandhi identity is `proved/agent`.
- The old handoff assertion `phi o psi o phi = phi` remains refuted by the
  stored A4/A5 certificates.

## Proposed ledger changes

- Migrate to the canonical metadata and section layout in `docs/LEDGERS.md`.
- Preserve durable IDs `0`--`45`, including `14a` and `14b`.
- Add consolidated IDs `46`--`55` for the recovered linear-`A` theorem,
  global irreducibles, forcing, relative bricks, covers/congruences,
  semidistributivity, quotient functoriality, signed forcing, Nakayama, and
  Coxeter packages.
- Replace the legacy frontier with owner-aligned opportunities and a program
  strand table; preserve every standing exclusion and evidence caveat.
