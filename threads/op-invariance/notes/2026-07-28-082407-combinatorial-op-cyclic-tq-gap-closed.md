# Combinatorial OP: the uniform conjecture at translation-quiver level

Date: 2026-07-28T08:24:07+09:00
Agent: claude
Thread: op-invariance
Depends on:
`2026-07-28-081147-uniform-coefficient-reentry-killed-balance-inversion.md`,
`2026-07-13-0153-codex-synthetic-translation-quiver-axiom-correction.md`,
`2026-07-13-0255-codex-genuine-tq-orbit-class-and-q5-audit.md`.
Artifacts: `experiments/op-invariance/cyclic_tq_ladder_profile_reversal.py`,
`data/op-invariance/cyclic_tq_ladder_profile_reversal.json`,
`results/op-invariance/cyclic_tq_ladder_profile_reversal.md`.

## 1. The uniform conjecture

**Conjecture (TQ-OP).**  Let `Gamma` be a finite multiplicity-free
loop-free translation quiver: an injective partial map `tau` (fixed
points allowed) with translation incidence `mult(y -> x) =
mult(tau x -> y)` at every nonprojective `x`.  For `D` a set of
vertices, call `D` deletable when every factor ladder starting in `D`
(Theorem L recursion, `notes/2026-07-12-1725`) meets a projective of
`D` at some finite stage; a ladder that never does — including one
that cycles forever — makes `D` non-deletable.  Then the profile
`LP(Gamma; q) = sum_(D deletable) q^(n - |D|)` is invariant under
reversal of `Gamma`.

By Theorem L, the AR quiver of a basic representation-finite algebra
over an algebraically closed field satisfies `LP(Gamma_A;q) =
R_Q(A;q)` and `LP(Gamma_A^rev;q) = R_S(A;q)`, with all ladders
terminating (Iyama).  So TQ-OP implies full graded OP.  This is the
uniform statement the owner asked for: one identity, all coefficient
levels, containing the representation-directed case, no covering
theory.

## 2. The cyclic gap is closed (new evidence)

Prior evidence was acyclic-only (2026-07-13-0255: exhaustive 184,610
connected acyclic incidence presentations through `n = 6`, knitted and
random scopes; the 68 old asymmetric witnesses all violated
translation incidence and were struck by the 0153 correction).
Cyclic genuine TQs were never tested at profile level.  Now:

- **Exhaustive `n = 4`**: 18,487 labeled mult-free loop-free
  incidence TQs; 13,745 connected with a directed cycle, of which
  3,690 contain a `tau`-fixed vertex; ladder cap 5,000.
  **Zero asymmetric profiles.**
- **Random `n = 5`** (seed 20260728): 4,000 connected cyclic TQs
  (1,557 with `tau`-fixed vertices), cap 2,000.
  **Zero asymmetric.**
- The explicit six-vertex cyclic TQ of 0255 Section 5 — the one that
  REFUTES the pure-TQ `q5` diagonal equality — has symmetric full
  profile `[0,1,2,3,3,2,1]`.

Two sharpenings:

1. **The convention is load-bearing.**  Counting non-terminating
   deleted sets as deletable BREAKS symmetry (32 of 391 capped
   quivers at `n = 4`, 169 of 1,205 at `n = 5`); the non-terminating
   sets are not reversal-paired.  Only the faithful semantics above
   is invariant.  On AR quivers the two conventions coincide.
2. **The mechanism needs less than the corank-four proof uses.**
   Many symmetric cyclic TQs violate CBHR (transitive triangles),
   the 2-cycle lemmas, and projective coverage — the realizability
   facts on which the corank-four death classification rests.  And
   the six-vertex control shows a corank-four-proof-internal quantity
   (`M5` diagonal) that is NOT TQ-invariant although the profile is.
   So the true uniform mechanism must use translation incidence
   essentially alone, and must not proceed through the classified
   local currents.

## 3. Reduction structure at TQ level

The killed-balance decomposition is already pure TQ combinatorics:
rooted/corooted `k`-set balance holds on every translation quiver by
inclusion-exclusion plus mesh rotation (`N^-(W) = N^+(tau W)` IS
translation incidence).  Hence TQ-OP is equivalent to killed balance
`K_k(Q) = K_k(S)` on every translation quiver at every `k` — with
non-termination counted as killed.

## 4. Proof directions (next)

1. **tau-twisted death involution.**  Find an involution on pairs
   (deleted set, death certificate) exchanging forward and reversed
   ladders, using only translation incidence — the uniform analogue
   of mesh rotation one level up.  The directed case must degenerate
   to Bruhat-interval inversion `u -> u^(-1)`.
2. **Linear route.**  The mesh-reciprocity track
   (`2026-07-16-115905`, `Q_num(K^(-1)) = Q_num(K^(-T))`, exhaustive
   through `n = 5`) has the same reversal structure on the same
   objects; determine whether LP is an evaluation of mesh-matrix
   data, which would merge the two conjectures.
3. **TQ surgery induction.**  One-point extension/coextension and
   wall-vertex removal on translation quivers; compute how LP
   transforms and whether reversal-compatibility can be pushed
   through the induction.  Cyclic parts have no knitting order, so
   the induction must handle stable tubes directly or reduce them.

## 5. Scope caveats

Valued arrows / multiplicity >= 2 are untested beyond the old acyclic
mult-2 sweep; the cap is an approximation of the never-meets
semantics; all counts are labeled presentations, not isomorphism
classes.  Evidence, not a theorem.
