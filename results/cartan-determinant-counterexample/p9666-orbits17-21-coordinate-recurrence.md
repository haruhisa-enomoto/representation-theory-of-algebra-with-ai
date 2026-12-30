# P9666 orbits 17 through 21 coordinate recurrence

Date: 2026-07-30T14:35:11+09:00

Agent: codex

Status: verified-computationally over `GF(2)`.

## Scope

The computation checks every filtered completion of homogeneous census
orbits 17 through 21 in `D36-S042-(2,4)-P9666`. Each orbit has `2^46` raw
tail assignments. Exact flatness leaves respectively
`2^21,2^23,2^21,2^23,2^21` presentations.

The algebras are split basic over `GF(2)`, modules are right modules, and
paths multiply from left to right.

## Implementation

- Program:
  `experiments/cartan-determinant-counterexample/p9666-orbits17-21-coordinate-recurrence/verify.py`
- Backend: CPython 3.12.11 and the `qpa` Python binding to the source-faithful
  Rust QPA port, package version 0.1.0.
- Exact command:

  ```text
  uv run python \
    experiments/cartan-determinant-counterexample/\
  p9666-orbits17-21-coordinate-recurrence/verify.py
  ```

- Ignored certificate:
  `data/cartan-determinant-counterexample/p9666-orbits17-21-coordinate-recurrence/certificate.json`
- Completed runtime: `852.680` seconds.
- All work limits are completion-safe; a limit miss cannot produce a closure.

## Results

For the coordinate right module `M_x1`, all five exact symbolic actual
presentations have `dim Omega^2(M_x1)=(10,11)`.

On orbits 17, 19, and 21 the coordinate blocks reduce to

```text
C ~ I6 direct_sum [c],  D ~ I7,  T ~ I16.
```

Thus the recurrence multiplicity is `3-rank([c])`, hence at least two on all
`3*2^21` flat tails.

On orbits 18 and 20 they reduce to

```text
C ~ I7 direct_sum [c],  D ~ I7 direct_sum [d1;d2],  T ~ I17.
```

Each residual block has rank at most one, so the recurrence multiplicity is
at least `3-1-1=1` on all `2*2^23` flat tails.

Ten QPA oracle fibers reproduce the quotient, cover, syzygy, and
composition-pairing data. Every odd orbit is checked at multiplicities 3 and
2, and every even orbit at multiplicities 3 and 1.

Consequently every raw tail assignment in these five homogeneous orbits is
outside the profile or defines an algebra of infinite global dimension.

## Canonical implications

Claim 56 now contains 21 exact P9666 recurrence-closed homogeneous orbits,
leaving 54 outside the current certificates. The hunter recognizes orbits
17 through 21 from their exact fingerprints before ideal-template
construction or traversal of their five `2^46` raw tail cubes.
