# Cyclic reversal reduces to the scalar trace identity; kernel-chain duality closes it blockwise

Date: 2026-07-27T22:53:35+09:00
Agent: claude
Thread: op-invariance
Depends on: claims 18, 19 and the note
`2026-07-27-215419-cyclic-zero-hecke-action-and-character-reduction.md`.
Scratch package: `.research-scratch/op-invariance/zero-hecke-reversal-20260727/`
(`allword_reversal.py`, `maskwise_probe.py`, `straight_shift_classes.py`,
`scc_block_duality.py`, `qfree_duality.py`, `sparse_duality.py`,
`kernel_chain.py`, `bull_chain.py`, `extract_duality.py`, with `*_out.txt`).

Setting as in claim 19: canonical automaton of a finite-rank Coxeter
system, per-letter operators `E_s` (diagonal on the s-extendable states),
`U_s` (transition partial map), `B_s = E_s + qU_s` over `Z[q]`,
`pi(w) = B_(s_1)...B_(s_n)` for a word `w = s_1...s_n`.  For a diagram
automorphism `sigma` write `w*` for the reversed word and
`pi^(*sigma)(w) := pi(sigma(w*))^T`; this is again a representation of the
free monoid on the letters.  The target of the whole campaign stratum is
the reversal identity `chi(pi_w) = chi(pi_(w*))` on straight periods,
where `chi = 1 - det(I - .)` (claims 18, 19).

## 1. Empirical strengthening: the identity is about all words

Complete strata (every word, forward versus reversed scan, every mask,
exact arithmetic): affine A2 lengths 1..7 (3279 words), paw / C4 / diamond
/ K4 lengths 1..5 (1364 words each), bull lengths 1..4 (780 words), plus a
labelled deterministic sample of 40 length-9 words per graph.  Forward and
reverse censuses agree at aggregate, per-exterior-degree, and full
cycle-type-census level for every word — including non-straight and
non-reduced words.  Straightness is not load-bearing; the mechanism is a
duality of the automaton itself.

Two refutations bracket the mechanism.  (i) Mask-by-mask equality fails
(3096 of 55986 sequences on affine A2; first failures are exactly the
`E_s U_s <-> U_s E_s` swaps at repeated letters), so the identity
genuinely aggregates across masks of equal weight.  (ii) Random families
with the automaton shape — and even with the per-letter law
`ran U_s cap dom U_s = empty`, which alone yields the termwise idempotent
relations — fail reversal (73 of 1500 tests), so the braid/root structure
is essential, not the partial-map formalism.  The letter maps `U_s` are
not injective (every letter, every graph), ruling out inverse-monoid
mechanisms.

A separate closed survey: all 169 cyclic-shift classes of straight
elements (21 strata over the six graphs, lengths up to 8-9) are ambivalent
up to `Aut(graph)`: the class of `w^(-1)` is the `sigma`-image of the
class of `w`.  No witness separates the conjugacy route; but by the
all-words strengthening the conjugacy route is not needed.

## 2. Master reduction: the k = 1 trace identity implies everything

**Theorem A.** Fix a diagram automorphism `sigma`.  Suppose

```text
tr pi(w) = tr pi(sigma(w*))        for every word w.          (2.1)
```

Then `det(I - pi(w)) = det(I - pi(sigma(w*)))` for every word, hence
`tr Lambda^k pi(w) = tr Lambda^k pi(sigma(w*))` for all k, hence
`chi(pi_w) = chi(pi_(w*))` for every word; combined with claims 18 and 19
this closes the cyclic-deck sorting identity for every straight period on
that graph.

*Proof.* `tr pi^(*sigma)(w) = tr pi(sigma(w*))^T = tr pi(sigma(w*))`, so
(2.1) says the finite-dimensional representations `pi` and `pi^(*sigma)`
of the free monoid algebra over `Q(q)` have equal trace functions.  By
Brauer--Nesbitt in characteristic zero they have the same composition
factor multiset.  `det(I - .)` is multiplicative along any filtration
(block triangularity), so evaluating both along composition series gives
`det(I - pi(w)) = det(I - pi^(*sigma)(w)) = det(I - pi(sigma(w*)))`.  The
canonical automaton carries a `sigma`-relabelling automorphism, so
`det(I - pi(sigma(v))) = det(I - pi(v))`; substituting kills `sigma`.
All `Lambda^k`-traces are coefficients of `det(I - t pi(w))`, which
equals `det(I - t pi(w*))` by the same argument applied to the family
`t B_s`.  qed

Conversely (2.1) is the k = 1 coefficient of the determinant identity, so
the scalar trace family is exactly equivalent to the full graded census
identity.  The level-B/C surveys were over-strong evidence for (2.1).

## 3. Block factorization and the kernel-chain theorem

**Lemma (block factorization).** Order states by the reverse topological
order of the strongly connected components of the transition digraph.
Every `B_s` is simultaneously block triangular, so for every word

```text
det(I - pi(w)) = prod over SCC blocks P of det(I - pi^(P)(w)),
```

where `pi^(P)` uses `E_s` restricted to the full-automaton extendability
predicate on P and the within-P transitions of `U_s`.  Singleton blocks
have no transitions (the automaton has no self-loops since reading s
makes `alpha_s` an inversion), so their factors are products of scalars
in {0,1}, invariant under reversal.  The identity therefore reduces to
the nontrivial SCC blocks.

**Theorem B (kernel chain).** Let `sigma` be involutive and `V` a
finite-dimensional representation of the free monoid on the letters.  If
`J: V -> V^(*sigma)` is an intertwiner with `J^T = +-J`, then

1. `ker J` is a subrepresentation and `V/ker J ~= im J`;
2. `coker J = V^(*sigma)/im J ~= (ker J)^(*sigma)`;
3. `det(I - pi_V(w)) / det(I - pi_V(sigma w*))
     = det(I - pi_(ker J)(w)) / det(I - pi_(ker J)(sigma w*))`.

Hence if a chain `V = V_0, V_(i+1) = ker J_i` with such `J_i` reaches 0
or a stage with invertible `J_i`, then
`det(I - pi_V(w)) = det(I - pi_V(sigma w*))` for every word.

*Proof.* Transposing `J pi(w) = pi(sigma w*)^T J` and substituting
`w -> sigma(w*)` (an involution on words since `sigma` is involutive and
acts letterwise) shows `J^T` is an intertwiner of the same type, so the
symmetric or antisymmetric part may be used from the start.  For (1):
`x in ker J` gives `J pi(w) x = pi(sigma w*)^T J x = 0`.  For (2):
`(V^(*sigma))^(*sigma) = V` canonically, and the annihilator of `im J`
inside `(V^(*sigma))^* = V` is `ker J^T = ker J`, so
`(coker J)^(*sigma) ~= ker J`; apply `(.)^(*sigma)` again.  For (3):
multiplicativity of `det(I - .)` along `0 -> ker J -> V -> im J -> 0` and
`0 -> im J -> V^(*sigma) -> coker J -> 0`, plus
`det(I - pi_(V^(*sigma))(w)) = det(I - pi_V(sigma w*))` and
`det(I - pi_(coker J)(w)) = det(I - pi_(ker J)(sigma w*))` by (2).  The
`im J` factors cancel.  qed

## 4. State of the chain across the six graphs

Nontrivial SCC blocks: affine A2 `[3,3,6]` of 16 states; paw `[50]` of
60; C4 `[4,4,6,12,12,12,12,12,24]` of 125; diamond `[50]` of 56; K4
`[30]` of 35; bull `[212]` of 236.  Affine graphs decompose into many
small blocks; wild graphs have one giant block.

- **Affine A2 is closed exactly.**  With global `sigma = (0 2 1)`, each
  arm block has the symbolic intertwiner `J = [[-q,1,0],[1,0,-q],[0,-q,1]]`
  with `det = q^3 - 1 != 0`, and the terminal 6-block has an invertible
  symmetric symbolic `J` (dense, entries `q^(-2)..q`; `extract_duality`).
  All hom spaces are one-dimensional.  By Theorems A/B the reversal
  identity and the O2 character identity hold for every word and every
  straight period on the triangle graph, unconditionally.
- C4: blocks of sizes 4, 4, 6 have exact symbolic invertible `J` for the
  antipodal `sigma = (1 0 3 2)`; the 12- and 24-blocks have invertible
  intertwiners mod p (hom-dimension 1, symmetric).
- Paw, diamond: unique symmetric `J` mod p, rank 46 of 50; the 4-dim
  kernel representation carries an invertible intertwiner.  Chain length 2.
- K4: unique symmetric `J`, rank 22 of 30; 8-dim kernel invertible at the
  next stage.  Chain length 2.
- Bull: unique symmetric `J`, rank 184 of 212; kernel 28, then kernel 4,
  then invertible.  Chain length 3.

All mod-p runs were repeated at two random specializations of `q` with
identical chain profiles (`p = 2147483647`, `q0 = 987654321` and
`55555333`).  A q-free `J` never exists (exact union-find certificate on
every block including bull), so the q-dependence of the duality is
essential; on cyclic blocks the intertwiner factors as
`J = (I - qC) Phi` with `C` the block rotation and `Phi` a reflection.
The set-level skeleton `Phi` does not exist on wild blocks (paw's
50-block admits no labeled-digraph anti-automorphism), so the duality is
genuinely linear, not combinatorial-bijective at block level.

Cross-block pairing is real: on the affine A2 arm block,
`tr(B_0B_1B_2) = 0` while the reversed product has trace `q^3`, and the
other arm gives `q^3` forward; only the `sigma`-paired product is
invariant.  The 3-dimensional arm representation has no common
eigenvector over any extension of `Q(q)` (`a = q^3 a` forces `a = 0`), so
composition factors of block representations are not all one-dimensional
and no basic-algebra shortcut exists.

## 5. The remaining lemma and the exchange program

What remains for the general theorem (all one-cycle-plus-trees graphs,
hence the full cyclic stratum; conjecturally all simply-laced graphs) is
any one of the following equivalent-or-sufficient statements:

1. the scalar trace identity (2.1) for all words;
2. composition-multiset closure of every block representation under
   `S -> S^(*sigma)`;
3. existence of a terminating kernel chain (Theorem B) for each block.

Combinatorial core of (1): expanding,
`tr pi(w) = sum over masks b of q^(|b|) #Fix(F_b)`, and fixed points
transport under cyclic rotation even for partial maps
(`x in Fix(fg) -> gx in Fix(gf)`), so (2.1) is a statement about
necklaces.  A fixed point is a closed run: a periodic reduced word `mu`
spelled by the selected slots, with each omitted slot demanding its
letter be readable at the current state — a past-certificate.  For the
reversed scan the same data demands future-certificates.  By the
claim-18 crossing lemma (straight sign sequences cross at most once)
every marked root is past-good, future-good, or both — never neither.

The candidate sign-reversing involution: for a future-crossing omitted
letter, its transported root collides with a specific letter of `mu`
after finitely many periods; exchange the mask bits of the two slots
(select the omitted letter, deselect the collision letter).  The move is
weight-preserving.  On the first recorded mask-by-mask failure (word
`0012` on affine A2) it reproduces the observed pairing
`0111 <-> 1011` exactly.  Open: well-definedness in general (the
collision slot must carry the right letter of `w`), local reducedness of
the exchanged period, and the involution property.  This is the sharpest
open lemma of the campaign; proving it closes the cyclic stratum O2 for
every graph at once.

## 6. Reproduction

From the scratch directory: `uv run python allword_reversal.py`,
`maskwise_probe.py`, `straight_shift_classes.py`, `qfree_duality.py`,
`kernel_chain.py [graphs]`, `bull_chain.py`, `extract_duality.py`.
Runtimes: seconds to ~1 minute each (`extract_duality` a few minutes).
