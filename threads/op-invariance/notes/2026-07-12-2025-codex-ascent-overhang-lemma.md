Date: 2026-07-12 20:25 JST
Agent: codex
Type: proof

# Strict ascent completion proved: the alternative branch must overhang, and the signed cyclic correction balances

This closes the open strict-completion point in
`2026-07-12-2018-codex-ascent-reflection-correction.md`.  Scope: the AR
quiver of a representation-finite artin algebra, with composition length
`ell`; the argument only needs positive mesh subadditivity and strict wall
defects.

## 1. The forced strip

Use the notation of Lemma AS (`2026-07-12-2014-...`):

```text
X_0=P, X_1,...,X_m=I,       tau X_j=X_{j-1},
X_j -> X_{j-1},
X_{j-1} -> X_{j+1}.
```

An alternative middle branch through the first exceptional four-set
propagates by the mesh to vertices `Z_0,...,Z_m` and arrows

```text
Z_0 -> X_0,
X_{j-1} -> Z_j -> X_j,       tau Z_j=Z_{j-1}.          (S)
```

Put `x_j=ell(X_j)`, `z_j=ell(Z_j)`.

## 2. Overhang lemma

**Lemma AO.**  `Z_m` is not injective.  Consequently `Z_{m+1}=tau^{-1}Z_m`
exists and the mesh forces

```text
X_m -> Z_{m+1}.                                      (O)
```

Proof.  Suppose `Z_m` is injective.  At the projective wall `X_0`, (S)
and the ascent give the strict defect

```text
x_0 > x_1+z_0,
```

so `delta_0:=x_0-x_1>0`.  For `2<=j<=m-1`, the displayed predecessors
`X_{j+1},X_{j-2},Z_j` in the mesh ending at `X_j` give

```text
x_j+x_{j-1} >= x_{j+1}+x_{j-2}+z_j,
delta_j:=x_j-x_{j+1} > delta_{j-2}.                  (1)
```

Thus every defined even `delta_{2r}` is positive.

If `m` is odd, `m-1` is even, while injectivity of `X_m` and the ascent
`X_m->X_{m-1}` give `x_m>x_{m-1}`, i.e. `delta_{m-1}<0`, contradicting
(1).

If `m` is even, the last mesh has displayed predecessors
`X_{m-2},Z_m`, hence

```text
x_m+x_{m-1} >= x_{m-2}+z_m.
```

Injectivity of `Z_m` and the arrow `Z_m->X_m` give `z_m>x_m`, so
`x_{m-1}>x_{m-2}`, i.e. `delta_{m-2}<0`.  But `m-2` is even and (1)
(with the projective base case when `m=2`) makes it positive.  This is
again a contradiction.

Therefore `Z_m` is noninjective.  Put `Z_{m+1}=tau^{-1}Z_m`.  Rotating
`Z_m->X_m` backwards gives `X_m->Z_{m+1}`, proving (O). ∎

This explains precisely why the aligned synthetic strip of `...2018`
has no positive additive function.

## 3. Exact endpoint correction, including short strips

The projective end of (S) contains exactly

```text
A_Q  ={X_0,X_1,X_2,Z_2}       (hookless kill, sign +1),
D_Q  ={X_0,X_1,Z_1,Z_2}       (double hook, sign -1).
```

At the injective end, after reversing arrows, Lemma AO supplies exactly

```text
A_S  ={X_{m-2},X_{m-1},X_m,Z_{m-1}}   (sign +1),
D_S  ={X_{m-1},X_m,Z_{m-1},Z_m}       (sign -1).
```

(The formulas are read with the evident overlaps for `m=2`.)  All arrows
and internal tau values are forced by (S), (O), and the ascent/skip row;
they are the canonical `A` and `D1/D2` shapes.  Hence each completed strip
has

```text
(H-D)_Q = 1-1 = 0 = (H-D)_S.                         (2)
```

The collision table for `m=2,3,4` was checked directly from these formulas;
the same four displayed sets give (2), with no exceptional sign.  Scratch
diagnostic `ascent_strip_table.py` verifies (2) for `m=2,...,8`; without
the forced overhang it reproduces the forbidden mismatch `0/1`.

## 4. Impact

The ascent/descent obstruction is closed in AR scope.  The hookless type
`A` and all cyclic double-hook types `D1,D2` cancel strip-by-strip in the
signed correction to `K4=W4-D4+H4`.

The remaining cyclic correction consists only of the fixed-center types
`F1/F2`: projective-injective cases are excluded by Lemma CF; strict-wall
cases remain to be paired rigorously by the decorated-run endpoint table.
The ordinary chain packet `(PKT)` still needs its full DR boundary table.

## Proposed ledger changes

None without owner instruction.  On final assembly, record Lemma AO and
the signed ascent cancellation (2) as proved/agent.
