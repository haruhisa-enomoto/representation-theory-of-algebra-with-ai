Date: 2026-07-25 14:17:17 JST
Agent: claude
Type: handoff / boot note
Strand: campaign

# Next-session boot: D2 setup pitfalls, and the String PV alternative

State at handoff: claim 138 closed claim 23 (OP for all in-degree-one string
algebras, proved via the flag-descent telescope of claim 137 and the
Theta-constancy proof of its descent lemma).  The residual open class is:
representation-finite, non-directed, not Nakayama, not radical-square-zero,
not a Dynkin quotient, not an in-degree-one string algebra, `n >= 10`.
Two live continuations, with what the next session must know for each.

## Route 1: O21/D2 — the `Z D_4` window-transfer purity test

The recorded D2 says "build the `Z D_4`, `G = <tau>` window transfer from the
mesh-matrix criterion."  Two pitfalls to settle *before* implementing:

1. **Stable versus full cover.**  Riedtmann's `Z Delta / G` classifies the
   *stable* AR-quiver of a self-injective algebra.  Claim 131's transfer
   needs the universal cover of the **full** AR-quiver: the cover category
   `R~` is locally bounded and has projectives (the lifts of the
   projective-injectives), which appear in `Gamma~` as extra vertices
   attached to the `Z D_4` fabric, one `G`-orbit per projective of `A`.
   Deleted sets range over *all* vertices including these.  Building the
   transfer on bare `Z D_4` computes the wrong lattice.  Check claim 133's
   note for how it handled the same point in the `Z A_l` calibration
   (there the projectives of `Lambda(n,l)` sit in the stripe).
2. **State-space size.**  The naive seam collar (Hom-range of `D_4`, about
   `h = 6` slices of 4 vertices) gives `2^{20+}` states.  Do not build that.
   Two reductions first: (a) the seam state only needs the deleted pattern
   on the collar *up to the regeneration equivalence* (two patterns are
   equivalent if they admit the same good completions — compute the
   Myhill-Nerode quotient on a small window before sizing the transfer);
   (b) purity can be tested without the matrix: purity of `T` is equivalent
   to `count(period r) = Lambda^r` for all `r`, and the period-`r` counts
   are computable downstairs via the engine on the Riedtmann algebras
   `(D_4, r, 1)` for `r = 1, 2, 3` — if someone constructs those algebras
   in qpa (quiver and relations from Riedtmann's list; this is the real
   implementation cost).  If the downstairs route is taken, what is being
   tested is `R_Q((D_4,r,1); q) = Lambda(q)^r` for a fixed `Lambda` — a
   *sharp, cheap, decisive* form of D2 that avoids the seam machinery
   entirely.  Run that first.
3. The prototype's engine was Theta-constancy: an arbitrary-weight
   exchange-collapse over decorations of one column.  The `Z D_4` analogue
   to hunt: decorations of one *mesh strand* (arm orbit) over the rest.
   The claim-138 proof's shape — reduce to a window with arbitrary weights,
   peel the extremal strand, show the decoration factor is rest-blind — is
   the template.

## Route 2: String PV (claim 25) with the Theta-constancy engine

The umbrella string target (all string algebras, in-degree 2 allowed) is
claims 17/24/25/47 territory.  After re-reading the peak-stem circuit memo
(`2026-07-07-2045-string-peak-stem-circuits.md`), the convergence with the
claim-137/138 technology is exact and should shape the campaign:

- The memo's own closing paragraph records that the maximal-string
  contraction fibers differ pointwise and "cancel only after the full
  deletion/contraction sum is kept" — i.e. String PV is a **trace-level**
  identity, not a fiber-level one.  Flag descent is precisely a device for
  proving trace-level identities without fiber matching.
- Claims 6/7/8 (shared-arrow gentle pairs; refined hereditary `A_m` line
  tables `F(E)` over marked triples; the two-walk gluing lemma with
  `R_Q = sum_E F_1(E) F_2(E) q^{-|E|}`) are exactly the **two-window case**
  of a marked-line transfer: windows = maximal strings, seam states = the
  markings `E` at shared arrows, window lemmas = the `F(E)` tables.  The
  proved Lock 1-3 apparatus (sorting-network value tracking) is what a
  Theta-constancy collapse should replace and generalize.
- Program shape, mirroring claims 137/138: (i) transfer along the string
  tree/graph with seam states = markings at shared arrows; (ii) window cost
  lemma = an `F(E) = Lambda . w(E)`-type refinement of the line tables
  (claim 7 already computes these tables — check whether they factor
  through a cost vector); (iii) flag on marking states with one-step
  descent, engine = an arbitrary-weight Theta-constancy over stem
  decorations; (iv) the Q- and S-side scalars agree by the line-level
  duality (hereditary `A_m` OP, claim 1/3 scope).
- First discriminator — **RUN, POSITIVE (2026-07-25, this session)**: on
  hereditary lines `A_3` (both arrow choices) and `A_4` (middle arrow),
  the marked profiles over the triple `(S_u, S_v, M(x))` factor exactly as
  `F(E) = F(empty) . prod_{marked} cost_marking` on the support, with two
  structural zeros (`M(x) in C` forces `S_u in C`).  At `q = 2` e.g.
  `A_4`, `x: 2->3`: `F = 93 . 2^a . 6^b . 6^c` on `{c <= a}` — checked on
  all six live classes.  Support-constrained cost factorization is exactly
  the shape of claim 138's flag relations, so the program has its (P1) on
  lines; the next step is the same test on claim 7's four *shapes* (line
  windows with relations) and then the flag on marking states.  Engine
  one-liner reproducing this: enumerate `L_Q(kA_m)`, classify by the
  triple's membership, compare against the rank-one prediction.
- Second discriminator — **RUN, POSITIVE (same session)**: edge-ratio
  constancy holds for EVERY marking bit in every tested configuration:
  hereditary and `rad^l` lines (`A_3, A_4, A_5`), Q-side and S-side, and
  the quadruple marking including the longer-overlap module `M[2,4]` that
  claim 6's proved scope excluded.  The fitted costs are the claim-138
  universal family: at `q = 2` they are `q`, `q[2] = 6`, `q[3] = 14`,
  `q^3/[3] = 8/7`.  So the line-level window lemma of the program holds
  with arbitrary markings and the SAME cost calculus as the in-degree-one
  proof.  Next: identify each cost as a function of the marking's position
  data, prove the line lemma by the Theta-constancy method, then build the
  two-line glued transfer for the shared-arrow class and check that the
  flag descends across the seam — that would reprove claims 6-8 by the new
  method and open the general string tree.
- Third increment — **the cost law (decoded against all runs, unproved)**:
  on the Q side, the cost of a marking `M` is `q . [k]_q` with
  `k = #{unmarked modules of the line having M as a quotient}` — checked
  against every fitted constant: `S_3` on `A_5 rad^3` has forcers
  `M[3,3..5]`, cost `q[3]`; `M(x)` with its longer extension also marked
  drops to `q[1] = q`; `M[2,4]` hereditary has forcers `M[2,4], M[2,5]`,
  cost `q[2]`.  On the S side the same law holds with submodule-forcers,
  and a marking with forced unmarked DOWN-chain contributes the
  claim-2/138 chain cost instead: the `8/7 = q^3/[3]` of `M[2,4]` on
  `A_5 rad^3` S-side is the forced insertion of the 3-chain
  `M[2,4] > M[3,4] > S_4` into a free 3-chain.  Both laws are exactly the
  cost calculus of claims 2-FORCED/138, so the line window lemma should
  fall to the same Theta-constancy induction; prove it first, as (P1) of
  the marked-line transfer.
- Fourth increment — **the line window lemma is PROVED** (five lines, no
  Theta-constancy needed at line level).  On a line `kA_m/rad^l`, every
  quotient of `M[a,b]` has top `S_a`, so a quotient-closed family is an
  independent choice of a down-interval per top-column; dually on the
  submodule side per socle-column.  Hence the marked profile is a product
  over columns of interval sums `q^{lo}[hi-lo+1]`, factorization on the
  support is automatic (markings on distinct columns are independent;
  markings on one column cut the interval, with the empty classes as the
  structural zeros), and every edge ratio is a ratio of interval sums --
  e.g. cost of `S_a` alone `= q[k]` with `k` the number of modules with
  top `S_a`, which is the observed law.  Theta-constancy is therefore
  needed only at the GLUING stage, where the seam couples columns: the
  correct next target is the shared-arrow two-line transfer (claims 6-8's
  class), where `R_Q = sum_E F_1(E) F_2(E) q^{-|E|}` with the now-explicit
  interval-sum tables, and the goal is to reprove Lock 1-3 by exhibiting
  the seam flag and its descent.  If that works, iterate along the string
  tree; junctions of in-degree 2 bring the peak-stem circuits of arity 2
  into the seam states, which is where the genuinely new content lives.
- Fifth increment — **pipeline validated end to end, and a scope
  correction**.  On the paper's smallest shared-arrow pair (`1->3->4`,
  `2->3`, relation `(2->3->4)`): whole-algebra engine profiles equal the
  bilinear gluing `sum_E F_1(E) F_2(E) q^{-|E|}` on BOTH closure sides
  (`R_Q = R_S = 4725` at `q = 2`), with the tables computed by the engine
  per line.  Two findings: (a) edge-ratio constancy holds even on the
  zigzag line `2->3<-1` (constants `38/7`, `2`, `30/19` at `q = 2`), so
  the phenomenon is robust; but (b) the fourth increment's product-of-
  chains proof covers only EQUIORIENTED lines — the zigzag line contains
  a two-peak walk module, so its marked table is not a product of
  independent chains, which is exactly why claim 7 needed ORT/sorting
  networks.  **Consequence: the general-orientation window lemma — marked
  profiles of hereditary type-A windows cost-factor on their support — is
  the same statement as O21's (WC) in its smallest case.  The String PV
  seam route and the covering route now share their next lemma.**  The
  natural proof tools are claim 124's machinery (the windows are
  representation-directed): claim 129's row transport localizes the
  marking's effect, and the target is the constancy of the marked-to-free
  ratio.  Prove it for type-A windows with the three seam markings first;
  that simultaneously grounds both routes.
- Test population: the crossing algebra (claim 21, chiral, `n = 13`) and
  the bowtie (`bh-campaign:18`, non-palindromic) are the honesty controls;
  both profiles are irregular, so any collapse the program predicts must
  reproduce them exactly.

## Standing cautions (do not re-learn)

- Read `CLAIMS.md` in full first; the proved-class table is in the ledger's
  theory map.  This session re-derived three catalogued results before its
  two real theorems (claims 137, 138).
- No permutation of `ind A` identifies the two closed families (claim 93,
  hereditary `A3`); no rigid mechanism (claim 77).  The flag/filtration
  mechanism is compatible with these — it never builds a matching.
- Scratch in `.research-scratch/`; pilots at seconds scale; the engine is
  `subcat.qpa_lattice` (AR-knitting) + `subcat.qpa_horn` (+ Rust profiler);
  today's session-built modules live in `.research-scratch/op-invariance/`
  (`cyclic_grid_identity.py`, `cyclic_transfer_algebra.py`,
  `f3_low_window.py`) with the durable consolidation in
  `experiments/op-invariance/cyclic_grid_flag_descent.py`.
