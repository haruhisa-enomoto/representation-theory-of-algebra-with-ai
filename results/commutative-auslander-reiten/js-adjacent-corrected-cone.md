# Corrected adjacent-cone native certificate manifest

Date: 2026-10-27. Packaging agent: `/root/canonical_engineering`.
Status: verified-computationally at the finite scope below.
Original candidate/probe: `/root`. All-degree theory: `/root/dg_realization`.
Engine: qpa-rust 0.2.1, exact rationals; current-task qpa preflight passed.

Program [js_adjacent_corrected_cone.py](../../experiments/commutative-auslander-reiten/js_adjacent_corrected_cone.py): 8342 bytes, SHA256
`f79ceef6462336e950382c0cc6d074efbd27ea785ba3fa9e70d29178210796b1`.

Certificate `data/commutative-auslander-reiten/js-adjacent-corrected-cone.json`: 8315 bytes, SHA256
`8a490e66609677d0edf762e9d1abf7c054ac6ac7e2ddae16d0aeb919a7841ff1`.

Generation:

```bash
uv run python experiments/commutative-auslander-reiten/js_adjacent_corrected_cone.py --generate data/commutative-auslander-reiten/js-adjacent-corrected-cone.json
```

This exited 0, reported 41.517 seconds, and had empty stderr. It reproduced
M dimension 192 and layers (4,30,74,70,14); free-map ranks (384,576,768);
Hom ranks (650,1006,1360); End dimension 502; Ext1 dimension 264; and Ext2
dimension 322. Every coefficient of the two polynomial differential products
vanished. The free-map ranks certify exactness at P1 and P2.

Standalone replay:

```bash
uv run python experiments/commutative-auslander-reiten/js_adjacent_corrected_cone.py --verify data/commutative-auslander-reiten/js-adjacent-corrected-cone.json
```

Replay exited 0, reported 41.960 seconds, and had empty stderr. It reconstructs
all mathematical fields, including the native cokernel and all six finite
ranks. Engine version is recorded, not used as a hash or revision gate.

The targeted negative control changes the uA coefficient of the first entry
of the constant d1 matrix from 1 to 2. Replaying `negative-control.json`
exited 1 with `certificate mismatch: differential_components`, before the
native cokernel was rebuilt. The control therefore does not require another
40-second module computation.

Retained logs:

- `generate-output.jsonl`, `generate-error.log`;
- `verify-output.jsonl`, `verify-error.log`;
- `negative-output.jsonl`, `negative-error.log`.

The certificate includes the complete ring presentation, parameters,
conventions, first-three polynomial differential components, regular-module
layers, module layers, prefix ranks and Hom outputs. Native right-module
conventions and the coefficient/block ordering are documented below.

Finite scope: Q, A/B parameters 2, adjacent source/target parameters 1 and 2,
e1 adjacent arrow, cone/adjacent parameters 1 for rank calculations. Polynomial
complex identities are checked symbolically through d1d2 and d2d3. All-degree
exactness and regular-target Ext vanishings remain separately attributed
constructing theory; they are not computational extrapolations.

The certificate is local and ignored by Git; regenerate it with the command above.
The program and this manifest are tracked.

## Exact finite result

Over Q, at both JS parameters 2 and cone parameter s=1, the native cokernel
M has dimension 192 over the 96-dimensional commutative ring R. Its radical
layer dimensions are

    4,30,74,70,14.

The displayed free presentation/resolution prefix is nonminimal. Its free
ranks in degrees zero through three are 6,10,14,18. The actual free-map ranks
and Hom-map ranks are

| Differential | Free source and target dimensions | Free-map rank | Hom source and target dimensions | Hom-map rank |
|---|---|---:|---|---:|
| d1 | 960 → 576 | 384 | 1152 → 1920 | 650 |
| d2 | 1344 → 960 | 576 | 1920 → 2688 | 1006 |
| d3 | 1728 → 1344 | 768 | 2688 → 3456 | 1360 |

Consecutive free-map products are zero. The identities

    960-384=576, 1344-576=768

therefore certify exactness at the free modules in degrees one and two.
The cokernel is constructed natively, so the right-hand end is exact by
construction. This finite exact prefix is sufficient for the following
computed groups:

    dim End_R(M)=1152-650=502,
    dim Ext_R^1(M,M)=1920-650-1006=264,
    dim Ext_R^2(M,M)=2688-1006-1360=322.

The first free-map rank comes from the native image submodule already used
to construct the cokernel. The other two are ranks of the native underlying
linear maps induced by the displayed polynomial matrices. The free-map
checks add roughly one second to the existing computation.

## Input and encoding

The quiver has one vertex and nine loops, in the order

    uA,vA,wA,zA,tA,vB,xB,yB,zB.

The certificate encodes the full rational path presentation, including every
commutativity relation. It also encodes all three coefficient matrices of
each of d1(s),d2(s),d3(s), in ascending powers of s. Thus the saved data include
constant, linear and quadratic cone terms, as well as the constant adjacent
arrow. The path encoding uses [1] for the identity and arrow indices 2 through
10 in the listed variable order.

The source module parameter is 1, the adjacent target module parameter is 2,
and the adjacent free-to-nonfree map sends the coefficient free generator to
e1. The A and B parameters are both 2. In each free module the source U block
comes first, followed by coefficient-resolution blocks in increasing j;
inside such a block the A index is outer and the coefficient index is inner.
The matrices are column presentations; the engine uses native right modules
over the commutative quotient.

For each of the two consecutive polynomial products the program checks all
five coefficients, in powers s^0 through s^4, are zero in R. This is an exact
polynomial identity for this prefix, not a test at a finite list of scalar
values. The module dimension, radical layers, free-map ranks and Hom ranks
are checked only at s=1.

## Constructing theory and evidence boundary

The exact family, recurrence formulas, all-degree resolution exactness and dual exactness, and the
regular-target vanishing are the constructing work preserved in
[the corrected-cone note](../../threads/commutative-auslander-reiten/notes/2026-10-27-180647-corrected-cones-and-adjacent-comparisons.md),
especially Sections 3–5. Its Section 7 records root's initial native result
and the grading-twist consequence for nonzero parameters. Those proofs are
retained with their original provenance; the packaging task did not audit
them.

The certificate itself establishes the finite result above over Q. It does
not infer complete exactness, all positive regular-target vanishings, or an
all-parameter Ext formula from the three displayed differentials. It does
not claim that these nonminimal ranks are the minimal Betti numbers.
