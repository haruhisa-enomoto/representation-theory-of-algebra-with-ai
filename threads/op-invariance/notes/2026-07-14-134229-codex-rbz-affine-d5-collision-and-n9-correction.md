Date: 2026-07-14T13:42:29+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: factor-tau ladder death geometry
Related strands: mechanism-guided realization/refutation; occurrence-current conservation

# Correction: the three-replicate affine-D5 branch needs eleven vertices, and the exact n=9 wall stratum is empty

## 1. Exact correction

Section 6 and the final two bullets of
`2026-07-14-133850-codex-rbz-affine-d5-wall-continuation.md` deliberately
made only the conservative claim that the three-replicate branch `(W2)`
needs at least ten indecomposables.  Its suggested possible collision of one
second-generation leaf with `q` is in fact impossible by the clean-section
nonarrow already proved in that note.

The corrected bound is

```text
(W2)  b,z noninjective  ==>  at least 11 indecomposables.    (1.1)
```

Consequently every nine- or ten-vertex completion of the strict `R=b+z`
core lies in the first-wall branch `(W0)`, where at least one of `b,z` is
injective.

## 2. Collision proof

Retain the three parallel sections from the source note:

```text
F0={q,a,y,x,b,z},
F1={u,z,y,b,t_b,t_z},
F2={x,t_z,u,t_b,s_b,s_z},

tau(t_b)=b,    tau(t_z)=z,
tau(s_b)=t_b,  tau(s_z)=t_z.
```

The union through `F1` has the nine distinct vertices

```text
q,a,y,x,b,z,u,t_b,t_z.                                (2.1)
```

Indeed the known tau values exclude a collision of `t_b,t_z` with every
earlier vertex except possibly `q`; but each of `t_b,t_z` has the translated
arrow to `z`.  Equality `t_b=q` or `t_z=q` would therefore give `q->z`, one
of the direct arrows excluded by the sectional bypass

```text
x->u->y->q
```

together with translation incidence.

The two leaves `s_b,s_z` are distinct by injectivity of `tau`.  Comparison
of their tau values with the known values on (2.1) again leaves only `q` as
a possible old vertex.  But both leaves have the `F2` arrow

```text
s_b,s_z -> t_z.                                       (2.2)
```

If either leaf equalled `q`, (2.2) would give `q->t_z`.  Since
`tau(t_z)=z`, translation incidence says

```text
q->t_z  iff  z->q.                                    (2.3)
```

The direct arrow `z->q` is excluded by the sectional bypass

```text
z->x->u->y->q.
```

Thus neither leaf collides with `q`; both are new.  Adding them to (2.1)
proves (1.1).  This argument is stronger than using the fact that at least
one leaf is injective: it excludes the collision of the other leaf as well.

Accordingly the statements in the source note that “one must not claim
eleven,” that `(W2)` starts at ten, and that its proposed ledger bound is ten
are superseded by this correction.  Its affine-D5 section, `m=3`, zero
defect, and one-or-three replication theorem are unchanged.

## 3. Exact theorem-selected n=9 completion run

The structural theorem leaves at `n=9` only the first-wall stratum:

```text
y nonprojective,
q=tau(y) the unique outside predecessor of u,
N^-(x)={b,z,y},
the induced affine-D5 section is clean,
at least one of b,z is injective,
and all Four-Term middle caps hold.                    (3.1)
```

The companion Four-Term/current analysis is recorded in
`2026-07-14-133545-codex-four-term-cut-and-forced-outside-zipper.md`.
The coordinator's exact completion run for precisely (3.1) is paired as

```text
experiments/op-invariance/c5_rbz_affine_d5_n9.py
data/op-invariance/c5_rbz_affine_d5_n9.json
results/op-invariance/c5_rbz_affine_d5_n9.md.
```

Its exact counts are

```text
admissible tau extensions:        31
arrow-orbit assignments:   1,085,738
structural survivors:          70,546
connected A--D tests:          69,428
fail condition A:              69,424
fail condition B:                   4
accepted A--D completions:           0.                 (3.2)
```

Thus, conditional only on the paired artifacts carrying these stated
counts, the strict core has no connected unvalued A--D completion on nine
vertices.  Together with the permanent `n<=8` battery, this advances bounded
nonrealizability to `n<=9`.  This remains
`verified-computationally`; no common persistent Euler obstruction is
asserted.

The collision theorem also proves that a future `n=10` exact search need
consider only the same first-wall alternative `(W0)`.  No `n=10` completion
run is claimed here.

## Proposed ledger changes

- Correct the `(W2)` size bound from ten to eleven and record the collision
  proof (2.2)--(2.3).
- Once the three permanent artifacts are present and audited, strengthen the
  bounded strict-core nonrealizability row from `n<=8` to `n<=9`, with the
  exact counts (3.2).
- Restrict any `n=10` mechanism-guided search to the `b`-injective or
  `z`-injective first-wall strata; do not run a broad unrestricted cube.
