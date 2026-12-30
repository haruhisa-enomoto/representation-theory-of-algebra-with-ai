# Computation: complete P1214 filtered-family closure

Date: 2026-07-29T21:48:35+09:00

Agent: codex

Status: verified-computationally

## Question and exact scope

For the binary rank-two profile

```text
D31-S046-(4,2)-P1214
Cartan matrix       ((6,5),(11,9))
arrow counts        (4,2)
radical layers      (4,2);(2,6);(5,2);(2,2);(2,1);(1,0)
```

decide exactly whether any same-parity filtered completion can have global
dimension at most five.

The scope is every homogeneous arrow-change orbit and every raw filtered-tail
chart over `GF(2)` for this one profile. It is not a closure of the complete
dimension-31 box or a statement over another field.

## Conventions and implementation

- Field: `GF(2)`.
- Path multiplication: left-to-right.
- Relation-socle certificates: right modules.
- Global-dimension bound: five.
- Presentation schema: `cartan-campaign-presentation-qpa-v17`.
- Exact family arithmetic: Python integer linear algebra over `GF(2)`.
- Family nonmembership solver: Z3 `5.0.0`.
- Python: `3.12.11`.
- QPA: not reached.
- Nondeterminism: none.
- Coverage caps: none.

Verifier:

```text
experiments/cartan-determinant-counterexample/
  verify_p1214_complete_profile.py
```

Exact command from the repository root:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
verify_p1214_complete_profile.py
```

Ignored machine-readable output:

```text
data/cartan-determinant-counterexample/
  p1214-complete-profile-closure.json
```

The verifier reconstructs the full homogeneous cover. It checks the complete
orbit partition, every raw tail-cube size, the symbolic-certificate method
distribution, the six universal-`HH_0` orbits, the unique use of the
`W=RI+IR` adjusted-family fallback, and the decisive orbit-30 relation chart.

## Exact result

```text
homogeneous orbits                                      30
processed homogeneous orbits                            30

relation-family closed orbits                           24
raw tails covered by relation-family certificates       289,406,976

universal-HH0 closed orbits                               6
raw tails covered by universal HH0                       75,497,472

total raw tail assignments covered                      364,904,448
flat tails enumerated                                             0
ideal-equality classes constructed                                0
filtered-action steps                                             0
QPA representatives                                               0
```

The six universal-`HH_0` closures are homogeneous orbits
`3,4,13,17,22,23`. The other 24 close by exact relation-family certificates:

```text
18  fixed homogeneous relation with transferred minimality
 3  affine defining relation
 2  fixed-dual minimality
 1  W-adjusted relation incidence
```

The adjusted-family fallback is needed only on orbit 29. Its independently
recorded
[`r,s,r+s` incidence certificate](p1214-adjusted-relation-family.md)
covers all 65,536 flat tails.

Orbit 30 has 22 tail coordinates and `2^22` raw assignments. Its ordinary
common-relation certificate has ideal rows/rank `3,670/1,577`, full
`RI+IR` rows/rank `13,168/4,637`, eight flatness equations, and the fixed
degree-six right self-relation `(1,6,2^43)`. All four outgoing-arrow channels
vanish identically, while flatness keeps the relation nonzero modulo
`RI+IR`.

Therefore every completion either fails the prescribed radical profile or
has a forbidden simple summand in a second syzygy. No algebra represented by
P1214 has global dimension at most five.

## Verification boundary

The final promoted verifier completed in `72.563` seconds. A separate
cap-free main-checkout replay completed in `79.204` seconds, and the
production checkpoint recorded the same exact counts in `75.875` seconds.
These are ordinary load-sensitive timings, not independent implementations.

Every closing route is completion-safe. A failed symbolic certificate,
resource-budget miss, or solver unknown would have fallen through to exact
tail enumeration; none did. The computation therefore does not infer closure
from a cap or timeout.

The general relation-socle and adjusted-family justification is Claim 41.
The complete result repairs P1214, the first profile invalidated by the
[`filtered-minimality correction`](../../threads/cartan-determinant-counterexample/notes/2026-07-29-172959-filtered-minimality-correction.md),
but dimension-wide frontier advancement requires separate validation of
every dimension checkpoint.
