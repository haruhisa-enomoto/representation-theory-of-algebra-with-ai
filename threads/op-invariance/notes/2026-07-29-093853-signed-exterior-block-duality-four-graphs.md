# Signed exterior block duality closes four cyclic Coxeter graphs

Date: 2026-07-29T09:38:53+09:00
Agent: codex
Type: proof and exact computation
Strand: cyclic covering and signed 0-Hecke transfer
Campaign: universal OP resolution

## Outcome

The cyclic signed-character identity of claim 19 is `proved/agent` for the
canonical reduced-word automata of affine `A2`, paw, diamond, and `K4`.
For every word `w=s_1...s_n` and every positive exterior degree `k`,

```text
tr B_(s_n)^(k)...B_(s_1)^(k)
 =
tr B_(s_1)^(k)...B_(s_n)^(k),

B_s^(k)=Lambda^k E_s + q Lambda^k U_s.
```

This is the required label-separated statement, not an ordinary exterior
power of the degree-one transfer.  Consequently the full alternating virtual
character is inversion-invariant on every word for these four graphs.  By
claims 15, 17, 18, and 19, the cyclic covering OP theorem follows whenever
the full-orbit Coxeter graph is one of these four and the covering hypotheses
of claim 17 hold.

The cases `C4` and bull from the old degree-one census are not proved here.
The general cyclic stratum remains open.

## 1. Exterior pair transport

Let `A,B` be `k`-subsets of automaton states.  For a letter `s`, write

```text
d_s(A) = 1  iff every member of A can read s,
u_s(A) = sorted image of A under U_s,
epsilon_s(A) = sign of the sorting permutation.
```

The image `u_s(A)` is undefined when two states collide.  On the exterior
basis,

```text
B_s^(k) A
 = d_s(A) A + q epsilon_s(A) u_s(A),
```

with the second term omitted when undefined.  Therefore
`J B_s^(k)=(B_s^(k))^T J` is entrywise

```text
(d_s(B)-d_s(A)) J[A,B]
 + q epsilon_s(B) J[A,u_s(B)]
 - q epsilon_s(A) J[u_s(A),B] = 0.                 (1)
```

Because `u_s(A)` can be defined only when `d_s(A)=1`, every instance of
(1) is either a two-cell relation

```text
J[x]=plus-or-minus q^e J[y]
```

or forces one cell to zero.  Thus in every exterior degree the intertwiner
space is a signed Laurent transport system on pairs of wedge states.
Collisions introduce zero components but no higher-arity relation.  This
proves the general exterior pair-transport reduction.

## 2. Recurrent SCC reduction

The `U_s`-transition graph on `k`-subsets simultaneously block
triangularizes every `B_s^(k)`.  Singleton diagonal blocks contain no
`U_s` self-loop and are scalar, hence reversal-invariant.  It is enough to
pair the nontrivial SCC blocks with their reversed-transpose duals, allowing
the symmetric kernel-chain cancellation of claim 20 for a self-block.

A `k`-subset belongs to a nontrivial SCC exactly when a nonempty word
transformation restricts to a permutation of it.  It is therefore a union
of cycles of an element of the finite transition semigroup.  Exact semigroup
enumeration gives:

| graph | automaton states | semigroup size | maximum recurrent points |
|---|---:|---:|---:|
| affine `A2` | 16 | 77 | 3 |
| `K4` | 35 | 2,358 | 3 |
| diamond | 56 | 8,361 | 4 |
| paw | 60 | 9,030 | 4 |

Hence all higher exterior degrees are simultaneously triangular with scalar
diagonal and require no further calculation.

## 3. Exact block certificates

In each remaining degree, the verifier constructs the SCCs and solves (1).
For a consistent transport component, a value at one cell determines every
other value as a signed Laurent monomial.  A nonzero determinant after
specialization modulo the prime `2147483647` at `q=987654321` certifies that
the formal Laurent determinant over `Q(q)` is nonzero.  All direct block
pairings pass.

Three degree-two self-blocks have singular canonical forms.  Polynomial
domain linear algebra over `Q(q)` gives terminating exact symmetric kernel
chains:

```text
K4:       36 -> 12 -> 0,
diamond:  74 -> 8  -> 0,
paw:      77 -> 10 -> 4 -> 0.
```

The final nonzero determinants are respectively

```text
-11502921902160,
3581822944,
240(3q^2+10)(5q^2+6).
```

The full SCC census, direct pair counts, stage Hom dimensions, and
determinants are pinned in the machine-readable certificate.

## 4. Reproduction

```text
uv run python experiments/op-invariance/cyclic_signed_exterior_block_duality.py
python -m json.tool data/op-invariance/cyclic_signed_exterior_block_duality.json
```

Artifacts:

- `experiments/op-invariance/cyclic_signed_exterior_block_duality.py`;
- `data/op-invariance/cyclic_signed_exterior_block_duality.json`;
- `results/op-invariance/cyclic_signed_exterior_block_duality.md`.

## Canonical implications

- Claim 20 is upgraded from a degree-one prototype to the full signed
  exterior reversal theorem on affine `A2`, paw, diamond, and `K4`.
- Claim 21 now records the general exterior pair-transport reduction while
  retaining the degree-one crossing-DAG structure.
- The exterior mismatch correction remains valid: the new theorem repairs
  four graphs by a direct exterior argument, not by reviving the false
  degree-one inference.
- The cyclic opportunity now starts with `C4`, bull, and a uniform proof of
  exterior block transport, rather than redoing the four closed graphs.
