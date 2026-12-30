# Dimension-31 profile C closes over `GF(2)`; profile D reduces to 150 cubic types

Date: 2026-07-25T00:51:08+09:00
Agent: codex, with exact computation by `d31_equal_outer_pipeline` and
`d31_profile_d_cubic_types`
Status: proved/agent (top-socle and grading implications);
verified-computationally (the exact finite censuses below)

Subsequent status: Claim 161 closes the remaining profile-D types and the
complete binary dimension-31 `gldim<=4` box. The counts below preserve this
earlier reduction checkpoint; see the
[`complete binary closure`](rank-two-dimension31-gf2-gldim4-closure.md).

## Result and scope

At the dimension-31 rank-two `gldim<=4` frontier, Claim 122 leaves

```text
C=[[6,5],[11,9]], arrows=(2,4),

profile C: (2,4);(3,6);(5,1);(2,2);(4,0),
profile D: (2,4);(4,6);(7,1);(1,2);(2,0).
```

Over `GF(2)`, profile C has exactly two possible cubic tensor orbits.
Claim 123 closed the independent-outer orbit. The present calculation closes
the equal-outer orbit, so every algebra in the complete binary profile-C box
has infinite global dimension.

For profile D over `GF(2)`, the complete necessary cubic classification has
252 orbits. Exact presentation censuses close 102 of them: all 88 with
`dim e(q)=3`, and the 14-orbit invariant stratum
`(2,3,1,0,7)`. Exactly 150 cubic types remain. These are finite-field
statements; profile D is not closed, and neither conclusion extends profile C
or D to another field.

## Equal-outer profile C

Fix the equal-outer cubic representative

```text
q=b tensor u tensor b
```

in `Y tensor X tensor Y`, where `dim X=2` and `dim Y=4`. Its stabilizer has
order 2,688. The complete homogeneous and filtered census is

```text
raw quadratic pairs                              7,112,889
quadratic-pair orbits                                5,136
capacity-valid pair orbits                              89
upper homogeneous flags                                209
true homogeneous flag orbits                           174
naive tail/gauge classes                         2,328,576
PBW-flat arrow-gauge classes                          4,487
raw flat arrow lifts                                55,096.
```

Saturating the four maintained quadratic top-socle tests through every arrow
lift closes 4,466 classes. The remaining 21 classes comprise 168 arrow
lifts. Every lift has a strictly positive integral arrow weighting making
all chosen minimal filtered relations homogeneous: seven classes contain the
path-length presentation and 14 require nonconstant positive weights.

A nonzero top-socle test splits a same-simple socle-top vector from a second
syzygy over the algebra or its opposite, forcing infinite projective
dimension. For the 21 residual classes, Claim 10's positive-grading
determinant theorem contradicts finite global dimension because the target
Cartan determinant is `-1`. Thus the complete equal-outer box has infinite
global dimension.

The compact summary is
`rank-two-dimension31-profile-c-equal-outer-summary.json`.
The 21 residual classes and explicit weights are in
`rank-two-dimension31-profile-c-equal-outer-positive-weights.json`.
The three larger deterministic intermediate censuses remain ignored under
`.research-scratch/`; the summary records their decisive invariants and the
tracked programs reproduce them.

## Complete profile-D cubic census

Put `X=GF(2)^2`, `Y=GF(2)^4`, normalize the quartic factor line to
`ka<=X`, and let the nonzero cubic line be represented by
`q in Y tensor X tensor Y`. Define

```text
e(q)<=X tensor Y,       f(q)<=Y tensor X,
E_a={y in Y : a tensor y lies in e(q)},
s=dim((E_a tensor X) intersect f(q)).
```

The seven-dimensional other cubic layer must contain

```text
(a tensor f(q))+(e(q) tensor X),
```

of dimension `2 dim e(q)+dim f(q)-s`. Requiring this dimension to be at most
seven forces a nonzero first-factor annihilator. Normalizing a chosen
annihilator reduces the exhaustive scan to `2^24-1` tensors. Under
`Stab_GL(X)(a) x GL(Y)`, the exact census gives

```text
allowed tensors in the normalized slice             363,279
enhanced (q, chosen annihilator) orbits                  410
ordinary (a,q) orbits after forgetting it                252
allowed q before quotient                          2,303,535.
```

The orbit-size reconstruction accounts for every nonzero annihilator choice,
each orbit size divides 40,320, and their sizes sum to 2,303,535. The complete
invariant distribution and representatives are in
`rank-two-dimension31-profile-d-gf2-cubic-types.json`.

## Closed profile-D strata

For all 88 cubic types with `dim e(q)=3`, exact homogeneous enumeration gives

```text
raw quadratic pairs                                  669,848
capacity-valid quadratic pairs                           221
homogeneous flags before stabilizers                      181
homogeneous flag orbits                                    98
tail-gauge classes before PBW validity                  4,032
PBW-valid tail-gauge classes                              146.
```

The PBW equations were checked against the exact truncated ideal on 903
targeted tails. Every one of the 146 valid classes has an arrow-lift-saturated
quadratic top-socle witness. QPA 0.1.0 constructs all 146 quotients and checks
dimension 31, Loewy length six, admissibility, and repository Cartan matrix
`[[6,5],[11,9]]`.

The invariant stratum

```text
(dim e,dim f,dim E_a,s,forced dimension)=(2,3,1,0,7)
```

contains 14 cubic orbits and 1,412,670 raw quadratic pairs. Seven homogeneous
flags survive capacity, yielding 224 tail-gauge classes and exactly seven
PBW-valid classes. All seven have saturated top-socle witnesses, and QPA
checks all seven target quotients.

Thus every presentation in these 102 cubic types has infinite global
dimension. The remaining profile-D census consists of seven `e`-rank-one
types and 143 `e`-rank-two types.

## Programs, commands, and software

The tracked programs are
[`rank-two-dimension31-profile-c-equal-outer`](../../experiments/cartan-determinant-counterexample/rank-two-dimension31-profile-c-equal-outer/)
and
[`rank-two-dimension31-profile-d-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension31-profile-d-gf2/).
They use repository left-to-right alternating-path conventions.

The equal-outer stages run successively as

```text
uv run python <equal-dir>/homogeneous.py --output <homogeneous.json>
uv run python <equal-dir>/tail_validity.py \
  --homogeneous <homogeneous.json> --output <flatness.json>
uv run python <equal-dir>/top_socle.py \
  --homogeneous <homogeneous.json> --flatness <flatness.json> \
  --output <top-socle.json>
uv run python <equal-dir>/residual_weights.py \
  --homogeneous <homogeneous.json> --flatness <flatness.json> \
  --top-socle <top-socle.json> --output <positive-weights.json>
```

The profile-D pipeline runs as

```text
rustc -O <profile-d-dir>/cubic_types.rs -o <cubic-binary>
<cubic-binary> <cubic-types.json>
uv run python <profile-d-dir>/e3_homogeneous.py \
  --cubic <cubic-types.json> --output <e3-homogeneous.json>
uv run python <profile-d-dir>/e3_top_socle.py \
  --flags <e3-homogeneous.json> --output <e3-top-socle.json>
uv run python <profile-d-dir>/e3_validity.py \
  --flags <e3-homogeneous.json> --top-socle <e3-top-socle.json> \
  --output <e3-validity.json>
uv run python tools/research_preflight.py --profile qpa
uv run python <profile-d-dir>/e3_qpa.py \
  --flags <e3-homogeneous.json> --validity <e3-validity.json> \
  --output <e3-qpa.json>
uv run python <profile-d-dir>/e2_f3_r7_stratum.py \
  --cubic <cubic-types.json> --output <e2-stratum.json>
```

The recorded environment is Python 3.12.11, Rust 1.88.0, and `qpa` 0.1.0
over `GF(2)`. QPA is used for quotient and Cartan checks here, so no module
side is involved. All enumeration and output ordering are deterministic.

## Remaining scope

The binary profile-D scope described here was subsequently closed `252/252`
at global-dimension bound four. Nonbinary profile-C and profile-D
realizations remain separate field scopes.
