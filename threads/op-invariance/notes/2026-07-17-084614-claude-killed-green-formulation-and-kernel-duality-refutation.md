Date: 2026-07-17T08:46:14+09:00
Agent: claude
Type: computation
Campaign: representation-directed-green-duality
Strand: killed-green-duality
Related strands: mesh-reciprocity, weak-OP

# Killed-Green formulation; kernel-local duality refuted; the flip biconditional

Green-duality campaign results: the exact reformulation, one certified
refutation, one certified biconditional, universal toggle-law verification,
and the surviving identities. All computations in
`.research-scratch/op-invariance/claude-rr-20260717/` (`greenlib.py`,
`parta.py`, `partb.py`, `h1_*`, `combinatorial_invariants.py`, results
JSONs), exact rational arithmetic, with self-checks (validity axioms,
`det K = +-1`, `H = K^{-1} >= 0`, iso-class counts 4/30/348/9043 and
unimodular counts 2/11/100/2046 matching the recorded exhaustive sweep,
and the hand-verified `kA_2` calibration). Specimens: the eight actual
meshes (A2; A3 in all three orientations; A4 equioriented; D4 subspace;
Nakayama linear and cyclic rad-square-zero) plus all 2,159 unimodular
valid unvalued translation quivers with at most four vertices. This is
mechanism discovery on fixed specimens, not a census.

## 1. The killed-Green formulation (proved; launch facts re-verified)

For the mesh matrix `K` of a finite valid translation quiver and a deleted
set `D`, with `G_D := (K_(D,D))^{-1}`:

    D Q-good  <=>  G_D >= 0  and  K_(D^c,D) G_D <= 0
    D S-good  <=>  G_D >= 0  and  G_D K_(D,D^c) <= 0 ,

so reciprocity is a left/right influence symmetry inside
`F = {D : G_D >= 0}`. `K^T` is the mesh matrix of the reversed quiver
including boundary columns; the dimension vector `delta` satisfies
`delta^T K = ` top-charge on projectives and `K delta = ` socle-charge on
injectives. (Block-inversion identifies `G_D` with the Hom--Schur
complement of the kept set, consistent with claims 92--93.)

## 2. Certified refutation: no kernel-local duality

Hypothesis H1 (the graded multisets of killed-Green kernels over Q-good
and S-good families agree up to simultaneous permutation and transpose)
is FALSE, with minimal witnesses:

- abstract: the 3-vertex star `0->1, 0->2` (no translation), grade 3;
- actual algebra: hereditary inward `A3`, grade 4 — Q-side class
  `[[1,0,0,0],[0,1,0,1],[1,0,1,0],[1,0,1,1]]` (multiplicity 2) versus
  S-side class `[[1,0,0,0],[0,1,0,0],[0,1,1,1],[1,1,0,1]]` (multiplicity
  2); row/column-sum multisets (`{1,2,2,3}` vs `{1,1,3,3}`) exclude
  equivalence under permutation and under permutation-with-transpose
  (re-checked by hand this session).

All tested weakenings fail as well: transpose-free and transpose-blind
variants, total Green mass (fails on `D4` at grade 6 and on a 3-vertex
abstract witness), entry multisets, projective/injective content,
tau-orbit profiles, kept-block Hom data, and the H4 charge-multiset
exchange (fails at grade 1 on inward `A3`). Exhaustive search also shows
no uniform vertex bijection maps the Q-family onto the S-family on inward
or outward `A3` or subspace `D4`. Consequence: whatever produces graded
reciprocity transports no kernel-local invariant and is not induced by
any fixed vertex map; it must be a configuration-dependent transport or a
non-bijective (generating-function-level) mechanism.

## 3. Certified biconditional: the flip on the self-dual locus

If the mesh admits an anti-automorphism `g` (vertex bijection with
`K_(g i, g j) = K_(j,i)`, i.e. an isomorphism with the reversed quiver),
then `D -> g(D)` is a graded kernel-preserving bijection Q-good -> S-good.
On the `H >= 0` stratum of the part-(b) population this is exact:
H1 holds iff an anti-automorphism exists (130 specimens, zero
exceptions; all 751 + 5 anti-automorphism specimens give kernel-preserving
bijections). So kernel preservation characterizes the reversal-symmetric
locus, where the duality is the flip.

## 4. Universal laws verified at family level (2,167 specimens, zero failures)

- Graded reciprocity itself, including 355 specimens whose good families
  contain deleted sets with `|det K_(D,D)| >= 2`: the counting symmetry
  survives past the unimodular-block gate, so the eventual theorem is
  likely stated for a broader family than the gates.
- Claim 110's toggle laws: toggling a unit column preserves the Q-family;
  toggling a unit row preserves the S-family. Neither acts on the opposite
  family (minimal witness `kA_2`), and one-shot quotienting breaks the
  count symmetry when the numbers of unit rows and columns differ (inward
  `A3`: 12 vs 6); the usable induction is the iterated paired
  row-plus-column peel of claim 110, not a group quotient.
- Green's second identity per deleted set, with `t = delta^T K`,
  `s = K delta`, `z_Q = G_D delta|_D`, `z_S = G_D^T delta|_D`:
  `t|_D . z_Q - s|_D . z_S` equals the difference of the two influence
  pairings against `delta|_(D^c)`; and the unique surviving global charge
  identity `t . delta = s . delta = delta^T K delta`.

## 5. Consequence for the route (the ORT anchor)

In the hereditary case the known pairing behind reciprocity is
`w -> w^{-1}` under the Oppermann--Reiten--Thomas correspondence, whose
effect on deleted sets is `D -> -w_D(D)`: each deleted root is moved by
the Weyl element that `D` itself determines. This is a
configuration-dependent transport, invisible to uniform-map searches, and
inward `A3` is hereditary — so the true pairing exists there while
preserving nothing kernel-local, exactly matching Section 2. The
campaign's next step is to express `D -> -w_D(D)` mesh-theoretically
(certificate/burning-order-driven transport through knitting moves) and
test whether that definition extends to non-hereditary directed meshes;
the observed inward-`A3` pairing (one mesh step toward the injective
boundary, e.g. `{P_2,P_1,P_3} -> {I_2,I_1,I_3}`) is the expected shadow.

## Proposed ledger changes

- At the next safe synchronization: record the killed-Green formulation
  as this campaign's working form of claim 93's target; add the Section 2
  refutation and Section 3 biconditional as a scoped computational claim;
  extend claim 93's verified scope by the 2,159-specimen family-level
  toggle/reciprocity confirmations (including the non-unimodular-block
  observation). No status change to OP or claim 93 itself.
