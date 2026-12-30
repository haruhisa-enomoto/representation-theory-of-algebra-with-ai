# P9666 orbit-2 recurrence verifier suite

This is the maintained verifier for the exact
`P9666_ORBIT2_HOMOGENEOUS_SIGNATURE` recurrence certificate. It has no
dependency on the homogeneous census JSON, scratch minimal-relation code, the
first-orbit correction fixture, another experiment directory, or another
orbit's phase output.

Every structural phase derives the minimal relation layers and the 52
same-parity tail slots from the named canonical signature.  Every JSON phase
artifact carries the same source fingerprint.  The default output directory
is

```text
data/cartan-determinant-counterexample/p9666-orbit2-recurrence/
```

and every phase also accepts `--output-dir`.  The environment variable
`P9666_ORBIT2_OUTPUT_DIR` supplies another default.

## Commands

From the repository root, a full replay is:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit2-recurrence/verify.py --workers 4
```

The full verifier runs the QPA preflight, homogeneous stabilizer, flatness,
symbolic coordinate-rank proof, arrow-action, over-transversal, 4,096-case
QPA replay, and targeted QPA rank audit. To audit existing maintained
outputs:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit2-recurrence/verify.py --reuse --workers 4
```

To derive and inspect the 4,096 representatives without running QPA:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit2-recurrence/replay_transversal.py --construct-only
```

## Exact phase boundary

- `fixture.py` binds the canonical signature and derives relations and slots.
- `stabilizer.py` exhausts the 120,960-element arrow-change group, obtaining
  raw weight 30,240, stabilizer order 4, the two canonical generators, and
  preservation of `M_x1`.
- `stagewise_linear_flat.py` derives the linear d4--d6 chart and detects the
  nonlinear d7 core.
- `degree7_active_enum.py` exhausts the `2^17` active residual-rank core.
- `degree7_graph.py` builds the full 17-coordinate ANF graph, including the
  identically-zero coordinate 16.
- `degree8_symbolic_core.py` derives
  `inactive_0=inactive_2=0` and
  `inactive_3=u0*u1`.
- `degree9_symbolic_core.py` substitutes that exact d8 graph into a reduced
  22-parameter chart and certifies that d9 adds no condition.
- `symbolic_rank.py` constructs the quotient and second syzygy over the
  22-variable Boolean function ring. It reduces the coordinate matrices to
  `C~I8`, `T~I18`, and
  `D~I8 direct_sum column(z1+z7,z8)`, proving recurrence on every flat tail
  before any action or QPA calculation.
- `lower_action.py` certifies all 26 degree-3/5 elementary lifts with the
  maintained `GF2FlatTailChartInverse`, including the rank-8 d5 translation
  space in the allowed 10-dimensional lower fiber.
- `top_action.py` certifies the eight d7 lifts and their rank-2 translation
  space on the four d8 tail coordinates.
- `replay_transversal.py` derives the two 2-dimensional complements, the
  exact 4,096-point over-transversal, and the QPA recurrence replay.
- `qpa_rank_sample_audit.py` checks the symbolic ranks against source-faithful
  QPA on 42 deterministic points spanning both rank strata.
- `verify.py` checks every invariant and writes `certificate.json`.

The 4,096 points are an exact over-transversal for the stated elementary-lift
subgroups.  The suite does not claim that they are 4,096 distinct or minimal
full filtered-action orbits. They supply independent exhaustive evidence;
the symbolic rank identity is the stronger family-wide recurrence proof.

The preserved phase artifacts and certificate live in the ignored `data/`
directory. The linked result record supplies their exact scope, conventions,
software boundary, and human-readable summary.
