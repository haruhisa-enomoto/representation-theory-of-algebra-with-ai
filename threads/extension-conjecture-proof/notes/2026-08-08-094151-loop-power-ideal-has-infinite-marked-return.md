# A loop power ideal has infinitely many marked returns

Date: 2026-08-08T09:41:51+09:00
Agent: codex
Type: proof using literature machinery

## Statement

Let `A` be a finite-dimensional split basic algebra over a field, let `p`
be a primitive idempotent, let `S` be the simple left module at `p`, and let

```text
a in p rad(A) p,              a notin p rad(A)^2 p
```

represent a loop. Choose `r>0` with `a^r=0`. Then for some
`i in {1,...,r-1}`,

```text
Ext_A^n(Aa^i,S) != 0
```

for infinitely many `n`. In particular, a loop-generated submodule of

```text
Aa subseteq rad(Ap)=Omega_A(S)
```

has infinitely many returns to the marked projective.

This conclusion does not assume bounded self-Ext. Under a hypothetical
Extension counterexample it says that the infinite marked recurrence is
already present inside the first syzygy, but is cancelled on passing from a
loop power ideal to the whole syzygy.

## Localized trace input

Apply Igusa--Liu--Paquette's localized Hattori--Stallings trace construction
to `A^op`. In left-module notation, a module `M` is `p`-bounded when
`Ext_A^n(M,S)=0` for all sufficiently large `n`. The localized trace is
defined for every endomorphism of a `p`-bounded module, is independent of
the chosen resolution and lift, and is additive in short exact sequences of
`p`-bounded modules.

The exact source is Igusa--Liu--Paquette, arXiv:1103.5361v1:

- localized trace and vanishing on complementary projectives: TeX lines
  217--247;
- `p`-bounded resolutions and well-definedness: lines 251--324;
- additivity: lines 336--387;
- the nilpotent-power telescoping argument in the stronger
  finite-injective-dimension setting: lines 396--419.

Only the modules in the finite power filtration below need to be
`p`-bounded; finite injective dimension of `S` is not used.

## Proof

Suppose to the contrary that every left ideal

```text
M_i=Aa^i,                  0<=i<=r,
```

is `p`-bounded. Here `M_0=A` is projective and `M_r=0`.
Right multiplication by `a` is a left `A`-module endomorphism of `A`, maps
`M_i` into `M_(i+1)`, and induces the zero endomorphism on
`M_i/M_(i+1)`.

The quotient `M_i/M_(i+1)` is also `p`-bounded. Indeed, the long exact Ext
sequence for

```text
0 -> M_(i+1) -> M_i -> M_i/M_(i+1) -> 0
```

shows eventual vanishing against `S` once it holds for the first two terms.
Localized-trace additivity therefore gives

```text
tr_p(a|M_i)=tr_p(a|M_(i+1))
```

for every `i`. Telescoping to `M_r=0` yields

```text
tr_p(a|A)=0 in HH_0(A/A(1-p)A).                         (1)
```

The Hattori--Stallings trace of right multiplication by `a` on the left
regular module is the class of `a` modulo commutators (equivalently apply
the cited right-module statement to `A^op`). Thus (1) says that the image of
`a` in

```text
B=A/A(1-p)A
```

is a commutator.

There is an algebra map

```text
B -> pAp / p rad(A)^2 p,             b |-> pbp.
```

It is well-defined because `pA(1-p)Ap` is contained in
`p rad(A)^2 p`. The target is commutative: its residue division algebra is
`k` and the product of any two radical classes is zero. Hence every
commutator in `B` maps to zero. Applied to `a`, this gives

```text
a in p rad(A)^2 p,
```

contrary to the choice of the loop representative. Therefore at least one
`Aa^i`, `1<=i<r`, is not `p`-bounded, proving the assertion.

## Boundary exposed

If total self-Ext of `S` were bounded, then

```text
Ext_A^n(Omega_A(S),S)=Ext_A^(n+1)(S,S)
```

would vanish eventually. For the power ideal `U=Aa^i` supplied above, the
long exact sequence of

```text
0 -> U -> Omega_A(S) -> Omega_A(S)/U -> 0
```

then gives, in all sufficiently large degrees,

```text
Ext_A^n(U,S) ~= Ext_A^(n+1)(Omega_A(S)/U,S).
```

Thus a counterexample must cancel the loop-power recurrence by transferring
it to the quotient of the first syzygy. The trace theorem forces the
recurrence to exist, but does not yet transfer it back to `S`.

This is a genuinely prefix-sensitive constraint and survives claim 8's
tail-only diagnostic. The next obligation is a no-cancellation theorem for
the inclusion `Aa^i -> Omega_A(S)`, not a theorem about the eventual corner
tail alone.

## Canonical implications

- Every loop has a nonzero power ideal whose minimal projective resolution
  visits the marked vertex infinitely often.
- In a hypothetical Extension counterexample, those visits are cancelled
  by the quotient of the first syzygy in arbitrarily high degrees.
- The localized-trace route reduces Extension to controlling this specific
  inclusion-induced cancellation; it does not require finite injective
  dimension of `S`.
