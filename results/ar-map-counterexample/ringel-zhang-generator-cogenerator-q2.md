# Diagnostic: Ringel--Zhang generator-cogenerator endomorphism algebra

Date: 2026-07-21T22:15:30+09:00
Agent: codex
Status: open after a verified finite QPA diagnostic

## Construction

Use the maintained Ringel--Zhang template over `Q` with `q=2`. Let

```text
A = Lambda(2)^op,
M = M(2)
```

in the right-module encoding of the paper's left module, and let `I` be QPA's
unique indecomposable injective right `A`-module. The two endomorphism algebras
tested are

```text
E_0 = End_A(A direct-sum M),
E   = End_A(A direct-sum I direct-sum M).
```

The injective summand is load-bearing: `A` is not selfinjective, so `A⊕M` is
only a generator, while `A⊕I⊕M` is a generator-cogenerator.

## Verified computation

QPA constructs both endomorphism algebras with path-length conversion bound
eight. Both relation sets are certified complete at final search length four.

For `E_0`, the shared classifier returns `NOT_ONE_GORENSTEIN`; this naive use
of the Ringel--Zhang module cannot have the required AR map.

For the three-vertex algebra `E`, QPA verifies the necessary 1-Gorenstein
projective-cover gate. At resolution and periodicity depth two, the shared
classifier returns

```text
RESOLUTION_BOUND kind=projective module=1.
```

Thus `E` reaches the first homological gate but is not classified. Direct QPA
syzygy computation through degree three gives:

| end-algebra injective | syzygy dimensions in degrees 0,1,2,3 | result |
|---:|---|---|
| 1 | `14,16,29,76` | nonprojective through degree 3 |
| 2 | `15` | projective in degree 0 |
| 3 | `10,20,55,113` | nonprojective through degree 3 |

The corresponding dimension vectors are stored in the JSON certificate. The
rapid growth rules out a short periodic explanation but does not prove
infinite projective dimension.

## Commands and implementation

The naive generator computation is:

```bash
uv run python \
  experiments/ar-map-counterexample/ringel-zhang-endomorphism-python-qpa.py \
  --exponents 1 \
  --output data/ar-map-counterexample/ringel-zhang-q2-generator-only.json
```

The generator-cogenerator classifier and diagnostic commands add
`--include-injective-cogenerator` and respectively use

```text
--resolution-bound 2 --periodicity-bound 2
--diagnostic-depth 3
```

with their recorded output paths. The experiment imports the maintained
`lib/ringel_zhang_qpa.py` constructor; it does not duplicate the opposite
presentation. QPA performs every algebra, module, injective, projective-cover,
endomorphism-algebra, resolution, syzygy, top, and isomorphism computation.
Python supplies only orchestration and JSON handling.

Metadata:

- QPA API: `qpa-rust` Python binding 0.1.0
- Python: 3.12.11
- Field: exact rationals
- Module side: right modules over `Lambda(2)^op`
- Endomorphism conversion bound: eight
- Nondeterminism: none

The durable artifacts and SHA-256 hashes are:

```text
ae1f1328811deb212bdd1d34b6987d5466ed6f6167b9c232dedd0ae10ebf3b61  ringel-zhang-q2-generator-only.json
ce364ef6d9e0ba0c16ce335c818b05b71f4ed874f31ee0d03c24d0be41583542  ringel-zhang-q2-generator-cogenerator-classifier-depth2.json
796c775a0653ca384ff0891379c979b8460db0e58efb15f80461f95f71bdea24  ringel-zhang-q2-generator-cogenerator-depth3.json
```

## Interpretation

No counterexample has yet been established. The naive algebra is excluded,
while the actual generator-cogenerator is a structured open lead: it passes
the first gate and has two rapidly growing injective resolutions.

Whole-resolution computation over `Q` becomes expensive beyond this depth,
and QPA's indecomposable-summand decomposition shortcut is finite-field only.
The next step should identify these end-algebra syzygies via the exact
Ringel--Zhang parameter-shift/relative-resolution theory, or use original
GAP/QPA as a targeted rational decomposition oracle. A deeper blind Python
run is not adequate evidence.
