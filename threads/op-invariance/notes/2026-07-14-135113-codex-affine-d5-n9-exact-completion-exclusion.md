Date: 2026-07-14T13:51:13+09:00
Agent: codex
Type: computation
Campaign: universal corank five
Strand: mechanism-guided realization/refutation
Related strands: factor-tau ladder death geometry; occurrence-current conservation

# No unvalued nine-vertex A--D completion of the forced affine-D5 `R=b+z` packet

## 1. Outcome

The exact theorem-selected completion search for the strict double-middle
`R=b+z` morphology has no hit on nine vertices.  The permanent run gives

```text
selected partial tau maps:             55
core-inconsistent tau maps:            24
admissible tau maps:                   31
Boolean arrow-orbit assignments: 1,085,738
structural survivors:              70,546
connected A--D tests:              69,428
fail condition A:                  69,424
fail condition B:                       4
accepted A--D completions:               0.
```

The paired evidence is

```text
experiments/op-invariance/c5_rbz_affine_d5_n9.py
data/op-invariance/c5_rbz_affine_d5_n9.json
results/op-invariance/c5_rbz_affine_d5_n9.md.
```

It is reproduced from the repository root by

```text
bash tools/uv-run python experiments/op-invariance/c5_rbz_affine_d5_n9.py --write
```

The exact run completed at `2026-07-14T13:49:40+09:00`.  A subsequent
`py_compile`, JSON count check, and `git diff --check` passed.

## 2. Exact search stratum

This is a mechanism-guided nonrealizability search, not a positive OP census
and not an unrestricted nine-vertex sweep.  It begins after the proved
actual-AR reductions in
`2026-07-14-133545-codex-four-term-cut-and-forced-outside-zipper.md`,
`2026-07-14-133850-codex-rbz-affine-d5-wall-continuation.md`, and the
append-only collision correction
`2026-07-14-134229-codex-rbz-affine-d5-collision-and-n9-correction.md`.

The strict core is

```text
a->u,       u->b,z,       b,z->x,       x->u,
tau(b)=a,   tau(x)=u,     tau(z)=x,      tau(u)=y,
```

with `a` projective.  Four Terms and R10 force

```text
y nonprojective,      q=tau(y),
N^-(u)={a,x,q},       N^-(x)={b,z,y}.
```

The induced subgraph on `{y,x,q,a,b,z}` is the full clean affine-D5
section with arrows

```text
y->q,a,x,       b,z->x.
```

Its Bautista--Brenner defect is zero and its replication parameter is
`m=3`.  The three-replicate branch needs at least eleven vertices, so every
nine-vertex completion lies in the first-wall branch in which at least one
of `b,z` is injective.

The run enumerates all partial injective translations compatible with this
wall branch.  For every nonprojective target `v`, it imposes the exact
translation-incidence equations

```text
(s->v) iff (tau(v)->s)
```

by taking their equivalence closure on ordered vertex pairs and enumerating
every remaining Boolean arrow orbit.  The structural cut then imposes the
closed `u`-mesh, the Four-Term middle bounds, and the proved carrier status
at the `z`-mesh.  The corrected `b`-carrier alternatives from
`2026-07-14-134653-codex-b-arm-injective-wall-correction.md` and
`2026-07-14-134940-codex-injective-b-arm-epimorphism-addendum.md` do not
remove either allowed branch.

Every surviving connected unvalued translation quiver is passed to the
independently audited checker in
`experiments/op-invariance/it_abcd_battery.py`.  All vertex weights are one
and all arrow valuations are `(1,1)`.

## 3. Interpretation and limits

Together with the earlier permanent `n<=8` battery, the computation proves

```text
no connected unvalued A--D completion of the strict R=b+z core
has at most nine vertices.                                (3.1)
```

The status is `verified-computationally`.  It does not exclude valued
translation quivers, it does not exclude ten or more vertices, and it does
not by itself prove that the morphology is absent in actual AR quivers.
The affine collision theorem does reduce a future ten-vertex check to the
same first-wall alternative; the delayed wall branch starts only at eleven.

The failure profile is strongly but not uniformly Euler-theoretic: all but
four connected candidates fail condition A, while the remaining four reach
termination and fail positivity condition B.  No common symbolic
obstruction is asserted from these counts alone.

## Proposed ledger changes

- Strengthen the strict `R=b+z` bounded nonrealizability scope from `n<=8`
  to `n<=9` for connected unvalued A--D completions, citing all three paired
  artifacts and the exact counts above.
- Record that the nine-vertex run is exhaustive only after the proved clean
  affine-D5 and first-wall reductions; it is not a broad census.
- Keep actual realizability, valued completions, the first-wall current, and
  universal corank five open.
