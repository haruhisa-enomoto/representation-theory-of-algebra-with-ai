Date: 2026-07-11 22:16 JST
Agent: codex
Type: correction

# Correction: the projective-pair shadow is the left Hom orthogonal, and the corrected pair already collapses in A2

## Correction and scope

This note corrects the handedness in Sections 0, 2, 4, and 5 of
`2026-07-11-2203-transpose-coordinate-shadow-obstruction.md`.  The
support-tau-tilting construction, the full noncoordinate A2 transpose
(equations (3.1)--(3.4) there), and the trace/associated-graded A2 collapse
(3.5)--(3.7) are unchanged.

The incorrect assertion was that the projective summands of
`B_C=Gamma/Gamma e_C Gamma` are indexed by the **right** Hom orthogonal

```text
C^perp={Y:Hom_A(C,Y)=0}.
```

They are indexed by the **left** Hom orthogonal

```text
{}^perp C={Y:Hom_A(Y,C)=0}.                            (0.1)
```

The difference is load-bearing.  The first set is S-closed, while (0.1) is
Q-closed.  Thus the two native S-closed projective shadows of the transpose
are

```text
cl_S(C),       cl_S({}^perp C),                       (0.2)
```

not `(cl_S(C),C^perp)`.  The corrected ordered pair in (0.2) is even less
injective: it already collapses in A2, and its image sizes are `13/24` on A3,
`35/192` on D4, and `11/20` on the lollipop.

The paired experiment and its JSON/Markdown outputs have been regenerated
with the corrected convention.  This note supersedes the old numerical table
and every identification of the projective-pair support with `C^perp` in the
2203 note.  It does not retract the main route verdict: the nonprojective
transpose/differential is essential, and the canonical projective shadows do
not give an injection into `L_S(A)`.

## 1. Correct corner calculation

Keep

```text
Gamma=End_A(G)^op,   I_C=Gamma e_C Gamma,   B_C=Gamma/I_C.
```

For `j notin C`, the argument in Proposition 2.1 of the 2203 note correctly
proved

```text
e_jB_C is projective over Gamma
  <=> e_jI_C=0
  <=> e_j Gamma e_C=0.                                (1.1)
```

The final corner identification was reversed.  With the repo convention

```text
e_x Gamma e_y isomorphic to Hom_A(M_x,M_y),            (1.2)
```

equation (1.1) says

```text
Hom_A(M_j,M_c)=0 for every c in C.                     (1.3)
```

This is exactly `M_j in {}^perp C`, proving (0.1).

The closure side is also immediate.  If `X ->> Y` and
`Hom_A(X,C)=0`, then a map `Y->C` precomposed with the epimorphism is zero,
and hence was zero.  Thus `{}^perp C` is quotient-closed.  There is no general
submodule-closure assertion, so applying `cl_S` in (0.2) is necessary before
it can be a target state.

The right orthogonal `C^perp` remains a legitimate S-closed Hom shadow, and
the pre-correction computation of it was arithmetically correct.  It is not,
however, the projective-pair support in the AIR transpose.  Its A2
noninjectivity was already isolated independently by the rank-five Hom
incidence matrix in `2026-07-11-2127-q1-hall-augmentation-no-go.md`.

## 2. Corrected A2 first contact

Use `a,b,x` as in the 2203 note.  The two Q-closed states

```text
C={a,x},       C'=ind A                               (2.1)
```

have the same first shadow because `x` has submodule `b`:

```text
cl_S(C)=cl_S(C')=ind A.                               (2.2)
```

They also have the same corrected second shadow.  Every indecomposable has a
nonzero map to either `a` or `x`:

- `a` and `x` have their identities;
- `b` embeds in `x`.

Hence

```text
{}^perp C={}^perp C'=empty,
cl_S({}^perp C)=cl_S({}^perp C')=empty.               (2.3)
```

Thus the corrected ordered pair (0.2) sends both states in (2.1) to
`(ind A,empty)`.  This is a field-independent hand obstruction.

For clarity, the full transpose itself still distinguishes these inputs: the
AIR dagger is a duality on support-tau-tilting pairs.  What collapses is the
projection to its two projective coordinate supports after forcing both into
`L_S(A)`.

## 3. Corrected mandatory battery

The verifier remains

```text
experiments/op-invariance/transpose_coordinate_shadow_probe.py
```

with paired outputs

```text
data/op-invariance/transpose_coordinate_shadow_probe.json
results/op-invariance/transpose_coordinate_shadow_probe.md
```

and exact command

```bash
bash tools/uv-run python experiments/op-invariance/transpose_coordinate_shadow_probe.py
```

It now computes `{}^perp C` from actual Hom spaces, asserts that it is
Q-closed, applies native S-closure, and tests the two shadows in (0.2), their
join, meet, and ordered pair.  Over `GF(2)` with right modules and the full
arbitrary-direct-sum trace/joint-kernel closures, the exact result is:

| algebra | `#L_Q` | image/max fiber of `cl_S C` | `cl_S({}^perp C)` | join | meet | ordered pair (0.2) |
|---|---:|---:|---:|---:|---:|---:|
| A2 | 6 | 5/2 | 3/3 | 2/4 | 2/5 | 5/2 |
| hereditary A3 fork | 24 | 13/8 | 5/13 | 5/10 | 2/17 | 13/8 |
| hereditary D4, center source | 192 | 35/104 | 9/135 | 8/112 | 8/185 | 35/104 |
| `x^3` lollipop | 20 | 11/6 | 4/15 | 8/7 | 2/17 | 11/6 |

Here

```text
join = cl_S(C union {}^perp C),
meet = cl_S(C) intersection cl_S({}^perp C).
```

The ordered pair never separates more states than `cl_S(C)` in this battery.
No general equality of those two image partitions is claimed; only the exact
four tested cases are recorded.  The JSON stores one collision and full
module metadata for each column.

## 4. Corrected route verdict

The valid structural statement is:

```text
(B_C,e_CGamma)^dagger
 = (Tr((B_C)_np) direct-sum Gamma e_C,
    ((B_C)_pr)^*),

projective coordinate supports: C and {}^perp C.       (4.1)
```

The first support is the marked projective summand of the module component;
the second is the projective-pair component.  Neither need be S-closed, and
the canonical repair (0.2) is noninjective already in A2.  The full dagger
retains the missing information in `Tr((B_C)_np)` and in the presentation
differential, but the independent coordinate-transpose certificate
`2026-07-11-2152-ringel-eta-and-coordinate-transpose-obstructions.md` shows
that raw transpose support is not an S-coordinate state on D4 either.

Therefore a surviving transpose route still needs a new nonlinear operation
on the full two-term object, together with an independent theorem that its
output is S-closed and injective.  No such operation follows from the
standard dagger or from the trace filtration itself.

## Proposed ledger changes

None without owner instruction.  If the 2203 result is recorded, use only the
corrected version (4.1) and the corrected table above.  Do not record
`C^perp` as the projective-pair support.
