# Rank-two dimension-31 frontier and the independent-outer binary box

Date: 2026-07-25T00:18:30+09:00
Agent: codex, with exact execution and independent stabilizer/top-socle audit
by `rank2_d30_independent_audit`, `d31_c_independent_pipeline`, and
`d31_structural_screens`
Status: proved/agent (tensor and top-socle reductions);
verified-computationally (the exact finite censuses stated below)

## Results and scope

For a finite-dimensional split basic algebra over an arbitrary field with
exactly two simple modules, dimension 31, determinant `-1`, and hypothetical
global dimension at most four, the necessary radical-layer frontier reduces,
up to vertex exchange and opposition, to the following two profiles:

```text
C = [[6,5],[11,9]], arrows = (2,4),

C: (2,4);(3,6);(5,1);(2,2);(4,0),
D: (2,4);(4,6);(7,1);(1,2);(2,0).
```

The exact profile screen initially leaves two further `(2,3)` profiles, but
they are unrealizable over every field.

For profile C over `GF(2)`, the cubic line has exactly two realizable orbits.
This record completely closes the independent-outer orbit

```text
q = b tensor u tensor c,  with b,c linearly independent.
```

Every algebra in this exact binary presentation box has infinite global
dimension. This does not close profile C's equal-outer orbit, profile D, or
the independent-outer orbit over fields other than `GF(2)`.

## Arbitrary-field dimension-31 frontier

The complete exact census is

```text
labeled determinant-minus-one Cartans                         28
Cartan orbits                                                   7
viable labeled Cartans                                         12
viable Cartan orbits                                            3
labeled Cartan-arrow states                                   288
state orbits                                                   72
labeled necessary profiles                                 83,316
full profile orbits                                        20,829
old-screen residual orbits                                    200
terminal-tail survivor orbits                                   4.
```

The old-screen orbit partition is

```text
equal left Loewy lengths                                    6,420
same left- and right-long projective                        7,495
quadratic-shift failure                                     6,714
not excluded                                                  200.
```

The terminal-tail screen removes 196 of the last 200 orbits and leaves

```text
A: (2,3);(3,5);(5,1);(1,1);(2,1);(1,2);(2,0),
B: (2,3);(3,5);(6,1);(1,1);(1,1);(1,2);(2,0),
C: (2,4);(3,6);(5,1);(2,2);(4,0),
D: (2,4);(4,6);(7,1);(1,2);(2,0).
```

For A and B, let `X` be the two-dimensional source-zero arrow space. The two
relevant degree-four quotient-dual spaces are lines, whereas the prescribed
source-zero degree-five quotient has dimension two. First- and last-arrow
deletion force

```text
W_5^0 <= (W_4^0 tensor X) intersect (X tensor W_4^1).
```

The intersection of these adjacent products of two nonzero lines has
dimension at most one over every field: a nonzero common tensor is pure for
both outer flattenings, and compatibility fixes its middle factor up to
scale. This contradicts `dim W_5^0=2`, excluding A and B.

## Binary cubic types in profile C

Write `X=GF(2)^2`, `Y=GF(2)^4`, and
`q=W_3^1 <= Y tensor X tensor Y`. High-degree deletion forces

```text
W_4^0 = X tensor q,
W_4^1 = q tensor X,
W_5^0 = X tensor q tensor X.
```

If `e(q)<=X tensor Y` and `f(q)<=Y tensor X` are the two contraction
supports, the five-dimensional other cubic space must contain

```text
(X tensor f(q)) + (e(q) tensor X).
```

The exact tensor census starts with 242,175 nonzero tensors having both
outer contraction ranks at most two. The dimension-five capacity leaves 675
tensors in two `GL(2,2) x GL(4,2)` orbits:

```text
q = b tensor u tensor b                    orbit size  45
q = b tensor u tensor c, b,c independent  orbit size 630.
```

## Independent-outer presentation census

Fix the independent-outer representative, encoded as bit vector `2` in
`Y tensor X tensor Y`. Its stabilizer has order 192. The homogeneous census
is

```text
raw quadratic-space pairs                              7,112,889
quadratic-pair orbits                                      46,360
capacity-valid pair orbits                                      8
upper homogeneous representatives                              24
true homogeneous flag orbits                                   19.
```

The graded stabilizer orders are

```text
16 (4 flags), 32 (6), 48 (1), 64 (2), 96 (5), 192 (1).
```

Quadratic-to-quartic and cubic-to-quintic tails give an 18-dimensional
binary tail space. Cubic arrow lifts form a six-dimensional gauge. The exact
degree-three-to-degree-five PBW obstruction has rank 7 on two flags and rank
10 on seventeen flags. Hence the valid tail quotient contains

```text
2*2^(18-6-7) + 17*2^(18-6-10) = 132
```

gauge classes, representing 8,448 raw valid arrow-lift presentations.
Maintained truncated-ideal calculations give the prescribed dimension 31
on every one of the 132 representatives and dimension 29 on a deliberately
chosen obstructed representative for each flag.

After a passing QPA preflight, `qpa 0.1.0` independently constructs all 132
quotients. Every quotient is admissible, has dimension 31 and Loewy length
6, and has repository-convention Cartan matrix `[[6,5],[11,9]]`. QPA's raw
Cartan convention gives the transpose.

The full filtered stabilizer action is not block diagonal. Moving a chosen
cubic minimal complement by a forced cubic product contributes the quintic
tail of a filtered quadratic relation. Including this cross term reduces
the 132 gauge classes to 104 true filtered presentation orbits:

```text
orbit size 1: 80 orbits
orbit size 2: 22 orbits
orbit size 4:  2 orbits.
```

The completed audit checks 164 exact transports of truncated two-sided
ideals across all nineteen flags.

## Infinite-global-dimension certificate

For a filtered presentation, take the kernel of each quadratic-to-quartic
tail map. This is its actual space of pure quadratic zero-relations in the
chosen arrow section. The four maintained full-factor intersections test
the two vertices and both multiplication orientations.

A nonzero intersection gives a minimal-relation top vector killed by the
radical. It is a same-simple top-socle direct summand of a second syzygy over
`A` or `A^op`. That simple therefore has infinite projective dimension.

For every one of the 132 arrow-gauge classes, exhaustive saturation through
all 64 arrow lifts finds such a witness. The side-mask distribution is

```text
mask 8: 68 classes
mask 9: 64 classes.
```

Thus all 132 gauge classes, and hence all 104 true filtered presentation
orbits, have infinite global dimension.

## Computation and verification

The compact arbitrary-field frontier and binary cubic classifier are
reproduced by

```text
uv run python \
  experiments/cartan-determinant-counterexample/\
rank-two-dimension31-gldim4-frontier.py \
  --output data/cartan-determinant-counterexample/\
rank-two-dimension31-gldim4-frontier.json

uv run python \
  experiments/cartan-determinant-counterexample/\
rank-two-dimension31-profile-c-cubic-types-gf2.py \
  --output data/cartan-determinant-counterexample/\
rank-two-dimension31-profile-c-cubic-types-gf2.json
```

The independent-outer pipeline is

```text
BOX=experiments/cartan-determinant-counterexample/\
rank-two-dimension31-profile-c-independent-outer
DATA=data/cartan-determinant-counterexample/\
rank-two-dimension31-profile-c-independent-outer

uv run python $BOX/homogeneous.py \
  --output $DATA-homogeneous.json

uv run python $BOX/tail_validity.py \
  --homogeneous $DATA-homogeneous.json \
  --verify-all-gauge-classes \
  --output $DATA-tail-validity.json

uv run python tools/research_preflight.py --profile qpa
uv run python $BOX/qpa_admissibility.py \
  --homogeneous $DATA-homogeneous.json \
  --tail-spaces $DATA-tail-validity.json \
  --output $DATA-qpa-admissibility.json

uv run python $BOX/filtered_stabilizer.py \
  --homogeneous $DATA-homogeneous.json \
  --validity $DATA-tail-validity.json \
  --ideal-audit \
  --output $DATA-filtered-stabilizer.json

uv run python $BOX/top_socle.py \
  --homogeneous $DATA-homogeneous.json \
  --validity $DATA-tail-validity.json \
  --stabilizer $DATA-filtered-stabilizer.json \
  --output $DATA-top-socle.json
```

The exact stabilizer artifact preserves the completed 350.36-second run and
its 164 ideal-transport checks; it was not repeated merely to update the
promoted filename. The other promoted stages were run successfully with
Python 3.12.11. Their current internal runtimes were 74.62 seconds
(frontier), 12.06 (cubic types), 20.00 (homogeneous flags), 30.12
(tail validity), 23.68 (QPA), and 20.73 (top-socle). The mathematical output
and ordering are deterministic.

Conventions: coefficients are in `GF(2)` for the presentation box; paths are
encoded left-to-right; relations have degree `2+4` or `3+5` components.
QPA is used only for quotient structure here, so module side is not
applicable.

## Remaining dimension-31 work

Over `GF(2)`, the remaining boxes are profile C with equal outer cubic lines
and profile D. Over an arbitrary field, profile C outside the binary
independent-outer slice and profile D also remain. No conclusion about the
complete dimension-31 `gldim<=4` target follows yet.
