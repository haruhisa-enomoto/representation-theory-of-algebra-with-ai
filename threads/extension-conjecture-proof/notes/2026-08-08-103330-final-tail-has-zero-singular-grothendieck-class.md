# The final one-loop tail has zero singular Grothendieck class

Date: 2026-08-08T10:33:30+09:00
Agent: codex
Type: proof and obstruction

## Statement

Assume the one-loop, characteristic-zero, bounded-self-Ext hypothesis of
claims 6 and 14--16. Let `P_bullet -> S` be the minimal `A`-projective
resolution, put

```text
b_i=dim_k Ext_A^i(S,S),
N=max{i:b_i!=0},
Gamma=fAf,
X=f Omega_A^(N+1)(S),
V=fAp.
```

Then there is a finite exact `Gamma`-sequence

```text
0 -> X -> C_N -> C_(N-1) -> ... -> C_0 -> 0,             (1)
```

where

```text
C_i ~= V^(b_i) direct-sum Q_i
```

and every `Q_i` is projective over `Gamma`. Consequently

```text
[X]=(-1)^N (sum_(i=0)^N (-1)^i b_i) [V]
```

in `K_0(D_sg(Gamma))`. Claim 2's one-loop Euler identity in characteristic
zero therefore gives

```text
[X]=0 in K_0(D_sg(Gamma)).                               (2)
```

But claim 6 gives `pd_Gamma(X)=infinity`, so `X` is a nonzero object of
`D_sg(Gamma)`. Thus a bounded one-loop counterexample forces a nonzero
singular final-tail object with zero Grothendieck class.

## Proof

Applying the exact idempotent functor `f(-)` to the augmented resolution of
`S` gives an exact complex because `fS=0`:

```text
... -> fP_2 -> fP_1 -> fP_0 -> 0.                        (3)
```

By the definition of `N`, all terms after degree `N` lie in `add(Af)`.
Their restriction is a minimal `Gamma`-projective resolution of `X`, as in
claim 6. Truncating (3) at its degree-`N` cycle gives (1).

The multiplicity of `Ap` in `P_i` is `b_i`. Every other indecomposable
projective summand is `Aq` for `q<=f`, and

```text
f(Ap)=fAp=V,
f(Aq)=Gamma q.
```

This proves the decomposition of `C_i`.

In `K_0(D_sg(Gamma))` the classes of the `Q_i` vanish. Additivity along the
finite exact sequence (1) gives

```text
[X]=sum_(i=0)^N (-1)^(N-i)[C_i]
   =(-1)^N (sum_(i=0)^N (-1)^i b_i)[V].                 (4)
```

Claim 2 states that the integer in parentheses is zero under the present
one-loop characteristic-zero boundedness assumption, proving (2). Finally,
a finite-dimensional module represents zero as an object of the singularity
category exactly when it has finite projective dimension. Claim 6 says that
`X` has infinite projective dimension, so it is a nonzero object.

## Boundary exposed

The restricted finite prefix places `X` in the thick subcategory generated
by the incoming bridge `V=fAp`, but its additive multiplicity there is
exactly zero. This is not an accidental loss of information: the same
zero-Euler condition which survives the derived-intersection trace is what
annihilates the bridge coefficient in (4).

Therefore no argument using only the Grothendieck class, Euler pairing, or
an additive invariant of the finite coresolution can transport claim 16's
Tor-infinite bridge quotient into the Tor-orthogonal module `X`. The missing
information is in the actual differentials of (1), equivalently in the
polynomially branched relation maps. A proof must use those maps or a
nonadditive refinement.

This obstruction is genuine in abstract singularity categories: nonzero
objects with zero Grothendieck class are common, for example direct sums of
torsion classes. Ordinary finite-dimensional realization and the specific
loop-power quotient remain essential.

## Canonical implications

- The final tail lies in `thick_Dsg(Gamma)(fAp)`.
- In characteristic zero its singular Grothendieck class is zero despite
  its infinite projective dimension.
- Additive bridge transport is exactly neutralized by the forced zero Euler
  characteristic; only the differential-level relation data can continue
  the proof.
