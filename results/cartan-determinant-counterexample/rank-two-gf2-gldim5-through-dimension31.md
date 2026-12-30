# Binary rank-two global-dimension-five frontier through dimension 31

Date: 2026-07-29T05:43:29+09:00

Agent: codex

Status: refuted as a dimension-31 frontier certificate

> Correction (2026-07-29): the dimension-29 and dimension-30 rows remain
> supported, but the dimension-31 presentation closures used an invalid
> higher-degree filtered-minimality transfer. The contiguous certified
> frontier ends at dimension 30. See
> [`filtered-minimality correction`](../../threads/cartan-determinant-counterexample/notes/2026-07-29-172959-filtered-minimality-correction.md).

## Outcome

Every finite-dimensional split-basic `GF(2)`-algebra `A` with exactly two
simple modules,

```text
dim A<=31,                 det C(A)=-1
```

satisfies

```text
gldim(A)>5.
```

The previously certified frontier ended at dimension 28. The autonomous
exact runner newly closed dimensions 29, 30, and 31:

| Dimension | Exact profiles | Route-1 closures | Presentation/QPA closures | Candidate / parked / error |
|---:|---:|---:|---:|---:|
| 29 | 8,266 | 8,263 | 3 | `0 / 0 / 0` |
| 30 | 1,351 | 1,351 | 0 | `0 / 0 / 0` |
| 31 | 20,829 | 20,816 | 13 | `0 / 0 / 0` |
| **Total** | **30,446** | **30,430** | **16** | **`0 / 0 / 0`** |

Every numerical census and profile scan is complete. All 16 profiles that
reached the presentation pipeline have a complete exact presentation cover,
decision `closed`, and null candidate.

## Scope and method

The computation covers split-basic algebras over `GF(2)`, two simples,
Cartan determinant `-1`, algebra dimensions 29--31, and global dimension at
most five. Combined with the prior exact certificate through dimension 28,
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

The closed prefix was produced by repository commit
`8389e665aae31431e622e6aea55d4afe9df4d461`, under Python 3.12.11.
The module engine was `qpa-rust` 0.1.0 through `import qpa`. Route 1 used
`swiglpk` 5.0.13 / GLPK 5.0 exact rational LP followed, when necessary, by
Z3 5.0.0 `QF_LIA`. QPA verification used a spawned four-process pool.

The command intentionally continues beyond dimension 31. The immutable
closed-dimension files were snapshotted while the same process proceeded to
dimension 32; this does not alter their mathematical scope.

## Artifacts and audit

The local machine-readable certificate is

```text
data/cartan-determinant-counterexample/
cartan-hunt-gf2-r2-g5-through-d31-20260729/certificate.json
```

The same directory preserves the three exact censuses and all 30,446
profile certificates under `dimension-29/`, `dimension-30/`, and
`dimension-31/`. The files are hard-linked snapshots of the immutable
closed-dimension artifacts, avoiding a second 565 MB allocation.

The promotion audit checked:

- the profile-file counts `8,266`, `1,351`, and `20,829` against the three
  exact census totals;
- every profile checkpoint has outcome `closed`;
- the closure partition is exactly the table above; and
- every presentation/QPA checkpoint has `complete=true`,
  `decision=closed`, and `candidate=null`.

No repeat of the complete search was made: one successful deterministic
closed run plus the targeted artifact audit is the repository's normal
verification standard.

## Canonical implication

Strengthen the binary part of Claim 18 from dimension 28 to dimension 31.
The former binary bound-four catalog entry is then strictly subsumed and should
be removed from the present claim catalog.
