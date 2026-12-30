# An aligned dependency branch forces an extension pencil

Date: 2026-08-11T08:20:11+09:00
Agent: codex

## The two-class lemma

Let `S` be a brick over an algebraically closed field and let

```text
0 -> R -> Q -> S -> 0                                  (1)
```

be a nonsplit exact sequence.  If `Ext^1_A(S,S)=0` and
`Ext^1_A(S,Q)!=0`, then

```text
dim_k Ext^1_A(S,R) >= 2.                                (2)
```

Indeed, let `q in Ext^1_A(S,R)` be the class of (1).  The relevant long
exact sequence is

```text
Hom_A(S,S) -> Ext^1_A(S,R) -> Ext^1_A(S,Q)
             -> Ext^1_A(S,S).
```

The identity of `S` is sent to `q`, which is nonzero because (1) is
nonsplit.  A nonzero class `zeta in Ext^1_A(S,Q)` lifts, by rigidity of
`S`, to a class `x in Ext^1_A(S,R)`.  Since `q` maps to zero whereas `x`
maps to `zeta`, the two classes are linearly independent.  This proves
(2).

The dual statement also holds.  If

```text
0 -> S -> K -> R -> 0                                  (3)
```

is nonsplit, `Ext^1_A(S,S)=0`, and `Ext^1_A(K,S)!=0`, then
`dim_k Ext^1_A(R,S)>=2`.  Apply `Hom_A(-,S)` to (3); its connecting map
sends `id_S` to the class of (3), and the same independence argument
applies.

If `R` is a brick Hom-orthogonal to `S`, either conclusion produces an
infinite semibrick by the extension-pencil theorem in claim 38.

## Application to the oriented dependency obstruction

Use the notation of the propagation theorem in claim 47:

```text
0 -> K -> D -> C -> 0,
0 -> B -> U -> Q -> 0,
eta in Ext^2_A(C,B),       eta != 0.                    (4)
```

There are two aligned cases.

1. Suppose the push of `eta` to `Ext^2_A(C,U)` vanishes.  Exactness gives
   a nonzero `zeta in Ext^1_A(C,Q)` mapping to `eta`.  If the chosen upper
   quotient has a nonsplit relative-length-two presentation

   ```text
   0 -> C' -> Q -> C -> 0,
   ```

   where `C,C'` are Hom-orthogonal relative `T`-simples and `C` is rigid,
   then the two-class lemma gives

   ```text
   dim_k Ext^1_A(C,C') >= 2.
   ```

   Claim 38 therefore supplies an infinite semibrick.

2. Suppose the push is nonzero but its pull to `Ext^2_A(D,U)` vanishes.
   Exactness gives a nonzero class in `Ext^1_A(K,U)`.  If the chosen lower
   kernel has a nonsplit relative-length-two presentation

   ```text
   0 -> U -> K -> B' -> 0,
   ```

   where `U,B'` are Hom-orthogonal relative `F`-simples and `U` is rigid,
   then the dual lemma gives

   ```text
   dim_k Ext^1_A(B',U) >= 2,
   ```

   and again claim 38 gives an infinite semibrick.

Thus the multiplicity two seen in the smallest computational survivor is
not accidental.  One extension class is the nonsplit branch itself.  A
second, linearly independent class is forced by lifting the oriented
second-extension obstruction through that branch.  The only escapes from
this argument are a self-extension of the repeated endpoint, failure of
Hom-orthogonality, a longer or differently aligned branch, or survival of
the class on the canonical `Ext^2(D,U)` boundary.

## QPA diagnostic

The bounded source-faithful QPA screen for

```text
A = GF(2)(1 ⇉ 2 ⇉ 3)/(ab,ad+cb)
```

used right modules, the row-vector convention, all indecomposables of
composition length at most five, label length at most three, and at most
three lower labels.  With relation basis `(6,1)` it found the forced cycle

```text
B_6 -> C_0 -> B_6.
```

The relevant upper-label quotient is an indecomposable `Q` with the
nonsplit sequence

```text
0 -> C_1 -> Q -> C_0 -> 0.
```

The screen reports

```text
Ext^1(C_0,C_0)=0,
dim Ext^1(C_0,C_1)=2,
Ext^2(D,U)=0 for every canonical lower-upper pair.
```

The two relative simples are Hom-orthogonal, so the aligned lemma recovers
the extension pencil exactly.  This computation is diagnostic only.  The
same bounded candidate was already excluded universally by the infinite
closed-point family of upper labels in claim 11.

The exact command was

```text
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPATH=../QPA_rust_python/python \
QPA_DERIVE_UPPER=1 QPA_ANALYZE_CYCLES=1 \
QPA_PRINT_EXT2=1 QPA_ONLY_FORCED_CYCLES=1 \
QPA_PRINT_CANDIDATES=1 \
.venv/bin/python \
.research-scratch/brick-semibrick-bicompact/2026-08-10-minimal-pair/search_canonical_pairs.py \
5 3 3 2 2 6,1
```

It used the Python `qpa` package 0.1.0 backed by the source-faithful Rust
QPA port over `GF(2)`.

## Canonical implications

- An oriented cycle class which dies at an aligned rigid two-factor branch
  forces a two-dimensional extension space, not merely one nonzero
  same-side extension.
- When the two branch factors are Hom-orthogonal bricks, this local
  configuration already gives an infinite semibrick.
- The residual finite-cycle problem is reduced further to canonical
  second extensions, self-extending or Hom-comparable repeated endpoints,
  and longer or misaligned branch filtrations.
