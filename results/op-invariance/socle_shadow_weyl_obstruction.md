# Socle-shadow/Weyl obstruction certificate

Date: `2026-07-11T20:43:02+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/socle_shadow_weyl_obstruction.py`

Conventions: right modules.  Fac closure uses all displayed Horn premises,
including the arity-two generation `{P1,P2} -> I2`.  This is a fixed exact
comparison, not a census.

## Same separated-socle algebra, different boundary tensors

The split lollipops with `x^2=0` and `x^3=0` have the same semisimple quotient
and the same two-sided radical-socle bimodule, hence the same

`H_soc = A3 disjoint-union A1`, with `1+ -> 2- <- 2+`.

Their exact profiles are respectively

`[1, 2, 3, 3, 2, 1]` and `[1, 2, 3, 4, 4, 3, 2, 1]`.

Even the four cells marked by whether `a` and `x^(m-1)` are hit differ.  In
the JSON, bit `10` means only `a` is hit and bit `01` means only the deep-loop
ideal is hit.

## Socle-shadow fibres

The hereditary target has 12 quotient-closed states in its epimorphism locus.
For `m=2`, the shadow map is bijective on the five indecomposables and on all
12 states.  For `m=3`, it is still onto those 12 target states, but its fibre
sizes are `7` singletons, `4` doubletons, and one fibre of size `5`.
Already `{S2}` and `{S2,U2}` are quotient-closed source states of ranks one
and two with the same shadow `{S2+}`.

## Bruhat intervals survive only in the target

Using `c=s_1 s_0 s_2` for the inward `A3`, the no-`a` and no-`x` loci in
`L_Q(H_soc)` are upper Bruhat intervals.  Their threshold words are
`s_0 s_1` and `s_2 s_1`; each has 24 elements after the isolated `A1` factor,
with relative profile `[1,4,7,7,4,1]`.  Each interval meets the 12-state
socle-shadow image in six states.  Its pullback nevertheless depends on the
hidden Loewy length: the no-`a` counts are `6` and `8`, and the no-deep-loop
counts are `6` and `12`, for `m=2,3` respectively.

## Crossing, bowtie, and hidden-layer D5 controls

The crossing algebra and the hidden-layer D5 quotient have isomorphic full
separated-socle algebras, both `2*A2 disjoint-union 6*A1`.  Each crossing edge
has one active projective-injective lift.  For the D5 edge `i+--j-`, both
`P_i` and `I_j` lift the same mixed `A2` root, but they are distinct:
`dim P_i=4`, `dim I_j=3`.  The lost datum is the path `u c` in
`soc(P_i)/e_i*Omega`.  The bowtie supplies the cyclic exposed control: both of
its isolated edges again have singleton projective-injective active loci.
