# The derived-intersection coring and the one-loop Euler obstruction

Date: 2026-08-07T23:53:58+09:00
Agent: codex

## Setup

Let `k` be algebraically closed, let `A` be a finite-dimensional basic
`k`-algebra, and let `S=S_x` be the simple at the primitive idempotent
`e_x`. Put

```text
e = 1-e_x,                 B = A/AeA,
Q = A /^L AeA,             C = B tensor_A^L B.
```

The two derived objects have different structures and must not be
conflated. The idempotent derived quotient `Q` is a nonpositive dg algebra.
The derived self-intersection `C` is naturally a counital derived
`B`-coring, coming from the restriction/extension adjunction. For a
noncommutative quotient it is not naturally a dg algebra.

The map `A -> Q` is a homological epimorphism and `B` is a `Q`-module, so
restriction gives a canonical identification

```text
B tensor_Q^L B ~= B tensor_A^L B = C.                 (1)
```

Thus `C` contains the finite descent data associated to the actual dg
algebra `Q`, but it cannot replace `Q` in a residue-perfectness argument.

## Perfect derived-intersection criterion

### Proposition

There is an equivalence

```text
dim_k Ext_A^*(S,S) < infinity
    iff C is perfect as a B-bimodule.                  (2)
```

When these conditions hold, a minimal finite projective `B^e`-model of
`C` has in homological degree `n` a free term of rank

```text
b_n = dim_k Ext_A^n(S,S).                              (3)
```

### Proof

Use the standard minimal bimodule resolution of a split basic algebra. Its
degree-`n` term is the direct sum, over vertices `i,j`, of the indecomposable
projective bimodule at `(i,j)` with multiplicity
`dim_k Ext_A^n(S_i,S_j)` (with the harmless transpose dictated by the
left/right convention). Tensoring with `B` on both sides kills every
summand except `(x,x)`. The resulting minimal `B^e`-complex computes
`B tensor_A^L B` and has the terms (3).

If total self-Ext is finite, this complex is finite and projective. In the
other direction, a perfect complex over the finite-dimensional local
algebra `B^e` has a finite minimal projective model. Uniqueness of minimal
models and (3) then force all but finitely many `b_n` to vanish. This proves
(2).

Together with claim 1, a hypothetical Extension counterexample therefore
has two simultaneous finite structures:

```text
S is perfect over the dg algebra Q,
C = B tensor_Q^L B is perfect over B^e.                (4)
```

The second line alone is not contradictory: a finite truncation of an
infinite resolution over a local algebra is a perfect complex with
nonzero homology at its left endpoint. The coring/descent structure in
(1), not just the ranks or homology of `C`, is load-bearing.

## One-loop Euler obstruction

Assume now

```text
dim_k Ext_A^1(S,S)=1.
```

By claim 1,

```text
B ~= k[z]/(z^d)                                      (d>=2).
```

In particular `B` is commutative. Put

```text
R=B^e ~= k[z_l,z_r]/(z_l^d,z_r^d),
delta=z_l-z_r in R.
```

The two actions of `z` on `C=B tensor_A^L B` agree in the derived category.
Indeed, lift `z` to `a in e_x A e_x`. Commutativity of `B` identifies left
multiplication by `z` on the first tensor factor with its right `A`-action
by `a`; derived balancing moves that action to the left `A`-action on the
second factor, which is right multiplication by `z`. Hence multiplication
by `delta` is null-homotopic on the perfect `R`-complex `C`.

Take the categorical trace in `HH_0(R)=R`. A null-homotopic endomorphism
has trace zero. On the minimal free model (3), multiplication by `delta`
has trace `b_n delta` in degree `n`. Therefore

```text
(sum_n (-1)^n dim_k Ext_A^n(S,S)) delta = 0 in R.       (5)
```

The element `delta` is nonzero. Since a nonzero scalar from `k` cannot
annihilate it, (5) gives the necessary condition

```text
sum_n (-1)^n dim_k Ext_A^n(S,S) = 0 in k.              (6)
```

Thus in characteristic zero the integer Euler characteristic of the total
self-Ext complex must be exactly zero. In characteristic `p`, it must be
divisible by `p`.

The condition is sharp at the current boundary: Booth's Pagoda simple has
self-Ext vector `(1,1,1,1)` and hence Euler characteristic zero. Its
ambient algebra is not finite-dimensional over `k`; finite-dimensional
central slices restore an infinite self-Ext tail. Consequently (6) removes
all nonzero-Euler one-loop patterns but deliberately does not dispose of the
known Pagoda-shaped obstruction.

## Canonical implications

- Bounded self-Ext is equivalent both to perfection of the residue over the
  idempotent derived quotient and to perfection of the derived
  self-intersection as a `B`-bimodule; the latter is a coring, not a
  substitute dg algebra.
- Over characteristic zero, a one-loop Extension counterexample must have
  zero self-Ext Euler characteristic.
- Any continuation of the one-loop route must use the multiplicative
  descent data in (1) to exclude the zero-Euler Pagoda pattern; ranks,
  socles, and bounded homology of the underlying `B`-complex are
  insufficient.
