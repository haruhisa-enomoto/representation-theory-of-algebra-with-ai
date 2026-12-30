# Rank-three global-dimension-three frontier through dimension 19

Date: 2026-07-24T16:34:09+09:00
Agent: codex, with independent arithmetic and mathematical audit by
`rank3_g3_independent_audit`
Status: exact arithmetic verified-computationally; structural screen
proved/agent

## Question and scope

The computation enumerates every necessary radical-layer profile for a
split basic algebra over an arbitrary field with exactly three simple
modules,

```text
det C(A)=-1,       14<=dim_k A<=19,
gldim(A)<=3.
```

It proves that dimensions 14--18 have no such algebra and identifies the
exact numerical frontier at dimension 19. The profile lists are necessary
dimension data, not assertions that every profile is realizable.

## Completeness beyond strongly connected quivers

The program enumerates strongly connected ordinary quivers. This is complete
for the stated problem by Claim 94.

Indeed, order the strongly connected components of a reducible three-vertex
quiver topologically. The Cartan matrix is block triangular. A singleton
diagonal block is `[1]`, because any nontrivial path leaving and returning
would merge components. If the full determinant is `-1`, a two-vertex
diagonal block therefore has determinant `-1`. Its full subquiver is convex,
so `gldim(A)<=3` would induce a split-basic rank-two determinant-minus-one
convex algebra of global dimension at most three, contradicting Claim 94.

## Numerical screen

Write

```text
H_d(t,s)=dim e_t J^d/J^(d+1)e_s,
R(s,t)=number of arrows s->t,
E=C^(-T).
```

Every actual radical profile occurs in the enumerated numerical universe:
`H_1=R^T`, the higher layers exhaust `C-I-H_1`, nonzero radical powers have
no gaps, and degree-one generation gives for every split `d=u+(d-u)`

```text
H_d(t,s)
 <= sum_v H_u(v,s) H_(d-u)(t,v).                (1)
```

For the radical-graded algebra, first- and last-arrow deletion bound the
degree-`d` minimal-relation corner by

```text
rho_d(s,t) <= min(
  sum_v R(s,v) H_(d-1)(t,v),
  sum_v H_(d-1)(v,s) R(v,t)
) - H_d(t,s).                                  (2)
```

Summing (2) through the truncating degree bounds the graded second Betti
matrix. The radical-filtration spectral sequence gives the cornerwise
inequality

```text
beta_2(A)<=beta_2(gr_J A),                      (3)
```

and composition dimensions of `Omega^2` give a second upper bound.

If a minimal resolution terminates by degree three, Euler gives

```text
beta_3=beta_2+I-R-E.                            (4)
```

Thus (4) supplies entrywise lower bounds on `beta_2`. Moreover, a projective
of globally maximal Loewy length cannot occur in the terminal third term:
its injection into the radical of a projective sum would kill its deepest
nonzero radical layer. The screen enforces this on both `A` and `A^op`.
Finally, determinant `-1` already rules out termination by degree two.

## Exact arithmetic

The complete pipeline is:

| `D` | Cartan compositions | Labeled `det=-1` Cartans | Strongly connected labeled pairs | Nonnegative left/right `Omega^2` | `J^3` capacity | Pair orbits | Cartan orbits | Profile orbits | Survivors |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 14 | 75,582 | 1,518 | 31,608 | 8,772 | 3,744 | 337 | 40 | 449 | 0 |
| 15 | 125,970 | 2,550 | 79,230 | 22,086 | 10,680 | 900 | 72 | 1,415 | 0 |
| 16 | 203,490 | 3,150 | 133,680 | 35,622 | 21,408 | 1,790 | 93 | 3,411 | 0 |
| 17 | 319,770 | 5,502 | 352,578 | 97,083 | 62,253 | 5,248 | 209 | 12,039 | 0 |
| 18 | 490,314 | 5,106 | 398,922 | 111,126 | 81,054 | 6,801 | 177 | 20,040 | 0 |
| 19 | 735,471 | 9,918 | 1,132,566 | 316,224 | 236,226 | 19,797 | 420 | 70,945 | 182 |

The code also reproduces the canonical dimension-13 regression:
`148` pair orbits, `31` Cartan orbits, and no bounded survivor.

At dimension 19, Claim 19 removes five of the `182` profiles. A universal
positive-arrow-weight certificate removes another `36`, leaving

```text
141 profile orbits on 44 pair orbits and three Cartan matrices.
```

Their total arrow-count distribution is

```text
7:8,       8:38,       9:54,       10:33,       11:8.
```

The eight seven-arrow profile boxes have respectively

```text
0, 468, 4,200, 43,008, 68,160, 177,723, 224,448, 1,983,744
```

raw `GF(2)` reduced-basis assignments when ordered by cost. The zero box has
no factorial normal language, so that numerical profile is unrealizable
over any field. Thus `140` of the `141` profiles remain after this first
presentation-realizability test.

Correction: the seven nonzero costs in this paragraph are ordinary
length-first Gröbner-chart costs, not complete radical-filtered profile
costs. This does not affect the exact arithmetic theorem through dimension
18 or the 141-profile dimension-19 necessary frontier. The corrected
radical-filtered costs, coverage argument, and subsequent closures are in
[`rank-three-dimension19-arrow7-radical-filtered-correction.md`](rank-three-dimension19-arrow7-radical-filtered-correction.md).

## Implementation

- Program:
  [`rank-three-gldim3-frontier-d14-d19.py`](../../experiments/cartan-determinant-counterexample/rank-three-gldim3-frontier-d14-d19.py)
- Maintained support:
  [`lib/cartan_search`](../../lib/cartan_search)
- Backend: deterministic Python integer arithmetic, Python `3.12.11`
- Nondeterminism: none
- Exact command:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-three-gldim3-frontier-d14-d19.py \
  --output data/cartan-determinant-counterexample/rank-three-gldim3-frontier-d14-d19.json
```

The machine-readable artifact is
`rank-three-gldim3-frontier-d14-d19.json`.
It retains the complete per-dimension summaries, all `141` final profile
triples, their two-sided Betti screens, and the eight seven-arrow language
costs.

An independent implementation separately reproduced every labeled and
orbit count, the exact set of `182` arithmetic survivors, the
`5+36+141` structural partition, the two module-side conventions, and the
dimension-13 regression.

## Result

Every split basic finite-dimensional algebra over any field with exactly
three simple modules, determinant `-1`, and dimension at most `18` has

```text
gldim(A)>3.
```

Dimension 19 is the first surviving numerical frontier. After the recorded
field-independent structural and language screens, it has `140` live
profile orbits. This is not a claim that all `140` are realizable, nor an
infinite-global-dimension conclusion.

## Canonical implications

- Close every exactly-three-simple `gldim<=3` box through dimension 18 over
  arbitrary fields.
- Use Claims 99--100 for the present dimension-19 filtered-presentation
  frontier and counts.
- Keep each finite-field profile box separate; a negative binary box has no
  automatic implication over another field.
