# Block-union boundary-leaf identity

Date: 2026-08-31T06:29:58+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Continue Claims 67--70 in the terminal category.  This note proves a new
exact formula for the curvature of any union of hook-cut branching blocks.
It then rewrites the weight of one block as an oriented boundary count.  The
identities are `proved/agent`; the displayed 748-state profiles are
`verified-computationally` only in that scope.

No covering, unfolding, pushdown, finite-hammock theorem, or representation-
directedness hypothesis is used.

## 1. The boundary data

Let `U` be a union of complete hook-cut branching blocks.  Equivalently,
`U` is a family of complete arrow-translation orbits which is closed across
every three-mesh and every nonmixed two-mesh.  Write

```text
u(U) = number of one-meshes met by U,
b(U) = number of mixed two-meshes with exactly one arm orbit in U,
f(U) = number of finite arrow-translation orbits in U,
t(U) = number of three-meshes met by U.
```

The mixed boundary count `b(U)` includes mesh multiplicity and ignores its
high/low orientation.  Let `s(U)` count the two-meshes for which both arm
orbits belong to `U`.  This includes every nonmixed two-mesh met by `U` and
the internal mixed two-meshes.

## 2. Exact orbit--mesh count

Order each finite arrow-translation orbit as its composable hook path.  An
orbit with `a` arrow occurrences traverses `a-1` mesh passages.  A cyclic
orbit with `a` occurrences traverses `a` passages.  Hence, if `A(U)` is the
number of selected arrow occurrences and `P(U)` the number of selected mesh
passages, then

```text
A(U)=P(U)+f(U).                                         (1)
```

Closure under hook-cut blocks leaves only four selected local profiles:

```text
one-mesh                         one selected passage,
crossing mixed two-mesh          one selected passage,
internal two-mesh                two selected passages,
three-mesh                       three selected passages.
```

Consequently

```text
P(U)=u(U)+b(U)+2s(U)+3t(U),
|M(U)|=u(U)+b(U)+s(U)+t(U),                             (2)
```

where `M(U)` is the set of meshes met by `U`.  Substituting `(1)--(2)` into
Claim 67's Hall curvature gives the exact **boundary-leaf identity**

```text
delta(U)=2|M(U)|-A(U)
        =u(U)+b(U)-f(U)-t(U).                           (3)
```

All internal two-mesh topology cancels.  In particular, the large first
Betti numbers from Claim 69 are irrelevant to `(3)`: they occur entirely in
the cancelled term `s(U)`.

Thus strict curvature for every nonempty block union containing a
three-mesh is equivalent to the unsigned boundary-leaf inequality

```text
u(U)+b(U) >= f(U)+t(U)+1.                               (BL)
```

This is an equivalent-strength reformulation for block unions, not a proof
of `(BL)`.

## 3. Oriented formula for one block

For one branching block `C`, let `h_in(C)` and `h_out(C)` be the incoming and
outgoing crossing mixed-hook occurrences.  Then

```text
b(C)=h_in(C)+h_out(C).
```

Claim 68 gives

```text
delta(C)=w(C)+2h_in(C).
```

Combining this with `(3)` yields

```text
w(C)=u(C)+h_out(C)-f(C)-t(C)-h_in(C).                   (4)
```

Therefore block positivity `(BP)` is exactly

```text
u(C)+h_out(C) >= f(C)+t(C)+h_in(C)+1.                  (OBL)
```

Formula `(4)` explains why suppressing mixed carriers is useful but not
fundamental.  Incoming hooks consume one unit of the block's internal
weight, outgoing hooks supply one, and the unoriented curvature automatically
restores two units at an incoming cut.

## 4. Exact profile

The Claim 67 verifier now checks `(4)` on all 622 branching blocks in the
748-state exact corpus and records the tuple

```text
(u,h_out,f,cyclic_orbits,t,h_in,w).
```

There are 33 such profiles.  Of the 622 blocks,

```text
588 have no crossing hook,
 34 have at least one crossing hook,
  2 have an incoming hook.
```

The two incoming-hook blocks are the positive self-return examples from
Claim 70.  The margin-one blocks are precisely

```text
(u,h_out,f,cyclic,t,h_in,w)       multiplicity
(6,0,3,0,2,0,1)                       26
(7,0,4,0,2,0,1)                        2
(8,0,4,0,3,0,1)                        2
(8,0,5,0,2,0,1)                        2.
```

The full profile is stored under

```text
hook_cut_branching_blocks.extrema_boundary_profile
```

in the schema-5 machine-readable output.

Evidence and regeneration:

- [`verify_arrow_orbit_mesh_hall.py`](../../../experiments/magnitude-module-categories/verify_arrow_orbit_mesh_hall.py)
- [`arrow-orbit-mesh-hall.md`](../../../results/magnitude-module-categories/arrow-orbit-mesh-hall.md)
- local machine-readable output
  `data/magnitude-module-categories/arrow-orbit-mesh-hall.json`

The computation uses the source-faithful `qpa` Python binding 0.1.0,
`GF(2)`, right modules, left-to-right path composition, and uncapped
knitting.

## 5. Revised proof frontier

The formula identifies a smaller terminal theorem than the earlier
exceptional-core description.  It is enough to prove `(BL)` for the block
unions arising from a minimal nonpositive orbit family; proving `(OBL)` for
every individual branching block is a stronger sufficient route.

The terms have existing intrinsic sources:

- `f` is the finite-orbit boundary demand already paired by Claim 36 and by
  the Butler--Ringel boundary blocks;
- `u` is the supply of one-mesh charge anchors from Claims 31--33 and 60;
- `t` is the new unit demand per three-mesh;
- `b` is the actual mixed-hook boundary retained by Claim 67.

Thus the next representation-theoretic task can be stated without serial
type words or empty-carrier topology: construct a boundary-aware injection
from the `f+t` demands into the `u+b` leaves, with one unused leaf in every
nonempty three-mesh component.  The old endpoint-only and residual
Butler--Ringel matchings remain refuted, so the injection must retain the
complete arrow-orbit boundary permutation.

## Canonical implications

- Add `(3)--(4)` as the exact block-union boundary-leaf identity.
- Replace internal carrier classification by the unsigned boundary count
  whenever the selected family is already a block union.
- Refine `(BP)` to the oriented leaf inequality `(OBL)` and the strict
  block-union target to `(BL)`.
- Continue to keep the reduction of an arbitrary minimal nonpositive family
  to a block union open.
