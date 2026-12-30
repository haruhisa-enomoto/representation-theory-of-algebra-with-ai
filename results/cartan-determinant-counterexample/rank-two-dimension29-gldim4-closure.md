# Rank-two dimension-29 global-dimension-four closure

Date: 2026-07-24T21:37:34+09:00
Agent: codex, with an independent census, symmetry, convention, and
structural audit by `rank2_d29_g4_audit`
Status: proved/agent (structural reductions);
verified-computationally (exact profile census)

## Result and scope

Let `A` be a finite-dimensional split basic algebra over an arbitrary field
with exactly two simple modules,

```text
dim_k A=29,       det C(A)=-1.
```

Then

```text
gldim(A)>4.
```

Together with Claims 95, 101, 102, 105, 106, and 108, this makes the
arbitrary-field split-basic rank-two `gldim<=4` lane empty through dimension
29. This is a strict bounded-global-dimension exclusion and does not address
nonsplit algebras.

## Exact census

Claims 14, 94, 95, and 102 reduce a hypothetical example to a loopless
bipartite radical-layer profile satisfying strict opposite left/right
projective Loewy orders and every terminal radical-tail inequality.

The exact dimension-29 census gives

```text
labeled determinant-minus-one Cartans                    26
full Cartan orbits                                         7
viable labeled Cartans / Cartan orbits                  10 / 3
labeled Cartan-arrow states                               196
full state orbits                                          65

directly enumerated labeled profiles                   28,294
full profile orbits                                     8,266
profile orbit sizes: 2 / 4                          2,385 / 5,881.
```

The direct enumeration over all 196 labeled states agrees exactly with the
symmetry expansion from canonical states. Canonical-state storage has 12,530
profile occurrences: 4,002 full orbits occur once and 4,264 occur twice
because of state stabilizers.

The full-orbit old-screen partition is

```text
equal left/right projective Loewy lengths               2,896
same left- and right-long vertex                        2,294
quadratic-shift failure                                 2,897
old-screen residual                                       179.
```

All 179 residual orbits have `C=[[7,5],[10,7]]`. The full terminal-tail
screen excludes 176 and leaves exactly three orbits, representing six
labeled profiles. Omitting terminal zero layers, they are

```text
A: arrows=(5,1)
   H=(5,1);(3,3);(2,1);(1,1);(2,1);(1,1);(1,1);(1,1);(0,1)
   direct/opposite terminal multiplicity z=2

B: arrows=(7,1)
   H=(7,1);(4,4);(2,2);(1,1);(1,1);(1,1);(0,1)
   direct/opposite terminal multiplicity z=3

C: arrows=(7,1)
   H=(7,1);(4,4);(3,2);(2,2);(0,2)
   direct/opposite terminal multiplicity z=3.
```

Here `H_d=(h_d^0,h_d^1)` records the source-indexed dimensions of
`J^d/J^(d+1)`.

## The `(5,1)` profile is unrealizable

Let `X` be the five-dimensional arrow space `0->1`, let `ky` be the unique
arrow space `1->0`, put `V=X^*`, and work in `gr_J(A)`. In quotient-dual
notation the two degree-four spaces are lines

```text
W_0=H_4^0 <= V tensor V,
W_1=H_4^1 <= V tensor V.
```

Degree-one generation and deletion of the first or last arrow give

```text
H_5^0 <= (W_0 tensor V) intersect (V tensor W_1).       (1)
```

For any two nonzero lines `W_0,W_1`, the intersection in (1) has dimension
at most one over every field. A nonzero tensor in it is pure for both
adjacent bipartitions, and compatibility fixes all three tensor factors up
to scalar. Profile A instead requires `dim H_5^0=2`, so it is not realizable
by an associated graded, and hence not by a filtered, algebra.

## The `(7,1)` profiles have infinite global dimension

Use source-indexed right modules `R_i=e_iA`. Let `T` be the simple at vertex
one, the source of the unique arrow `y:1->0`. The map

```text
R_0 -> e_1J,       a |-> ya
```

is a strict filtered projective cover. For `K=Omega^2(T)` its kernel
filtration satisfies

```text
dim gr_n(K)=h_n^0-h_(n+1)^1,
```

with odd degrees at vertex one and even degrees at vertex zero. Both B and C
give the graded dimension sequence

```text
3,2,1,0,0,...
```

Thus a filtration-one three-space `U<=K e_1` injects into `top(K)`, while
`dim K e_0=2`. Right multiplication by the only arrow leaving vertex one
maps `U` into this two-space, so a nonzero top vector is killed by the whole
radical. It generates a top-socle copy of `T`, hence

```text
T | Omega^2(T).
```

This forces `pd(T)=infinity`. The other member of each size-two profile
orbit is covered by opposition and vertex exchange. Since finite-dimensional
algebras have equal finite left and right global dimensions, B and C cannot
have finite global dimension.

## Verification

The maintained program enumerates every Cartan, arrow state, necessary
radical-layer profile, screen outcome, terminal-tail interval, and full
vertex/opposition orbit. It asserts the exact census and the numerical
premises of all three structural closures.

- Program:
  [`rank-two-dimension29-gldim4-closure.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension29-gldim4-closure.py)
- Machine-readable result:
  `rank-two-dimension29-gldim4-closure.json`
- Reusable screens:
  [`gldim_four.py`](../../lib/cartan_rank_two/gldim_four.py)
- Backend: deterministic Python integer arithmetic, Python `3.12.11`
- Field scope: arbitrary

Exact command:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension29-gldim4-closure.py \
  --jobs 3 \
  --output data/cartan-determinant-counterexample/rank-two-dimension29-gldim4-closure.json
```

The maintained run took 21.29 seconds internally and 27.15 seconds
externally, with peak RSS 148,608 KiB. An independent implementation
reproduced all Cartan, state, profile, orbit, stabilizer, old-screen, and
terminal-tail counts, then audited the tensor-intersection and strict
right-module filtration arguments over arbitrary fields.

## Canonical implications

- Extend the arbitrary-field split-basic rank-two `gldim>4` boundary through
  dimension 29.
- Any split-basic two-simple determinant-minus-one algebra of global
  dimension four has dimension at least 30.
- Dimension 30 is the next rank-two bounded-global-dimension-four target.
