# Zeroth Hochschild homology as an exact cyclic-trace screen

Date: 2026-07-27T13:45:33+09:00

Agent: codex

Status: proved/agent, using the stated Keller input as proved/literature;
P25 audits and benchmark comparisons verified-computationally over their
stated binary finite scope

> Correction (2026-07-29): the cyclic-trace theorem, universal
> `1,385/1,387` orbit audit, and exact 512-tail checks remain valid. The
> production partition and timings that first removed `7/493` prefixes by
> the unsupported higher-degree relation-capacity transfer are withdrawn.
> See
> [`2026-07-29-172959-filtered-minimality-correction.md`](2026-07-29-172959-filtered-minimality-correction.md).

## Result

Zeroth Hochschild homology gives two exact pre-action closures for the
filtered-presentation pipeline:

1. a tail-independent coefficient-span test before the tail cube is
   enumerated; and
2. an exact cyclic-trace rank test on the remaining flat tails before
   ideal-equality and filtered-action quotienting.

On the complete P25 homogeneous cover, the universal test closes 1,385 of
1,387 terminal homogeneous orbits.  In production, after Claim 43 has already
closed seven parent prefixes, it closes 484 of the 486 constructed terminal
orbits and avoids 123,904 raw tail assignments.  The two residual orbits have
exactly 512 terminal-flat tails, all with the required `dim HH_0=2`.

## Literature input

Bernhard Keller, *Invariance and localization for cyclic homology of DG
algebras*, Journal of Pure and Applied Algebra 123 (1998), 223--273,
§2.5 proposition, pp. 234--235, proves the following exact statement.

Let `A` be a finite-dimensional ordinary algebra of finite global dimension
over a field `k`.  Assume `A/rad(A)` is a product of copies of `k` and every
simple has endomorphism ring `k`.  If a semisimple subalgebra
`E subset A` maps isomorphically onto `A/rad(A)`, then `E -> A` induces an
isomorphism of mixed complexes.  In particular,

```text
HH_0(A) ~= HH_0(E) ~= E.
```

For a split-basic algebra with `n` simples, `dim_k HH_0(A)=n`.

Checkable local reading aid:
`references/derived/text/keller-invariance-localization-cyclic-dg.ocr.txt`,
lines 915--1043.  The proposition and its hypotheses were also checked
against the source pages because the derivative is OCR.

## Quotient consequence

For every surjective algebra map `A -> B`, the induced map

```text
A/[A,A] -> B/[B,B]
```

is surjective.  Therefore, if `A` is split basic with `n` simples and one of
its quotients has `dim HH_0(B)>n`, then `A` cannot be both finite-dimensional
and of finite global dimension.  This consequence is elementary from the
definition of `HH_0` and is recorded as proved/agent.

The runner applies it to an asserted truncated Loewy presentation, so its
safe conclusion is

```text
the asserted finite-dimensional profile fails,
or the realization has infinite global dimension.
```

## Cyclic traces for the truncated bipartite algebra

Let

```text
T_m = kQ/R^(m+1)
```

for the loopless two-vertex bipartite quiver, and let `V` be the span of
paths of degrees 2 through `m`.  Odd paths are commutators with a vertex
idempotent.  For even paths, the remaining commutator relation identifies
cyclic rotations.  Let `C` be this commutator subspace of `V` and

```text
q:V -> V/C
```

the cyclic-trace map.  The two vertex idempotents remain independent.  For
an ideal image `I subset V`,

```text
dim HH_0(T_m/I)
  = 2 + dim(V/C) - rank q(I).
```

This is an exact finite-dimensional linear-algebra formula over `GF(2)`.

## Exact and universal affine-tail tests

Write the affine ideal rows determined by one terminal homogeneous orbit as

```text
r_i(t)=b_i + sum_j t_j e_(ij),
```

where the bits `t_j` are the same-parity filtered-tail coordinates.  For a
fixed tail `t`, the formula above gives the exact value

```text
dim HH_0 = 2 + dim(V/C) - rank{q(r_i(t))}.
```

Thus every flat tail with value greater than two closes exactly before
ideal equality.

There is also a universal bound.  Put

```text
U=span{q(b_i), q(e_(ij)) : all i,j}.
```

Every evaluated row `q(r_i(t))` lies in `U`, so

```text
dim HH_0(T_m/I_t) >= 2 + dim(V/C) - dim U.
```

If `dim U<dim(V/C)`, every tail specialization closes before the tail cube is
enumerated.  Failure to fill the cyclic space is a certificate; equality is
only a miss and continues to exact tail evaluation.

## Complete P25 audit

For P25, `dim(V/C)=27`.  Across all 1,387 terminal homogeneous orbits, the
coefficient-span ranks are

| Rank | Orbits |
|---:|---:|
| 25 | 930 |
| 26 | 455 |
| 27 | 2 |

Hence 1,385 orbits close universally.  The only misses are source terminal
orbits 1073 and 1182.  Each has eight tail bits and all 256 assignments are
terminal-flat.  Exact evaluation gives `dim HH_0=2` for all 512 tails, so the
screen preserves them all.

In the production pipeline Claim 43 first closes 7 of the 493 extendable
degree-three prefixes.  The surviving 486 terminal orbits therefore split
as

```text
484 universal HH_0 closures,
2 residual homogeneous orbits,
512 flat tails,
512 equal ideal classes,
14 filtered-action representatives,
2 positive-gradability closures,
12 syzygy-recurrence closures,
0 bounded-GSZ fallbacks.
```

The final decision and every residual count agree with the complete
per-tail route.

## Benchmark and frontier consequence

Both runs used the complete natural
`d23-p25-prefix3-all` fixture, five workers, the source-faithful QPA Rust port
through Python package `qpa 0.1.0`, Python 3.12.11, and the command

```text
/usr/bin/time -v tools/benchmark_cartan_hunt.sh optimized \
  --fixture d23-p25-prefix3-all --workers 5 --output RUN.json
```

The reproducible per-tail-only control, which disables the universal tier but
retains the exact evaluated-tail screen, is

```text
/usr/bin/time -v tools/benchmark_cartan_hunt.sh \
  pre-universal-zeroth-hochschild-homology \
  --fixture d23-p25-prefix3-all --workers 5 --output RUN.json
```

The presentation convention is left-to-right path multiplication, Cartan
rows are targets and columns are projective sources, `R^5=0` is the asserted
P25 radical cutoff, and QPA computations use right modules.

| Measurement | Per-tail only | Universal + per-tail |
|---|---:|---:|
| External wall | 43.88 s | 33.40 s |
| Internal including source load | 27.473 s | 17.254 s |
| Internal after source load | 17.493 s | 7.524 s |
| Tail census | 9.940 s | 0.045 s |
| Flat tails enumerated | 124,416 | 512 |
| Equal ideal classes | 512 | 512 |
| Filtered-action representatives | 14 | 14 |

Peak resident memory changed from 79,420 KiB to 76,152 KiB.  The paired
external wall reduction is about 23.9%; the after-load internal reduction is
about 57.0%.  An earlier same-scope development run measured 45.72 versus
27.13 seconds externally, illustrating that WSL source-loading and process
startup noise are appreciable; the stage counts and internal work reduction
are the durable comparison.

This optimization acts before the previous 157-prefix target and makes even
the complete P25 prefix frontier shorter than the documented 40-second
advance threshold.  P25 is therefore preserved as a completed achievement
and deterministic regression fixture.  There is currently no harder
complete natural presentation cover already available; the
Presentation/QPA lane is explicitly awaiting its first honest successor
rather than being padded, duplicated, or replaced by an untrusted partial
profile.

## Implementation and validation

Presentation schema v6 stores either the universal coefficient-span
certificate or the exact evaluated-tail certificate at each affected orbit.
Validation reconstructs the homogeneous signature, minimal relations, affine
row templates, cyclic projection, ranks, tail accounting, and aggregate
counts.  Schema-v5 prefix covers remain reusable only when their stage chain
reaches the actual terminal cutoff; a coherently truncated chain is rejected.

The focused suite covers direct commutator and cyclic-trace calculations,
agreement of the annihilator and direct routes, universal closure and miss
cases, pipeline ordering, tail-census bypass, aggregate accounting, cache
tampering, old-schema compatibility boundaries, and the complete runner
path.

## Canonical implications

- Add the cyclic-trace formula and both affine-tail screens as Claim 46.
- Run the universal coefficient-span test immediately after the terminal
  Claim-43 screen, then enumerate flat tails and apply the exact per-tail
  rank test before ideal equality and filtered action.
- Use presentation schema v6 and reconstruct every HH0 certificate during
  artifact validation.
- Preserve full P25 as a completed benchmark; leave the current
  Presentation/QPA frontier awaiting a harder complete natural cover.
