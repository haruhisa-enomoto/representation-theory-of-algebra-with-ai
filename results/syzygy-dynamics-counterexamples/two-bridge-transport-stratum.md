# Two-reverse-bridge transport stratum

Status: verified-computationally

## Command

```text
uv run python -u experiments/syzygy-dynamics-counterexamples/verify_two_bridge_transport_stratum.py
```

The machine-readable output is
`data/syzygy-dynamics-counterexamples/two-bridge-transport-stratum.json`.

## Scope and conventions

- Engine: the `qpa` Python binding backed by `qpa-rust` version `0.1.0`.
- Field: `GF(3)`.
- Modules: right modules; paths are written in traversal order.
- Quiver: a marked loop `a:1->1`, a forward bridge `b:1->2`, two
  reverse bridges `c1,c2:2->1`, and away loops `u,v:2->2`.
- The away corner is the commutative exterior packet

  ```text
  u^2=0,  v^2=0,  v*u=u*v.
  ```

- Write `T=(t_ij)`, where every `t_ij` is one of the nine linear forms
  `alpha*u+beta*v` over `GF(3)`. The remaining relations are

  ```text
  a^2=b*c1,
  a*b=b*(u+v),
  c_i*a=t_i1*c1+t_i2*c2,
  c1*b=2*u*v,
  c2*b=gamma2*u*v.
  ```

Associativity of the prescribed transport is exactly the coefficient
condition

```text
T^2 = [[2,0],[gamma2,0]] * u*v.
```

The census enumerates all `3^8=6561` coefficient matrices `T`. Exactly 234
satisfy this coherence condition. No path-length truncation or extra
finite-dimensionality relation is imposed.

## Outcome

All 234 coherent presentations are finite-dimensional and retain the full
two-bridge reverse block: the away projective has dimension vector `(8,4)`.
Their marked-simple resolutions fall into exactly three classes.

```text
171 cases:  dim A=24,  Omega^4(S) isomorphic to S
 45 cases:  dim A=26,  Omega^2(S) isomorphic to Omega(S)
 18 cases:  dim A=25,  Omega^5(S) isomorphic to
                       Omega^2(S) direct-sum Omega(S)
```

These are all-degree certificates, not finite-window observations. The first
class has the initial marked profile

```text
1,1,1,0,1,1,
```

so its degree-three zero is temporary and repeats with period four. The
second class is periodic after the first syzygy. In the third class, applying
the syzygy functor to the displayed direct-sum isomorphism gives, for every
`r>=0`,

```text
Omega^(r+5)(S) isomorphic to
Omega^(r+2)(S) direct-sum Omega^(r+1)(S).
```

Consequently its marked multiplicities satisfy

```text
d_n=d_(n-3)+d_(n-4)  for n>=5
```

and are nonzero in every degree. Thus none of the 234 algebras is a
counterexample to the Extension Conjecture.

## Interpretation

This closes the complete coherent coefficient stratum for this particular
rank-one forward-square architecture over `GF(3)`. A second reverse bridge
does create genuine two-dimensional transport, but it does not create a
permanent handoff away from the marked vertex: coherence closes the syzygies
into period four, period one, or an additive recurrence.

The result is not a no-go theorem for arbitrary two-vertex algebras. In
particular it does not cover two independent forward bridges, higher-rank
loop-square factorizations, larger away corners, or other relation shapes.
Those are exactly the changes capable of breaking the rank-one identity
`a^2=b*c1` on which this stratum is built.
