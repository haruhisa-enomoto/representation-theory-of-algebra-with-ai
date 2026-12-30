Date: 2026-07-17T14:16:13+09:00
Agent: codex
Type: theory
Campaign: representation-directed-zero-flux
Strand: representation-directed Coxeter sorting
Related strands: killed-Green duality, Hom--Schur criterion

# Split τ-orbits reduce inverse-minor positivity to reflection functors

## Outcome

The most economical route to representation-directed OP is now a relative
BGP-reflection theorem for a deleted set, rather than an abstract root-basis
theorem.  This note proves the elementary reduction which makes that target
precise and identifies the two remaining sign statements.

Let `Gamma` be the directed Auslander--Reiten quiver, read in a linear
extension of its path order, and let `K=H^{-1}` be its mesh matrix.  A deleted
set `D` spells a subword in the Coxeter group of the orbit graph.  Put

```text
G_D = (K_(D,D))^(-1),        N_D = K_(D^c,D) G_D.
```

The other campaign's gamma reduction says that the quotient-side dictionary
will follow from positivity of `G_D` for reduced `D` and the sign comparison
between `N_D` and leftmostness.

## 1. The restricted mesh is obtained by splitting τ-orbits

Form the full induced quiver `Gamma_D` on the vertices in `D`.  Define
`tau_D x=tau x` exactly when both vertices lie in `D`; otherwise make `x` a
projective boundary vertex.  Thus deleting a vertex splits its original
τ-orbit into intervals.

### Lemma 1

If the subword spelled by `D` is reduced, every nonprojective `tau_D`-mesh has
at least one middle in `D`.

Proof.  Suppose `x,tau x` lie in `D` and no middle of the mesh ending at `x`
lies in `D`.  By the interleaving/window lemma, the positions strictly between
`tau x` and `x` whose letters are adjacent to their common letter are exactly
the mesh middles.  Every selected letter between the two occurrences
therefore commutes with that common simple reflection.  In the selected word
the two equal reflections can be commuted together and cancelled, contrary to
reducedness.  QED

Consequently `Gamma_D` is again a directed translation quiver with nonzero
middles.  Its mesh columns are obtained from those of `Gamma` by deleting all
coordinates outside `D`, so

```text
K(Gamma_D) = K_(D,D).                                      (1)
```

This elementary identity is the missing interpretation of the principal
minor: it is not an arbitrary matrix and need not be treated as the Euler
matrix of a mysterious idempotent quotient.  It is the full mesh matrix after
splitting τ-orbits at the deleted vertices.

## 2. The reflection-functor lemma which would prove gamma1

Let `Delta_D` be the orbit graph after splitting.  The reading word of
`Gamma_D` alternates on every edge of `Delta_D`; equivalently, after choosing
the orientation determined by first occurrences, it is a
`(+)-admissible` sink sequence.  This follows directly from the inherited
embedding in the repetition quiver: occurrences on adjacent orbit intervals
interleave, and splitting only shortens the intervals.

For an ordinary acyclic quiver, BGP reflection functors turn a reduced
`(+)-admissible` sequence into genuine preprojective modules.  The exact
reduced-word criterion is Kleiner--Pelley, *Admissible sequences,
preprojective modules, and reduced words in the Weyl group of a quiver*,
arXiv:math/0607001, Theorem `seqreducedwrd`: an admissible sequence is a
shortest annihilating sequence of a preprojective module exactly when its
Coxeter word is reduced.  The local source is
`references/items/arxiv/math-0607001/source/arxiv-source.tex`, especially
lines 643--724.

Applied to `Gamma_D`, the standard reflection-functor construction would give
preprojective modules whose AR meshes are precisely the columns in (1).  Their
Hom-dimension matrix is therefore `K_(D,D)^(-1)`, proving

```text
D reduced  =>  G_D >= 0.                                  (gamma1)
```

There is one exact bridge still to prove before invoking this argument:

> **Split-orbit reducedness lemma.** If the word on `D`, with the original
> orbit labels, is reduced, then the admissible word obtained by giving each
> split τ-orbit its own simple reflection is reduced in `W(Delta_D)`.

This is much smaller than gamma1 and is purely Coxeter-combinatorial.  The
potential obstruction is also explicit: splitting removes edges between
separated orbit intervals, so one must prove that the extra commutations cannot
create a cancellation.  Lemma 1 handles the only local cancellation; a proof
of the full statement should use the canonical decomposition of admissible
sequences into principal sequences in Kleiner--Pelley, rather than arbitrary
braid manipulation.

The arbitrary-word counterexamples do not contradict this route: they contain
two occurrences of an adjacent letter between consecutive equal letters, so
they are not readings of a full repetition-quiver mesh and the split
admissible-sequence construction does not apply.

## 3. The boundary matrix should prove gamma2 and gamma3

Once gamma1 is realized by preprojective modules, the remaining matrix has a
categorical meaning.  For `p` outside `D`, the row

```text
N_D[p,-] = K[p,D] G_D
```

is the Euler-coordinate vector of the boundary simple at `p` against the
preprojective projectives constructed from `Gamma_D`.  In reflection-functor
language it is the dimension vector, with the conventional sign, obtained by
transporting that boundary simple across the selected tail.

The word-side delta walk already transports the corresponding simple root
across exactly the same tail.  The next target is therefore the comparison

```text
row N_D[p,-]  =  occurrence-level lift of the delta-walk root at p.   (2)
```

Under (2), the Coxeter sign dichotomy gives the desired conclusions:

- for reduced `D`, all boundary rows are nonpositive exactly when no unused
  position is a left descent, i.e. exactly when `D` is leftmost (gamma2);
- if `D` is nonreduced but `G_D>=0`, the first cancelling delta walk produces
  a positive boundary coordinate (gamma3).

Thus the full proof route has two focused lemmas, not a new layer of
terminology:

1. prove split-orbit reducedness and obtain gamma1 by BGP/Kleiner--Pelley;
2. prove the boundary-row/delta-walk identity (2), which yields gamma2 and
   gamma3 by the existing exchange theorem.

The opposite algebra reverses the construction and supplies the rightmost
side, so these two lemmas feed directly into the conditional graded-OP
endgame already isolated by the other campaign.

## Proposed ledger changes

- Record Lemma 1 and the principal-minor identity (1) as proved/agent.
- Add the split-orbit reducedness lemma and boundary-row/delta-walk identity
  (2) as the two concrete open targets for the representation-directed
  sorting route.
- Treat BGP/Kleiner--Pelley as the intended positivity engine after the
  split-orbit bridge is proved; do not yet promote gamma1.
- Keep representation-directed weak and graded OP open.
