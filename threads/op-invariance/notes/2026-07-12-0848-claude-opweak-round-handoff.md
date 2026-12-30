Date: 2026-07-12 08:48 JST
Agent: claude
Type: handoff

# OP/weak-OP relaunch round: W1 exhausted, sequential conservation dead, commutative habitat opened

Round mandate: `2026-07-12-0940-claude-opweak-campaign-mandate.md` (solo, no
subagents by owner instruction; the 0940 stamp is an opaque campaign ID —
the mandate was filed first). Terminal target (unchanged from the 23:31
correction): prove OP or weak OP for ALL representation-finite algebras
over one stated field scope, or certify a counterexample. **This round did
not reach the terminal target.** Neither OP nor weak OP is claimed proved;
no counterexample was found. Durable outputs below.

## 1. Route W1 (ungraded-gap mechanisms) is exhausted

The relaunch hypothesis: some 2026-07-11 refutations kill only graded
refinements, leaving weak-OP-specific (q = 1) mechanisms alive.

- The lead candidate — the same-semibrick interval-fiber identity of
  `2026-07-11-1856-semibrick-extension-fiber-obstruction.md` — is refuted
  at q = 1 by hand: fiber counts 7 vs 5 over the all-simples semibrick of
  the hereditary A3 fork
  (`2026-07-12-0818-claude-ungraded-semibrick-and-window-nogo.md` §1).
- Registry audit of the other dead ends: projective flag counts (1617),
  boundary-annihilator nullity distributions (0010), torsion-fiber
  multisets and extreme-point sizes (1815), per-E line fibers at q = 1
  (1815), selected-bridge defects (1835; ±4 at q = 1), Hall augmentation
  and orthogonality-incidence (2127) — each is already a count-level
  refutation or has non-cancelling defects at q = 1. After this round no
  filed refutation is graded-only. W1 is closed.

## 2. Sequential conservation laws are dead (new certified no-go)

For partial assignments sigma, defect(sigma) = #(Q-closed extending sigma)
minus #(S-closed extending sigma) admits NO bounded suffix-window
compression along the QPA knitting order or its reversal on the
six-algebra battery (A3 fork/line/rad², D4 star, dual x³ lollipop,
crossing): the minimal window grows linearly with the branch level (max
level−window gap 4). Paired artifacts: `defect_window_probe_v1`
(experiments + data + results). Together with the linear-intertwiner
obstruction (1551/1553), every sequential/transfer-matrix proof shape for
weak OP is excluded in certified form: a surviving conservation law must
carry non-sequential (separator-tree or genuinely global) state.

## 3. New refute habitat: poset incidence algebras (commutative, non-monomial)

Every filed census is monomial/special-biserial/Nakayama/rad²/Brauer/
tilted-D4 flavored. This round opened the maximally commutative habitat:
incidence algebras kP of connected non-self-dual posets (one per dual
pair, since A^op(kP) = k(P^op); self-dual posets are OP-trivial;
forest-Hasse posets excluded as hereditary), over GF(2).

Complete designed scope 4 ≤ |P| ≤ 6: 43 cases — 23 completed rep-finite
incidence algebras, EVERY one satisfying graded OP with the dual
cross-check (R_Q(A) = R_S(A) = R_Q(A^op) coefficientwise); 793,656 closed
subcategories verified in total; largest case 38 indecomposables /
172,800 states per side; 18 knitting-cap skips (likely rep-infinite, not
certified); 2 GAP timeouts (undecided, named in the results file). Zero
mismatches. Paired artifacts: `poset_incidence_op_hunt_v1.{json,md}` +
`experiments/op-invariance/poset_incidence_op_hunt.py`.

Extensions: the n = 7 width ≤ 3 subset is running as a checkpointed
background job (`poset_incidence_op_hunt_n7w3_v1.json`, resumable via
`--resume`; state at note time: 2 cases recorded); completed |Aut(P)| = 2
cases (six of them, listed in the results file) are ready-made targets for
a folded/Galois-form probe — the natural meet of this habitat with the
finite-field-form habitat of the 0104 handoff.

## 4. Verification and infrastructure

- Row 20 (bi-closure/annihilator refinement — the sole surviving
  refinement) independently re-verified per stratum, graded, on all six
  battery algebras via an independent code path (Horn-dump closure
  families; stratum counts 13/14/13/35/11/116; every stratum key is
  bi-closed; every per-stratum profile pair equal). Scratch corroboration
  (`.research-scratch` `biclosure_stratum_check.py`), non-load-bearing.
- The AR-interface lemma of 1553 independently re-derived by hand
  (0818 note §3).
- Two latent library bugs fixed, each pinned by a regression test
  (`lib/python/subcat/test_nonsb_op_test.py`): (i) `profiles(want_sub=False)`
  — the opposite-algebra leg of every sweep's `run_case` — crashed with
  UnboundLocalError; (ii) the GAP timeout handler crashed on bytes stdout
  (`can't concat str to bytes`), killing sweeps mid-flight. Both were
  introduced in the Phase-3 reset refactor (`0186b6d`); both fail LOUDLY,
  so no recorded result is tainted; pre-reset evidence used the archived
  scripts, not this path.

## 5. Sharpened fork for the next round

Any future aggregate-identity proof of (weak) OP must simultaneously:

1. refine to bi-closure strata (row 20, re-verified) — equivalently be
   built on faithful strata of quotient algebras (row 11 normal form);
2. be non-pointwise: flags, same-index fibers (now including ungraded),
   and coordinate-preserving functors are all dead;
3. be non-sequential (§2) and non-mesh-local (1551/1553);
4. survive non-palindromic strata, live finite-field folds, and
   component-migrating Horn factorizations (0046/0104);
5. pre-specify its complex, coordinate restrictions, and multiplicity
   normalization before any zero-specialization (0018, 0044).

Surviving shapes consistent with all five: the global maximal-minor /
determinant identity on the Auslander mesh (0104's recommendation), the
stable-birational congruence of total private-witness spaces (0044), and
a side-free characterization of the socle-safe coordinate count (2328) —
necessarily chain-free, since two-sided rejective chains exist iff
Nakayama (Tsukamoto).

For refutation: the commutative/poset habitat at |P| ≤ 6 is clean; its
n = 7 extension, its Galois folds, and non-hereditary valued/species
algebras with asymmetric valuations are the widest untested habitats.

## Proposed ledger changes

None applied without owner instruction. If the owner records this round:

1. Apply the three proposals of
   `2026-07-12-0818-claude-ungraded-semibrick-and-window-nogo.md`
   (ungraded semibrick kill; sequential suffix-window no-go; independently
   reproved annotation on the 1553 AR-interface lemma).
2. New `verified-computationally` row: the poset-incidence scope exactly
   as in `results/op-invariance/poset_incidence_op_hunt_v1.md` (23
   rep-finite incidence algebras, graded OP + dual check, GF(2), with the
   width/cap/timeout caveats stated there).
3. Row 20 annotation: independently re-verified per-stratum on the
   six-algebra battery (claude 2026-07-12; this note §4).
4. Keep OP and weak OP `open` in every full representation-finite field
   scope.
