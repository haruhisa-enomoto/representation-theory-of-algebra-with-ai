# Resolution-first and direct-existential pilots on binary dimension-25 P2

Date: 2026-07-25
Agent: codex
Status: verified-computationally (Route 1 complete in the stated P2 box; Route
2 complete for one fixed resolution template)

## Scope and conclusion

This audit assumes Claim 171 and the maintained complete binary P2 normal-form
cover. Thus the field is `GF(2)`, path multiplication is left-to-right, QPA
uses right modules, and the profile is

```text
D25-S12-(2,2)-P2
C=[[5,4],[9,7]]
terminal degrees=(5,4;5,4).
```

Route 1 is a substantial improvement for this profile. The coupled
finite-projective-dimension system has exactly 261 distinct projected Betti
tables. Every one requires

```text
beta_2(S1,P0) >= 2,
```

whereas every P2 presentation has only one minimal relation generator in the
relevant corner, so `beta_2(S1,P0) <= 1`. Adding that single bound makes the
complete coupled system infeasible. This closes P2 before enumerating its
131,072 tail assignments.

Route 2 is technically viable but is not yet competitive as a complete
method. A single Z3 model quantifies all 256 exact flat P2 quotients and
excludes the lexicographically first of the 261 Betti templates, but it does
not test the other 260 templates.

## Comparison

| Method | Complete scope in this pilot | Measured work | Assessment |
|---|---|---:|---|
| 0: presentation-first | all 131,072 tails, 256 exact quotients, 12 filtered orbits | 47.72 s | reliable baseline; cost grows with presentation covers and actions |
| 1: resolution-first | all 261 numerical templates, then one universal relation-generator bound | about 2.95 s including the prior 1.14 s cover construction | best first screen here; about 16 times faster than Method 0 |
| 2: direct existential | all 256 flat quotients, one Betti template | 32.28 s | useful residual solver or candidate producer; incomplete as a replacement |

Route 1's additional all-256 QPA second-Betti census took 13.30 seconds. It is
an audit of the universal generator bound, not part of the deployed screen.
Once that bound is known, the reusable screen itself takes about 1.15 seconds
including the existing cover construction, roughly 42 times faster than the
Method 0 baseline.

Timing comparisons are measurements on one machine, not asymptotic claims.
Method 0's number is the sum of the maintained cover-construction and closure
artifacts. Route 2's preprocessing deliberately uses the already enumerated
256-tail flat slice, so it does not replace Method 0's flatness stage.

## Route 1 certificate

The Claim-171 coupled system has 128 nonnegative integer variables and 719
constraints. Z3 blocks only the 16 projected Betti coordinates in degrees
two through five, never auxiliary filtration variables, and proves exhaustion
after 261 projections.

There are ten projected second-Betti types:

```text
[[3,1],[m,2]] or [[4,1],[m,2]],  2 <= m <= 6.
```

QPA independently computes the actual second-Betti matrices for every one of
the 256 terminal-flat quotients:

```text
[[3,1],[1,2]]  for 128 tails,
[[4,1],[1,2]]  for 128 tails,
```

and obtains the same distribution over the opposite algebras. The two sets
are disjoint. More conceptually, for an admissible bound quiver algebra,
`beta_2(S_i,P_j)=dim e_i I/(JI+IJ)e_j`; the P2 normal form supplies only one
generator in the `S1,P0` corner. GLPK and CBC both certify the resulting
720-constraint system infeasible.

## Route 2 certificate and limits

For all 256 flat tails, QPA supplies the multiplication table in the same 25
fixed path representatives. These tables interpolate to an affine
eight-variable algebra family with 117 nonzero product formulas and 125
vector-valued terms. Evaluation of the interpolation is checked back at all
256 points.

For the selected Betti template, the one-sided exact-resolution model has
51,048 Boolean-equivalent variables, 872 packed Z3 symbols, and 1,323
bit-vector equations. It imposes minimal `A`-linear differentials,
augmentation and `d^2=0`, and arbitrary `GF(2)`-linear contracting
homotopies, including terminal injectivity. The result is `UNSAT` in 4.58
seconds after 15.33 seconds of family/QPA preparation and 12.31 seconds of
formula construction.

The same encoding passes two controls on
`GF(2)(1 -> 2 -> 1)/(ab)`: QPA gives global dimension two on both sides, the
correct full resolutions are `SAT`, and a deliberately shortened nonexact
resolution is `UNSAT`.

No Route 1 second-Betti inequality is asserted in the direct model. Its
`UNSAT` result therefore genuinely excludes the selected raw template over
all 256 tails, but says nothing about the other 260 templates. A `SAT` result
would still require QPA validation before becoming a candidate.

## Strategy

For new profiles, first combine the numerical finite-projective-dimension
system with cheap presentation-level bounds on minimal relation generators.
Enumerate projected Betti templates only when the single feasibility test does
not already close the profile. Use the direct existential model after those
screens leave a small residual template set, or when an explicit `SAT`
witness would be especially informative. Keep Method 0 as the complete
fallback and verification route.

## Reproduction

```text
uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension25-p2-gf2/resolution_first.py \
  --output data/cartan-determinant-counterexample/\
rank-two-dimension25-p2-gf2-resolution-first.json

uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension25-p2-gf2/direct_existential.py \
  --case control --timeout 30 \
  --output data/cartan-determinant-counterexample/\
rank-two-dimension25-p2-gf2-direct-control.json

uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension25-p2-gf2/direct_existential.py \
  --case p2 --timeout 10 \
  --output data/cartan-determinant-counterexample/\
rank-two-dimension25-p2-gf2-direct-existential.json

uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension25-p2-gf2/verify_pilots.py
```

The runs used Python 3.12.11, `qpa-rust 0.1.0`, `z3-solver 5.0.0.0`, GLPK
5.0, and CBC 2.10.7.
