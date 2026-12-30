# Rank-three radical-filtered correction and six-profile closure

Date: 2026-07-24T17:33:23+09:00
Agent: codex, with independent audits by `rank3_g3_independent_audit` and
`rank2_g4_independent_audit`
Status: proved/agent (coverage and profile-58 exclusion);
verified-computationally (stated `GF(2)` boxes)

## Correction

The ordinary length-first Gröbner charts in Claims 97 and 98 were incorrectly
identified with complete arithmetic radical-layer profiles. Their finite
computations remain valid for the exact presentations enumerated, but normal
path counts by ordinary path length need not equal radical-layer dimensions
when a longer tip has a shorter tail.

The distinction became load-bearing in the apparent `177,723`-assignment
profile. Its direct ordinary chart is entirely path-length homogeneous, but
an independently reconstructed quotient in another ordinary chart has the
same target radical layers and genuinely inhomogeneous quartic-to-quadratic
relations. Its fourth syzygy is nonzero, so it is not a counterexample, but
it refutes the proposed whole-profile homogeneous closure.

## Corrected method and result

Use `gr_J A` to select the factorial language, then lift its reduced
homogeneous basis through the finite radical filtration. A shortest-degree
tip may have same-degree earlier tails or strictly longer normal tails, and
all paths beyond the prescribed Loewy length are zero. This produces the
complete finite filtered charts for a fixed radical profile.

The maintained `lib/cartan_search` API now exposes this boundary separately
from ordinary length-order Gröbner coordinates. Focused tests include an
explicit quadratic-to-cubic filtered deformation whose QPA quotient retains
the prescribed radical layers.

The exact eight-profile filtered census has `813,363` raw binary assignments
and `425,463` overlap-valid quotients. Profile 58 has no cross-degree tail in
any of its `46` languages, so Wilson excludes the complete profile over every
field. Exact QPA runs close the complete filtered boxes for profiles
`0,52,53,54,57`: all `42,150` valid quotients have nonzero right fourth
syzygy. Together with the zero-language profile 46, only profile 47 remains
in the seven-arrow binary lane; after its homogeneous locus is removed it has
`287,091` genuinely filtered valid points.

The full proof, tables, conventions, commands, outputs, and independent-audit
scope are in
[`rank-three-dimension19-arrow7-radical-filtered-correction.md`](../../../results/cartan-determinant-counterexample/rank-three-dimension19-arrow7-radical-filtered-correction.md).

## Canonical implications

- Claims 97 and 98 require ordinary-chart scope rather than radical-profile
  scope.
- The field-independent dimension-19 frontier has `139` profiles.
- The binary dimension-19 `gldim<=3` frontier has `134` profiles.
- The next seven-arrow target is profile 47, with `287,091` nonhomogeneous
  overlap-valid presentations; compare a sharper structural/QPA treatment
  against the independently promising rank-two dimension-24 `G=4` closure.
