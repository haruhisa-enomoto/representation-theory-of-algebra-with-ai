Date: 2026-07-13 03:20 JST
Agent: claude
Type: computation

# Coxeter dictionary for the pretorsion lattice (synthesis + one theorem)

## Outcome

Answering the owner's Coxeter question by assembling tonight's theorems
in root/Weyl coordinates.  Q a Dynkin quiver, W its Weyl group, Phi+ the
positive roots; Gabriel matches ind(kQ) with Phi+.

1. AMBIENT.  By Oppermann-Reiten-Thomas, L_Q(kQ) is isomorphic to the
   weak order on W (our D4 censuses record |L_Q| = 192 = |W(D4)|, row
   27), and L_S(kQ) to the weak order of the opposite orientation.  So
   PT(kQ) order-embeds into (W, weak) x (W, weak)^op, cut out by the
   pretorsion criterion; for equioriented A_n the cut is the explicit
   permutation-pair criterion of the 2026-07-11 18:50 note.  The
   embedding is NOT a sublattice embedding (mp-corrections), which is
   exactly what the least-compatible-partner formulas quantify.

2. IRREDUCIBLES AS SIGNED ROOTS.  Theorem I + Gabriel: the
   join-irreducible congruences of PT(kQ) embed into
   {+, -} x Phi+ (Theorems E/F: every JI congruence is a signed
   point-closure congruence theta_{+-, alpha}).  For the weak order
   itself the JI congruences are classically indexed by join-irreducible
   permutations/shards; here BOTH one-sided lattices contribute, one per
   sign -- the pretorsion lattice literally doubles the shard-side data.

3. HEIGHT MONOTONICITY (theorem, equioriented A_n).  For uniserial
   modules Loewy length = length = root height, so Corollary A (01:10
   note) reads: theta_{s, alpha} >= theta_{s', beta} in Con(PT(kA_n))
   implies ht(alpha) <= ht(beta).  The signed forcing order on
   {+,-} x Phi+ is graded upward by root height.

4. COVERS DELETE BOUNDARY SIMPLES (verified n <= 4).  The decoded
   forcing covers of PT(kA_n) are, in root language,
     (+, beta - alpha_last(beta)) -> {(+, beta), (-, beta)},
     (-, beta - alpha_first(beta)) -> {(+, beta), (-, beta)},
   where alpha_first/last are the boundary simple roots of the interval
   support of beta: the shoulder arrows of the 22:00/22:15 notes.  The
   isolated elements are (+, alpha_n) and (-, alpha_1) -- the two
   "extreme" simple roots of the orientation.

5. BEYOND FINITE TYPE / OTHER CLASSES.  For cyclic Nakayama algebras
   (02:30 note) the uniserials are windows on a cycle, i.e. the natural
   ambient combinatorics is the AFFINE type A world (periodic
   sequences), with the truncation l bounding window length; the
   transfer law x_n = 5x_{n-1} + 2x_{n-2} (l = 2) is the first exact
   affine-side enumeration.  A precise affine-permutation-pair criterion
   is the proposed continuation.

Status: items 1-2 are syntheses of proved results through ORT/Gabriel
(ORT attribution is a literature pointer, not yet source-checked to the
repo's standard); item 3 is proved (Corollary A + uniseriality); item 4
verified-computationally for n <= 4; item 5 is a program.

## Proposed ledger changes

- Record the dictionary (items 1-4 with the stated statuses) alongside
  the congruence rows; add the ORT source-check and the D-type forcing
  decode (does "delete a boundary simple" survive at branch vertices?)
  as frontier items; item 5 joins the Nakayama frontier of the 02:30
  note.
