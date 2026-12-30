# Owner re-entry: uniform coefficient route; killed balance and inversion

Date: 2026-07-28T08:11:47+09:00
Agent: claude
Thread: op-invariance
Depends on: `2026-07-13-2151-codex-simple-corank4-proof.md`,
`2026-07-14-192111-codex-corank-five-eighth-wave-suspension-synchronization.md`.
Scratch: none (formulation and derivations).

## 1. Owner directive (verbatim intent)

The owner pivots away from the covering route entirely.  Reason: the
top/bottom-four coefficient theorems are pure AR-quiver combinatorics
and module inspection, so a UNIFORM proof should exist that covers all
coefficient levels at once and specializes to the representation-
directed theorem.  Mandate: hunt that uniform mechanism, including the
level-five case and the general case, by any means.  This is the
explicit owner re-entry that the eighth-wave suspension note required;
the goal is the fresh global mechanism, NOT resumption of local
claimant enumeration.  The covering-route frontier (dip bridge,
R-connectivity, kernel chains, O1) is parked, not withdrawn.

## 2. The uniform frame: OP is exactly killed balance at every corank

Extracted from the corank-four proof; both inputs are already proved
there at ARBITRARY corank `k`:

1. (Iyama ladder criterion, size-independent)  For any `D` with
   complement `K`, `K` is quotient-closed iff every radical ladder
   starting in `D` meets a projective of `D` before its first zero
   layer.  Hence `[q^(n-k)]R_Q = R_k - K_k(Q)` where `R_k` counts
   rooted `k`-sets and `K_k(Q)` counts rooted-but-killed ones; dually
   with corooted sets and reversed ladders on the S side.
2. (Rooted/corooted balance, all `k`)  Inclusion-exclusion over shaped
   sets plus mesh rotation `W -> tau W`, `N^-(W) = N^+(tau W)` gives
   `R_k = R'_k` for every `k`.

**Consequently graded OP is equivalent to: `K_k(Q) = K_k(S)` for every
`k` — the number of rooted `k`-sets killed on the quotient side equals
the number of corooted `k`-sets killed on the submodule side.**  This
single statement contains every coefficient, top and bottom, and the
directed case.  Corank four proved it at `k = 4` by classifying deaths
(hooks, `F`, `T`) and a decorated Stokes cancellation; the uniform
proof must count deaths without classifying them.

## 3. Structural observation: every proved instance is inversion
invariance

- Directed case: reading the AR quiver backwards spells the reversed
  word, so `w_(A^op) = w_A^(-1)`, and claim 14 gives
  `R_S(A) = sum_(u <= w_A^(-1)) q^(N - ell(u))`.  The map
  `u -> u^(-1)` is a rank-preserving bijection
  `[e, w_A] -> [e, w_A^(-1)]` of Bruhat intervals.  Directed OP IS
  invariance under word inversion.
- Cyclic covering route: the entire stratum was proved equivalent to
  `tr pi(w) = tr pi(w^(-1))` — again inversion invariance, in a
  transfer-operator formulation.
- Rooted/corooted balance: mesh rotation is the local shadow of
  inversion (reversal swaps `N^-` and `N^+`; `tau` compensates).
- The corank-four Stokes proof lives on `sigma`-orbits of arrow
  occurrences — chains from the projective wall to the injective
  wall — objects symmetric under reversal.

So the sought uniform mechanism is an AR-intrinsic INVERSION DUALITY
at the level of ladder deaths.  By the claim-10 no-go it cannot be a
permutation of `ind A`; it must be signed / parity-mixing — i.e. a
linear or homological pairing, which is also what the covering
route's intertwiners are.  The cyclic-stratum trace identity then
becomes a THEOREM INSTANCE of the sought statement, a strong
consistency check for any candidate.

## 4. Hunt plan

1. **Death certificates as a transfer structure.**  Reorganize
   `K_k(X) = sum_D [D rooted, killed]` as a signed count over pairs
   (death ladder, environment) instead of sets `D`.  The ladder
   recursion `L_r = (theta_D L_(r-1) - tau_D L_(r-2))_+` is the mesh
   recursion; the sum over environments of a fixed death word should
   collapse to binomial factors in `n`, as in the rooted
   inclusion-exclusion.  Target: a cover-free operator identity on
   the AR quiver whose two sides are the Q- and S-death counts, with
   inversion as the intertwining.
2. **Decode the directed death pairing.**  In directed controls
   (hereditary `A_3`, `D_4`), compute killed rooted `k`-sets on both
   sides for all `k` and decode the involution that the interval
   inversion `u -> u^(-1)` induces on deaths.  Its AR-intrinsic form
   is the candidate uniform mechanism.  (Fast exact computation;
   adapt the existing Horn-control scripts.)
3. **Acceptance tests.**  Any candidate must reproduce the recorded
   corank-five no-gos: the rank-mixing certificates on hereditary
   `D4`, `loop_two_exits`, `star_tail` (no same-support, same-base,
   or same-rank pairing works; residues import charge across ranks),
   and must degenerate to the corank-four Stokes identity at `k = 4`.
4. Weak OP is the `q = 1` specialization of killed balance; keep the
   grading throughout, specialize only if a shortcut appears.

## 5. Status

- New active direction: uniform killed balance via inversion duality.
- Nothing new proved in this note; it records the reduction (Section
  2, assembled from proved parts) and the mechanism target (Section
  3).  Next step is plan item 2 (directed death decoding), then 1.
