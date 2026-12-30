# Type-A half-cancellation profiles

## Conventions

For an image-closed interval family `Z`, an extreme interval `X`, and
`D=Z-{X}`, put

```text
Rq = sp(D) - sp(Z),
Rs = si(D) - si(Z),
G  = (sp(D) union si(D)) - ((sp(Z) union si(Z)) - {X}).
```

Thus `Rq` and `Rs` retain the normal/conormal colours, whereas `G` counts
only genuinely new uncoloured extreme summands.  The orientation convention
is `R: i->i+1` and `L: i+1->i`.

## Exact exhaustive census through A6

The source/sink-cover model of claim 49 exhausts every subset for all 63
labelled orientations of `A1,...,A6`.  It tested 13,715,522 image-closed
states and 112,549,745 half cancellations.

| n | orientations | image-closed states | cancellations | max `|G|` |
|---:|---:|---:|---:|---:|
| 1 | 1 | 2 | 1 | 0 |
| 2 | 2 | 16 | 24 | 0 |
| 3 | 4 | 240 | 696 | 1 |
| 4 | 8 | 6,112 | 27,824 | 2 |
| 5 | 16 | 240,000 | 1,524,176 | 2 |
| 6 | 32 | 13,469,152 | 110,997,024 | 2 |

The global side-coloured maxima in this scope are `max |Rq|=3`,
`max |Rs|=3`, and `max |Rq union Rs|=6`; these larger numbers can merely
recolour old opposite-side extremes.  An independent first-principles GF(2)
calculation agrees on every closure and every split-projective/injective mask
for all 15 labelled orientations through `A4` (8,466 subsets, 6,370 closed
states).

## Solver optimization in A7--A9

For each reflection/opposition orbit representative and every possible
deleted interval, a binary MILP exactly linearizes the source/sink OR/AND
conditions, image-closedness of both endpoints, and the indicator of genuine
recruitment.  Each returned integral witness is independently rechecked by
the direct cover implementation.

The recorded runs used Python 3.12.11, NumPy 2.4.3, SciPy 1.18.0, and
HiGHS 1.12.0 under WSL2.

| n | orientation orbits | deleted-interval problems | all statuses | max gap | max `|G|` |
|---:|---:|---:|---|---:|---:|
| 7 | 20 | 560 | optimal | 0 | 3 |
| 8 | 36 | 1,296 | optimal | 0 | 3 |
| 9 | 72 | 3,240 | optimal | 0 | 4 |

These upper bounds have status `verified-computationally`, not
`proved/agent`: HiGHS optimality is not a formal mathematical certificate.
Together with the exhaustive census, the computed maximum sequence through
`A9` is

```text
0, 0, 1, 2, 2, 2, 3, 3, 4.
```

The first rank with three genuine recruits is therefore `A7`, with the
negative minimality part `verified-computationally`.  A field-independent
positive witness is the `m=3` member of the family below.

## Dense unbounded family

For `m>=2`, put `n=2m+1`, orient edge `e` by `L` exactly when
`e mod 4` is `0` or `1`, and delete `X=[1,n]` from the family described in
claim 62.  The exact formulas give `m=(n-1)/2` genuinely new summands.  The
field-independent source/sink checker tests every outside interval and all
four extreme sets for `2<=m<=15`; every row agrees with the formulas.

These computed values originally suggested

```text
max |G| = floor((n-1)/2) for n>=5.
```

Claim 64 now proves this formula for every orientation and every `n>=5`;
the computation is retained as an independent regression check.  See
`threads/image-closed/notes/2026-07-21-030059-exact-type-a-half-cancellation-bound.md`.

The naive proof by assigning a distinct private source/sink to every recruit
cannot work: for `A5` with word `LLRL`, deleting `X=[1,4]` can genuinely
recruit both `[1,5]` and `[2,4]` on the q-side, and both use source `3` as
their private requirement.

## Coloured rank rigidity and maximal words

For a doubly-extreme deletion, order the genuine recruit supports by their
simultaneously increasing endpoints and write their q/s word as
`c_1...c_m`.  For a one-sided deletion all genuine recruits have the active
colour.  Put

```text
E=#{i:c_i=c_(i+1)}.
```

Claim 65 proves, over every field and for every orientation,

```text
n>=2m+E,                                      n>=5,
n>=2m+E+1,                                    n>=6.
```

The rank-five boundary is sharp: `RRLL`,

```text
Z={[1,2],[2,2],[2,4],[4,4],[4,5]},       X=[2,4]
```

has the word `qq`.  The proof uses an exact nonnegative defect identity for
the ordered interval lengths and start increments; each equal-colour
transition consumes two defect units, and equality has an impossible local
quotient/submodule cut once there are at least three recruits.

The colour words of maximum exchanges are completely classified:

- odd `n>=7`: the two alternating words;
- even `n>=8`: the two alternating words and the four words whose unique
  repetition is the first or last transition.

All occur.  For a terminal repeat in `n=2m+2`, use the periodic orientation
`RRLLRRLL...`, delete `X=[2,n]`, and take recruits

```text
J_1=[2,2],                         J_i=[2i,2i+2] (2<=i<=m).
```

The resulting word is `qqsqs...`; duality and reflection give the other
three.  An internal repetition would force a four-interval core of lengths
`(3,3,3,3)` and start increments `(2,4,2)`, while its zero-defect tail can
have only increments one and three.

The construction checker recomputes both closures and all four extreme sets
for `3<=m<=15`.  These checks are independent of the proof.

## Reproduction

```text
bash tools/uv-run python experiments/image-closed/type_a_half_cancellation_census.py --min-n 1 --max-n 6 --crosscheck-small --compact --output /tmp/type_a_half_cancellation_a1_a6.json
bash tools/uv-run python experiments/image-closed/type_a_half_cancellation_milp.py 7 --compact --output /tmp/type_a_half_cancellation_milp_a7.json
bash tools/uv-run python experiments/image-closed/type_a_half_cancellation_milp.py 8 --compact --output /tmp/type_a_half_cancellation_milp_a8.json
bash tools/uv-run python experiments/image-closed/type_a_half_cancellation_milp.py 9 --compact --output /tmp/type_a_half_cancellation_milp_a9.json
jq -s '{schema:"type_a_half_cancellation_milp_a7_a9_v1",status:"verified-computationally",method:"deterministic merge of three compact solver runs",scope:{n_min:7,n_max:9},runs:.}' /tmp/type_a_half_cancellation_milp_a7.json /tmp/type_a_half_cancellation_milp_a8.json /tmp/type_a_half_cancellation_milp_a9.json > /tmp/type_a_half_cancellation_milp_a7_a9.json
bash tools/uv-run python experiments/image-closed/type_a_half_cancellation_dense_family.py --max-m 15 --output /tmp/type_a_half_cancellation_dense_family_m2_m15.json
bash tools/uv-run python experiments/image-closed/type_a_half_cancellation_terminal_words.py --max-m 15 --compact --output /tmp/type_a_half_cancellation_terminal_words_m3_m15_compact.json
```

Machine-readable records:

- `data/image-closed/type_a_half_cancellation_a1_a6.json`
- `data/image-closed/type_a_half_cancellation_milp_a7_a9.json`
- `data/image-closed/type_a_half_cancellation_dense_family_m2_m15.json`
- `data/image-closed/type_a_half_cancellation_terminal_words_m3_m15.json`
