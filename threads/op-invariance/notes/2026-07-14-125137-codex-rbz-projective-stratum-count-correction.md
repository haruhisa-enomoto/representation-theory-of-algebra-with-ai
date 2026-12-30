Date: 2026-07-14T12:51:37+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: mechanism-guided realization/refutation
Related strands: factor-tau ladder death geometry; occurrence-current conservation

# Correction: exclude the all-projective outside stratum at every bounded size

## 1. Exact correction

Section 5 of
`2026-07-14-123920-codex-rbz-it-abcd-bounded-nonrealizability.md`
proved the following statement without a size restriction:

```text
if y=tau(u) is projective, no projective outside vertex can carry
any of the four compulsory boundary occurrences.                 (1.1)
```

The first permanent script used (1.1) to skip the all-projective outside
tau stratum only at `n=8`.  This was an implementation-scope error.  The same
proof applies at `n=6` and `n=7`: when `tau` has only its four fixed core
values, `y` and every genuinely new vertex are projective, so the entire
arrow-orbit cube is length-impossible before A--D.

The theorem and final nonrealizability conclusion of the 12:39 note remain
correct.  Only the allocation of the `n=6,7` assignments among the
length-excluded, no-boundary, and A-failure columns was wrong.

## 2. Rechecked inequality

The required arrows `u->y->a` and projective defect give

```text
Y>=U+1,       A>=Y+1.
```

The `u` mesh equality then gives

```text
U-X=A-Y+e_u>=1,       hence U>X.                    (2.1)
```

If a projective outside vertex `q` feeds `u,b,x,z`, mesh rotation gives it a
predecessor `y,a,u,x`, respectively.  Thus in every position `Q>X`, whereas
the boundary budget

```text
X=e_u+e_b+e'_x+e_z
```

contains the summand `Q` and forces `X>=Q`.  This proves (1.1) uniformly.

At `n=6`, the separate arrow audit still shows directly that `y` supplies no
legal boundary.  The length proof simply excludes the same eight-orbit cube
at an earlier and more uniform stage.

## 3. Corrected official run

The permanent script was repaired by applying the projective-boundary test
whenever

```text
tau == {u:y, b:a, x:u, z:x},
```

with no condition on `n`.  The corrected official command is unchanged:

```text
bash tools/uv-run python experiments/op-invariance/c5_rbz_it_abcd_bounded.py --write
```

The regenerated artifacts are

```text
data/op-invariance/c5_rbz_it_abcd_n_le_8.json
results/op-invariance/c5_rbz_it_abcd_n_le_8.md.
```

Their exact corrected counts are:

| `n` | tau extensions | core-inconsistent | admissible | assignments length-excluded | orbit assignments enumerated | no boundary | disconnected | exact A--D tests | fail A | accepted |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 3 | 2 | 1 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | 13 | 6 | 7 | 4,096 | 163 | 16 | 0 | 147 | 147 | 0 |
| 8 | 73 | 26 | 47 | 8,388,608 | 400,702 | 3,152 | 16,536 | 381,014 | 381,014 | 0 |

The run took 3:51.99 and used 43,064 KB maximum resident memory.  Every
enumerated candidate reaching the numerical criterion fails condition A, and
there are no A--D hits.  Hence the exact conclusion remains:

```text
no connected unvalued A--D completion of the strict R=b+z core
exists on at most eight vertices.                              (3.1)
```

## 4. Euler-recurrence diagnostic

After removing the 4,096 length-impossible `n=7` assignments, the 147 genuine
A-tests still do not share a clean local Euler recurrence.  Twenty-four
develop a negative Euler entry, while the determinant defects

```text
det(I-tD+t^2C)-1
```

already have only the automatic common factor `t` after 121 candidates.  A
finite degree-by-degree table can select some nonzero core entry at every
tested degree, but the selected entry changes with the degree.  No persistent
single-entry or common cyclotomic witness is claimed.

## Proposed ledger changes

- Use the corrected counts in Section 3, superseding only the count table and
  run statistics in the 12:39 note.
- Retain (3.1) at `verified-computationally` and the projective-boundary
  exclusion at `proved/agent`.
- Do not promote a common persistent-chi mechanism from the bounded failures.
