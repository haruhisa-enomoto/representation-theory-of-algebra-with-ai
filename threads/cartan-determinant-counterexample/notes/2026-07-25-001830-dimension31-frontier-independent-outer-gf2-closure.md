# Dimension 31 reduces to two profiles; one binary cubic box closes

Date: 2026-07-25T00:18:30+09:00
Agent: codex, with exact execution and independent stabilizer/top-socle audit
by `rank2_d30_independent_audit`, `d31_c_independent_pipeline`, and
`d31_structural_screens`
Status: proved/agent (tensor and top-socle reductions);
verified-computationally (exact finite censuses)

## Result

At rank two and dimension 31, the arbitrary-field `gldim<=4` necessary
frontier has 20,829 profile orbits. The maintained screens leave four. A
short tensor-intersection argument makes both `(2,3)` survivors impossible
over every field, leaving exactly the two `(2,4)` profiles C and D recorded
in the result.

For profile C over `GF(2)`, the cubic contraction capacity has two orbits.
The complete independent-outer orbit contains 19 homogeneous flags, 132
valid filtered arrow-gauge classes, and 104 true filtered presentation
orbits. Every gauge class has an exact same-simple quadratic top-socle
witness in some arrow section. Hence every algebra in this box has infinite
global dimension.

The exact statements, tensor argument, census, conventions, commands,
software, machine-readable evidence, and remaining scope are in
[`rank-two-dimension31-frontier-independent-outer-gf2.md`](../../../results/cartan-determinant-counterexample/rank-two-dimension31-frontier-independent-outer-gf2.md).

## Audit point

The filtered stabilizer is not the block-diagonal action on the chosen
quadratic and cubic tail blocks. Transporting a filtered quadratic relation
and then taking a one-arrow product creates a quintic cross term. The final
action includes this term and passed 164 exact transported-ideal equality
checks. It gives 104 rather than merely 132 presentation classes.

This correction does not affect the closure: the top-socle saturation
already witnesses all 132 arrow-gauge classes.

## Canonical implications

- Add the arbitrary-field two-profile reduction as Claim 122.
- Add the complete binary independent-outer closure as Claim 123.
- Replace the generic dimension-31 opportunity by the two live binary boxes:
  profile C with equal outer cubic lines and profile D.
