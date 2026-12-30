Date: 2026-07-17T08:49:35+09:00
Agent: claude
Type: theory
Campaign: representation-directed-green-duality
Strand: killed-green-duality
Related strands: mesh-reciprocity, weak-OP

# The subword-sliding mechanism: identification in the hereditary case and the general program

This note identifies the mechanism behind mesh reciprocity in the
hereditary case, with exact literature grounding and hand verification,
and states the precise generalization program for arbitrary
representation-directed meshes. Status vocabulary: the hereditary
statements below are proved/literature plus hand-checked dictionary; the
general program is open.

## 1. The hereditary dictionary (Oppermann--Reiten--Thomas)

Source: ORT, *Quotient closed subcategories of quiver representations*,
`references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/arxiv_2014-01-10.tex`,
lines 453--500 (Theorem 2.2 and its construction). Order the projectives
`P_1,...,P_n` with `Hom(P_j,P_i)=0` for `i<j` and read the preprojective
component in tau-slices `P_1..P_n, tau^{-1}P_1..tau^{-1}P_n, ...`,
assigning to `tau^{-i}P_j` the letter `s_j`. The component becomes the
word `c^infty`, `c = s_1...s_n` the Coxeter element of the orientation.
ORT Theorem 2.2: `w -> ` (delete the LEFTMOST reduced subword of `w` in
`c^infty`) is a bijection from `W_Q` to cofinite quotient-closed
subcategories, with `|D_w| = ell(w)`. For Dynkin type the whole module
category is the finite truncation of `c^infty` on `N` letters, so:

    Q-good deleted sets = position sets of leftmost (greedy-left)
    reduced subwords, graded by length.

Applying this to `A^op` (the reversed mesh word = the reversed reading;
a subword read backwards is a reduced word of the inverse element):

    S-good deleted sets = position sets of rightmost (greedy-right)
    reduced subwords, graded by length.

The graded bijection realizing `R_Q = R_S` is

    leftmost embedding of w  <-->  rightmost embedding of w ,

i.e. SLIDE the embedded reduced word across the mesh word by braid and
commutation moves. The transport is configuration-dependent (each `D`
slides along the element it spells), so it is invisible to every uniform
vertex map (consistent with claim 77 and with the refutations in
`2026-07-17-084614-claude-killed-green-formulation-and-kernel-duality-refutation.md`),
and it preserves no kernel-local invariant (consistent with the certified
H1 refutation on inward `A3`, which is hereditary).

## 2. Hand verifications (this session)

- `kA_2`: word `2 1 2` on positions `(P_2, P_1, S_1)`. Leftmost reduced
  subwords: `{}`, `{P_2}`, `{P_1}`, `{P_2,P_1}`, `{P_1,S_1}`, all —
  exactly the computed Q-good family (dossier section 3). Rightmost:
  `{}`, `{P_1}`, `{S_1}`, `{P_2,P_1}`, `{P_1,S_1}`, all — exactly the
  computed S-good family. Conventions (which projective is letter-first)
  come out right with `c = s_2 s_1`.
- Inward `A3` (`1->2<-3`): word `2 1 3 | 2 1 3` on positions
  `(P_2,P_1,P_3,I_2,I_3,I_1)` (mesh-knitting gives `tau^{-1}P_1 = I_3`,
  `tau^{-1}P_3 = I_1`). The Q-good graded counts `1,3,5,6,5,3,1` equal
  the length generating function of `W(A_3) = S_4` (as they must), on
  all three `A3` orientations per the part-(a) data. Spot checks:
  `{P_2,P_1,P_3}` spells `s_2s_1s_3` leftmost; its rightmost embedding
  is `{I_2,I_3,I_1}`. `{P_2,P_1,I_2}` spells `s_2s_1s_2`, whose element
  has exactly two embeddings `{P_2,P_1,I_2}` (leftmost, spelling 212)
  and `{P_1,I_2,I_3}` (rightmost, spelling 121). `{P_1,I_2,I_1}` spells
  `s_1s_2s_3` and is its element's unique embedding, hence in the
  Q-and-S intersection. All consistent with the computed families.

## 3. The generalization program (open; exact targets)

A representation-directed mesh is not a `c^infty` word — tau-orbits have
unequal lengths and there is no ambient Coxeter group. The program:

- G1 (local greedy characterization, the key lemma). Prove, first in the
  hereditary case WITHOUT using `W`: `D` is Q-good iff no deleted vertex
  can be exchanged one mesh step toward the projective boundary by a
  mesh-local move preserving the spelled data — and the killed-Green
  certificate (`G_D >= 0`, `K_(D^c,D)G_D <= 0`) is precisely the witness
  of this left-reducedness. The burning/greedy scan order of the
  certificate is the analogue of the position order of the subword.
- G2 (mesh moves as the slide). Identify the elementary slide with the
  mesh-exchange operations already proved in claim 90 (Hom-compatible
  forward/backward triangular scans, out-of-order insertion reduced by
  the unmultiplied bar map, unique one-shore normal forms): forward scan
  normal form = leftmost embedding; backward scan = rightmost. Claim
  90's termination and uniqueness would then give existence/uniqueness
  of both normal forms per "element" in the directed setting, where the
  Weyl element is replaced by the element of the mesh groupoid presented
  by the mesh relations.
- G3 (the bijection). Prove: every Q-good `D` has a unique right normal
  form `rho(D)` with the same cardinality, `rho` is injective into
  S-good sets, and dually — giving graded reciprocity, hence
  representation-directed graded OP by claim 93.
- Control order: hereditary `A_n` (all orientations; must recover ORT),
  Nakayama linear then cyclic meshes (the word becomes a cylinder;
  claim 2 gives the answer to match), then subspace `D4` (first genuine
  branching), then general.

Honest risk register: (i) the mesh groupoid may fail to have unique
normal forms at branching vertices (the D4 occurrence subtleties of
claims 103--105 live exactly there — occurrences of the doubled middle
must be part of the "letters"); (ii) sliding may not preserve
cardinality when a mesh move rewrites one letter into several (valued or
multiple-arrow cases); (iii) in the non-hereditary case deleted sets can
include injective-boundary vertices with no `tau`-successors — the slide
must stop gracefully (the claim-110 unit-row/column toggles are exactly
the degenerate slides, verified family-level on 2,167 specimens). Each
risk is testable on the named controls before any general proof attempt.

## Proposed ledger changes

At the next safe synchronization: record the mechanism identification
(hereditary case: proved/literature + hand-checked dictionary; the
leftmost/rightmost subword model) and the G1--G3 program as this
campaign's active route; cross-link claim 90 as the candidate carrier of
the directed normal-form structure. No claim-status changes.
