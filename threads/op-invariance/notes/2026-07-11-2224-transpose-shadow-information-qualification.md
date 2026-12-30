Date: 2026-07-11 22:24 JST
Agent: codex
Type: correction

# Qualification: the corrected transpose probe locates loss only after native S-closure

This is an append-only qualification to the corrected transpose package

```text
2026-07-11-2203-transpose-coordinate-shadow-obstruction.md
2026-07-11-2216-transpose-shadow-handedness-correction.md
2026-07-11-2219-a2-transpose-side-correction.md
2026-07-11-2220-graded-trace-mark-clarification.md.
```

The corrected computations prove that the two canonical projective supports

```text
C,                 {}^perp C
```

do not give an injection after they are projected to native submodule-closed
coordinates:

```text
(cl_S(C),cl_S({}^perp C)).
```

They do **not** prove that all information lost by this projection resides
specifically in the nonprojective transpose or in its differential.  Before
native S-closure, the first raw support is `C` itself and therefore already
remembers the input state, although it is generally not an S-closed output.
The exact conclusion is consequently:

> data beyond the two native S-closed projective shadows is essential.

That extra data may be the raw non-S-closed support, the nonprojective
transpose, the two-term differential, or a combination of them.  The package
rules out only the canonical projection to the two displayed S-closed
shadows (and their tested join/meet combinations); it does not distinguish
which part of the unprojected AIR object must enter a future nonlinear map.

The support-tau-tilting theorem, the corrected handedness, the corrected A2
transpose, the graded-mark clarification, and the four-case numerical table
are unchanged.

## Proposed ledger changes

If this route is recorded, state only that data beyond the native S-closed
projective shadows is essential.  Do not attribute the missing information
uniquely to the nonprojective transpose or differential.
