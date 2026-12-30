# One-mesh spawning, orbit ownership, and end anchors

Date: 2026-08-31T20:05:58+09:00

Agent: Claude (Fable 5)

## Scope and status

Continue Claims 30--36, 56, and 72 in the terminal representation-finite
category.  This note proves three supply theorems for the strict
leaf-routing target `(JH)` and a polarity-run classification for arrow
orbits.  All four results are `proved/agent`, cover-free, and use only
already-catalogued claims plus two elementary splitting observations.
The computational profiles quoted at the end are
`verified-computationally` in their stated scope only.

## 0. Two splitting observations

**Lemma A.** The kernel of an irreducible epimorphism `g: M -> N` between
indecomposables is never injective, and the cokernel of an irreducible
monomorphism `f: M -> N` is never projective.

*Proof.* `K = ker(g)` is nonzero because `g` is not an isomorphism.  If
`K` were injective, the inclusion `K -> M` would split and `K` would be a
proper nonzero direct summand of the indecomposable `M`.  Dually for the
cokernel: a projective cokernel would split the quotient `N -> C` and make
`C` a proper nonzero summand of `N`.  ∎

Consequently, whenever Claim 31 produces a nonsimple charge, the
almost-split sequence it refers to actually exists: a nonsimple kernel of
an irreducible epi is noninjective, so the mesh starting at it exists; a
nonsimple cokernel of an irreducible mono is nonprojective, so the mesh
ending at it exists.

## 1. Monochromatic meshes spawn three private one-meshes

**Theorem 1 (spawning).** Let

```text
0 -> tau X -> B_1 + B_2 + B_3 -> X -> 0
```

be an all-epic (type `00`) three-middle mesh with upper arms
`a_i: tau X -> B_i` and kernels `K_i = ker(a_i)`.  Then:

1. each `K_i` is indecomposable, nonsimple, and noninjective;
2. the almost-split sequence starting at `K_i` is a one-middle mesh
   `W(K_i)`;
3. the three one-meshes `W(K_1), W(K_2), W(K_3)` are pairwise distinct,
   and one-meshes spawned by different type-`00` meshes are distinct.

Dually, every all-monic (type `33`) mesh spawns three pairwise distinct
one-middle meshes through the cokernels `C_j = coker(b_j)` of its lower
arms, ending at the `C_j`, with global distinctness across all type-`33`
meshes.

*Proof.* Indecomposability is Claim 31.  For nonsimplicity choose `j != i`
and apply Claim 56 to the epic pair `(a_i, b_j)`: it gives a nonsplit
exact sequence `0 -> L_j -> K_i -> B_k -> 0` with `L_j = ker(b_j) != 0`
and `B_k != 0`, so `length(K_i) >= 2`.  Noninjectivity is Lemma A.  Then
Claim 31 makes the mesh starting at `K_i` one-middle.  For distinctness,
Claim 72 states that a fixed kernel occurs on at most one upper epic arm
among all type-`00` meshes, including different arms of the same mesh;
since `K` determines the mesh starting at `K`, the spawned one-meshes are
distinct.  The type-`33` statement is dual.  ∎

**Corollary 1.1.** A one-mesh `0 -> A -> E -> Z -> 0` can absorb at most
one `00`-spawn (through `A`) and at most one `33`-spawn (through `Z`).
Hence, with `u` the number of one-middle meshes and `t_00, t_33` the
numbers of monochromatic three-meshes of the two types,

```text
u >= 3 t_00,        u >= 3 t_33,        u >= ceil(3 (t_00 + t_33) / 2).
```

In particular a terminal category with a monochromatic three-mesh has at
least three one-middle meshes.

## 2. Ownership: one-meshes are partitioned among arrow orbits

**Theorem 2 (ownership).** Let `W` be a one-middle mesh
`0 -> A -> E -> Z -> 0` with lower arm `b: E -> Z` (epic) and upper arm
`a: A -> E` (monic).  Then `a = theta(b)`, so the two arms are consecutive
arrows of one arrow-translation orbit `O(W)`.  The assignment
`W -> O(W)` partitions the one-middle meshes among the (finite or cyclic)
arrow-translation orbits.  Both arms are the canonical charge anchors of
Claim 31: `b` is the canonical kernel occurrence of the charge `A` and `a`
the canonical cokernel occurrence of the charge `Z`.

Consequently, in Claim 80's strict leaf-routing graph, the two anchor
leaf paths of every one-mesh `W` belong to the neighborhood of the demand
of `O(W)` whenever `O(W)` is finite.  Writing `m(O)` for the number of
one-meshes owned by an orbit `O`, every finite orbit demand satisfies

```text
|N(O)| >= 2 m(O),
```

by paths that no other orbit owns, and

```text
sum over all orbits of m(O) = u.
```

*Proof.* `theta(b: E -> Z) = (tau Z -> E) = (A -> E) = a` by definition of
arrow translation, since `A = tau Z`.  The anchor identification is Claim
32 (for a nonsimple charge) together with the fact that for the
one-middle mesh the two occurrence sequences coincide with the mesh
itself; for a simple charge the near extremum is still this occurrence by
Claim 78's orientation.  Distinct one-meshes have distinct anchor
occurrences and every occurrence lies in exactly one orbit, so the
neighborhood paths are supplied injectively per owned one-mesh.  ∎

## 3. End anchors of finite orbits

**Theorem 3 (end anchors).** Let `O` be a finite arrow-translation orbit,
`g_O` its initial arrow (injective source, epic by the dual of Lemma A's
splitting argument) and `f_O` its final arrow (projective target, monic).
Put `K_O = ker(g_O)` and `C_O = coker(f_O)`.  Then `K_O` is noninjective,
`C_O` is nonprojective, and:

1. if `K_O` is nonsimple, the mesh starting at `K_O` is one-middle;
2. if `C_O` is nonsimple, the mesh ending at `C_O` is one-middle;
3. across finite orbits the assignments `O -> K_O` and `O -> C_O` are
   injective, so the spawned one-meshes are distinct within each side.

If `K_O` is simple it is torsionless and its inclusion factors through a
projective; if `C_O` is simple it is cotorsionless and its quotient
factors through an injective (Claim 31's exceptional alternative).

*Proof.* An irreducible map out of an injective is epic and one into a
projective is monic, else it would split.  Claim 36 gives the unique
boundary arrows of the orbit.  Nonsimple charges spawn one-meshes by
Claim 31 plus Lemma A as before.  Injectivity is Claim 33: the `ell`
arrows into projectives have pairwise nonisomorphic cokernels, and the
kernels of the `ell` arrows out of injectives are pairwise nonisomorphic
because their `tau^{-1}`-translates are and the kernels are noninjective.
∎

## 4. Polarity runs and the naked-orbit alternative

Order a finite orbit from its injective start to its projective end.  Its
arrows are alternately grouped into epic and monic runs; the passage from
an arrow `b` to `theta(b)` at the mesh `X` flips polarity exactly when the
column `(lower b, upper theta b)` has mixed kinds.  Classify the flips
(`EM` = epi lower to monic upper, `ME` = monic lower to epic upper):

1. a one-middle mesh passage is always an `EM` flip;
2. a two-middle mesh is either nonmixed (types `(0,0)`, `(2,2)`, no flip
   in either column) or mixed (type `(1,1)`), and in the mixed case Claim
   32 forces the crossed configuration: one column is an `EM` flip and
   the other an `ME` flip;
3. at a three-middle mesh, an `EM` column requires a monic upper over an
   epic lower; by Claim 30's type list this occurs only at type `(1,2)`
   in the nonaligned configuration.  All other flip columns are `ME`.

Every finite orbit starts epic and ends monic, so it has one more `EM`
flip than `ME` flips; a cyclic orbit has equally many.  Summing over all
orbits recovers Claim 30's identity `E_1 = ell + sum (q_X - p_X)`.

**Corollary 4.1 (naked orbits).** A finite orbit owning no one-mesh
(`m(O) = 0`) crosses a mixed two-middle mesh or a nonaligned type-`(1,2)`
three-middle column.  Equivalently, an orbit that meets only nonmixed
two-meshes and three-mesh columns of the other types owns a one-mesh, and
its leaf-routing demand is supplied by its own anchors.

## 5. Computational verification

The `--spawn-probe` of the strict leaf-routing verifier checks, for every
monochromatic port: nonsimplicity, the splitting observations, the
one-middle property of the spawned mesh, per-colour privacy, and the
count `u >= 3 max(t_00, t_33)`; for every finite orbit: the polarity of
its boundary arrows, the end-anchor alternative of Theorem 3, and Claim
33's privacy; and, for every one-mesh, Theorem 2's ownership assignment
(no one-mesh is claimed twice).

Scope and results:

- the established 748-state exact terminal corpus: no failures of any
  checked assertion; 1043 of 1059 monochromatic ports spawn a one-mesh
  in the same hook-cut branching block, 16 in a different block;
- a new 328-algebra seven-point positive-definite incidence stratum
  ([`2026-08-31-200841-seven-point-incidence-stress-stratum.md`](2026-08-31-200841-seven-point-incidence-stress-stratum.md)):
  no failures; 600 of 606 monochromatic ports spawn in-block;
- in both corpora the monochromatic spawn charges never coincide with an
  orbit-end charge of the same colour (cross-privacy, empirical only).

The runs use the source-faithful `qpa` Python binding 0.1.0, `GF(2)`,
right modules, left-to-right path composition, and uncapped knitting.
Evidence: [`verify_factor_order_escape_leaf_routing.py`](../../../experiments/magnitude-module-categories/verify_factor_order_escape_leaf_routing.py),
outputs `spawn-column-full.out` and `spawn-column-poset7.out` in the
ignored scratch workspace (regenerable by the commands recorded in the
seven-point stratum note).

## Canonical implications

- Add the spawning theorem, ownership partition, and end-anchor theorem
  to the claim catalog as new supply-side claims for `(JH)`.
- A minimal deficient or tight leaf-routing configuration must exhaust
  this supply; in particular monochromatic meshes are never isolated
  from one-middle meshes, and `u >= 3 max(t_00, t_33)` holds in every
  terminal category.
- The hard residual demands are the naked orbits of Corollary 4.1 and
  the mesh reserve; naked orbits are exactly the orbits confined to
  hook and `(1,2)`-column flips, aligning the remaining Hall gap with
  the recorded hook-reset obstruction.
- Same-block spawning is frequent but not universal; the block-local
  form must carry a mixed-hook boundary correction, consistent with
  Claim 71's `b(U)` term.
