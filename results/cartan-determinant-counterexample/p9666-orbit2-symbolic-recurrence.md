# Computation: P9666 orbit-2 symbolic syzygy recurrence

Date: 2026-07-30T06:24:22+09:00

Agent: codex

Status: verified-computationally

## Scope and conventions

This computation exhausts all filtered completions over `GF(2)` of the
homogeneous orbit identified by
`P9666_ORBIT2_HOMOGENEOUS_SIGNATURE` in profile
`D36-S042-(2,4)-P9666`.

- Cartan matrix: `((8,9),(9,10))`.
- Arrow counts: `(2,4)`.
- Radical layers:
  `(2,4);(3,4);(3,2);(2,2);(2,2);(2,2);(2,1);(0,1)`.
- Path multiplication: left-to-right.
- Module side: right.
- Python: `3.12.11`.
- Algebra/module engine: `qpa-rust 0.1.0` through the Python `qpa` API.
- Nondeterminism: none.
- Coverage caps: none.

The result covers this one orbit, not the other P9666 orbits, another field,
or the complete dimension-36 box.

## Maintained program

Run from the repository root:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit2-recurrence/verify.py --workers 4
```

Audit preserved outputs with:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit2-recurrence/verify.py --workers 4 --reuse
```

The full command runs the QPA preflight and reconstructs every structural
phase. Ignored machine-readable outputs are:

```text
data/cartan-determinant-counterexample/p9666-orbit2-recurrence/
  stabilizer.json
  stagewise_linear_flat.json
  degree7_active_enum.json
  degree7_graph.json
  degree8_symbolic_core.json
  degree9_symbolic_core.json
  symbolic_ambient_residual_rank.json
  lower_action.json
  top_action.json
  transversal_manifest.json
  qpa_replay.json
  qpa_rank_sample_audit.json
  certificate.json
```

## Exact result

```text
raw filtered-tail assignments                 2^52
degree-seven flat prefixes                    2^21
complete flat assignments                     2^22

homogeneous stabilizer order                      4
homogeneous raw weight                        30,240

symbolic quotient dimension                       36
symbolic relation multiples checked           172,987
dependent polynomial residuals checked          10,400
dim Omega^2(M_x1)                              (10,11)
```

On the 22-variable Boolean flat chart, literal unit-pivot operations give

```text
C ~ I8,       T ~ I18,
D ~ I8 direct_sum column(z1+z7,z8),

C_hat ~ I15,  T_hat ~ I64,
D_hat ~ I47 direct_sum column(z1+z7,z8).
```

Hence the exact family distribution is

```text
(rank C,rank D,rank T)   pairing rank   flat tails
(8,8,18)                      2            2^20
(8,9,18)                      1          3 * 2^20.
```

Thus `M_x1` is a direct summand of its second syzygy on every flat tail.

The independent action/QPA certificate has:

```text
degree-five lower translation rank               8
lower complement dimension                        2
degree-seven top translation rank                  2
top complement dimension                           2
over-transversal representatives                4,096
set-theoretic weight of each cell                2^10

Hom(2,2), pairing rank 1                         3,072
Hom(2,3), pairing rank 2                         1,024
zero pairing/direct-summand failures                 0
```

No minimal full-action orbit count is claimed.

## Verification boundary

The maintained flatness/action/QPA replay completed successfully in
`686.57` seconds. Its 4,096-point QPA phase took `214.83` seconds and
separately checked quotient dimension 36, `dim End(M)=1`, composition
pairing, and QPA's direct-summand test on every representative.

The strengthened degree-nine symbolic verifier took `41.16` seconds. It
checked all degree-nine paths and all `172,987` relation multiples before
constructing the quotient and second syzygy. A 42-point QPA compatibility
audit matched the symbolic ranks and reached both strata.

An independent certificate audit checked the unique orbit signature,
flat-count progression, action arithmetic, stabilizer, and 32 fresh QPA
representatives. A separate symbolic audit checked the full polynomial
reduction, including all `10,400` nontrivial dependent residuals, and
approved the exact residual column. The promoted verifier then passed its
reuse audit. No hash comparison was used or needed.

The mathematical account is
[`2026-07-30-062422-p9666-orbit2-symbolic-recurrence.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-30-062422-p9666-orbit2-symbolic-recurrence.md).
