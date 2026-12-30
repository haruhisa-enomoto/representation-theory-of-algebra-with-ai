# Direct rational QPA materialization and a first self-Ext check

Date: 2026-10-11T17:37:10+09:00
Agent: OpenAI coding agent
Status: verified-computationally over Q for the completed finite calculations below; regular-target Ext timed out and degree two was not reached

## Result and scope

Let Lambda be the [published 7708-dimensional rational algebra](arc-expanded-bound-quiver.md)
and Z its [published 110-dimensional left module](arc-expanded-witness.md).
This report assumes familiarity with bound-quiver modules and Ext.

Using the ordinary Python QPA API, **qpa-rust 0.2.1** now completes the full
quotient Groebner calculation and computes

```text
dim_Q Lambda = 7708,
dimvec Z = (26,30,40,13 | 0,0,0,1),
dim_Q End_Lambda(Z) = 13,
dim_Q Ext^1_Lambda(Z,Z) = 0.
```

The checked module constructor accepts the saved arrow matrices over the
completed quotient. No supplied Groebner basis, special triangular-algebra
Ext formula, finite-field calculation, or indirect all-degree argument is used.

The subsequent native call for Ext^1 against the eight indecomposable
projective modules did **not** finish within the configured 180-second
per-call guard. No regular-target Ext dimension was returned. The script
stopped at that call, so its planned degree-two calculations were **not
reached**, rather than computed or found nonzero.

This is a finite computational check of self-Ext in degree one only. The
identification of Z with the construction, its indecomposability, and the
all-degree ARC assertion retain their existing proved/agent status, not
independently audited or owner-checked. No minimization or transferred-object
materialization was undertaken.

## What is now materialized by the ordinary API

The earlier expanded-presentation and witness certificates remain unchanged.
The new point is that the full opposite quotient can now be constructed with
`PathAlgebra.quotient(relations)`, followed by its native dimension calculation,
checked witness construction, and native projective modules. The prior bounded
0.2.0 attempt had timed out before attaching a Groebner basis.

The eight projectives have the following dimension vectors, in the vertex
order L0,L1,L2,L3,U0,U1,U2,U3:

| Projective | Dimension vector | Total |
|---|---|---:|
| P(L0) | (20,12,16,6,0,0,0,0) | 54 |
| P(L1) | (12,20,16,2,0,0,0,0) | 50 |
| P(L2) | (16,16,24,8,0,0,0,0) | 64 |
| P(L3) | (6,2,8,6,0,0,0,0) | 22 |
| P(U0) | (436,412,672,276,20,12,16,6) | 1850 |
| P(U1) | (412,340,608,284,12,20,16,2) | 1694 |
| P(U2) | (672,608,1024,432,16,16,24,8) | 2800 |
| P(U3) | (276,284,432,160,6,2,8,6) | 1174 |

Their dimensions sum to 7708. Their direct sum is the left regular module;
computing Ext against these eight targets would compute its eight summands.
The attempted `Z.ext1_dimensions(projectives)` call returned no list, so no
individual regular-target summand value is claimed from that call.

## Conventions and native operations

The coefficient field is Q. Paths multiply in traversal order. Public witness
matrices act on columns, with one-based sparse indices. The program reverses
arrows and paths and transposes their action matrices, realizing left Lambda
modules as QPA right modules over Lambda^op. It preserves the saved vertex
and arrow orders and parses coefficients with `fractions.Fraction`.

The completed operations are:

```python
algebra = path_algebra.quotient(relations)
algebra.dimension()
Z = algebra.module_from_matrices(dimension_vector, actions)
Z.hom_dimension_to(Z)
Z.ext1_dimension(Z)
algebra.indecomposable_projectives()
```

The next call, `Z.ext1_dimensions(projectives)`, hit the resource guard.
The planned degree-two calls use `Z.first_syzygy().ext1_dimension(...)`, but
no syzygy or degree-two result was emitted in this run. The 0.2.1 release's
standard quotient preconditioning and dimension-only Ext optimizations are
internal to QPA, not experiment-specific replacement algorithms.

## Timings and resource boundary

Single-run observations, not universal performance guarantees:

| Stage | Elapsed stage time |
|---|---:|
| Full opposite quotient with Groebner basis | 27.384 s |
| Algebra dimension | 0.002 s |
| Checked witness construction | 0.019 s |
| Hom(Z,Z) dimension | 0.035 s |
| Ext^1(Z,Z) dimension | 13.167 s |
| Eight indecomposable projectives | 65.004 s |
| Ext^1(Z, projectives), batched | no result; 180 s alarm configured |

The process used a 16 GiB address-space guard and disabled core dumps.
The complete command's wall time was 5:02.94, including process teardown;
peak resident memory was 8,447,972 KiB (about 8.06 GiB). Its exit status was
142 after SIGALRM. This was a time cutoff, not a reported memory-allocation
failure. It does not establish that the regular-target calculation cannot
finish with a larger budget.

The direct-only instruction was retained: the attempt stopped at this
obstruction instead of substituting a proof or an alternative Ext construction.

## Reproduction and local outputs

Program: [compute_arc_low_degree_ext.py](../../experiments/auslander-reiten-counterexample/compute_arc_low_degree_ext.py).
It is the exact probe used for the run, promoted unchanged from scratch.
Backend: Python 3.12, qpa-rust 0.2.1, exact Q arithmetic; the `qpa` preflight
passed. The program reads the two existing local certificates, whose creation
is documented in the [algebra manifest](arc-explicit-presentation.md) and
[witness manifest](arc-explicit-witness.md):

- `data/auslander-reiten-counterexample/arc-explicit-presentation.json`, SHA-256
  `e71ae5226be420df18d779bf6169b3cdde3a98975ed92e9934aeaa5c781f4b93`.
- `data/auslander-reiten-counterexample/arc-explicit-witness.json`, SHA-256
  `48b7cf82f8b1d84f7c9fcbcceb8ba8335c2b16fa93253debc18089fc644a97e3`.

From the repository root, reproduce with:

```bash
uv run python tools/research_preflight.py --profile qpa
timeout --signal=TERM --kill-after=5s 900s /usr/bin/time -v \
  uv run python experiments/auslander-reiten-counterexample/compute_arc_low_degree_ext.py \
  > data/auslander-reiten-counterexample/arc-low-degree-ext.jsonl \
  2> data/auslander-reiten-counterexample/arc-low-degree-ext.stderr
```

The native-operation alarm is 180 seconds **per call**; the outer timeout is
only an overall safety guard. JSON events are flushed immediately, so earlier
successful results survive a timeout. A final `completed` event would mean
all planned calls returned. The saved run has no such event. An unmatched
`start` event must not be interpreted as a completed calculation.

Local outputs from this session:

- `data/auslander-reiten-counterexample/arc-low-degree-ext.jsonl` — 19 structured
  events, including the exact input hashes, backend version, dimensions,
  successful Ext result, projective vectors, and last attempted stage.
  SHA-256: `5055e1bfaaa8880fa86a4c1c9c94b16b9861e8a848b7c79c29fe0bcce2418f97`.
- `data/auslander-reiten-counterexample/arc-low-degree-ext.stderr` — resource
  and exit record. SHA-256:
  `ade796d74408fac01125637700a9321b46ec95f07b61673759bb7a8d36693a83`.

The original combined scratch log was separated into these two outputs after
the run; the resource record retains its original scratch invocation. Times,
memory readings, and the displayed invocation can change on regeneration.
The archived event structure, source fingerprints, successful result scope,
and cutoff were checked before recording. This is not an independent proof
audit or an independent implementation of Ext.
