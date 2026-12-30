# Refutation of the width split and the boundary-charge replacement

Date: 2026-08-22T03:57:37+09:00

Agent: Codex (GPT-5.6)

Further correction: throughout this note, `C_w` should be read as the total
Schur correction `sigma_w=u^T K_Dv`.  In general it is
`c_w+ell_w-r_w`, where `ell_w` counts lost ambient meshes with retained end
terms, rather than merely `c_w-r_w`.  The bipartite `E_8` example here has
`ell_w=0`, so its numerical width refutation is unchanged.  See
[`2026-08-22-051652-one-socle-schur-boundary.md`](2026-08-22-051652-one-socle-schur-boundary.md).

## Correction

The provisional one-socle inequalities

```text
T_w >= -m_w,                    C_w >= m_w,
m_w=max_(X in D_w) dim_k Xw,
```

recorded during the first mixed and S5 diagnostics are not valid in general.
Only the second inequality is refuted below; the exact identities in Claim 22
remain valid.

Take the bipartite orientation of `E_8`

```text
3 -> 1 <- 2,       3 -> 4 <- 5 -> 6 <- 7,       3 -> 8
```

and let `w` be the arrow `3 -> 4`.  Since this orientation has radical square
zero, `kw` is a one-dimensional two-sided ideal.  Exact AR knitting over
`GF(2)`, followed by Hom-matrix inversion, gives

```text
|D_w|=100,          m_w=5,             Delta_w=21,
c_w=10,             ell_w=0,           r_w=7,
C_w=sigma_w=c_w+ell_w-r_w=3,
T_w=18,             q_w=1^T K_D 1=20.
```

Thus `C_w=3<5=m_w`.  The identity `Delta_w=T_w+C_w` is exact in the same
record.  The computation used the Python `qpa` binding with right-module
conventions, `GF(2)`, and AR knitting with cap 200; the complete run covered
every arrow of the bipartite orientations of `D_6,D_7,D_8,E_6,E_7,E_8`.
Its command and machine-readable output are

```text
uv run python .research-scratch/magnitude-module-categories/
  claude-layer-hammock/dynkin_bipartite_width.py

.research-scratch/magnitude-module-categories/claude-layer-hammock/
  dynkin_bipartite_width.json
```

The session compatibility gate passed with the Python binding backed by
qpa-rust commit `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.

## Corrected exact frontier

Retain Claim 22's notation and put

```text
q=1^T K_D 1,
a=u^T K_D 1,                    b=1^T K_D v.
```

Then the exact decomposition is

```text
T_w=q-a-b,                      Delta_w=C_w+q-a-b.              (1)
```

The first 134-record factor diagnostic has

```text
(a,b)=(1,1) in 132 records,     (a,b)=(2,2) in 2 records.
```

The recomputed 131-record S5 subcorpus, chosen to include every one of the
13 records for which the old output only implied `a+b=4`, has

```text
(a,b)=(1,1) in 118 records,     (a,b)=(2,2) in 13 records.
```

There is no unequal pair in either diagnostic.  In every tested record,
writing the common value as `e`, one also has

```text
q >= e,                         C_w >= e.                        (2)
```

Equations `(1)` and `(2)` would give `Delta_w>=0`.  Unlike the false width
split, this separates the two correction mechanisms by their actual common
boundary charge rather than by the maximum value of the faithful hammock.
At present, `a=b`, `q>=a`, and `C_w>=b` are computational observations, not
proved statements.  The immediate proof target is to identify `a` and `b`
as the two Nakayama-paired boundary counts of the strict factor
tau-category, then prove the two inequalities in `(2)` by its rejection
ladders.

## Canonical implications

- Remove the width split from active state; it is refuted by the `E_8`
  record above.
- Keep Claim 22 unchanged: its block correction and compensation identities
  are exact and contain no sign assertion.
- Replace the width target by the boundary-charge target following `(1)`.
