Date: 2026-07-16T20:15:01+09:00
Agent: codex
Type: theory
Campaign: representation-directed graded OP
Strand: mesh reciprocity
Related strands: characteristic gate realization, Iyama invertible pairs

# Double-boundary Schur pivot and the necessary pre-ladder step

## Outcome

The two-boundary cross-identity of claim 110 cannot be transported directly
by an Iyama invertible pair on the unchanged residual state.  Its target
terms fail exactly the sign conditions needed for the residual
double-boundary matrix to be a Hom matrix.  A principal pivot/toppling step
must occur before the wall-avoiding invertible ladder.

The required pivot is not vague: it has an exact rank-one Schur law.  Toggling
an interior vertex `x` moves its two boundary-Hom coordinates into the two
selected-wall conditions and changes the endpoint scalar by their product.
For a directed mesh every pivot scalar is one.  Thus the corrected mechanism
is

```text
boundary failure -> Schur pivot/toppling -> nonnegative Hom window
                 -> Iyama invertible ladder -> reverse Schur pivot.
```

This is number-free and uses the actual AR/Hom order.  What remains open is
to construct the global pivot paths and prove that the same-sign branching
residues are absorbed by the aggregate characteristic complex of claims
103--108.

## 1. The double-boundary Hom block

Let `K=H^(-1)` be the mesh matrix of a representation-directed algebra, let
`omega` be a unit-column vertex, and let `z` be a distinct unit-row vertex.
After choosing a selected set `E` in the double deletion, write `F` for its
complement there.  On the principal window `(omega,F,z)`, the endpoint
conditions give

```text
K_W = [1  a  kappa]
      [0  B    b  ],                 B=K_(F,F),
      [0  0    1  ]
```

and put

```text
G=B^(-1),
u=-G b,
v=-a G,
rho=-kappa+a G b.                                      (1)
```

Direct block inversion gives

```text
K_W^(-1) = [1  v  rho]
            [0  G   u  ].                              (2)
            [0  0   1 ]
```

Consequently:

- `G>=0` is the interior Green condition;
- `C1` is exactly `u>=0`;
- `D1` is exactly `v>=0`; and
- the remaining endpoint-to-endpoint Hom entry is `rho`.

Thus `G,u,v,rho>=0` is precisely the nonnegative-Hom condition for this
formal double-boundary window.  In a realizable strict factor it reads

```text
u_X=dim Hom(X,z),       v_X=dim Hom(omega,X),
rho=dim Hom(omega,z),                                  (3)
```

with the dimensions recovered by the finite radical ladders.  Formula (2)
is the exact matrix object to which Iyama's invertible-pair/radical-layer
transport could apply.

## 2. The one-vertex Schur diamond

Fix `x in F` and put `F_0=F-{x}`.  Eliminate `F_0` first and write

```text
lambda_x=(K/K_(F_0,F_0))_(x,x).
```

The two new wall entries after moving `x` from `F` to `E` are

```text
C2_x=-K_(x,z)+K_(x,F_0)K_(F_0,F_0)^(-1)K_(F_0,z),
D2_x=-K_(omega,x)
     +K_(omega,F_0)K_(F_0,F_0)^(-1)K_(F_0,x).
```

Taking the Schur complement in the order `F_0` and then `x`, or simply
inverting the resulting `3 x 3` endpoint block, gives

```text
C2_x=lambda_x u_x,
D2_x=lambda_x v_x,
rho_F=rho_(F_0)+lambda_x u_x v_x.                       (4)
```

These are exact identities over the ground field.  Directedness supplies a
Hom-compatible ordering in which `K` is unitriangular, so every principal
minor is one and

```text
lambda_x=det K_(F,F)/det K_(F_0,F_0)=1.                 (5)
```

Hence a pivot literally migrates `u_x` to `C2_x`, migrates `v_x` to
`D2_x`, and changes `rho` by `u_xv_x`.  In particular, when
`u_x<0<=v_x` (or dually `v_x<0<=u_x`), the pivot moves one bad boundary
coordinate to the selected wall without corrupting the opposite coordinate;
`rho` changes monotonically.  If both `u_x` and `v_x` are negative, the
scalar changes in the opposite, genuinely two-sided direction.  That is the
branch-joint residue which cannot be treated by a one-sided pivot.

Formula (4) is the matrix analogue of the Boolean--mesh occurrence
pushout: the two wall coordinates are the two rails, and their product is the
rank-one correction at the joint.  Unlike a formal Boolean complex, it is
attached to the actual `C1/C2/D1/D2` gates.

## 3. Why the unchanged target is not an invertible-pair window

The double-peel cross-identity can be written, grade by grade, as

```text
#[Q'' and D1 and not(C1 and rho>=0 and C2)](k)
 = #[S'' and not C1](k-1)
   + #[S'' and D1 and D2 and not(C1 and rho>=0)](k).     (6)
```

Every state in the first term on the right has `u not>=0`.  Every state in
the second term has either `u not>=0` or `rho<0`.  Therefore (2) is not a
nonnegative Hom matrix for any RHS occurrence of (6).  The obstruction is
logical and universal, not merely experimental.

Iyama's invertible pair transports radical layers of actual functors in a
`tau`-category.  It cannot be applied to the unchanged formal residual
window in (6), whose would-be Hom dimension vector already has a negative
entry.  This does not refute invertible-pair transport.  It locates its
necessary input: first use (4) to change the residual set until a
wall-avoiding nonnegative Hom window is reached, totalize the invertible
ladder there, and then undo the pivots.  Packetwise Nakayama pairing remains
refuted by the prior inward-`A3` obstruction; the new route is explicitly
cross-packet.

## 4. Mechanism controls

The permanent verifier is

```text
experiments/op-invariance/double_boundary_schur_pivot.py
data/op-invariance/double_boundary_schur_pivot.json
results/op-invariance/double_boundary_schur_pivot.md
```

with command

```text
uv run python experiments/op-invariance/double_boundary_schur_pivot.py
```

It checks (2) and (4) on every residual state and every possible interior
pivot for all unit-column/unit-row endpoint pairs on hereditary inward
`A3`, hereditary subspace `D4`, and equioriented `A4`.  There are six
endpoint pairs, `3,360` residual states, and `16,448` pivot diamonds.  It
also independently recomputes (6) grade by grade.

The number of LHS occurrences which already have a nonnegative Hom window is
`2/6` on each inward-`A3` endpoint pair, `52/88` on each of the three `D4`
arm frames, and `27/36` on `A4`; the two RHS terms have zero such occurrences,
as forced by the preceding argument.

For a shifted RHS state, inspect the paired sign `v_x` at every negative
`u_x`.  On inward `A3` every such state has a positive partner.  On `A4`,
four have a positive partner and twenty-six have only a zero partner.  On
each `D4` arm frame the split is

```text
positive partner: 36,       zero partner only: 19,
all partners negative: 5.                                  (7)
```

For `(omega,z)=(1,4)`, the five same-negative states consist of the Boolean
square

```text
{0,2,3,6,7} union T,           T subset {10,11},           (8)
```

with the negative pair `(u_9,v_9)=(-1,-1)`, together with its top cap

```text
{0,2,3,5,6,7,10,11},
```

where both `(u_8,v_8)` and `(u_9,v_9)` equal `(-1,-1)`.  The other two arm
frames are its arm rotations.  Thus the genuinely branching residue is not
diffuse: it is a two-arm Boolean square plus one characteristic cap, exactly
the shape for which the aggregate Boolean--mesh/Yoneda machinery is relevant.
This is a fixed mechanism diagnostic, not a bounded proof.

## Status and next gate

Proved here:

1. the double-boundary inverse/Hom formula (2);
2. the one-vertex Schur diamond (4) and unit pivot scalar (5); and
3. the necessity of a pre-ladder pivot for every target occurrence in (6).

Verified computationally in the stated controls: all block identities,
pivot identities, cross-identity profiles, and the sign-stratum data
(7)--(8).

Open: construct an aggregate pivot complex whose mixed-sign edges use (4),
whose same-negative branch joints are resolved by the occurrence-pushout
Koszul rows of claims 106--108, and whose wall-avoiding pieces carry Iyama
invertible pairs.  Prove that the resulting pivot--ladder--pivot complex is
filtered exact and that its two boundary Euler terms are exactly the two
sides of (6).  This is still OP-strength, but it is now a concrete map-level
target rather than a direct application of invertible pairs to invalid Hom
data.

## Proposed ledger changes

1. Add the double-boundary Hom block and Schur-pivot diamond as a
   `proved/agent` claim after claim 110.
2. Correct O14 and the active route: direct invertible-pair transport on an
   unchanged cross-identity state is impossible; require a
   pivot--ladder--pivot construction.
3. Record the D4 same-negative residue as a two-arm Boolean square plus one
   cap, linking the matrix route to the aggregate characteristic/Koszul route
   without claiming the global filtered complex has been constructed.
