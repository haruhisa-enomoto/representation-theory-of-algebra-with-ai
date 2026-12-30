# Computation: P9666 orbit-55 symbolic controlled-depth recurrence

Date: 2026-07-30T07:34:37+09:00

Agent: codex, with independent proof and implementation audits by internal
agents

Status: verified-computationally

## Scope and conclusion

Over `GF(2)`, this computation covers every filtered completion of the
homogeneous orbit identified by
`P9666_ORBIT55_HOMOGENEOUS_SIGNATURE` in
`D36-S042-(2,4)-P9666`.  It uses right modules and left-to-right path
multiplication.  It does not cover another P9666 orbit, another field, or
the complete dimension-36 box.

For

```text
M_x0: dim M=(1,1), x0=1, x1=0, y0=y1=y2=y3=0,
```

the exact `2^22`-point Boolean flat chart splits into two equal strata:

```text
z7=0: M_x0 | Omega^2(M_x0),
z7=1: M_x0 | Omega^3(M_x0).
```

Every raw tail is therefore outside the prescribed profile or gives an
algebra of infinite global dimension.

## Program and data

Maintained symbolic phase:

```text
experiments/cartan-determinant-counterexample/
  p9666-orbit55-mixed-recurrence/symbolic_depth.py
```

Maintained suite:

```text
experiments/cartan-determinant-counterexample/
  p9666-orbit55-mixed-recurrence/verify.py
```

Ignored machine-readable outputs:

```text
data/cartan-determinant-counterexample/
  p9666-orbit55-mixed-recurrence/
    degree7_flat_chart.json
    degree89_flatness.json
    gauge_over_transversal.json
    symbolic_depth.json
    qpa_replay.json
    certificate.json
```

Exact symbolic command from the repository root:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit55-mixed-recurrence/symbolic_depth.py
```

Audit command:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit55-mixed-recurrence/verify.py --reuse --workers 4
```

The full verifier without `--reuse` regenerates all flatness, action,
symbolic, and QPA phases.

## Software and conventions

- Python: `3.12.11`.
- Reusable certificate arithmetic:
  `lib.cartan_rank_two.symbolic_recurrence`.
- Algebra/module engine for the independent concrete check:
  `qpa-rust 0.1.0` through `import qpa`.
- Field: `GF(2)`.
- Module side: right.
- Path multiplication: left-to-right.
- Nondeterminism: none.
- Coverage caps: none.

The symbolic phase is an independently motivated verifier of a declared
filtered presentation.  It does not replace QPA's module algorithms in the
search runner.

## Exact invariants

```text
raw tail assignments                         2^40
flat assignments                             2^22
points in each z7 stratum                    2^21
quotient dimension                              36
relation multiples checked                157,271
selected relation pivots                    37,412
dependent relation rows                    119,859
nontrivial residuals reducing to zero        9,218

dim Omega(M_x0)                               (7,8)
dim Omega^2(M_x0)                           (10,11)

z7=0 rank triple                           (7,8,17)
z7=0 pairing multiplicity                         2

z7=1 rank triple                           (9,9,18)
z7=1 pairing multiplicity                         0
z7=1 actual top of Omega^2                    (2,1)
z7=1 projective-cover dimension             (25,28)
z7=1 dim Omega^3                            (15,17)
z7=1 depth-three rank triple              (12,13,26)
z7=1 depth-three pairing multiplicity              1
```

The initial map with generator images `x0*y2` and `x1` is certified
internally as the minimal presentation of `Omega(M_x0)`: its image has
dimension `(7,8)`, both images annihilate `M_x0`, and its kernel lies in the
source radical.

The homogeneous `Omega^2` top is `(4,1)`, whereas the actual top on `z7=1`
is `(2,1)`.  The specific fixed-common-symbol prefix has homology `(2,2)`;
the valid depth-three proof instead constructs the actual top, actual
projective cover, and complete unit-pivot kernel.

The full symbolic run took `49.37` seconds.  The previous exact
filtered-action/QPA over-transversal remains an independent concrete check:
four cells close at depth two with pairing rank two and four close at depth
three with pairing rank one.

## Verification boundary

The quotient certificate checks every relation multiple through the Loewy
cutoff and every dependent polynomial residual.  Literal unit pivots certify
the displayed kernels and make specialization commute with kernel formation.
The cover maps are checked against all six arrow actions.  The verifier then
asserts the exact residual forms and every numerical invariant above.

Focused shared-library tests, Ruff, `py_compile`, the orbit-2 full symbolic
compatibility replay, and this suite's reuse audit all passed.

The mathematical proof and controlled-depth theorem are in
[`2026-07-30-073437-p9666-orbit55-controlled-depth.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-30-073437-p9666-orbit55-controlled-depth.md).
