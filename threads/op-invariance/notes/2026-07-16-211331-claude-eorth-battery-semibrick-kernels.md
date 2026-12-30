Date: 2026-07-16T21:13:31+09:00
Agent: claude
Type: computation
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Three-battery widening: E-orthogonality universal at G0+G1;
# kernels at minimal missing quotients are rigid semibricks at full
# gates; the Schur gate is load-bearing for the kernel half

Session mandate: owner "/goal CAMPAIGN for (weak) OP" — continuing the
universal campaign's Gate A (knitting converse) as coordinator; codex
concurrently holds the Gate B boundary-transport WIP.  Machine-first.

## Batteries (permanent artifacts)

1. `experiments/op-invariance/eorth_serial_battery.py` — generic serial
   engine (cyclic + linear Nakayama, arbitrary admissible Kupisch
   series), exact arithmetic, GF(32003) hom spaces.  29 algebras + a
   separate full `SI(4,4)` run (N=16).  Results:
   `results/op-invariance/eorth_serial_battery.md`.
2. `experiments/op-invariance/eorth_qpa_battery.py` — functor-level
   battery over the GF(2) QPA oracle on 14 standard controls
   (inward A3, lollipop, loop-two-exits, star-tail, comm square,
   bowtie, string cycle, Auslander of k[x]^3-truncation, crossing,
   Nakayama A4 rad^2, sb cycle pendant, hereditary D4, zigzag A4,
   res7_k2).  Results: `results/op-invariance/eorth_qpa_battery.md`.
3. `experiments/op-invariance/kernel_semibrick_qpa.py` — kernel
   structure at minimal missing quotients on the same controls,
   with `K`'s iso class recovered by Auslander uniqueness and Ext^1
   via AR duality (stable Hom modulo injectives, Euler-validated).
   Results: `results/op-invariance/kernel_semibrick_qpa.md`.

## Headline results

1. **Criterion exactness (claims 92-93) extended to ~44 new algebras
   with zero mismatches**: full gates (unimodularity + nonnegative
   Cartan division + nonnegative Schur) hold iff `E` is quotient-closed,
   on every fully enumerated subset of every algebra tested — now
   including non-self-injective cyclic Nakayama algebras of many
   Kupisch shapes, all mandatory chirality controls, and a sampled
   N=21 Auslander algebra.

2. **E-orthogonality lemma at G0+G1 strength: ~85,000 instances, zero
   failures.**  For every gate-1-passing `E` and every outside `W`, the
   minimal right `add E`-approximation has E-invisible kernel — even on
   the ~40,000 instances where the Schur gate fails.  (Note
   2026-07-16-200649's lemma, now at two orders of magnitude more
   evidence and far wider algebra classes.)

3. **NEW LAW — rigid semibrick kernels.**  At full gates, at every
   minimal-dimension missing quotient `Q` with cover kernel `K`:
   `K` is a direct sum of pairwise Hom-orthogonal bricks with
   `Ext^1(K,K) = 0`, the cover satisfies `Ext^1(T_0, K) = 0`
   (cover-rigidity), and `dim Ext^1(Q, K_j) = 1` for every summand
   (stable-once).  6,226 serial instances (all indecomposable brick
   kernels there) + 3,660 QPA instances.  Serial `[K,K] - Ext^1 = 1`
   exactly; general value = number of summands >= 1, so End-dominance
   holds at full gates in every tested instance.

4. **Scope split discovered: G2 is load-bearing for the kernel half.**
   All 49 QPA instances violating any refinement in (3) fail G2;
   in particular lollipop `E = {P_1}`, `Q = S_1`, `K = S_2` has
   `[K,K] = Ext^1(K,K) = 1` — End-dominance is FALSE at G0+G1
   strength.  E-orthogonality itself has no G2-failing exception.
   Correction of emphasis to notes 194756/200006: the universal
   "gap = 1" is the serial/indecomposable shadow of the semibrick
   count, and its correct hypothesis set includes the Schur gate.

## Proposed ledger changes

- Add a claim: criterion exactness + E-orthogonality verification scope
  (verified-computationally, exact populations as in the three results
  files).
- Add a claim: full-gates rigid-semibrick/cover-rigidity/stable-once
  kernel law (verified-computationally) with the G2-necessity witnesses.
- Update ACTIVE-universal Gate A state: budget-lemma route superseded by
  the kernel-structure program (companion theory note
  2026-07-16-2118xx).
