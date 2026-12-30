# The non-equioriented A4 single-sorting boundary

Date: 2026-07-20.

The two symmetry classes behave differently. The alternating orientation is
an exact sorting order for an infinite right-angled Coxeter system; the
one-turn orientation is not a sorting order for any Coxeter system.
The alternating model cannot occur in a finite Coxeter system: its four
feasible root-singleton pairs force a Coxeter-diagram vertex of degree four.

| orientation | image-feasible sets | rooted circuits | single sorting? |
|---|---:|---:|---|
| `LLR` | 784 | 3 | no |
| `LRL` | 880 | 2 | yes, infinite RACG |

## Alternating construction

The word is

`x y p q r y s x a b`.

Its noncommuting pairs are `x-p, x-q, x-r, x-s, y-q, y-r`; all other
distinct pairs commute. The exact geometric-representation audit checks all
1024 supports and finds symmetric difference 0.

## One-turn obstruction data

With `A=[2,2]`, `B=[2,4]`, `p=[1,2]`, `q=[2,3]`, `u=[1,4]`, and
`v=[3,4]`, feasibility is exactly

`A => (p or q) and (p or B); B => (u or q or v)`.

The permanent note proves from Armstrong recognition and Coxeter gluing that
no reduced word can have this language. The JSON records the ten local sets
used in that proof.

## Reproduction

```bash
bash tools/uv-run python experiments/image-closed/li_a4_single_sorting_boundary.py
```
