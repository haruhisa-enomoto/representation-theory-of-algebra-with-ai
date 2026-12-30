# Rank-two dimension-24 P13 binary bounded closure

Date: 2026-07-25T09:43:28+09:00
Agent: codex, with exact computation by `d24_p13_resume`
Status: proved/agent (complete cover, structural and filtered-isomorphism
implications, and sixth-syzygy implication); verified-computationally
(complete finite censuses and QPA check)

## Result and scope

Every finite-dimensional split basic algebra over `GF(2)` with exactly two
simple modules and Claim-140 profile

```text
D24-S04-(2,2)-P13
layers=(2,2);(1,3);(2,2);(1,2);(1,1);(1,1);(1,1);(1,0)
C=[[5,6],[6,7]]
```

has global dimension greater than five. This is a bounded exclusion; it does
not assert infinite global dimension for every P13 algebra.

## Complete presentation cover

There are 63 homogeneous quotient-dual flags. Their exact
`GL(2,2) x GL(2,2)` arrow-change quotient has four orbits, with orbit weights
`9,9,9,36`. Complete same-parity tails over the four representatives give
98,304 assignments. The last possible tails land in radical degree eight,
and the target radical layer in degree nine is zero, so the cover omits no
later corrections.

Exact two-sided ideal tests leave 2,048 dimension-24 target presentations.
The exclusive direct structural partition is:

| Certificate | Presentations |
|---|---:|
| Positive integral grading | 120 |
| Quadratic top-socle recurrence | 60 |
| Saorin guard only | 17 |
| Structural residual | 1,851 |

Thus 197 targets are closed directly with infinite global dimension.

## Filtered action and bounded QPA witness

The exact filtered-arrow action is computed in the truncated path algebra
from homogeneous stabilizers and the complete available higher-degree arrow
lifts. It transports structural certificates to 1,787 further residual
tails. The verifier recomputes the action components and directly checks
three source classes for each of the 70 recorded generators, giving 210
matching ideal transports.

One filtered-isomorphism class remains. It lies in homogeneous orbit three
and covers the final 64 tails. QPA rebuilds its representative as an
admissible dimension-24 algebra of Loewy length nine with repository Cartan
matrix `[[5,6],[6,7]]`. For the right simple at vertex zero, its sixth
syzygy is nonprojective and has dimension vector `(137,158)`. Hence this
class has right global dimension greater than five.

The complete arithmetic is

```text
197 + 1,787 + 64 = 2,048.
```

## Durable computation

The machine-readable records are:

- `homogeneous flags`;
- `complete tail capacity`;
- `exact presentation census`;
- the four exact filtered-action records with prefix
  `rank-two-dimension24-p13-gf2-filtered-orbit`; and
- `bounded QPA audit`.

The promoted drivers and cross-artifact verifier are in
[`rank-two-dimension24-p13-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension24-p13-gf2/).
The generation commands are retained in the artifacts. Run the canonical
verifier from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension24-p13-gf2/verify.py
```

The computation used Python 3.12.11, the Python `qpa` binding with
`qpa-rust 0.1.0`, `GF(2)`, left-to-right path multiplication, and right
modules. The QPA preflight, cross-artifact verifier, Ruff, and Python
compilation pass.

## Canonical consequence

P13 is the ninth Claim-140 profile eliminated over `GF(2)`. At most 42 binary
dimension-24 boxes remain. The 51-profile arbitrary-field numerical frontier
is unchanged.
