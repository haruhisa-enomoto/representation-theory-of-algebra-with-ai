# A bounded pattern forces a mixed-simple escape inside the first syzygy

Date: 2026-08-08T09:48:46+09:00
Agent: codex
Type: proof and reduction

## Statement

Let `A` be a finite-dimensional split basic algebra, let `p` be primitive,
and let `S` be the simple left module at `p`. Suppose

```text
Ext_A^1(S,S)!=0
```

but total self-Ext of `S` is finite-dimensional. Then there is a simple
module `T` not isomorphic to `S` such that

```text
T is a composition factor of Omega_A(S),
Ext_A^n(T,S)!=0 for infinitely many n.                    (1)
```

More precisely, for every loop representative `a` at `p`, claim 9 supplies
a nonzero power `u=a^i` such that `U=Au` has infinitely many marked
extensions. This cyclic module satisfies

```text
U subseteq Omega_A(S),             top(U)~=S,
```

and `T` can be chosen as a composition factor of `rad(U)`.

## Proof

Choose `u=a^i` as in claim 9 and put `U=Au`. Since `u` belongs to the
radical and has right idempotent `p`,

```text
U subseteq rad(Ap)=Omega_A(S).
```

Right multiplication by `u` gives a surjection of left modules

```text
Ap -> U.
```

The class of `u` in `U/rad(U)` is nonzero. Indeed, if
`u in rad(A)U`, then `u=cu` for some `c in rad(A)`; the unit `1-c` would
annihilate `u`, forcing `u=0`. Hence the displayed surjection is a
projective cover. Since `Ap` has simple top `S`,

```text
top(U)~=S.                                                (2)
```

Let `N` be the last degree with `Ext_A^N(S,S)!=0`. From

```text
0 -> rad(U) -> U -> S -> 0
```

the long exact Ext sequence and self-Ext vanishing above `N` give

```text
Ext_A^n(U,S) ~= Ext_A^n(rad(U),S)                         (3)
```

for every `n>N`. Claim 9 says the left side is nonzero for infinitely many
`n`, so the same is true for `rad(U)`.

Take a composition series of `rad(U)`. If every simple composition factor
`V` had `Ext_A^n(V,S)=0` for all sufficiently large `n`, a finite induction
through the long exact Ext sequences would give eventual vanishing for
`rad(U)`, contradicting (3). Thus some simple composition factor `T` has
nonzero `Ext_A^n(T,S)` in infinitely many degrees. It cannot be `S`, whose
self-Ext is bounded. Finally

```text
T in comp(rad(U)),       rad(U) subseteq U subseteq Omega_A(S),
```

which proves (1).

## Interpretation

This identifies the precise way a hypothetical Extension counterexample
must evade localized trace. Infinite recurrence cannot disappear: it moves
from the marked simple to a different simple already occurring inside the
marked first syzygy. Thus the injective dimension of `S` is infinite for a
specific mixed reason, not merely by the abstract contrapositive of Strong
No Loop.

The result does not yet force self-recurrence. A surviving algebra path from
the marked vertex to `T`, together with infinitely many classes from `T`
back to `S`, need not have nonzero Yoneda composites. Proving that some
composite survives is the remaining mixed-Ext no-cancellation problem; it
is not a formal consequence of support alone.

## Canonical implications

- Every bounded-self-Ext counterexample has at least two simple modules.
- The first syzygy contains a different simple whose projective resolution
  returns to the marked vertex infinitely often.
- Any proof by localized trace must control mixed Yoneda composition, not
  only existence of the recurrent mixed Ext classes.
