# Rank-two dimension-24 P30 binary bounded closure

Date: 2026-07-25T11:38:53+09:00
Agent: codex, with exact computation by `d24_six_cost`
Status: proved/agent (cover, structural, filtered-isomorphism, and
sixth-syzygy implications); verified-computationally (complete finite
censuses and QPA checks)

## Result and scope

Every finite-dimensional split basic algebra over `GF(2)` with exactly two
simple modules and Claim-140 profile

```text
D24-S04-(2,2)-P30
layers=(2,2);(2,2);(2,2);(2,2);(2,2);(0,2)
C=[[5,6],[6,7]]
```

has global dimension greater than five.

This is a bounded exclusion. It does not assert infinite global dimension for
every P30 algebra, and it does not address another field or another
dimension-24 profile.

## Complete presentation cover

The 349 homogeneous quotient-dual flags form 29 orbits under
`GL(2,2) x GL(2,2)`. Their complete same-parity tail cover has 978,944
assignments. Exact ideal dimensions retain 25,600 dimension-24 target
presentations.

The direct structural partition is:

| Certificate | Presentations |
|---|---:|
| Path-length grading | 5 |
| Positive integral grading | 723 |
| Quadratic top-socle recurrence | 2,838 |
| Saorin guard only | 265 |
| Structural residual | 21,769 |

Thus direct structural implications close 3,831 targets.

## Exact filtered action and QPA bound

The exact filtered-arrow action in `GF(2)Q/J^7` gives 557 isomorphism orbits
on the 25,600 target presentations. Orbit saturation transports a structural
certificate to another 17,705 residual tails. The computation checks three
direct ideal images for each recorded action generator, for 1,554 matching
images in total.

The remaining 4,064 raw tails form 136 filtered-isomorphism classes. QPA
rebuilds every representative as an admissible dimension-24 algebra of Loewy
length seven with repository Cartan matrix `[[5,6],[6,7]]`. In every case the
right simple at vertex zero has a nonprojective sixth syzygy. Therefore every
remaining representative, and hence every algebra in the exact cover, has
global dimension greater than five.

## Durable computation

The main records are:

- `homogeneous flags`;
- `complete tail capacity`;
- `exact presentation census`;
- `filtered-action summary`; and
- `bounded QPA audit`.

The 29 exact filtered-action records use the common filename prefix
`rank-two-dimension24-p30-gf2-filtered-orbit`. The promoted generators and
cross-artifact verifier are in
[`rank-two-dimension24-p30-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension24-p30-gf2/).
The artifacts retain the exact generation commands. Run the canonical
verifier from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension24-p30-gf2/verify.py
```

The computation used Python 3.12.11, the Python `qpa` binding /
`qpa-rust 0.1.0`, `GF(2)`, left-to-right path multiplication, and right
modules. The QPA preflight and canonical cross-artifact verifier pass.

## Canonical consequence

P30 is eliminated from the six binary profiles surviving Claim 170. The
dimension-24 binary `gldim<=5` frontier now has five numerical profiles:
S04 P1, P22, P117 and S05 P93, P117. The 11-profile arbitrary-field frontier
is unchanged.
