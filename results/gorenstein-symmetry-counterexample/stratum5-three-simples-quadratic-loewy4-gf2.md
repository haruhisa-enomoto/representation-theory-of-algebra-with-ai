# Stratum GS-5: three-simple quadratic-generated Loewy-4 GF(2) sieve

Date: 2026-07-23
Agent: claude
Engine: qpa (Rust QPA port, Python binding) 0.1.0, GF(2), bound 8, cap 200.
Program: `experiments/gorenstein-symmetry-counterexample/stratum5-three-simples-quadratic-gf2.py`
Data: `data/gorenstein-symmetry-counterexample/stratum5-quiver-{3CL,3CD,3CR}-three-simples-quadratic-loewy4-gf2.json`

## Question

Does any three-simple GF(2) algebra `kQ/(<I_2> + J^4)` of Loewy length
exactly 4, on the oriented 3-cycle plus one extra arrow, have exactly one
finite self-injective dimension?

## Scope

Quiver classes on vertices 1, 2, 3 with 3-cycle `a: 1->2`, `b: 2->3`,
`c: 3->1` plus one extra arrow: `3CL` (loop `x` at 1), `3CD` (parallel
`e: 1->2`), `3CR` (reverse `d: 2->1`). Each class is isomorphic to its
opposite via a vertex swap (involutions machine-validated); presentations
are folded under that involution. `I_2` runs over all componentwise GF(2)
subspaces of the degree-2 path space; ideal `= <I_2> + J^4`, Loewy length
exactly 4 enforced, visibly monomial presentations excluded.

## Counts

| quiver | enumerated | op-folded | Loewy-excluded | monomial-excluded | computed | Gorenstein | undecided | candidates |
|---|---|---|---|---|---|---|---|---|
| `3CL` | 64 | 20 | 10 | 34 | 0 | 0 | 0 | 0 |
| `3CD` | 50 | 13 | 16 | 14 | 7 | 5 | 2 | 0 |
| `3CR` | 32 | 8 | 10 | 14 | 0 | 0 | 0 | 0 |

`3CL` and `3CR` have all degree-2 components one-dimensional, so every
subspace choice is coordinate (visibly monomial) once folding and the Loewy
filter act: the classes contain no non-monomial case at all. Only `3CD`
(with its 2-dimensional components from the parallel pair) carries
non-monomial presentations.

Gorenstein self-injective dimensions in `3CD`: 1, 3, 3, 4, 4 — the first
id-4 algebras of the campaign.

## Outcome

Closed, no counterexample candidate. Follow-up opportunity: boundary probes
(degree-3 extensions) at the five `3CD` Gorenstein anchors; larger
three-simple classes (3-cycle plus two extra arrows) if the two-simple axes
are exhausted first.
