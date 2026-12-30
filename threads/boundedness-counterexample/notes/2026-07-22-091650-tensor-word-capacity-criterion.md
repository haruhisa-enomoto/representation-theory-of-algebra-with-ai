# Exact tensor-word capacity and a three-module rank-two reduction

Date: 2026-07-22T09:16:50+09:00
Agent: codex

## Exact Kunneth criterion

Let `A` be a finite-dimensional algebra over a field `k`, and let
`M_1,...,M_m` be finite-dimensional right modules.  For an ordered pair of
letters define the nonnegative-coefficient series

```text
E_rs(z) = sum_{d>=0} dim_k Ext_A^d(M_r,M_s) z^d.
```

For words `u=(u_1,...,u_t)` and `v=(v_1,...,v_t)`, put

```text
M_u = M_{u_1} tensor_k ... tensor_k M_{u_t}.
```

The Kunneth formula gives

```text
sum_{d>=0} dim_k Ext_{A^(tensor t)}^d(M_u,M_v) z^d
  = product_j E_{u_j v_j}(z).                         (1)
```

Call `(r,s)` **positive** when all positive `Ext_A^d(M_r,M_s)` vanish, and
call it **strong** when `Hom_A(M_r,M_s)` also vanishes.  Thus `E_rs` is
constant for a positive pair and is the zero series for a strong pair.

Because every coefficient in (1) is a nonnegative integer, its positive-degree
part vanishes exactly in either of the following situations:

1. some coordinate `(u_j,v_j)` is strong, so the entire product is zero; or
2. every coordinate `(u_j,v_j)` is positive, so every factor is constant.

Indeed, if no factor is zero, a product of nonzero nonnegative-coefficient
series is constant only when every factor is constant.  This proves the exact
criterion

```text
Ext^{>0}(M_u,M_v)=0
iff
(some coordinate u_j -> v_j is strong)
or
(every coordinate u_j -> v_j is positive).          (2)
```

It is important that (2) is an equivalence, not merely a sufficient screen.

Suppose now that every `M_r` is indecomposable and elementary:

```text
End_A(M_r)/rad End_A(M_r) = k.
```

Then every tensor word `M_u` is indecomposable.  Indeed,
`End(M_u)` is the tensor product of the local endomorphism algebras; the sum
of the tensor ideals having one radical factor is nilpotent and its quotient
is `k`, so the tensor product is local.  Two words are certainly
non-isomorphic whenever at least one direction between them contains a strong
coordinate, because the corresponding Hom space is zero.

Consequently, any set `C` of words such that (2) holds in both directions for
every pair, and every distinct pair is separated by a strong coordinate in at
least one direction, gives a basic self-orthogonal sum

```text
direct-sum_{u in C} M_u.
```

If `A` is split of rank `n` and `|C|>n^t`, this is a boundedness
counterexample over the split algebra `A^(tensor t)`.

## A five-word code from three source modules

The general criterion has a particularly small rank-two consequence.  Let
`A` be split of rank two and suppose it has elementary indecomposable
self-orthogonal modules `X,Y,Z` satisfying

```text
Ext_A^{>0}(X,Y) = Ext_A^{>0}(Y,X) = 0,
Ext_A^{>0}(X,Z) = Ext_A^{>0}(Z,X) = 0,
Ext_A^{>0}(Y,Z) = 0,

Hom_A(X,Y) = Hom_A(X,Z) = Hom_A(Y,Z) = 0.             (3)
```

There is no condition on `Ext_A^{>0}(Z,Y)`.  In the positive/strong graph,
the pairs `X<->Y` and `X<->Z` are positive in both directions, while
`X->Y`, `X->Z`, and `Y->Z` are strong.

Consider the five right `A tensor A`-modules encoded by

```text
XX, XZ, YZ, ZX, ZY.                                   (4)
```

Applying (2) to the ten pairs in (4) proves positive Ext vanishing in both
directions.  For clarity, a strong coordinate separating each pair can be
chosen as follows:

| pair | strong coordinate in one direction |
|---|---|
| `XX, XZ` | second, `X->Z` |
| `XX, YZ` | first, `X->Y` |
| `XX, ZX` | first, `X->Z` |
| `XX, ZY` | first, `X->Z` |
| `XZ, YZ` | first, `X->Y` |
| `XZ, ZX` | first, `X->Z` |
| `XZ, ZY` | first, `X->Z` |
| `YZ, ZX` | first, `Y->Z` |
| `YZ, ZY` | first, `Y->Z` |
| `ZX, ZY` | second, `X->Y` |

Thus the five words are pairwise non-isomorphic as well as mutually
self-orthogonal.  Each is indecomposable by the elementary-residue argument.
The split algebra `A tensor A` has rank four, so their direct sum has five
summands and refutes boundedness.

This is strictly more targeted than seeking a compatibility triangle over
`A`: the potentially nonzero direction `Ext^{>0}(Z,Y)` is allowed.  It also
uses only three source modules, not a semiorthogonal sequence longer than the
rank as in claim 17.

## Search consequence

For a certified elementary pool, retain two directed relations:

```text
P(r,s): Ext_A^{>0}(M_r,M_s)=0,
S(r,s): P(r,s) and Hom_A(M_r,M_s)=0.
```

Tensor amplification is then a finite word-code problem governed exactly by
(2).  In rank two, the concrete first target is the configuration (3), or any
other five-word code in the same directed data.  Generic gendo pools examined
in scratch had many `P`-edges but almost no `S`-edges; hereditary Kronecker
pools had `S`-edges only along adjacent chains.  Future constructions should
therefore engineer Hom-zero directions together with all-degree Ext control,
rather than merely enlarge pools having many positive-Ext walls.

## Canonical implications

- Exact tensor-word capacity is determined by the positive and strong
  directed relations through criterion (2).
- The three-module configuration (3) over any split rank-two algebra is
  sufficient for a boundedness counterexample over its tensor square.
