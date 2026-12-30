# Split Hom transfer

Date: 2026-08-27T00:27:33+09:00
Agent: codex
Status: proved/agent

## Result

Let `K,A` be finite-dimensional basic `k`-categories and let

```text
F:K→A
```

be a `k`-linear functor.  Suppose the natural Hom map

```text
K(x,y) → A(Fx,Fy)                                      (H.1)
```

has a retraction natural in both variables:

```text
E_x,y:A(Fx,Fy)→K(x,y),          E_x,y F=id.            (H.2)
```

If `K` is representation-infinite, then `A` is representation-infinite.

This is the exact transfer principle needed for explicit affine, zigzag, and
finite-census certificates.  Its proof uses only tensor extension,
restriction, and Krull--Schmidt.

## 1. Extension and restriction

Use right modules.  Restriction along `F` is

```text
F*:mod A→mod K,             (F*N)(x)=N(Fx).
```

Its left adjoint is extension

```text
F_!:mod K→mod A,
(F_!M)(a)=M⊗_K A(F-,a).                                  (1.1)
```

Because both categories and `M` are finite-dimensional, `F_!M` is
finite-dimensional.  At an object `x` of `K`, the adjunction unit is the map

```text
η_M(x):M(x)=M⊗_K K(-,x) → M⊗_K A(F-,Fx)                (1.2)
```

induced by `(H.1)`.

Naturality of `E` in the first variable says that

```text
m⊗a ↦ m⊗E(a)                                             (1.3)
```

respects the balancing relations in `(1.1)`.  Naturality in the second
variable says that these maps assemble over the objects `x` to a morphism of
`K`-modules

```text
π_M:F*F_!M→M.                                            (1.4)
```

Equation `(H.2)` gives

```text
π_M η_M=id_M.                                            (1.5)
```

Thus every finite-dimensional `K`-module is a direct summand of the
restriction of its extension.

## 2. Finite type cannot contain all these retracts

Assume for contradiction that `A` is representation-finite, and choose
indecomposable representatives

```text
N_1,…,N_s.
```

Let `M` be an indecomposable finite-dimensional `K`-module.  Decompose
`F_!M` into the `N_i`.  By `(1.5)`, `M` is an indecomposable direct summand of
the restriction of that finite direct sum.  Krull--Schmidt then makes `M`
isomorphic to an indecomposable direct summand of one of the finitely many
modules

```text
F*N_1,…,F*N_s.                                          (2.1)
```

Each module in `(2.1)` has only finitely many indecomposable summands.
Consequently `K` would have only finitely many indecomposable modules, contrary
to its assumed representation-infinite type.  Hence `A` is
representation-infinite.

## Certificate interface

For a finite source category `K`, a load-bearing finite-type certificate now
needs only:

1. an explicit infinite family of pairwise nonisomorphic indecomposable
   `K`-modules;
2. an explicit functor `F:K→A` respecting the source relations; and
3. coefficient projections `(H.2)` satisfying the finitely many naturality
   equations for source arrows.

All three items are exact finite algebra.  In particular, a sparse integral
matrix for `E` is a complete certificate; no general cleaving-category theorem
or representation-type classification remains hidden behind the word
“cleaving.”

## Canonical implications

- Every future affine occurrence must expose its Hom-bifunctor retraction, but
  may then invoke this theorem for representation-infinite transfer.
- Computer assistance can search for `E`; a small independent checker only
  has to verify `(H.2)` and the source-arrow naturality equations.
