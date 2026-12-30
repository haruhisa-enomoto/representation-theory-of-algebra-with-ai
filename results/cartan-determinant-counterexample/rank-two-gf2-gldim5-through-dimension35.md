# Binary rank-two global-dimension-five frontier through dimension 35

Date: 2026-07-29T11:13:17+09:00

Agent: codex, with an independent artifact audit by
`audit_d32_d33_frontier` and independent dimension-34 and dimension-35
audits by `audit_d34_frontier`

Status: refuted as a contiguous dimension-35 frontier certificate

> Correction (2026-07-29): affected closures at dimensions 31, 32, and 35
> used an invalid higher-degree filtered-minimality transfer. Individually
> safe later boxes do not bridge the gap; the contiguous certified frontier
> ends at dimension 30. See
> [`filtered-minimality correction`](../../threads/cartan-determinant-counterexample/notes/2026-07-29-172959-filtered-minimality-correction.md).
>
> A fresh current-schema computation subsequently restored the frontier
> through dimension 35. See
> [`corrected dimension-35 certificate`](rank-two-gf2-gldim5-through-dimension35-corrected.md).

## Outcome

Every finite-dimensional split-basic `GF(2)`-algebra `A` with exactly two
simple modules,

```text
dim A<=35,                 det C(A)=-1,
```

satisfies

```text
gldim(A)>5.
```

The previously certified frontier ended at dimension 31. The autonomous
exact runner newly closed dimensions 32 through 35:

| Dimension | Exact profiles | Route-1 closures | Presentation/QPA closures | Candidate / parked / error |
|---:|---:|---:|---:|---:|
| 32 | 27,507 | 27,463 | 44 | `0 / 0 / 0` |
| 33 | 1,798 | 1,798 | 0 | `0 / 0 / 0` |
| 34 | 42,123 | 42,119 | 4 | `0 / 0 / 0` |
| 35 | 18,167 | 18,160 | 7 | `0 / 0 / 0` |
| **Total** | **89,595** | **89,540** | **55** | **`0 / 0 / 0`** |

All four numerical censuses and all four profile scans are complete. Every
profile artifact is closed and candidate-null.

All 55 presentation records are complete. Their decisions are

```text
40  nonrealizable;
14  homogeneous-prefix-theory-or-nonrealizable;
 1  every concrete quotient is theory-closed or has global dimension >5.
```

No final QPA representative remained in any of these records.

## Scope and method

The computation covers split-basic algebras over `GF(2)`, two simples,
Cartan determinant `-1`, algebra dimensions 32--35, and global dimension at
most five. Combined with the prior exact certificate through dimension 31,
it gives the contiguous frontier stated above.

For each dimension, the maintained runner:

1. generated the exact determinant-`-1` Cartan, arrow, radical-layer, and
   terminal-degree census;
2. applied the characteristic-free structural screens and exact Route-1
   finite-projective-dimension systems;
3. for every surviving profile, constructed the complete `GF(2)`
   homogeneous and filtered presentation cover without a coverage cap; and
4. retained only exact theory certificates or QPA module computations.

The presentation convention is left-to-right path multiplication. Algebra
and module calculations use QPA right modules through the source-faithful
Rust QPA Python binding.

## Invocation and software

The exact invocation from the stable checkout was

```bash
bash tools/hunt_cartan.sh \
  --max-algebra-dimension 100 \
  --max-global-dimension 5 \
  --workers 4
```

Dimensions 32 through 35 completed on repository commit
`9fee187a951b44060e3123c0522eb1d191393022`, under Python 3.12.11.
The module engine was `qpa-rust` 0.1.0 through `import qpa`. Route 1 used
`swiglpk` 5.0.13 / GLPK 5.0 exact rational LP followed, when necessary, by
Z3 5.0.0 `QF_LIA`. The completing invocation passed the QPA smoke check and
configured a spawned four-process QPA pool.

All coverage limits were null. The recorded 2,000,000 filtered-action-step
value is a completion-safe optimization budget: an overflow falls through
to slower exact work rather than parking or discarding a case.

The command continued beyond dimension 35. The closed-dimension files were
hard-linked while the same process proceeded to dimension 36; normal resume
does not rewrite them, but physical write-protection is not claimed. This
does not alter their mathematical scope.

## Artifacts and audit

The local machine-readable certificate is

```text
data/cartan-determinant-counterexample/
cartan-hunt-gf2-r2-g5-d32-d35-20260729/certificate.json
```

The same directory preserves the four exact censuses and all 89,595 profile
certificates under `dimension-32/` through `dimension-35/`. They are
hard-linked views of the closed-dimension artifacts, avoiding duplicate data
allocation.

The independent promotion audit checked:

- exact profile-file counts `27,507`, `1,798`, `42,123`, and `18,167`
  against the census totals;
- complete censuses with no incomplete arrow states or stop reasons;
- agreement and uniqueness of census, profile-file, and manifest IDs;
- correct dimension, determinant, radical-layer total, bound, and schema in
  every artifact;
- every manifest row finished, fully scanned, closed, candidate-null, and
  free of operational errors; and
- all 55 presentation records complete, closed, and candidate-null.

The dimension-32 artifacts use Route-1 schemas v9, v12, and v13 in counts
`17,187`, `99`, and `10,221`; dimensions 33 through 35 use v13 throughout.
Each stored artifact validates under the runner version that accepted it,
while new and recomputed rows use the current schema.

No repeat of the complete search was made: one successful deterministic
closed run plus the targeted artifact audit is the repository's normal
verification standard.

## Canonical implication

Strengthen the binary part of Claim 18 from dimension 31 to dimension 35.
