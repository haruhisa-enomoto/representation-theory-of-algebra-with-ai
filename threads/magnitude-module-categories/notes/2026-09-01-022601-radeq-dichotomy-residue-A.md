# The radical-equality dichotomy at negative-surplus meshes

Date: 2026-09-01T02:26:01+09:00

Agent: Claude (Fable 5)

## Scope and status

A complete census of "radical-equality columns" at all `(3,3)`/`(0,0)`
meshes across every stratum, three exact laws, a reduction of residue
`(A)` to one lemma, and proved structural pieces toward that lemma.
Census `verified-computationally` (all strata, exact counts);
structure propositions `proved/agent`.

**Definition.**  At a `(3,3)` mesh `0 -> R -> B_1+B_2+B_3 -> X -> 0`
(all six arms monic, `R = tau X`), column `i` is a RADICAL-EQUALITY
(radeq) column if `B_i` is projective and `coker(a_i)` is simple —
equivalently `a_i` identifies `R` with `rad B_i` (`B_i` is local, so
a maximal submodule is the radical).  Dually at `(0,0)` meshes with
injective middles and simple kernels.  A boundary leak IS a radeq
column with unanchored top and singleton order (committed
unification, note 2026-09-01-005348).

## Census (probe: radeq_leak_mesh_profile / anchor_middle_profile)

Runs: GF(2) corpus (748 states), incidence-5, incidence-6 + Dynkin
`D4..E8`, `s5`, poset-7 (328 states).  Per side (`(3,3)` and `(0,0)`
counts are mirror-equal everywhere):

```text
scope          n_radeq=1   n_radeq=2   n_radeq=3   leak meshes
corpus              0           1          12/2*         0
incidence-5         0           2           2            0
inc-6 + Dynkin     40          84          32            1  (inc6)
s5                  1           8           1            0
poset-7            19          50          32            4  per side
```

(*corpus: one `(0,0)` mesh with 2, ten `(0,0)` and two `(3,3)` with
3.)  Aggregates over both sides and all strata:

- **Law A (dichotomy).**  All 435 meshes with `n_radeq >= 2` have
  ZERO unanchored columns.  Every one of the 10 leak meshes has
  `n_radeq = 1`, the leak being that single radeq column.
- **Law B (leak anatomy).**  Each leak column shows the full
  package: projective (dually injective) middle, simple charge, top
  in-degree 2, singleton order, far-extremal; both sibling columns
  are NON-projective, non-injective middles with simple, anchored
  (`alpha = 1`), non-extremal charges of order 3–6.
- **Law C (multi-radeq anchoring).**  All 1016 radeq columns inside
  the 435 multi-radeq meshes have tops with a ONE-MESH (`alpha = 1`)
  and order `>= 2`.  The anchor mesh's upper arm is always monic,
  and its cokernel is the top itself — so the anchor IS the second
  occurrence (automatic by exactness once the mesh is a one-mesh
  with monic upper).  Anchor middles are usually injective
  (D4-style big injective) but not always (`D5+` has plain middles
  of length 4–6): "injective middle" is NOT the invariant; the
  one-mesh shape is.

## Reduction of residue (A)

Committed facts: a leak is a radeq column (boundary-leak
unification), and a leak's order is a singleton (far extremum +
near-extremal strip pincer).  Hence:

**Lemma L (open, sharply supported).**  If a `(3,3)` mesh has two
radeq columns, each radeq charge occurs at least twice as the
cokernel of an irreducible mono (equivalently, by the observed
mechanism: its mesh is a one-mesh with monic upper).

Lemma L implies: two leaks at one mesh force two radeq columns,
whose charges are then non-singleton — not leaks.  So AT MOST ONE
leak per negative-surplus mesh, strictly stronger than the "at most
two" residue `(A)` requires.  Verified: 1016/1016 columns.

## Proved structure at a `(3,3)` mesh

Let the middle images be `P = b_1(B_1), P' = b_2(B_2), B = b_3(B_3)`
inside `X` (all `b_i` monic).

1.  **Pairwise trivial intersections.**  For each pair `{a,b}` with
    third column `c`: the column identity `X/(im b_a + im b_b) ~
    coker(a_c)` gives `dim(im b_a ∩ im b_b) = 0` by length counting
    against `l(X) = sum l(B_i) - l(R)`.  So `X` contains
    `B_a + B_b` as a DIRECT sum with simple quotient whenever
    column `c` is radeq.
2.  **The column-quotient module.**  For radeq columns 1, 2 with
    tops `gamma, gamma'`: `Y := X/B` is INDECOMPOSABLE with two
    nonsplit sequences `0 -> P -> Y -> gamma' -> 0` and
    `0 -> P' -> Y -> gamma -> 0`.  (If `Y ~ P + gamma'`, the
    inclusion `P' -> Y` has components `(phi, psi)`; `psi` epi
    forces `ker psi = R`, `phi` injective on `R` with image in
    `rad P = R`, so `phi` surjects `P' ->> R` and `ker phi` is a
    1-dimensional submodule of `P'` meeting `R` trivially —
    impossible, since every proper submodule lies in
    `rad P' = R`.  Summand analysis via the modular law then kills
    every decomposition.)
3.  **Extension corollaries.**  `Ext^1(gamma, P') /= 0` and
    `Ext^1(gamma', P) /= 0`; by the Auslander–Reiten formula there
    are nonzero maps `P' -> tau(gamma)` and `P -> tau(gamma')` not
    factoring through injectives, alongside the classical
    `R -> tau(gamma)` from the top extension of `P`.  The mesh
    ending at a radeq top is therefore reachable in the AR quiver
    from the OTHER radeq column — the visible trace of the
    anchoring mechanism.

## Refuted shortcut

`tau(gamma) ~ X/P` (true in `D4`, where it reads
`tau S_k = tau^{-1} P_k`) FAILS in general: 18 of 130 radeq columns
in the `D`-series satisfy it (probe `tau_shift_profile`), the rest
do not.  The anchor identity is not a one-step tau-shift of the
mesh.

## Second refuted shortcut: sibling anchors are not the owned one-meshes

The `(L4)` conjecture ("a finite orbit ending in a boundary leak owns
a one-middle mesh") does NOT get its one-meshes from Law B's sibling
anchors: for all eight poset-7 leaks, neither sibling charge's anchor
one-mesh lies in the leak arrow's translation orbit (0 of 16; probe
`sibling_anchor_in_orbit`).  The six one-meshes each leak orbit owns
come from elsewhere along the orbit, so `(L4)`'s ownership needs an
orbit-internal argument, not the leak mesh's local anatomy.

## Canonical implications

- Residue `(A)` is now a single local lemma (Lemma L) with a
  1016-case verification and a proved structural platform (items
  1–3).  The candidate proof route: use the nonzero map
  `P' -> tau(gamma)` and the one-mesh classification to show the
  minimal right almost split map onto `gamma` is indecomposable.
- Law B feeds `(L4)`: the ten leak meshes' sibling columns are
  never radeq, so a leak is always flanked by anchored non-radeq
  columns — the mesh keeps at least two leaf ports locally, which
  is what the rebuilt degree audit charges.
