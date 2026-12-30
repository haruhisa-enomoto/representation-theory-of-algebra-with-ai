# The intertwiner space is a pair-transport system; six-graph census and consistency instance

Date: 2026-07-27T23:46:37+09:00
Agent: claude
Thread: op-invariance
Depends on: claim 21 and
`notes/2026-07-27-233616-zero-hecke-factorization-and-symmetry-free-duality.md`.
Scratch: `.research-scratch/op-invariance/zero-hecke-reversal-20260727/`
(`pair_groupoid.py` with `pair_groupoid_out.txt`, `defect_potential.py`,
`setstat_potential.py`).

## 1. Theorem: intertwiners are transport characters

For the canonical automaton with letter operators `B_s = E_s + qU_s`, the
condition `J B_s = B_s^T J` (bilinear form making every `B_s`
self-adjoint, `sigma = 1`) is entrywise equivalent to the three relation
families on state pairs

```text
(1) x, y both s-readable:      J[x.s, y] = J[x, y.s]
(2) x s-readable, y s-blocked: J[x.s, y] = -q^{-1} J[x, y]
(3) y s-readable, x s-blocked: J[x, y.s] = -q^{-1} J[x, y]
```

(expand `B_s` and compare coefficients; blocked columns of `E_s` and the
absence of self-loops do the bookkeeping).  Hence the full intertwiner
space is computed with no linear algebra: build the graph on state pairs
with edge weights 0 (cut shift) and +-1 (crossing), take connected
components, and call a component consistent when every cycle has zero net
crossing weight.  The intertwiner space has dimension = number of
consistent components; a basis element per component assigns `(-q)^pot`
along the transport, and the space is closed under transpose since the
relation set is swap-symmetric.  Interpretation: rule (1) shifts a cut
through a virtual biinfinite configuration (past state, future state);
rules (2), (3) are weighted crossings where the partner side blocks the
letter.  This is the well-definedness statement behind the boolean Hankel
form of the reduced-word language, now with the exact q-weights.

## 2. Census: all components consistent, chains terminate

`pair_groupoid.py`, exact component analysis; generic character mod p at a
random q; the intertwining identity `J B_s = B_s^T J` verified explicitly
mod p on every graph; kernel chains dense mod p:

| graph | states | components | consistent | generic J rank | chain |
|---|---:|---:|---:|---|---|
| affine A2 | 16 | 7 | 7 | 16: invertible | closed at depth 0 |
| C4 | 125 | 32 | 32 | 125: invertible | closed at depth 0 |
| paw | 60 | 11 | 11 | 56, ker 4 | terminates depth 1 |
| diamond | 56 | 7 | 7 | 52, ker 4 | terminates depth 1 |
| K4 | 35 | 6 | 6 | 27, ker 8 | terminates depth 1 |
| bull | 236 | 25 | 25 | 207, ker 29 | 29 -> 4 -> 0, depth 2 |

The affine A2 component count 7 equals the symbolic solution-space
dimension of the previous note, confirming the theorem end to end.  The
affine graphs close at depth 0: the global `sigma = 1` character is
invertible, so `pi ~= pi^(vee)` outright; the earlier blockwise
identity-sigma failures on C4 were an artifact of forcing self-pairing,
resolved by the global form pairing sibling blocks.

## 3. A consistency instance from the spherical-descent theorem

The simplest potential inconsistency would be a transport cycle that
walks the x-coordinate around an automaton cycle with word `v` while `y`
stays blocked at every letter, giving net crossing `l(v) != 0`.  This
cannot happen on any Coxeter graph: an automaton cycle forces its word's
element to be straight, so `supp(v)` is non-spherical; a state blocked on
all of `supp(v)` would contain `alpha_s` for every `s` in `supp(v)`,
making all of `supp(v)` right descents of a group element — but descent
sets are always spherical.  So the blocking structure kills the obvious
obstruction on every graph.  (A pure counting argument cannot do this:
signed closed-walk lengths only constrain net crossings modulo the gcd of
automaton cycle lengths, which is typically 1.)

## 4. Potential-formula refutations

Two closed-form candidates for the transport potential are refuted
exactly:

- min-defect `F(x,y) = min l(a)+l(b)-l(ab^{-1})` over representatives:
  diagonal pairs give full cancellation `2 l(a)` while the actual
  potential stays bounded (21 mismatches on affine A2 at ball 8);
- the bounded set statistics `|x cap y|`, `-|x cap y|`, `|x|+|y|`,
  `|x cup y|`: none is constant plus potential on components (all four
  fail on affine A2, paw, K4, C4).

The potential is a bounded, blocking-sensitive statistic of the pair; its
closed form is open and not needed for the census.  Two more exact
refutations from the same session: the simple-root intersection count
`-#{s: alpha_s in x cap y}` matches all sampled potentials on the small
affine A2 components but violates the edge relations globally on all
seven graphs tested (adjacent-letter corrections are real), and the
Poincare-series ansatz `J = sum_u lambda^(l(u)) e_(A(u)) e_(A(u^-1))^T`
at `lambda = -1/q` (or `1/q`) is symmetric with the right support shape
but fails intertwining by a structural defect: exact +-1 entries at
`(emptyset, {alpha_s})` for the acting letter plus non-decaying tails,
stable under truncation depth and Cesaro averaging.  The obstruction is
that left multiplication acts on states by root additions
(`A(su) = A(u) cup ({u^{-1}alpha_s} cap Sigma)`), not automaton steps,
and `U_s`-fibers are not singletons, so the `u -> us` reindexing does not
telescope.  A correct closed construction must weight by a crossing
statistic, not by length alone.

## 5. The remaining lemma, final form

By claims 20 and 21 and Section 1, the cyclic stratum O2 reduces to two
statements about the pair-transport system of each one-cycle-plus-trees
graph:

1. **Consistency**: every component carries zero net crossing on cycles
   (empirical 6/6 graphs; Section 3 proves the leading obstruction away
   on all graphs).
2. **Termination**: the generic consistent-character `J` has a kernel
   chain reaching an invertible stage (empirical 6/6, depth <= 2; depth 0
   on the affine graphs).

Both are now finite, elementary combinatorial-linear statements about
small-root automata — no Hecke algebra, no masks, no straightness.

Winding reformulation of consistency (proved): along any edge, the x and
y coordinates move by read/unread automaton steps — T1 moves them
oppositely, T2/T3 move one side while the other is blocked — and the
crossing weight is exactly minus the blocked reads.  Summing around a
closed path, net crossing = -(net x-steps + net y-steps).  So consistency
says precisely: the coupling forces the two automaton walks of a closed
transport path to wind oppositely.  Free windings are multiples of
automaton cycle lengths; the blocking conditions must forbid all unequal
combinations.  Section 3 is the pure-winding instance (y frozen); the
general case should follow by pushing the descent-set argument through
mixed cycles: whenever the x-walk gains net winding, the y-walk must
absorb it through the cut shifts, because sustained blocking on one side
pins `alpha_s`-membership constraints that only finitely many states
satisfy.  The
natural next steps: prove consistency by extending the Section 3 blocking
argument to mixed cycles (the crossing letters of a transport cycle
assemble into descent data of the virtual configuration), and attack
termination via the observed structure that kernels are supported on the
wild blocks and shrink by an order of magnitude per step.

## 6. Reproduction

`uv run python pair_groupoid.py [graphs]` (seconds per graph, bull ~2
min), `defect_potential.py affineA2 8`, `setstat_potential.py`.
