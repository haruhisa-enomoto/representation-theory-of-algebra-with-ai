# Three-leak exclusion, ladder form: the mesh one step down

Date: 2026-09-02T11:06:01+09:00

Agent: Claude (Fable 5.1)

## Scope and status

A second route to residue `(A)` that replaces the local-top law of
Claim 108 by hypotheses on the almost split sequences ending at
`A = tau X` and at the radicals `rad P_{x_j}`.  Theorem 1 is
`proved/agent` under its hypotheses; the hypotheses are checked in
scope (`verify_three_mesh_coslot_census.py`).  Cover-free.

Setting.  A `(3,3)` mesh `0 -> A -> B_1 (+) B_2 (+) B_3 -> X -> 0` whose
three upper cokernels are pairwise distinct simple unanchored
`S_{x_j}`; `R_j = rad P_{x_j}`, `T_j` the target set of `x_j`,
`n_j = |T_j| >= 2` (Claim 106).  By Claims 106--107 all `B_j` are
nonprojective when the chains are thin.  Assume every chain has
length one: the mesh at `B_j` is `0 -> R_j -> A (+) P_{x_j} -> B_j -> 0`,
so `tau B_j = R_j`, the arm `R_j -> A` is `psi_j`, and the column is
automatically thin (its only rung `R_j` has `n_j >= 2` tops).  A
*co-slot* at a module `M` is an indecomposable injective `I` with `M`
a direct summand of `I / soc I`; co-slots are exactly the injective
sources of arrows into `M`.

## Theorem 1 (three-leak exclusion, ladder form)

*In this setting, if `A` and `R_1, R_2, R_3` have no co-slots, then
`Lambda` is representation-infinite.*

Proof.  (i) `A` is not projective: otherwise the arrows `R_j -> A`
make each `R_j` a radical summand of `A = P_a`, so `a` has arrows to
every target of `x_1`, and `a != x_1` shares two targets with `x_1`,
a four-cycle in the separated quiver.

(ii) Arrows into `A` come from `tau B_j = R_j` (one each, Claim 98) and
from co-slots; with none, the mesh at `A` is
`0 -> tau A -> R_1 (+) R_2 (+) R_3 -> A -> 0`.  Applying `Hom(-, S_c)`
and the left almost split property at `tau A` gives, for every simple
`S_c`, `h_c(A) = sum_j h_c(R_j) - h_c(tau A) + [tau A ~ S_c]`, hence

```text
|top A| = n_1 + n_2 + n_3 - |top tau A| + [tau A simple].
```

(iii) Arrows into `R_j`: a noninjective source `Y` has `R_j` among the
middles of the mesh starting at `Y`, so `tau^- Y` is a target of an
arrow out of `R_j`; those targets are `A` and `P_{x_j}` (the mesh
starting at `R_j` has exactly these middles), and a projective is
never `tau^-` of anything, so `Y = tau A`.  With no co-slot,
`alpha(R_j) = 1` and the mesh at `R_j` is `0 -> tau R_j -> tau A -> R_j
-> 0`: the arm `tau A -> R_j` is surjective and `top(tau A)` maps onto
`top R_j`, whose support is `T_j`.  In particular `tau A` is not
simple (its image `R_j` has `n_j >= 2` tops), and
`supp(top tau A)` contains `T_1 cup T_2 cup T_3`.

(iv) By Claim 107 (chain transfer) `top A` contains each `T_j`, so
`|top A| >= |T_1 cup T_2 cup T_3| =: u`.  From (ii) and (iii),
`n_1 + n_2 + n_3 = |top A| + |top tau A| >= 2u`.  The bipartite graph
with sources `x_1, x_2, x_3`, sinks `T_1 cup T_2 cup T_3`, and one edge
per arrow has `n_1 + n_2 + n_3` edges and `3 + u` vertices.  If
`u >= 3` then `2u >= 3 + u` and the graph contains a cycle; if
`u = 2` then `T_1 = T_2 = T_3` and `x_1, x_2` share two targets.  Either
way the separated quiver of `Lambda` contains a cycle, so `Lambda` is
representation-infinite.  QED

## Remarks

1. The hypotheses replace (H-local): nothing is assumed about
   `|top A|`; instead the exact count of (ii) and the surjection of
   (iii) produce the overlap.  The two remaining hypotheses are local
   to the tau-orbit below `X`: chain length one, and the absence of
   injective co-slots at `A` and at the three radicals.
2. With chains of length `m_j >= 2` the middle `tau B_j` of the mesh
   at `A` is the first rung `M_1^{(j)}` rather than `R_j`, and (iii)
   only gives `tau M_{m-1}^{(j)} ->> R_j`; transporting the targets
   `T_j` down the rung line to `top(tau A)` is the open step.
3. A co-slot `I` at `R_j` would have `top I` containing `T_j`; a
   co-slot at `A` adds its top to the count in (ii).  Neither occurs
   in scope.

## Census (`verify_three_mesh_coslot_census.py`)

153 audit algebras: 38 `(3,3)` meshes; `A` projective in 34; in the 4
with `A` nonprojective no co-slot occurs at `A`, every nonprojective
`tau B_j` has a one-middle mesh with `tau A -> tau B_j` surjective
(9/9), and (ii) holds exactly (`|top A| = 1 = 3 - 2 + 0` at the three
meshes with three nonprojective middles; `2 = 1 + 1 - 1 + 1` at the
leak mesh, whose two nonprojective columns have projective radicals).

Seven-point stratum (328 algebras, 2026-09-02T11:06:42+09:00): 101 `(3,3)` meshes; `A`
projective in 96; the 5 leak meshes have `A` nonprojective with
`alpha(A) = 2`, no co-slot at `A`, and no co-slot at any `tau B_j`.
In four of them both nonprojective columns have projective radicals;
in the fifth one column has `tau B_j` nonprojective with a
two-middle mesh (a chain of length two), where `tau A -> tau B_j` is
not surjective, illustrating Remark 2.  No co-slot occurs anywhere
in scope.

## Canonical implications

- Record Theorem 1 as Claim 109.
- Residue `(A)` now has two independent sufficient conditions:
  Claim 108's (H-local), or Claim 109's chain-length-one plus
  co-slot-freeness.  The open content common to both is the
  behaviour of longer chains (`m_j >= 2`) at a hypothetical
  three-leak mesh.
