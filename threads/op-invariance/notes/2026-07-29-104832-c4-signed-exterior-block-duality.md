# C4 signed exterior block duality in all recurrent degrees

Date: 2026-07-29T10:48:32+09:00
Agent: codex
Type: proof and exact computation
Strand: cyclic covering and signed 0-Hecke transfer
Campaign: universal OP resolution

## Outcome

The cyclic signed-character identity of claim 19 is `proved/agent` for the
canonical reduced-word automaton of the four-cycle Coxeter graph `C4`.  For
every word `w` and every positive exterior degree `k`,

```text
tr B_w^(k) = tr B_(w^rev)^(k),
where B_s^(k) = Lambda^k E_s + q Lambda^k U_s.
```

Together with the four graphs already treated in
`2026-07-29-093853-signed-exterior-block-duality-four-graphs.md`, this proves
claim 20 on affine `A2`, `C4`, paw, diamond, and `K4`.  By claims 15 and
17--19, cyclic covering OP follows whenever the full-orbit Coxeter graph is
one of these five and the local covering hypotheses of claim 17 hold.

The bull graph and the general cyclic stratum remain open.

## 1. Complete recurrent-state reduction

The canonical `C4` automaton has 125 states.  Its partial-transition
semigroup has exactly 1,928 elements, and no element has more than 16 cyclic
points.

A wedge basis state `A` lies in a recurrent SCC exactly when some nonempty
word transformation restricts to a permutation of `A`.  Equivalently, `A`
is a nonempty union of cycles of an element of the transition semigroup.
Indeed, a return path makes the restriction a permutation; conversely, a
union of cycles returns under a power of the same nonempty word.  It follows
that:

- every nontrivial diagonal SCC block occurs among these cycle unions;
- every exterior degree `k>16` is transient and has only scalar diagonal
  blocks;
- enumeration of the 125-state full wedge spaces is unnecessary.

The exact cycle-union enumeration contains 527,118 recurrent subsets over
degrees 1 through 16.

## 2. Exact Laurent block duality

For each recurrent degree, the verifier constructs every nontrivial SCC and
uses the general pair-transport equation from claim 21:

```text
(d_s(B)-d_s(A)) J[A,B]
 + q epsilon_s(B) J[A,u_s(B)]
 - q epsilon_s(A) J[u_s(A),B] = 0.
```

Short-word characters at two finite-field specializations only index likely
partners.  A pairing is accepted only after reconstructing the formal signed
Laurent transport space, checking every specialized intertwining equation,
and finding a nonzero determinant modulo `2147483647` at
`q=987654321`.  This proves that the formal determinant over `Q(q)` is
nonzero.

Across all degrees there are 44,022 nontrivial recurrent blocks.  They split
as 10 invertibly self-dual blocks and 22,006 invertible reverse-dual block
pairs.  There are no unmatched blocks and no singular kernel-chain
exceptions.

Thus the trace of every diagonal block is invariant under word reversal.
Block triangularity gives the identity for the full exterior
representation.  Degrees above 16 contribute only scalar diagonal blocks,
so the theorem holds for every `k>=1`.

## 3. Reproduction and scope

The closed computation was run degree by degree:

```text
uv run python .research-scratch/op-invariance/signed-fock-20260729/c4_recurrent_duality_probe.py K K
```

for every `K=1,...,16`, with central degrees run in parallel only to reduce
wall time.  The permanent deterministic verifier implements the same
cycle-union and Laurent-certificate argument:

```text
uv run python experiments/op-invariance/cyclic_c4_signed_exterior_duality.py
uv run python experiments/op-invariance/cyclic_c4_signed_exterior_duality.py --degree 1 --degree 16
```

The second command was replayed after packaging and matched the pinned data.
The exact per-degree recurrent counts, SCC sizes, self-dual counts, and pair
counts are stored in:

- `data/op-invariance/cyclic_c4_signed_exterior_duality.json`;
- `results/op-invariance/cyclic_c4_signed_exterior_duality.md`;
- `experiments/op-invariance/cyclic_c4_signed_exterior_duality.py`.

This is a complete finite proof for the canonical `C4` automaton, not a
bounded word search or a sample.

## Canonical implications

- Claim 20 is strengthened from four to five canonical Coxeter graphs by
  adding `C4`.
- The cyclic signed route now leaves bull and the uniform exterior-block
  theorem open.
- Cycle-union enumeration is validated as the practical closed-stratum
  method for automata whose full exterior powers are too large to enumerate.
