# Rank-two dimension-30 global-dimension-four exclusion

Date: 2026-07-24T22:34:41+09:00
Agent: codex, with independent proof, census, symmetry, stabilizer, and
implementation audit by `rank2_d30_independent_audit`
Status: proved/agent (structural reductions);
verified-computationally (exact profile census)

## Result and scope

Let `A` be a finite-dimensional split basic algebra over an arbitrary field
with exactly two simple modules,

```text
dim_k A=30,       det C(A)=-1.
```

Then `gldim(A)>4`. This is a strict bounded-global-dimension exclusion, not
an infinite-global-dimension statement or a nonsplit analogue.

## Complete census

The exact layer enumerator and full symmetry action give

```text
labeled determinant-minus-one Cartans                    6
Cartan orbits                                             2
labeled Cartan-arrow states                              98
state orbits                                             27
labeled profiles                                      4,738
full profile orbits                                   1,351.
```

State orbit sizes are `5*2+22*4=98`; profile orbit sizes are
`333*2+1,018*4=4,738`. Canonical-state enumeration stores 1,481 profile
occurrences: 1,221 full orbits once and 130 twice. Direct labeled
enumeration agrees exactly with symmetry expansion.

The full-orbit old-screen partition is

```text
equal left/right projective Loewy lengths                404
same left- and right-long projective                      605
quadratic-shift failure                                   340
not excluded                                                2.
```

## Terminal-tail contradiction

Both residual orbits have

```text
C=[[4,7],[7,12]],       arrows=(2,5),
H_1=(2,5), H_2=(2,10), H_4=(1,1),
```

with `(H_3,H_5)=((3,2),(2,0))` or `((4,2),(1,0))`. Each orbit has size
four.

On the direct side the complete terminal relation interval is `[0,0]`. On
the opposite side Claim 102's depth-two necessary inequality has

```text
a=12,       b=7,       r=5,       h_2(u)=10.
```

It reads

```text
(a+1)(b-r) <= (b+r)(a-1-h_2(u)),
13*2 <= 12*1,
26 <= 12,
```

which is impossible. The full terminal system equivalently records
`0*z<=-14`; its relation floor and lower bound are eight while its complete
upper bound is `-7`. The second profile also has a later `0*z<=-1`
constraint, but the common depth-two failure already closes both. Across
the eight labeled residual members, four fail on the left and four on the
right.

The argument is field-independent and retains arbitrary filtered
higher-degree relation tails because it uses actual radical layers and
terminal composition multiplicities.

## Implementation and verification

- Program:
  [`rank-two-dimension30-gldim4-terminal-tail.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension30-gldim4-terminal-tail.py)
- Machine-readable result:
  `rank-two-dimension30-gldim4-terminal-tail.json`
- Reusable screen:
  [`gldim_four.py`](../../lib/cartan_rank_two/gldim_four.py)
- Backend: deterministic Python integer arithmetic, Python `3.12.11`
- Field scope: arbitrary
- Nondeterminism: none in mathematical output

Exact command:

```text
/usr/bin/time -f 'external_wall=%e max_rss_kb=%M' \
  uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension30-gldim4-terminal-tail.py \
  --output \
  data/cartan-determinant-counterexample/rank-two-dimension30-gldim4-terminal-tail.json
```

The canonical run took 2.90 seconds internally and 16.13 seconds externally,
including environment startup, with peak RSS 64,360 KiB.

The independent audit did not import the canonical experiment. It
reconstructed every Cartan, state, profile, orbit, stabilizer duplication,
screen status, residual, interval, and terminal constraint with separate
formulas, and matched the maintained program and JSON exactly. The command

```text
uv run python -m unittest tests.test_cartan_rank_two_gldim_four
```

passed all 12 focused tests.
