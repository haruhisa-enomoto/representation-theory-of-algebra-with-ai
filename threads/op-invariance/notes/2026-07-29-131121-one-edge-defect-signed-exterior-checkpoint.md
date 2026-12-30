# One-edge defect in the complete Coxeter graph

Date: 2026-07-29T13:11:21+09:00
Agent: codex
Type: proof, computation, and route checkpoint
Strand: cyclic covering and signed 0-Hecke transfer
Campaign: universal OP resolution

## Scope

Let `G_n=K_n-e`, where the missing edge is `{0,1}`.  This note records the
first extension of the complete-graph exterior proof across a deleted edge,
and separates the exact finite theorem from the still-open rank-uniform
pattern.

## Exact finite theorem

For `n=5,6`, on the canonical reduced-word automaton of `G_n`,

```text
tr B_w^(k)=tr B_(w^rev)^(k)
```

for every word `w` and every `k>=1`.  This is `proved/agent`, by the exact
closed certificates in
`../../../results/op-invariance/cyclic_one_edge_defect_signed_exterior.md`.
Every direct pairing is an exact signed Laurent transport, and every residual
kernel chain is computed over `Q(q)`.

Together with the already-proved diamond case `G_4`, the first three ranks of
the family are exact.

## Stable recurrent pattern

Write `r=n-2`.  Closed transition-semigroup enumeration for every
`n=4,5,6,7` gives no recurrent exterior subset above degree four.  The
nontrivial SCCs have the following stable shape:

```text
degree 1: one block A_n,

degree 2: c_n blocks of size 3, two blocks D_n, one block C_n,

degree 3: c_n blocks of size 3, two blocks D_n,
          one block of size 2 dim(D_n),

degree 4: one block D_n,
```

where

```text
dim A_n = (n-2)(n^2+5n+14)/2,
c_n     = (n-3)(n-2)(n+2)/3,
dim D_n = (n-2)(n+1),
dim C_n = (n-2)(n^2+4n+5).
```

The canonical top forms have the observed ranks

```text
rank A_n = (3n^2+25n-56)/2,
rank D_n = 5(n-2),
rank(2D_n block) = 10(n-2),
rank C_n = (n-2)(2n+25).
```

These formulas are exact over `Q(q)` at `n=4,5,6`; the `D_n` and doubled
`D_n` formulas are exact also at `n=7`.  The rank-7 `A_n` and `C_n` values
were verified only after specialization modulo `2,147,483,647`, so the
rank-uniform statement remains open.

## Character-radical structure

At exact ranks five and six, the first radicals are commuting semisimple
0-Hecke modules.  A bit string records the generator values in vertex order.
Only the characters with zero sets

```text
{0,1}, {0}, {1}, and {c} for c in {2,...,n-1}
```

occur.  Their multiplicities fit the following formulas:

| block | each of `{0,1},{0},{1}` | each ordinary `{c}` |
|---|---:|---:|
| `A_n` | `(n^2-5n+4)/2` | `(n^2-n-8)/2` |
| `C_n` | `(n-2)(n-4)` | `n^2-n-8` |
| `D_n` | `0` | `n-4` |

Thus all observed radicals are sums of self-dual one-dimensional characters,
exactly as in the complete-graph theorem, but with three new special
characters caused by the commuting pair `{0,1}`.

The cross-degree data also expose the weaker mechanism relevant to OP itself.
The size-three degree-two and degree-three blocks have matching characters;
all copies of `D_n` have the same character; and the doubled degree-three
block has twice that character in every tested word through length five.
Consequently the alternating virtual character empirically reduces to

```text
[A_n] - [C_n] + [D_n].
```

This cancellation is not yet recorded as a rank-uniform theorem.  It is,
however, the first concrete realization of the alternating-degree route left
open by the generic affine 0-Hecke obstruction.

## Automaton classification behind the formulas

The small roots of `G_n` are

```text
alpha_i,
alpha_i+alpha_j  ({i,j}!={0,1}),
alpha_0+alpha_1+alpha_c  (c>=2).
```

Apart from the empty state, the `n` simple states, and
`{alpha_0,alpha_1}`, every automaton state lies in one recurrent component.
Under `S_{n-2} x S_2`, that component has 19 state types.  Counting those
types gives

```text
|A_n|=(n-2)(n^2+5n+14)/2.
```

This finite type classification explains why the rank-uniform problem is
tractable: the remaining proof is an equivariant finite table plus the ranks
of three `S_{n-2} x S_2`-equivariant Laurent forms, rather than a new
semigroup enumeration at every rank.

## What remains open

The exact family theorem for every `n` still needs:

1. a proof from the 19-type transition table that the listed recurrent SCCs
   are complete and no fifth recurrent point occurs;
2. explicit radicals for `A_n`, `C_n`, and `D_n` with the multiplicities
   above;
3. nondegeneracy of the quotient forms, most naturally by decomposing the
   three permutation modules under `S_{n-2} x S_2`;
4. either an exact cross-degree cancellation theorem for the virtual
   character or degreewise closure of the remaining blocks.

The failed rank-7 `Q(q)` elimination was a harness-scale issue: the
410-dimensional bulk rank computation reached 4.6 GB before termination.
Finite-field elimination returned rank 195 immediately.  This does not
indicate a mathematical failure; it shows that the next step should be the
equivariant determinant calculation, not larger generic elimination.

## Canonical implications

- Claim 20 gains the exact noncomplete graphs `K_5-e` and `K_6-e`.
- Opportunity O2 now has a concrete one-edge-defect proof target with three
  stable modules and explicit conjectural radical multiplicities.
- The rank-7 finite-field profile is retained only as bounded evidence.
