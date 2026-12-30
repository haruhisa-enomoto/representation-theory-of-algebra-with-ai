# Theorem: TQ-OP holds at deleted size 3 on all valid translation quivers

Date: 2026-07-28T09:07:47+09:00
Agent: claude
Thread: op-invariance
Depends on:
`2026-07-28-085939-tq-op-corank-two-theorem-corank-three-classification.md`,
`2026-07-13-2151-codex-simple-corank4-proof.md` (Section 1: rooted
balance),
Artifacts: `experiments/op-invariance/tq_corank_small_theory_checks.py`
(part D), `data/op-invariance/tq_corank_small_theory_checks.json`,
`results/op-invariance/tq_corank_small_theory_checks.md`.

Setting as in the corank-two note: Gamma finite, multiplicity-free,
loop-free, tau injective partial with N^-(x) = N^+(tau x) on
dom(tau); P = complement of dom(tau), I = complement of im(tau).
All statements below hold for EVERY such translation quiver — cyclic,
non-realizable, tau-fixed vertices included.

**Theorem.**  The number of deletable 3-element sets of Gamma equals
that of Gamma^rev.

Combined with the corank-two note, TQ-OP is now proved at deleted
sizes 0, 1, 2, 3.  On AR quivers this recovers the top-four
coefficient theorems of graded OP, but the present proof needs no
realizability input (no CBHR, no 2-cycle lemmas, no wall coverage).

## 1. Reduction: rooted minus killed

Call D rooted when every vertex of D is reachable inside D by a
directed path from a projective of D.  The ladder criterion gives
(deletable count) = R_3 - K_3, with R_3 the rooted count and K_3 the
count of rooted-but-dead sets.  Rooted/corooted balance R_k = R'_k
holds for every k on every valid translation quiver: the
inclusion-exclusion over shaped sets W (disjoint unions of strongly
connected components off P with no inter-component arrows) plus the
mesh rotation W -> tau W matches the two formulas term by term.  The
rotation argument needs only: Gamma[W] iso Gamma[tau W] (arrow a -> b
iff arrow tau a -> tau b, by two applications of translation
incidence, valid since W avoids P), N^-(W) = N^+(tau W) as sets, and
loop-freeness (for |W cap N^-(W)| = number of nonsingleton-component
vertices).  So the corank-4 note's Section 1 is TQ-general as
written, and the theorem reduces to killed balance K_3(Q) = K_3(S).

## 2. The killed 3-sets are mesh-rigid

From the corank-3 classification (085939 note, Section 3), a rooted
3-set fails its ladder only through the mesh-relation block
tau(y) = p.  Working out when the block is active:

**Lemma 1.**  The killed 3-sets on the Q side are exactly the sets
{p, tau^{-1}p, z} where p is a projective noninjective vertex and z a
nonprojective out-neighbor of p.  The correspondence with the arrow
set  arrows(P cap nonI -> nonP)  via (p -> z) is bijective, so

    K_3(Q) = #arrows(P cap nonI -> nonP).

Proof.  Let D = {p, y, z} be rooted with block tau(y) = p (so p in
im(tau), i.e. p noninjective, and y = tau^{-1}p).  The chord p -> y
is the loop tau(y) -> y, hence absent; so y's only certificates are
paths p -> z -> y, and both arrows exist iff z in N^-(y) = N^+(p) —
one condition, by translation incidence.  The block kills exactly
this path (the tau-subtraction removes the p-coordinate at the stage
it would appear, and the subsequent layers oscillate inside {y, z}
or die; both count as dead).  The z-side is certified by the wall
arrow p -> z itself.  Rootedness is automatic for the same reason.
Finally z must be nonprojective (else D is in the two-projective
stratum, which has no deaths: its ladders end at layer 1).  Distinct
pairs give distinct sets since p is the unique projective member and
y = tau^{-1}p is determined by p.  QED

Dually K_3(S) = #arrows(nonI -> I cap nonP): killed corooted 3-sets
are {j, tau j, w} with j injective nonprojective, w a noninjective
in-neighbor of j.

## 3. The sigma-hop and killed balance

**Lemma 2 (sigma-hop).**  For every valid translation quiver,

    #arrows(P cap I -> nonP) = #arrows(nonI -> P cap I).

Proof.  sigma(t -> w) = (tau w -> t) maps the left set to the right
set: it is defined exactly when w is nonprojective, its source
tau w is a tau-image hence noninjective, its target is still t.  The
inverse sigma^{-1}(v -> t) = (t -> tau^{-1}v) is defined exactly when
v is noninjective and returns to the left set.  QED

**Proposition (killed balance at 3).**  K_3(Q) = K_3(S).

Proof.  Split off the projective-injective sources and targets:

    K_3(Q) = #arrows(P -> nonP)   - #arrows(P cap I -> nonP),
    K_3(S) = #arrows(nonI -> I)   - #arrows(nonI -> P cap I).

The first terms agree by the corank-two chain theorem (085939,
Section 2); the second terms agree by Lemma 2.  QED

This proves the Theorem.

## 4. Machine verification and shape of the general mechanism

Artifact part D (500 random valid TQs, n = 4..6, seed 31337): zero
failures for each of: the two closed forms of Lemma 1 and its dual,
killed balance, the sigma-hop identity, rooted balance at k = 3, and
the assembled equality.

What the proof teaches for general corank:

1.  Killed sets are MESH-RIGID: the death at size 3 is forced by a
    single wall arrow (p -> z) plus the translation structure; the
    whole killed set reconstructs from wall data.  The count of
    killed sets becomes a count of decorated wall arrows.
2.  Balance of wall-arrow counts is a sigma-CALCULUS: the corank-two
    chain theorem handles the generic term, and boundary corrections
    at projective-injective vertices cancel through one-step sigma
    hops.  Both live on translation incidence alone.
3.  The stratum mixing observed empirically (085939, Section 4) is
    now explained: the deletable-count strata (by |D cap P|) are not
    preserved, but the rooted/killed decomposition IS the right
    splitting — rooted balance is stratum-blind, and the killed
    correction is a pure wall count.

Next target: classify the killed 4-sets of a general valid TQ in
closed form (on AR quivers these are the marked hooks, double hooks,
F and T of the corank-4 note; TQ-generally new cyclic deaths exist,
e.g. rooted 2-cycle cores with tau-links, and non-terminating
oscillations).  If K_4 is again a finite sum of chain-parametrized
wall counts, the sigma-calculus should balance it, and the inductive
shape of the uniform mechanism (killed sets = mesh-rigid decorations
of wall chains) becomes the general-k program.
