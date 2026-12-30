# Bull signed exterior block duality in every degree

Date: 2026-07-29T11:26:09+09:00
Agent: codex
Type: proof and exact computation
Strand: cyclic covering and signed 0-Hecke transfer
Campaign: universal OP resolution

## Outcome

The cyclic signed-character identity of claim 19 is `proved/agent` for the
canonical reduced-word automaton of the bull Coxeter graph.  For every word
`w` and every positive exterior degree `k`,

```text
tr B_w^(k) = tr B_(w^rev)^(k),
where B_s^(k) = Lambda^k E_s + q Lambda^k U_s.
```

Together with
`2026-07-29-093853-signed-exterior-block-duality-four-graphs.md` and
`2026-07-29-104832-c4-signed-exterior-block-duality.md`, this proves claim
20 on all six census graphs: affine `A2`, `C4`, paw, diamond, `K4`, and
bull.  By claims 15 and 17--19, cyclic covering OP follows whenever the
full-orbit Coxeter graph is one of these six and the local covering
hypotheses of claim 17 hold.

The general cyclic Coxeter stratum remains open.

## 1. Complete recurrent census

The bull automaton has 236 states.  Its partial-transition semigroup has
exactly 301,833 elements, and no element has more than eight cyclic points.
As proved in the C4 note, a recurrent wedge basis state is exactly a nonempty
union of cycles of a nonempty semigroup transformation.  Hence only degrees
1 through 8 require block analysis; all higher exterior degrees are
transient.

The exact recurrent counts and nontrivial SCC sizes are:

| degree | recurrent subsets | nontrivial block sizes |
|---:|---:|---|
| 1 | 212 | `212` |
| 2 | 838 | `3^2,10,30,178^2,436` |
| 3 | 1,038 | `3^2,10^2,30^10,178^2,356` |
| 4 | 818 | `10^4,30^20,178` |
| 5 | 560 | `10^2,30^18` |
| 6 | 280 | `10,30^9` |
| 7 | 80 | `10^2,30^2` |
| 8 | 10 | `10` |

There are 85 nontrivial recurrent blocks in total.  Five are directly
self-dual and 72 form 36 invertible reverse-dual pairs.

## 2. Exact symmetric kernel chains

The remaining eight blocks have singular symmetric Laurent transports.
For a symmetric intertwiner `J B_s=B_s^T J`, `ker J` is invariant and
`coker J` is dual to `ker J`.  The trace-reversal difference for the block
therefore equals the corresponding difference on `ker J`.  Iterating this
reduction proves reversal once a kernel chain reaches an invertible form.

Sparse linear algebra over `Q(q)` gives:

```text
212 -> 28 -> 4  -> 0       once
178 -> 24 -> 10 -> 0       five times
436 -> 78 -> 18 -> 0       once
356 -> 48 -> 20 -> 0       once.
```

The stage data are:

| top block | top rank | first radical: Hom/rank | second radical: Hom/rank |
|---:|---:|---:|---:|
| 212 | 184 | `40/24` on dimension 28 | `5/4` on dimension 4 |
| 178 | 154 | `17/14` on dimension 24 | `11/10` on dimension 10 |
| 436 | 358 | `126/60` on dimension 78 | `25/18` on dimension 18 |
| 356 | 308 | `56/28` on dimension 48 | `34/20` on dimension 20 |

Here `Hom` is the exact dimension of the symmetric intertwiner space over
`Q(q)`.  Every displayed final rank is full.  The verifier checks each
formal intertwining identity and every rank/kernel sandwich exactly; finite
field arithmetic is used only to accelerate candidate lookup for direct
block partners.

Combining the 77 directly paired blocks and the eight terminating chains
proves the trace identity on every recurrent diagonal block.  Block
triangularity and transience above degree eight prove it in all degrees.

## 3. Reproduction

The complete deterministic certificate was run successfully:

```text
sage -python experiments/op-invariance/cyclic_bull_signed_exterior_duality.py
python -m json.tool data/op-invariance/cyclic_bull_signed_exterior_duality.json
```

Selected degrees can be replayed with `--degree K`.  Artifacts:

- `experiments/op-invariance/cyclic_bull_signed_exterior_duality.py`;
- `data/op-invariance/cyclic_bull_signed_exterior_duality.json`;
- `results/op-invariance/cyclic_bull_signed_exterior_duality.md`.

The computation exhausts the transition semigroup, all recurrent subsets,
all nontrivial SCC blocks, and all residual exact kernel chains.  It is not a
bounded-word test or a specialization-only certificate.

## Canonical implications

- Claim 20 is strengthened from five to all six census Coxeter graphs.
- No graph from the census remains open at the signed-exterior level.
- The remaining cyclic problem is uniform: explain or prove termination of
  recurrent-block Laurent duality beyond the six finite test graphs.
- The repeated `178 -> 24 -> 10 -> 0` type across degrees 2--4 and the sparse
  exact radical systems are new structural data for that uniform problem.
