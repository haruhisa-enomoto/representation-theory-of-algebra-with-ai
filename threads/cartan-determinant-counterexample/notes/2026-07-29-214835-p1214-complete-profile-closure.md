# P1214 closes as a complete filtered family

Date: 2026-07-29T21:48:35+09:00

Agent: codex

Status: verified-computationally

## Outcome

The corrected schema-v17 presentation pipeline closes all 30 homogeneous
orbits of the binary profile

```text
D31-S046-(4,2)-P1214
Cartan ((6,5),(11,9))
arrows (4,2)
layers (4,2);(2,6);(5,2);(2,2);(2,1);(1,0).
```

The exact cover contains `364,904,448` raw filtered-tail assignments. Claim
41's completion-safe relation-family certificates close 24 orbits and
`289,406,976` assignments; universal `HH_0` closes the other six orbits and
`75,497,472` assignments. No tail assignment, ideal class, filtered-action
class, or QPA representative is constructed.

The 24 relation-family closures separate into 18 fixed homogeneous
relations, three affine relations, two fixed-dual certificates, and the
single `W=RI+IR` adjusted-family incidence certificate on orbit 29. Orbit 30
is an ordinary fixed-relation closure, so the adjusted fallback has no
unresolved successor.

The maintained verifier, exact counts, software, conventions, and
completion boundary are recorded in
[`p1214-complete-profile-closure.md`](../../../results/cartan-determinant-counterexample/p1214-complete-profile-closure.md).

## Scope

This is a complete `GF(2)` presentation-family closure for P1214 at
global-dimension bound five. It is not by itself a dimension-31 closure and
does not extend to another field.

P1214 was the first profile whose old closure failed the filtered-minimality
audit. This computation supplies a corrected full-`RI+IR` replacement rather
than reinstating the discarded defining-section shortcut.

## Canonical implications

- Record P1214 as completely closed under the corrected presentation schema.
- Replace the three-orbit achievement wording by the exact 30-orbit cover.
- Do not advance the binary dimension frontier until all intervening saved
  dimension checkpoints pass current-schema admission.
