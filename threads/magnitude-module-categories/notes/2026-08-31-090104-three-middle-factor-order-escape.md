# Three-middle factor-order escape

Date: 2026-08-31T09:01:04+09:00

Agent: Codex (GPT-5.6)

## Scope and status

This note identifies the exact local mechanism by which a fixed-cokernel
factor order can continue beyond a lower monic port of a three-middle mesh.
The continuation must switch through an upper epic arm at the same mesh and
uses the canonical mixed bridge.  The dual statement controls fixed-kernel
continuation beyond an upper epic port.

The result is `proved/agent`.  Claim 72 is its monochromatic no-escape case.
The global capacity of networks assembled from these switches remains open.

## 1. The local quotient maps

Let

```text
0 -> A --(a_1,a_2,a_3)^T-> B_1 direct_sum B_2 direct_sum B_3
     --(b_1,b_2,b_3)-> X -> 0                           (1)
```

be an almost-split sequence.  Fix a lower monic component `b_j`, put
`C=coker(b_j)`, and write `q:X->C` for the quotient.  For `i!=j`, let `k`
be the remaining index and put

```text
h_i=q b_i:B_i->C.                                       (2)
```

There are exactly two cases, determined by the opposite upper component
`a_k`.

- If `a_k` is monic, Claim 56 gives

  ```text
  0 -> B_i --h_i-> C -> coker(a_k) -> 0,
  ```

  so `h_i` is a proper monomorphism.

- If `a_k` is epic, quotienting `(1)` by the `B_j` component and applying
  exactness gives

  ```text
  0 -> ker(a_k) -> B_i --h_i-> C -> 0.                  (3)
  ```

  Thus `h_i` is epic.  The first map in `(3)` is the restriction through
  `A` which appears in Claim 63's canonical mixed bridge.

## 2. Escape theorem

Suppose

```text
0 -> B' --f-> X' --q'-> C -> 0,              q'=q s,    (4)
```

where `f` is an irreducible monomorphism between indecomposables and `(4)`
is inequivalent to the sequence defined by `b_j`.  Thus `q'` lies farther
from the canonical one-middle anchor than `q` in Claim 31's order.

For each `i!=j`, apply Auslander--Reiten--Smalø, Proposition V.5.6, to the
map `h_i:B_i->C` and the irreducible-monomorphism sequence `(4)`.  One has
one of the alternatives

```text
h_i=q't_i,                         or                 q'=h_i r_i.       (5)
```

If the first alternative held for both indices `i!=j`, then, exactly as in
Claim 72, there would be maps `d_i:B_i->B_j` with

```text
s t_i-b_i=b_jd_i.
```

Hence every component `b_1,b_2,b_3` of the minimal right almost-split map
in `(1)` would factor through

```text
(b_j,s):B_j direct_sum X' -> X.
```

The bicartesian kernel square gives a nonsplit exact sequence with this as
its final map.  It would therefore be right almost split, and its
minimalization would have at most two indecomposable source summands,
contradicting `alpha(X)=3`.

Consequently the second alternative in `(5)` holds for at least one
`i!=j`.  Since `q'` is epic, the corresponding `h_i` must be epic.  By
Section 1, the remaining upper component `a_k` is epic and the factorization
passes through the mixed bridge `(3)`:

```text
q'=h_i r_i,
0 -> ker(a_k) -> B_i --h_i-> C -> 0.                    (6)
```

This proves the local rule:

> Every continuation away from the anchor past a lower monic port of a
> three-middle mesh escapes through an upper epic port at that mesh.

At type `33` there is no upper epic port, so no escape exists.  This recovers
the monic half of Claim 72.  Notice that `(6)` is stronger information than
mere extremality: it identifies the exact opposite-colour bridge whenever
extremality fails.

## 3. Dual rule and network interpretation

Dualizing proves that every fixed-kernel continuation away from the anchor
past an upper epic port must escape through a lower monic port at the same
three-middle mesh.  The intervening third summand carries the dual canonical
mixed bridge.  At type `00` no such lower monic port exists, recovering the
dual half of Claim 72.

Together with Claim 73, a factor-order augmenting path now has only the
following transitions:

1. an opposite-arm two-middle smoothing;
2. a recorded mixed-hook crossing;
3. a colour switch at a three-middle mesh through `(6)` or its dual; or
4. termination at the one-middle anchor or AR boundary.

Thus no additional unrecorded local move is available.  The remaining
problem is global: prove that a closed or deficient network assembled from
these switches is impossible, or has enough mixed-hook and anchor leaves to
satisfy Claim 71's boundary-leaf inequality.

## Canonical implications

- Add the three-middle factor-order escape rule to the claim catalog.
- Use Claims 72--74 as the complete local transition package for the broad
  anchor--hook network.
- Keep the global Hall-capacity and strict spare-leaf assertions open.
