Date: 2026-07-17T12:52:33+09:00
Agent: claude
Type: theory
Campaign: representation-directed-green-duality
Strand: killed-green-duality
Related strands: mesh-reciprocity, weak-OP

# G2 results: the mesh-word dictionary and the reduction of directed OP to three lemmas

Results of phase G2. Full statements, proofs, constructions, and
verification data:
`.research-scratch/op-invariance/claude-rr-20260717/g2-deliverable.md`
(sections 0--7) with `g2_specimens.py`, `g2_verify.py`,
`g2_results.json` (exact arithmetic; full self-check battery; seconds
under the resource rule; scripts pending promotion to `experiments/`).
Delegated proofs pending referee, as marked; the G1 package's referee
round validated this pipeline and its statuses are unchanged by G2
except as below.

## 1. G1b' is now unconditional (G2a)

The reading-order-invariance lemma is proved, in more generality than
required, via a new interleaving lemma: in a directed mesh that is a
full translation subquiver of `Z Delta` with interval orbits, nonzero
mesh middles, and realized orbit-diagram edges, vertices with equal or
adjacent letters are path-comparable; hence incomparable vertices carry
commuting reflections and leftmostness, rightmostness, and spelled
elements are independent of the linear extension. (G1's convexity
route is genuinely dead in the non-hereditary setting — convexity of
the image fails already on Nakayama `A4` rad-square-zero; interleaving
replaces it.) With the Bjorner--Brenti pins of
`2026-07-17-121236-...md`, Theorem G1b' (the delta-walk leftmost
criterion) is promoted to unconditional proved-in-delegated-session,
pending referee.

## 2. The mesh-word dictionary (Conjecture G2): verified, zero discrepancies

Precise form: read the directed mesh `Gamma` in tau-slices of its
embedding into `Z Delta`, where `Delta` is the ORIENTED ORBIT DIAGRAM
(a section of the ambient translation quiver, not of `Gamma` — four of
five new specimens have no section inside `Gamma`); each vertex gets
the letter of its orbit. Then:

    D is Q-good  <=>  D is a leftmost reduced subword of the mesh word
    D is S-good  <=>  D is a rightmost reduced subword,

in the Coxeter group `W(Delta)`. Verified exhaustively both-sided on:
Nakayama `A4` rad^2=0 (word `0102030` in `W(D4)`; 54=54), Nakayama
`A4` rad^3=0 (96=96), the commutative square (168=168), a tilted `A4`
gentle algebra with its complete slice (72=72), and Nakayama `A5`
rad^2=0, whose orbit diagram is AFFINE `D~4` with infinite Weyl group:
the killed-Green predicate computes exactly the 162 spellable elements
of an infinite Coxeter group, graded by length. The graded bijection
`leftmost(w) <-> rightmost(w)` is total on every specimen. Boundary
case: cyclic-4 Nakayama confirms Q-good = (`F` and unslidable),
256/256. The feared branch-vertex occurrence bookkeeping did not
materialize on any specimen.

## 3. The gamma-reduction (G2c): directed OP rests on three lemmas

Audit of the G1 proof chain against arbitrary directed meshes: the
window lemma (via interleaving), slide soundness, and the full
delta-walk criterion are PROVED for arbitrary directed meshes —
Bjorner--Brenti's exchange and subword theorems are general Coxeter
facts, and nothing word-side used hereditary structure. The single
remaining gap is the dictionary itself, isolated into three exact
statements about the mesh matrix `K`, with `N_D = K_(D^c,D) G_D`:

    (gamma1) D reduced  =>  D in F (i.e. G_D >= 0);
    (gamma2) for reduced D in F:  N_D <= 0  <=>  D leftmost;
    (gamma3) D in F non-reduced  =>  N_D has a positive entry.

All three are verified on eleven specimens and open in general. First
general step proved: Law 1 in its commutation-slide case
(`N_D[tau x, x] = G_D[x,x] = 1` by triangularity). Strategy note: the
reduction-to-ORT alternative is dead — the affine specimen has no
hereditary counterpart.

## 4. The conditional endgame theorem (G2d)

Theorem (conditional; proved given gamma1--gamma3): the S-side
dictionary is free from the Q-side by op-symmetry
(`Gamma_(A^op) = Gamma^op`, reversed word, greedy-left there =
greedy-right here). Hence, for every basic representation-directed
finite-dimensional algebra over an algebraically closed field,

    R_Q(A;q) = R_S(A;q),

via `Q-good <-> Spell(word) <-> S-good` (both graded by length) and
claim 93. The proof of representation-directed graded OP is therefore
reduced to the three integer-matrix lemmas gamma1--gamma3 above, plus
one flagged structure import ([SI]: existence of the `Z Delta`
embedding along the orbit diagram for directed components; candidate
sources Liu JLMS 1993, Zhang Canad. J. Math. 1991, Ringel LNM 1099,
ASS IX — to be exact-source pinned; dischargeable by direct knitting
for tree orbit diagrams, and not needed for any specimen
verification).

## Proposed ledger changes

At the next safe synchronization: record the G2 package — the
unconditional G1b' promotion (pending referee), the mesh-word
dictionary with its exact verified scope including the affine
specimen, the gamma-reduction, and the conditional endgame theorem —
as scoped claims of this campaign. The campaign's open set is now
exactly: referee G2, pin [SI], prove gamma1--gamma3. No OP-status
change yet.
