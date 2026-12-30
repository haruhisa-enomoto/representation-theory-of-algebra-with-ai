# A terminal loop-power layer carries the infinite recurrence

Date: 2026-08-08T09:57:48+09:00
Agent: codex
Type: proof and reduction

## Statement

Let `A` be a finite-dimensional split basic algebra, let `p` be primitive,
let `S` be the simple left module at `p`, and let

```text
a in p rad(A) p,             a notin p rad(A)^2 p
```

represent a loop. Choose `r>0` with `a^r=0` and put

```text
U_i=Aa^i                         (0<=i<=r).
```

There is an index `j`, `1<=j<r`, such that

```text
Ext_A^n(U_j,S)!=0                    for infinitely many n,
Ext_A^n(U_(j+1),S)=0                 for all sufficiently large n.   (1)
```

For the single power layer

```text
W=U_j/U_(j+1),                                                   (2)
```

one then has

```text
top(W)~=S,
Ext_A^n(W,S)!=0                      for infinitely many n,          (3)
```

and right multiplication by `a` induces the zero endomorphism of `W`.

If total self-Ext of `S` is finite-dimensional, there is moreover a simple
`T` not isomorphic to `S`, occurring in `rad(W)`, such that

```text
Ext_A^n(T,S)!=0                      for infinitely many n.          (4)
```

Thus the mixed-simple escape from claim 10 can be located in one terminal
layer of the nilpotent loop-power filtration, rather than merely somewhere
inside a loop power ideal.

## Proof

A left module `M` will be called marked-bounded if
`Ext_A^n(M,S)=0` for all sufficiently large `n`. The modules
`U_0=A` and `U_r=0` are marked-bounded. Claim 9 says that at least one
`U_i`, `1<=i<r`, is not marked-bounded. Choose `j` maximal with this
property. Then `U_(j+1)` is marked-bounded, proving (1).

The class of marked-bounded modules is closed under extensions, by the long
exact Ext sequence. Hence the exact sequence

```text
0 -> U_(j+1) -> U_j -> W -> 0
```

and (1) show that `W` is not marked-bounded.

The module `U_j` is cyclic: right multiplication by `a^j` gives a
projective cover

```text
Ap -> U_j.
```

Indeed, its generator `a^j` is nonzero modulo `rad(A)U_j`; otherwise a
unit of the form `1-c`, with `c in rad(A)`, would annihilate `a^j` and force
`a^j=0`. Moreover

```text
U_(j+1) subseteq rad(A)U_j,
```

because `ba^(j+1)=(ba)a^j` and `ba in rad(A)` for every `b in A`.
Therefore quotienting by `U_(j+1)` preserves the simple top, and
`top(W)~=S`. This proves (3).

Right multiplication by `a` maps `U_j` into `U_(j+1)` and maps
`U_(j+1)` into `U_(j+2)`. It therefore descends to the zero
`A`-endomorphism on `W`.

Finally assume total self-Ext of `S` is finite-dimensional. The sequence

```text
0 -> rad(W) -> W -> S -> 0
```

identifies `Ext_A^n(W,S)` with `Ext_A^n(rad(W),S)` in every sufficiently
large degree. Thus `rad(W)` is not marked-bounded. A finite
composition-series induction supplies a simple composition factor `T` of
`rad(W)` which is not marked-bounded. Since `S` is marked-bounded against
itself, `T` is not isomorphic to `S`, proving (4).

## Boundary exposed

The terminal layer `W` removes two possible sources of vagueness in the
trace reduction:

- recurrence is already present in one quotient `Aa^j/Aa^(j+1)`;
- the loop-induced endomorphism on that quotient is strictly zero.

Nevertheless this is not yet a self-return. The module `W` is a subquotient
of `Omega_A(S)`, not generally an object generated from `S` in the derived
category, and a composition factor of `rad(W)` need not occur in the top of
a syzygy of `S`. Consequently support or the zero loop operator alone does
not provide a Yoneda class from `S` to `T` whose products with (4) must
survive.

The next plausible use of (2) is filtered: compare the connecting maps for
successive power layers and ask whether all of the infinitely many mixed
classes in (4) can be killed by the finite exact couple associated to the
`a`-power filtration.

## Canonical implications

- A loop has a single terminal power layer with simple marked top and
  infinitely many marked Ext groups, even though the next power ideal is
  eventually marked-orthogonal.
- In a bounded-self-Ext counterexample, the different simple carrying the
  recurrence occurs in the radical of that layer.
- Any remaining cancellation must be realized inside the finite exact
  couple of the loop-power filtration; it cannot be deferred indefinitely
  to deeper powers.
