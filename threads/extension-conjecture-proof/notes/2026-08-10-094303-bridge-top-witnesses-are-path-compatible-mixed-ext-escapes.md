# Bridge-top witnesses are path-compatible mixed-Ext escapes

Date: 2026-08-10T09:43:03+09:00
Agent: codex
Type: ambient interpretation of the square-branch corner-top witness

## Statement

Retain Claims 67 and 74 in the square branch `q=0`. Work with right
modules, put `S=S_p`, and suppose the universal corner tail map extends.
Then there is a primitive idempotent `e_y<=f` such that

```text
p A e_y != 0,
Ext_A^(M+1)(S_p,S_y) != 0.                              (1)
```

Thus vanishing of Claim 66's corner extension obstruction forces a mixed
Ext class one degree after the last self-return whose endpoint is connected
to `p` by an actual nonzero outgoing Peirce component.

Applying the statement to `A^op` gives the dual alternative: if the
opposite universal comparison is also square and its corner obstruction
vanishes, then some `e_z<=f` satisfies

```text
e_z A p != 0,
Ext_A^(M+1)(S_z,S_p) != 0.                              (2)
```

The vertices `y,z` need not coincide, and the Yoneda product of the two
mixed classes is not asserted to be nonzero.

## From a corner top to the correction resolution

Write

```text
K_E=p rad(A)^2+pAfA,
Y=Omega_A^M(K_E)f.
```

Claim 74 gives a component `h:U=pAf->Y` which is nonzero on semisimple
`Gamma=fAf`-tops. Hence some simple right `Gamma`-module `S_y` occurs in
both `top_Gamma(U)` and `top_Gamma(Y)`.

The first occurrence implies `Ue_y=pAe_y!=0`, proving the first part of
(1). For the second, use the exact-induction description of the final tail:
the minimal `Gamma`-projective resolution of `Y` induces to the wholly
complementary minimal `A`-projective tail of `Omega_A^M(K_E)`. Therefore
the multiplicity of `e_yA` in the projective cover of
`Omega_A^M(K_E)` is the multiplicity of `e_yGamma` in the projective cover
of `Y`. Since `S_y` occurs in `top_Gamma(Y)`, this gives

```text
Ext_A^M(K_E,S_y) != 0.                                  (3)
```

## The universal-kernel sequence shifts the witness

The defining exact sequence is

```text
0 -> K_E -> p rad(A) -> T=S_p tensor_k E^* -> 0.        (4)
```

At degree `M`, its long exact Ext sequence contains

```text
Ext_A^M(p rad(A),S_y) -> Ext_A^M(K_E,S_y)
 -> Ext_A^(M+1)(T,S_y).                                 (5)
```

The projective-cover sequence

```text
0 -> p rad(A) -> pA -> S_p -> 0
```

and `T~=S_p^m` identify the two outer groups in (5) with

```text
Ext_A^(M+1)(S_p,S_y),
Ext_A^(M+1)(S_p,S_y)^m.                                 (6)
```

If the common group in (6) were zero, exactness would force the middle
group in (5) to vanish, contradicting (3). This proves (1).

Passing to `A^op` and translating by finite-dimensional duality gives (2).

## Boundary exposed

The square branch can no longer hide entirely inside `fAf`. If its corner
`Ext^1` obstruction vanishes, it produces a mixed ambient class beyond the
last self-Ext degree, and that class points along a nonzero bridge out of
the marked vertex. The opposite branch analogously points back into the
marked vertex.

This is not yet a self-return. Even when `y=z`, two nonzero mixed Ext
classes can have zero Yoneda product; when `y!=z`, a connecting corner
class is additionally required. The next proof obligation is therefore to
show that the actual universal comparison maps make one such concatenation
nonzero, rather than relying on support or arbitrary Ext products.

## Canonical implications

- A square, extendable right universal comparison gives the outgoing
  witness (1).
- The opposite comparison gives the incoming witness (2).
- A bounded square candidate must kill every resulting high-degree
  concatenation back to `S_p`.
