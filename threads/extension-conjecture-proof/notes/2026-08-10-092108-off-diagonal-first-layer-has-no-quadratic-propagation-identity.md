# The off-diagonal first layer has no quadratic propagation identity

Date: 2026-08-10T09:21:08+09:00
Agent: codex
Type: exact guardrail for the radical-depth propagation route

## Statement

Retain Claims 69--70. At a first failed radical stage

```text
A_(r+1)=A/J^(r+1) -> A_r=A/J^r,       r>=2,
I_r=J^r/J^(r+1),
```

write the lifted graded decomposition and the actual differential as

```text
d = [ d_E  u ]
    [  v  d_F ],                                        (1)
```

where `u,v` have coefficients in `I_r`. Then the equation `d^2=0` imposes
no equation at all on `u` and `v`: every idempotent-corner-compatible pair
of such matrices is allowed once `d_E^2=d_F^2=0`.

Consequently Claim 70's off-diagonal obstruction, by itself, does not imply
the matrix-square identities

```text
x^2=qv,       xq=qW
```

required by Claim 57. Any propagation theorem from the radical-depth branch
must use additional ancestry of the selected terminal summand through the
lower bridge/radical layers. It cannot be a formal consequence of the first
commutator and `d^2=0`.

## Proof

Minimality puts every entry of `d_E` and `d_F` in the image of `J`. In
`A_(r+1)` one has

```text
J I_r=I_r J=0,       I_r^2=0,                           (2)
```

because all three products lie in `J^(r+1)`. Squaring (1) gives

```text
d^2 = [ d_E^2+uv       d_Eu+ud_F ]
      [ vd_E+d_Fv      vu+d_F^2 ].                      (3)
```

Every term in (3) containing `u` or `v` vanishes by (2). Hence (3) reduces
to the two independent diagonal equations `d_E^2=d_F^2=0` and contains no
condition on the cross-components.

Conversely, for any two diagonal minimal complexes over `A_(r+1)` and any
corner-compatible matrices `u,v` with entries in `I_r`, formula (3) shows
that (1) is again a differential. Thus the absence of an equation is
literal, not merely failure of the current proof to extract one.

## Boundary exposed

Claim 70 remains useful because it removes internal deformations and
identifies the two directions. But the first path layer forgets precisely
the products that drive Claim 57: multiplying a new-layer coefficient by a
minimal differential or by another new-layer coefficient is already zero.

The radical-depth branch can regain leverage only by retaining the full
filtered lift of the terminal `B^q[-M]` summand and comparing its cross-map
with earlier nonzero layers. In the absence of such an ancestry theorem,
the square top-Yoneda branch has better immediate leverage because its
universal comparison is already invertible on the complete last marked
block.

## Canonical implications

- Off-diagonality is the complete formal consequence at the first radical
  layer.
- The first-layer equation `d^2=0` supplies no matrix-square or recurrence
  identity for the cross-components.
- Claim 57 cannot be applied to Claim 70 without a new filtered-ancestry
  input.
