# General-k modulewise delooping obstruction

Date: 2026-08-13T08:02:57+09:00
Agent: Codex (GPT-5)

## Statement

The modulewise strengthening of Guo--Igusa's general-`k` comparison is false.
There is a finite-dimensional monomial algebra `Lambda` and a finitely
generated module `M` such that

```text
2-sub-ddell M = 0 < 2-ddell M.
```

This does **not** settle the algebra-level question

```text
k-ddell Lambda <= k-sub-ddell Lambda,
```

because the algebra invariants are suprema over simple modules and the module
`M` below need not be simple.

## Construction

Use Guo--Igusa's five-vertex monomial algebra from *Derived Delooping Levels
and Finitistic Dimension*, arXiv:2311.00661v2, Example 2.3, TeX lines
406--445.  In the paper's notation let `K=S_1`.  The calculation gives

```text
dell K = 2.                                               (1)
```

The same example revisited at TeX lines 629--633 supplies an embedding

```text
0 -> K -> D -> Q -> 0                                    (2)
```

where `D` is the length-two module with top `S_2` and socle `S_1`, `Q=S_2`,
and

```text
dell D <= 1.                                              (3)
```

Here `(3)` is also forced by the paper's statement at line 633 that the same
length-one sequence proves `k-sub-ddell K<=1` for every `k>1`: the defining
condition on its first term is `k-dell D<=1`, hence `dell D<=1`.

Put `M=Omega K`, and splice the projective-cover sequence

```text
0 -> M -> P -> K -> 0
```

with `(2)`.  This gives an exact sequence

```text
0 -> M -> P -> D -> Q -> 0.                              (4)
```

## The two values

Sequence `(4)` is a length-two certificate for `2-sub-ddell M=0`.  In the
definition of `2-sub-ddell`, with `m=0`, its three terms satisfy

```text
2-dell P = 0,
1-dell D = dell D <= 1,
0-dell Q = 0.
```

Thus `2-sub-ddell M=0`.

On the derived side, `2-ddell M=0` is equivalent to `2-dell M=0`, because a
derived certificate with `m=0` has length zero.  But `2-dell Omega K=0` would
say precisely that

```text
Omega K is a stable summand of Omega^2 N
```

for some `N`.  That is a stage-one ordinary delooping certificate for `K`,
and would imply `dell K<=1`, contradicting `(1)`.  Hence

```text
2-ddell M > 0.
```

## Canonical implications

- Do not attempt to prove the general-`k` algebra comparison through a
  stronger modulewise inequality: that strengthening already fails for
  `k=2` over a finite-dimensional monomial algebra.
- Guo--Igusa's algebra-level general-`k` question remains open here; a future
  proof must use the supremum over simple modules, and a counterexample must
  promote this kind of module obstruction to a simple without another simple
  raising the sub-derived supremum.
