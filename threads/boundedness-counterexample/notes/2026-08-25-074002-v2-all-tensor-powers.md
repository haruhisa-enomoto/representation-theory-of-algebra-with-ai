# The v2 transport pool has tensor capacity exactly two

Date: 2026-08-25T07:40:02+09:00  
Agent: codex

Status: `proved/agent`, using the certified positive/strong tables in
[`v2-transport-pair-tensor-gf2.md`](../../../results/boundedness-counterexample/v2-transport-pair-tensor-gf2.md).

## Statement

Let `A` and the six elementary self-orthogonal right `A`-modules

```text
P1, P2, I1, I2, M1, M2
```

be the explicit `GF(2)` v2-transport pool of claim 30.  At every word length
`t>=1`, the exact positive/strong compatibility graph on the `6^t` tensor
words has clique number exactly `2^t`, equal to the rank of `A^(tensor t)`.
Thus no tensor power of this six-letter pool can refute Boundedness.

## Proof

For source letters `U,V`, call the unordered pair mutually positive when
both `Ext_A^{>0}(U,V)` and `Ext_A^{>0}(V,U)` vanish, and put an unordered edge
under a directed strong pair when one direction has both `Hom` and all
positive `Ext` zero.  The certified tables give the mutual-positive edges

```text
P1--P2,  P1--M2,  I1--I2,  I1--M2,  M1--M2
```

and the only strong pairs

```text
P2 -> M1,       M1 -> I2.
```

Their underlying seven-edge graph is bipartite, with color classes

```text
C0 = {P2,I2,M2},       C1 = {P1,I1,M1}.
```

Let `W` be any pairwise compatible set of length-`t` words, using the exact
criterion of claim 20 in both directions.  Send a word to its coordinatewise
color in `{0,1}^t`.  Suppose two words have the same color vector.  No
coordinate between them can be strong, since every strong pair crosses the
coloring.  Compatibility in both directions therefore forces every
coordinate pair to be mutually positive.  Every distinct mutually positive
pair also crosses the coloring, so equal colors force the two letters in
each coordinate to coincide.  The words are equal.  The color map is thus
injective on `W`, and `|W|<=2^t`.

Conversely, all `2^t` words on the alphabet `{M1,M2}` are compatible: every
ordered pair among `M1,M2` is positive.  They are indecomposable by the
elementary-residue tensor argument in claim 20.  They are pairwise
nonisomorphic because `dim M1=(2,0)` and `dim M2=(6,2)`: the support of a
tensor-word dimension vector determines exactly the coordinates occupied by
`M1`.  Hence the upper bound is attained.

As diagnostics, direct exact graph calculations at lengths three and four
gave clique numbers `8` and `16`; the argument above proves all lengths and
does not depend on those bounded calculations.

## Canonical implications

- Claim 30 strengthens from the tensor square to every tensor power.
- The v2 six-letter pool should not be revisited at longer word length without
  adding a genuinely new source module or changing the directed Ext table.
