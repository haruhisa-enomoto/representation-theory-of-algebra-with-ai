# Claim catalog curation

Date: 2026-10-07T08:03:15+09:00
Agent: claude (refactor helper)
Type: canonical record curation and citation crosswalk; no new mathematical evidence

The owner asked to refactor oversized ledgers and claim catalogs.  This
curation changes the catalog from 110 entries (about 4,170 lines) to 88
entries in eleven subject groups.  No statement is strengthened, no evidence
status is upgraded, and owner direction is unchanged.  The pre-curation
catalog is in Git at commit `f8b425910`.

## Decisions

- Removed five entries that are runner-internal lemmas or closed census
  milestones without a live reusable boundary: old 47, 48, 49 (elementary
  tail-census lemmas), 56 (partial census of one D36 profile, later closed in
  production), and 64 (one closed host census; its completion part is
  subsumed by old 73).
- Merged entries that state one result in several steps, or one host in
  several censuses: old 27--29, 32--33, 54--55, 68+70, 71+102, 72+74, 86+87,
  92+97, 94+95, 99+100, 79+80+89+90+91, 83+84, and 103+104.
- Compacted oversized or proof-bearing entries by dropping proof sketches,
  census partitions, route advice, and supersession commentary.  All dropped
  text is in the cited evidence notes and is also copied below.
- Converted dependency fields to local catalog ids and dropped non-claim
  dependency prose; the evidence notes own the internal dependency graph.
- Fixed stale in-text references inside old 27--37, which were off by one
  from an earlier renumbering (the dependency fields were already correct):
  old 27: `Claim 27 setting` meant old Claim 26;
  old 29: `Claim 29` meant old Claim 28; `Claims 27 and 29` meant old 26 and 28;
  old 31: `Claims 24 and 31` meant old 23 and 30;
  old 32: `Claim 27` meant old Claim 26;
  old 33: `Claim 27` and `Claim 30` meant old 26 and 29;
  old 35: `Claim 34's rank-three top-socle setting` meant old Claim 26;
  old 37: `Claims 24 and 27` meant old 23 and 26.

Historical notes, results, and code comments keep the old numbers; use the
table below to resolve them.

## Old-to-current claim coordinates

| Old claim | Current claim | Change |
|---|---|---|
| 1 | [1](../CLAIMS.md#1-current-status-of-the-cartan-determinant-conjecture) | unchanged number |
| 2 | [2](../CLAIMS.md#2-necessary-source-checked-envelope-for-a-split-elementary-counterexample) | unchanged number |
| 3 | [3](../CLAIMS.md#3-split-basic-finite-global-dimension-algebras-specialize-to-finite-fields) | unchanged number |
| 4 | [4](../CLAIMS.md#4-formal-acyclic-quiver-and-self-injective-exclusions) | unchanged number |
| 5 | [5](../CLAIMS.md#5-audited-graded-and-truncated-extension-positive-classes) | unchanged number |
| 6 | [6](../CLAIMS.md#6-positive-structural-classes-with-determinant-one-criteria) | unchanged number |
| 7 | [7](../CLAIMS.md#7-short-parallel-paths-force-path-length-homogeneity) | unchanged number |
| 8 | [8](../CLAIMS.md#8-uniform-projective-loewy-length-forces-finitistic-dimension-zero) | unchanged number |
| 9 | [9](../CLAIMS.md#9-nonpositive-cross-euler-form-forces-cartan-determinant-one) | unchanged number |
| 10 | [10](../CLAIMS.md#10-rank-two-euler-second-syzygy-and-loewy-constraints) | unchanged number |
| 11 | [11](../CLAIMS.md#11-split-basic-rank-two-determinant-minus-one-algebras-have-global-dimension-greater-than-three) | unchanged number |
| 12 | [12](../CLAIMS.md#12-the-pair-level-terminal-relay-is-a-necessary-global-dimension-three-screen) | unchanged number |
| 13 | [13](../CLAIMS.md#13-all-stage-radical-filtration-packing-is-a-necessary-finite-projective-dimension-screen) | unchanged number |
| 14 | [14](../CLAIMS.md#14-overlapping-tensor-windows-have-contraction-bounds-and-a-saturation-gap) | unchanged number |
| 15 | [15](../CLAIMS.md#15-any-field-rank-two-bound-four-frontier-through-dimension-30) | unchanged number |
| 16 | [16](../CLAIMS.md#16-the-complete-rank-two-dimension-16-target-has-infinite-global-dimension) | unchanged number |
| 17 | [17](../CLAIMS.md#17-any-field-rank-two-bound-five-frontier-through-dimension-23) | unchanged number |
| 18 | [18](../CLAIMS.md#18-the-d24-bound-five-frontier-has-two-arbitrary-field-profiles-and-the-binary-frontier-is-closed-through-d35) | unchanged number |
| 19 | [19](../CLAIMS.md#19-the-dimension-25-bound-five-frontier-has-one-arbitrary-field-profile) | unchanged number |
| 20 | [20](../CLAIMS.md#20-exactly-three-simple-algebras-through-dimension-32-have-global-dimension-greater-than-three) | unchanged number |
| 21 | [21](../CLAIMS.md#21-the-dimension-33-global-dimension-three-pair-frontier-has-5190-survivors) | unchanged number |
| 22 | [22](../CLAIMS.md#22-minimal-rank-counterexamples-are-vertex-deletion-and-recollement-critical) | unchanged number |
| 23 | [23](../CLAIMS.md#23-loewy-peaks-force-negative-deletion-corners-in-global-dimension-three) | unchanged number |
| 24 | [24](../CLAIMS.md#24-two-sided-loewy-dismantling-forces-determinant-one-in-global-dimension-three) | unchanged number |
| 25 | [25](../CLAIMS.md#25-loewy-peak-deletion-has-exact-singular-self-replication) | unchanged number |
| 26 | [26](../CLAIMS.md#26-rank-three-top-socle-quotients-have-exact-third-syzygy-replication) | unchanged number |
| 27 | [27](../CLAIMS.md#27-top-socle-repair-is-grassmannian-transversality-governed-by-yoneda-products) | merged with old 28, 29; stale in-text reference fixed |
| 28 | [27](../CLAIMS.md#27-top-socle-repair-is-grassmannian-transversality-governed-by-yoneda-products) | merged with old 27, 29 |
| 29 | [27](../CLAIMS.md#27-top-socle-repair-is-grassmannian-transversality-governed-by-yoneda-products) | merged with old 27, 28; stale in-text reference fixed |
| 30 | [28](../CLAIMS.md#28-every-distinct-loewy-peak-pair-obeys-an-all-depth-relation-growth-inequality) | renumbered |
| 31 | [29](../CLAIMS.md#29-rank-three-negative-peaks-force-two-way-even-ext-surplus) | renumbered; stale in-text reference fixed |
| 32 | [30](../CLAIMS.md#30-rank-three-top-socle-repair-preserves-the-sign-and-removes-exactly-the-selected-relations) | merged with old 33; stale in-text reference fixed |
| 33 | [30](../CLAIMS.md#30-rank-three-top-socle-repair-preserves-the-sign-and-removes-exactly-the-selected-relations) | merged with old 32; stale in-text reference fixed |
| 34 | [31](../CLAIMS.md#31-yoneda-taylor-maps-reconstruct-every-ordinary-split-basic-algebra) | renumbered |
| 35 | [32](../CLAIMS.md#32-the-top-relation-filtration-is-strict-and-its-overlaps-use-full-taylor-support) | renumbered; stale in-text reference fixed |
| 36 | [33](../CLAIMS.md#33-exact-radical-layer-grading-obstruction-at-loewy-length-four) | renumbered |
| 37 | [34](../CLAIMS.md#34-genuine-rank-three-negative-peaks-have-loewy-length-at-least-five) | renumbered; stale in-text reference fixed |
| 38 | [35](../CLAIMS.md#35-higher-loewy-peak-resolutions-satisfy-a-defect-corrected-filtered-identity) | renumbered |
| 39 | [36](../CLAIMS.md#36-a-higher-loewy-two-plus-one-peak-has-a-quadratic-top-first-column) | renumbered |
| 40 | [37](../CLAIMS.md#37-singleton-top-paths-obey-penultimate-relation-capacity-alternatives) | renumbered |
| 41 | [38](../CLAIMS.md#38-minimal-relation-socle-blocks-force-simple-summands-and-detect-infinite-global-dimension) | renumbered |
| 42 | [39](../CLAIMS.md#39-rank-two-filtered-ranks-control-syzygy-transitions-and-socle-incidence) | renumbered |
| 43 | [40](../CLAIMS.md#40-rank-two-terminal-ext-has-a-socle-constrained-diamond-and-singular-top-quotients) | renumbered |
| 44 | [41](../CLAIMS.md#41-a-reachable-syzygy-summand-cycle-forces-infinite-projective-dimension) | renumbered |
| 45 | [42](../CLAIMS.md#42-zeroth-hochschild-homology-gives-quadratic-and-cyclic-trace-closures) | renumbered |
| 46 | [43](../CLAIMS.md#43-full-dimensional-overlap-bounds-every-universal-cubic-layer) | renumbered |
| 47 | removed | runner-internal flatness lemma; [`2026-07-27-202815-first-tail-degree-flatness-and-p7-cost.md`](2026-07-27-202815-first-tail-degree-flatness-and-p7-cost.md) |
| 48 | removed | elementary linear-algebra lemma for the runner; [`2026-07-27-205542-fixed-span-tail-reduction-and-p7-benchmark.md`](2026-07-27-205542-fixed-span-tail-reduction-and-p7-benchmark.md) |
| 49 | removed | elementary block-rank lemma for the runner; [`2026-07-27-212314-isolated-two-block-tail-obstruction.md`](2026-07-27-212314-isolated-two-block-tail-obstruction.md) |
| 50 | [44](../CLAIMS.md#44-single-jump-arrow-lifts-act-by-exact-tail-translations) | binary P7 closure dropped (inside Claim 18's binary box); status and dependencies simplified |
| 51 | [45](../CLAIMS.md#45-two-state-quartic-symmetry-and-tensor-ceiling-equality-force-cyclic-core-transitions) | renumbered |
| 52 | [46](../CLAIMS.md#46-cubic-boundary-contractions-control-both-universal-quartic-layers) | renumbered |
| 53 | [47](../CLAIMS.md#47-a-line-parent-and-its-cyclic-defect-control-two-consecutive-children) | supersession paragraph shortened |
| 54 | [49](../CLAIMS.md#49-p3109-escapes-the-tensor-capacities-but-has-global-dimension-greater-than-five) | merged with old 55 |
| 55 | [49](../CLAIMS.md#49-p3109-escapes-the-tensor-capacities-but-has-global-dimension-greater-than-five) | merged with old 54 |
| 56 | removed | partial census of one D36 profile, later closed exactly in production; the P9666 orbit notes listed in its evidence and [`2026-08-02-095120-flag-prune-audit-memos-and-work-cap.md`](2026-08-02-095120-flag-prune-audit-memos-and-work-cap.md) |
| 57 | [50](../CLAIMS.md#50-coordinate-arrow-modules-have-an-exact-block-rank-recurrence-detector) | renumbered |
| 58 | [52](../CLAIMS.md#52-filtered-ambient-defects-and-unit-pivot-covers-control-recurrence) | P9666 checkpoint count dropped |
| 59 | [53](../CLAIMS.md#53-a-common-liftable-terminal-core-transports-recurrence-multiplicity) | renumbered |
| 60 | [51](../CLAIMS.md#51-coordinate-modules-have-canonical-quadratic-minimal-presentations) | renumbered |
| 61 | [48](../CLAIMS.md#48-transverse-quadratic-pairs-collapse-every-line-transition) | proof sketch and supersession commentary dropped |
| 62 | [54](../CLAIMS.md#54-an-e8-trivial-extension-refutes-the-precluster-cartan-criterion) | non-claim dependency text dropped |
| 63 | [55](../CLAIMS.md#55-auslander--reiten-knitting-preserves-the-cartan-determinant) | proof detail and non-claim dependency text dropped |
| 64 | removed | closed `GF(2)` census of one host; its full-completion part is subsumed by current Claim 69; [`2026-08-10-004951-trivial-kronecker-auslander-completion.md`](2026-08-10-004951-trivial-kronecker-auslander-completion.md) and [`trivial-kronecker-auslander-completion-gf2.md`](../../../results/cartan-determinant-counterexample/trivial-kronecker-auslander-completion-gf2.md) |
| 65 | [60](../CLAIMS.md#60-quadratic-descent-splits-the-cartan-determinant-into-two-sectors) | non-claim dependency text dropped |
| 66 | [61](../CLAIMS.md#61-the-first-dimension-40-filtered-descent-family-is-universally-periodic) | route advice dropped |
| 67 | [62](../CLAIMS.md#62-rank-three-descent-isolates-an-odd-permutation-without-negative-self-euler-values) | renumbered |
| 68 | [63](../CLAIMS.md#63-the-symmetric-rank-three-target-has-a-green-dg-realization-that-naive-compilers-cannot-make-ordinary) | merged with old 70 |
| 69 | [64](../CLAIMS.md#64-free-equivariant-elementary-cells-preserve-both-descent-orientations) | renumbered |
| 70 | [63](../CLAIMS.md#63-the-symmetric-rank-three-target-has-a-green-dg-realization-that-naive-compilers-cannot-make-ordinary) | merged with old 68 |
| 71 | [59](../CLAIMS.md#59-one-periodic-han-folding-cannot-create-the-first-counterexample) | merged with old 102 |
| 72 | [68](../CLAIMS.md#68-three-kronecker-singular-host-atoms-reach-determinant-minus-one-but-stay-periodic) | merged with old 74 |
| 73 | [69](../CLAIMS.md#69-canonical-kronecker-auslander-completion-has-determinant-one-uniformly) | route commentary and non-claim dependency text dropped |
| 74 | [68](../CLAIMS.md#68-three-kronecker-singular-host-atoms-reach-determinant-minus-one-but-stay-periodic) | merged with old 72 |
| 75 | [70](../CLAIMS.md#70-cm-auslander-determinants-compare-stable-mesh-and-projective-boundary) | non-claim dependency text dropped |
| 76 | [71](../CLAIMS.md#71-monomial-gorenstein-projective-stable-categories-are-standard-type-a) | renumbered |
| 77 | [76](../CLAIMS.md#76-partial-generators-have-complementary-ar-relation-determinants) | normalization proof detail and non-claim dependency text dropped |
| 78 | [79](../CLAIMS.md#79-the-first-d4-higher-cluster-class-excludes-all-negative-mesh-minors) | census distribution dropped; boundary kept |
| 79 | [80](../CLAIMS.md#80-negative-partial-generators-in-the-first-standard-and-nonstandard-rfs-hosts-have-infinite-global-dimension) | merged with old 80, 89, 90, 91 |
| 80 | [80](../CLAIMS.md#80-negative-partial-generators-in-the-first-standard-and-nonstandard-rfs-hosts-have-infinite-global-dimension) | merged with old 79, 89, 90, 91 |
| 81 | [77](../CLAIMS.md#77-finite-relative-resolution-is-nilpotence-of-an-omitted-summand-transition-matrix) | renumbered |
| 82 | [78](../CLAIMS.md#78-the-ar-relation-sign-factors-through-the-complementary-quotient-category) | nonstandard `D6` census moved to current Claim 80 |
| 83 | [81](../CLAIMS.md#81-negative-partial-generators-of-the-cluster-tilted-d5-host-are-periodic-and-non-gorenstein) | merged with old 84 |
| 84 | [81](../CLAIMS.md#81-negative-partial-generators-of-the-cluster-tilted-d5-host-are-periodic-and-non-gorenstein) | merged with old 83 |
| 85 | [56](../CLAIMS.md#56-canonical-mixed-trivial-extensions-preserve-the-higher-auslander-determinant) | mechanism dropped |
| 86 | [72](../CLAIMS.md#72-derived-trivial-gorenstein-tails-preserve-cm-auslander-orientation) | merged with old 87 |
| 87 | [72](../CLAIMS.md#72-derived-trivial-gorenstein-tails-preserve-cm-auslander-orientation) | merged with old 86 |
| 88 | [73](../CLAIMS.md#73-the-first-infinite-global-dimension-replicated-boundary-repairs-orientation) | renumbered |
| 89 | [80](../CLAIMS.md#80-negative-partial-generators-in-the-first-standard-and-nonstandard-rfs-hosts-have-infinite-global-dimension) | merged with old 79, 80, 90, 91 |
| 90 | [80](../CLAIMS.md#80-negative-partial-generators-in-the-first-standard-and-nonstandard-rfs-hosts-have-infinite-global-dimension) | merged with old 79, 80, 89, 91 |
| 91 | [80](../CLAIMS.md#80-negative-partial-generators-in-the-first-standard-and-nonstandard-rfs-hosts-have-infinite-global-dimension) | merged with old 79, 80, 89, 90 |
| 92 | [74](../CLAIMS.md#74-precluster-cm-auslander-compilers-over-dynkin-and-folded-rfs-hosts-are-positive) | merged with old 97 |
| 93 | [65](../CLAIMS.md#65-surface-involutions-have-positive-anti-invariant-euler-sector) | proof sentence dropped |
| 94 | [75](../CLAIMS.md#75-the-smallest-tensor-higher-preprojective-precluster-compiler-is-positive-and-has-no-proper-boundary-quotient) | merged with old 95 |
| 95 | [75](../CLAIMS.md#75-the-smallest-tensor-higher-preprojective-precluster-compiler-is-positive-and-has-no-proper-boundary-quotient) | merged with old 94 |
| 96 | [57](../CLAIMS.md#57-simple-gluing-cannot-create-the-first-cm-auslander-counterexample) | renumbered |
| 97 | [74](../CLAIMS.md#74-precluster-cm-auslander-compilers-over-dynkin-and-folded-rfs-hosts-are-positive) | merged with old 92 |
| 98 | [58](../CLAIMS.md#58-radical-embedding-realization-is-a-determinant-one-compiler) | proof sentence and non-claim dependency text dropped |
| 99 | [66](../CLAIMS.md#66-the-asymmetric-dimension-30-descent-lattice-has-green-dg-realizations-without-ordinary-tilting-generators) | merged with old 100 |
| 100 | [66](../CLAIMS.md#66-the-asymmetric-dimension-30-descent-lattice-has-green-dg-realizations-without-ordinary-tilting-generators) | merged with old 99 |
| 101 | [67](../CLAIMS.md#67-a-parity-cover-compiles-a-super-cartan-defect-but-the-preferred-input-forces-loops) | renumbered |
| 102 | [59](../CLAIMS.md#59-one-periodic-han-folding-cannot-create-the-first-counterexample) | merged with old 71 |
| 103 | [82](../CLAIMS.md#82-terminating-partial-auslander-complements-of-omission-rank-at-most-four-have-positive-orientation) | merged with old 104 |
| 104 | [82](../CLAIMS.md#82-terminating-partial-auslander-complements-of-omission-rank-at-most-four-have-positive-orientation) | merged with old 103 |
| 105 | [83](../CLAIMS.md#83-sixteen-omission-rank-five-partial-auslander-patterns-are-impossible) | method sentence and cap diagnostics dropped |
| 106 | [84](../CLAIMS.md#84-closed-translation-components-have-nonnegative-orientation) | Iyama input moved into the evidence list |
| 107 | [85](../CLAIMS.md#85-terminal-chains-compress-to-a-boundary-green-matrix) | Iyama input moved into the evidence list |
| 108 | [86](../CLAIMS.md#86-full-rank-pretilting-endomorphisms-preserve-euler-orientation) | renumbered |
| 109 | [87](../CLAIMS.md#87-rickard--schofield-bounded-unrolling-is-negative-only-with-infinite-global-dimension) | renumbered |
| 110 | [88](../CLAIMS.md#88-the-natural-krah-bounded-unrolling-is-hereditarily-unitriangular) | proof paragraph dropped |

## Removed, merged, and compacted entries, verbatim

Each block below is the former entry exactly as it stood before curation.
Relative links were written for the thread root.

### Old claim 27 (now in current Claim 27)

````markdown
### 27. Top-socle repair is a Hochschild determinantal problem

Status: proved/agent

Statement: Let `0->T->A_eta->B->0` be a square-zero extension with
`J(B)T=TJ(B)=0`. Suppose the first three terms in the minimal resolution of
a simple `S` satisfy

```text
T P_0(S)=T P_2(S)=0,
Omega_B^3(S) and T P_1(S) are semisimple with equal multiplicities.
```

Then the extension class defines a linear map

```text
kappa_(eta,S):Omega_B^3(S)->T P_1(S).
```

The lifted length-two `A_eta`-projective resolution is exact exactly when
`kappa_(eta,S)` is invertible. In the Claim 27 setting, simultaneous
invertibility for all right-peak simples is sufficient for
`gldim(A_eta)<infinity`; hence the product of the corresponding determinant
polynomials is an exact sufficient repair test.

Evidence:

- [`2026-07-26-130305-socle-extension-repair-and-sign-boundary.md`](notes/2026-07-26-130305-socle-extension-repair-and-sign-boundary.md)

Dependencies: cartan-determinant-counterexample:26 for the rank-three specialization
````

### Old claim 28 (now in current Claim 27)

````markdown
### 28. Socle-repair classes are endpoint maps on minimal relations

Status: proved/agent

Statement: Let `B` be split basic, `E=B/J(B)`, and let `T` be annihilated by `J(B)` on
both sides. With
`K_B=ker[J(B) tensor_B J(B)->J(B)^2]`,

```text
K_B isomorphic to Tor_2^B(E,E),
HH^2(B,T) isomorphic to Hom_(E^e)(K_B,T).
```

For the extension defined by `phi:K_B->T`,
`T intersect rad(A_phi)^2=image(phi)`. It introduces no new arrows exactly
when every endpoint map is onto. Each terminal repair block factors through
a fixed contraction `Lambda` followed by the endpoint maps; invertibility
forces the relevant contractions injective and endpoint maps surjective.
There are no additional Hochschild cocycle equations coupling endpoints.

Evidence:

- [`2026-07-26-130305-socle-extension-repair-and-sign-boundary.md`](notes/2026-07-26-130305-socle-extension-repair-and-sign-boundary.md)

Dependencies: cartan-determinant-counterexample:26 and cartan-determinant-counterexample:27
````

### Old claim 29 (now in current Claim 27)

````markdown
### 29. Terminal repair is Grassmannian transversality governed by Yoneda products

Status: proved/agent

Statement: In the endpoint setup of Claim 29, simultaneous repair exists
exactly when there are kernels `N_alpha<=K_alpha` of codimension
`dim T_alpha` transverse to every fixed contraction image
`Lambda_s(V_s)`. Hence repair is an open condition on a product of
Grassmannians. Over an infinite field it exists exactly when every
individual determinant polynomial is nonzero, and then it also exists
over every sufficiently large finite extension. With unrepeated endpoints,
feasibility is equivalent to the Hall--Rado rank inequalities in the
evidence; repeated endpoints already realize general linear matrix-space
nonsingularity, so no Hall-type criterion is sufficient in general.

In the setting of Claims 27 and 29, each fixed contraction is the `(2,1)`
deconcatenation component

```text
Tor_3^B(E,E)->Tor_2^B(E,E) tensor_E Tor_1^B(E,E),
```

dual to chronological Yoneda multiplication
`Ext_B^1 tensor Ext_B^2 -> Ext_B^3`. A no-new-arrow repair is invertible
exactly when the selected subspaces
`L_(r,l)<=Ext_B^2(S_l,S_r)` make

```text
direct sum_l Ext_B^1(S_s,S_l) tensor L_(r,l)
 -> Ext_B^3(S_s,S_r)
```

an isomorphism for every right-peak pair `(s,r)`.

Evidence:

- [`2026-07-26-135200-terminal-repair-transversality-and-yoneda.md`](notes/2026-07-26-135200-terminal-repair-transversality-and-yoneda.md)

Dependencies: cartan-determinant-counterexample:26 and cartan-determinant-counterexample:28
````

### Old claim 32 (now in current Claim 30)

````markdown
### 32. Rank-three top-socle repair preserves the determinant sign

Status: proved/agent

Statement: In the rank-three setting of Claim 27, one peak set is a singleton. If `q`
is its third-syzygy replication factor, then

```text
det C(B)=(q+1)det C(A).
```

Thus killing or restoring the top socle preserves the Cartan determinant
sign. In the singleton-right-peak case,
`dim Ext_B^2(S_r,S_r)=dim Ext_A^2(S_r,S_r)`.

Evidence:

- [`2026-07-26-135642-euler-sign-and-rank-three-surplus.md`](notes/2026-07-26-135642-euler-sign-and-rank-three-surplus.md)

Dependencies: cartan-determinant-counterexample:26,
cartan-determinant-counterexample:29, and
cartan-determinant-counterexample:30
````

### Old claim 33 (now in current Claim 30)

````markdown
### 33. Rank-three top-socle repair removes exactly the selected relations

Status: proved/agent

Statement: In the rank-three top-socle setting of Claim 27, assume the
selected relation subspaces satisfy the terminal Yoneda isomorphisms of
Claim 30. For `B=A/T`, the relation sequence is short exact:

```text
0 -> Tor_2^A(E,E) -> Tor_2^B(E,E) -> T -> 0,
0 -> T^* -> Ext_B^2(E,E) -> Ext_A^2(E,E) -> 0.
```

Thus restoring the top socle removes exactly `T^*` and creates no minimal
arrow-times-top relation at any endpoint. Every same-side peak `Ext^2`
block and every third-vertex `Ext^2` block is unchanged from `B` to `A`.
If one peak side has two vertices `u,v`, then

```text
E_(u,v)>0, E_(v,u)>0, E_(u,v)E_(v,u)>=5,
```

and this surplus is already present in `B`.

Evidence:

- [`2026-07-26-144210-relation-overlap-separation.md`](notes/2026-07-26-144210-relation-overlap-separation.md)
- [`2026-07-26-150542-singleton-adjacent-regularity.md`](notes/2026-07-26-150542-singleton-adjacent-regularity.md)

Dependencies: cartan-determinant-counterexample:26, cartan-determinant-counterexample:29, and cartan-determinant-counterexample:31
````

### Old claim 47 (removed)

````markdown
### 47. The first filtered-tail target degree is automatically flat

Status: proved/agent

Statement: In the reduced filtered-relation parameterization by later
same-parity tails, let `t` be the least degree supporting a tail coordinate.
For every assignment of the coordinates first appearing in degree `t`, the
ideal truncated through degree `t` has the same rank as the homogeneous
ideal. Hence the first stage of the stagewise tail census retains every
branch without an assignment-wise rank calculation.

Evidence:

- [`2026-07-27-202815-first-tail-degree-flatness-and-p7-cost.md`](notes/2026-07-27-202815-first-tail-degree-flatness-and-p7-cost.md)

Dependencies: none
````

### Old claim 48 (removed)

````markdown
### 48. Fixed-span quotients exactly control filtered-tail rank and ideal equality

Status: proved/agent

Statement: Let `F` be the tail-independent span in a finite-dimensional
vector space, and let `r_j(x)=b_j+sum_i x_i e_{ji}` be affine row families.
Any row whose effects all lie in `F` may have its base promoted to `F`
without changing the generated space for any assignment; this operation may
be iterated. For the final fixed span and quotient map `pi`,

```text
rank span(F,r_1(x),...,r_m(x))
  = dim F + rank span(pi r_1(x),...,pi r_m(x)),
```

and two assignments generate the same full row space if and only if their
quotient row spaces agree.

Evidence:

- [`2026-07-27-205542-fixed-span-tail-reduction-and-p7-benchmark.md`](notes/2026-07-27-205542-fixed-span-tail-reduction-and-p7-benchmark.md)

Dependencies: none
````

### Old claim 49 (removed)

````markdown
### 49. An isolated two-block tail has an exact linear rank obstruction

Status: proved/agent

Statement: Let `B,C,T` be matrices over a field with compatible sizes, let
the rows of `L` form a basis of the left kernel of `B`, and let the columns
of `N` form a basis of the right kernel of `C`. Then

```text
rank [B T; 0 C]
  = rank B + rank C + rank(L T N).
```

Consequently, an affine tail matrix `T(x)` preserves the homogeneous rank
exactly when `L T(x) N=0`. Rank defects add across direct sums of such
isolated path-block components.

Evidence:

- [`2026-07-27-212314-isolated-two-block-tail-obstruction.md`](notes/2026-07-27-212314-isolated-two-block-tail-obstruction.md)

Dependencies: none
````

### Old claim 50 (now in current Claim 44)

````markdown
### 50. Single-jump arrow lifts act by exact tail translations and close P7

Status: proved/agent for the action theorem and transitivity criterion;
verified-computationally for the stated binary P7 rank certificates

Statement: Let `B=kQ/J^(N+1)`, let `I_0` be a homogeneous ideal minimally
generated by homogeneous spaces `R_e`, and let `d` be the least degree with
`R_e!=0`. Fix `Delta>0` with `N<d+2 Delta`, and use the complete
degree-`Delta` tail chart obtained from sections of
`B_(e+Delta)/(I_0)_(e+Delta)`. For same-endpoint arrow corrections
`u_a in B_(1+Delta)`, let `Phi_u(a)=a+u_a`, and let `D(u)` be the quotient
projection of the induced degree-`Delta` derivation on the minimal
relations. Then

```text
Phi_u(I_theta)=I_(theta+D(u)).
```

If the exact flat-tail set `F` satisfies `0 in F`, `F subset ker L` for a
linear obstruction `L`, and `rank D=dim ker L`, then

```text
F=im D=ker L,
```

so every flat quotient is isomorphic to the homogeneous one.

For each of the two terminal homogeneous orbits of the split-basic `GF(2)`
profile `D26-S004-(4,2)-P7`, the tail space has dimension 18, the exact
obstruction has rank six, and the cubic arrow-lift map has rank twelve.
Thus all 4,096 flat tails in either orbit are isomorphic to its homogeneous
tail-zero quotient. Every split-basic `GF(2)` algebra in this exact
presentation profile is therefore positively gradable up to isomorphism and
has infinite global dimension.

Evidence:

- [`2026-07-27-223141-single-jump-gauge-transitivity-and-p7-closure.md`](notes/2026-07-27-223141-single-jump-gauge-transitivity-and-p7-closure.md)

Dependencies: cartan-determinant-counterexample:5 and
cartan-determinant-counterexample:49
````

### Old claim 53 (now in current Claim 47)

````markdown
### 53. A line parent and its cyclic defect control two consecutive children

Status: proved/agent

Statement: Let `H_n^s` be the source-`s` degree-`n` quotient-dual radical
layer of a split-basic loopless rank-two algebra of finite global dimension.
For every `n>=2`, source `s`, and `r>=1`,

```text
dim H_n^s=r, dim H_n^(1-s)=1  imply
dim H_(n+1)^0<=r,
dim H_(n+1)^1<=r,
dim H_(n+1)^0+dim H_(n+1)^1<=r+1.
```

For `u=dim H_(n+1)^s` and `v=dim H_(n+1)^(1-s)`,

```text
dim H_(n+2)^s<=uv,       dim H_(n+2)^(1-s)<=1.
```

If `uv=0`, both degree-`n+2` layers vanish. At the universal-overlap level,
not necessarily for the actual radical layer, equality `u+v=r+1` forces
the exact ordered dimensions `(uv,1)`.

For the sharper cyclic forms around degree `2m`, let the arrow dimensions
be `p,q`, put `N=pq`, let `rho` be one-step rotation from the source-one
degree-`2m` space to the source-zero space, and let `theta` be two-step
rotation there. Define

```text
c_m=dim(H_(2m)^0 intersect rho(H_(2m)^1) intersect Fix(theta)),
B_(m-1)=sum_(j=1)^(m-1)
 (2N^j-h_(2j)(0)-h_(2j)(1)-nu_j(N)),
nu_j(N)=(1/j) sum_(d|j) phi(d)N^(j/d).
```

In either orientation, each of the following implications holds:

```text
h_(2m)=(r,1), h_(2m+1)=(u,v)
  implies u+v<=r+min(1,c_m)<=r+min(1,B_(m-1));

h_(2m+1)=(r,1), h_(2m+2)=(u,v)
  implies u+v<=r+min(1,c_m)<=r+min(1,B_(m-1)).
```

Both first inequalities are tensor theorems independent of global
dimension; finite global dimension and Claim 45 give
`0<=c_m<=B_(m-1)`. In particular, `B_0=0` sharpens both transitions
adjacent to the quadratic layer. All assertions are characteristic-free and
need no arrow-dimension or separate transversality hypothesis.

Under finite global dimension, Claim 61 supersedes the total bounds at
every line transition: `u+v<=r` holds for every `n>=2` without any
cyclic-defect hypothesis at the transition degree. The per-component and
two-step assertions here are unaffected.

Evidence:

- [`2026-07-28-085844-all-degree-line-child-bounds.md`](notes/2026-07-28-085844-all-degree-line-child-bounds.md), [`2026-07-28-235927-line-parent-two-step-overlap.md`](notes/2026-07-28-235927-line-parent-two-step-overlap.md)
- [`2026-07-29-203321-odd-line-cyclic-defect.md`](notes/2026-07-29-203321-odd-line-cyclic-defect.md), [`2026-07-29-230149-even-line-cyclic-defect.md`](notes/2026-07-29-230149-even-line-cyclic-defect.md)
- [`rank-two-odd-line-cyclic-defect.md`](../../results/cartan-determinant-counterexample/rank-two-odd-line-cyclic-defect.md), [`rank-two-even-line-cyclic-defect.md`](../../results/cartan-determinant-counterexample/rank-two-even-line-cyclic-defect.md)

Dependencies: cartan-determinant-counterexample:14 and cartan-determinant-counterexample:45
````

### Old claim 54 (now in current Claim 49)

````markdown
### 54. P3109 has a transverse finite homogeneous subproduct realization

Status: proved/agent

Statement: Over every field there is a finite-dimensional split-basic
two-simple homogeneous monomial algebra whose degree-two quotient-dual spaces
are transverse, whose quotient-dual radical-layer dimensions are

```text
((3,3),(4,4),(3,3),(2,2),(2,2),(0,2)),
```

and whose exact universal capacities in degrees three through seven are

```text
((5,5),(2,2),(2,2),(2,2),(0,0)).
```

Up to vertex permutation its Cartan matrix is `[[7,8],[8,9]]`, with
determinant `-1`. Its global dimension is infinite by Claim 5. Consequently
quadratic transversality, the displayed layer profile, exact one-step tensor
capacities, and the coupled product inequalities do not by themselves close
P3109.

Evidence:

- [`2026-07-29-082450-p3109-coordinate-subproduct-obstruction.md`](notes/2026-07-29-082450-p3109-coordinate-subproduct-obstruction.md)

Dependencies: cartan-determinant-counterexample:5
````

### Old claim 55 (now in current Claim 49)

````markdown
### 55. P3109 has global dimension greater than five

Status: proved/agent

Statement: Let `A` be a split-basic finite-dimensional algebra over any
field with two simples, Cartan matrix `[[7,8],[8,9]]`, and source-indexed
radical-layer dimensions

```text
((3,3),(4,4),(3,3),(2,2),(2,2),(0,2)).
```

Then `gldim(A)>5`. The same conclusion holds for the profiles obtained by
opposition or simultaneous vertex relabeling.

Evidence:

- [`2026-07-29-093043-p3109-global-dimension-five-exclusion.md`](notes/2026-07-29-093043-p3109-global-dimension-five-exclusion.md)

Dependencies: cartan-determinant-counterexample:11,
cartan-determinant-counterexample:13,
cartan-determinant-counterexample:14,
cartan-determinant-counterexample:43,
cartan-determinant-counterexample:45, and
cartan-determinant-counterexample:46
````

### Old claim 56 (removed)

````markdown
### 56. Forty-two binary P9666 homogeneous orbits are recurrence-closed

Status: verified-computationally

Statement: Work over `GF(2)` in profile
`D36-S042-(2,4)-P9666`, with Cartan matrix `((8,9),(9,10))` and radical
layers `((2,4),(3,4),(3,2),(2,2),(2,2),(2,2),(2,1),(0,1))`. Suppose the
homogeneous arrow-change signature is one of the 42 exact `FIRST`, `ORBIT2`,
`ORBIT3`, `ORBIT4`, `ORBIT5`, `ORBIT6`, `ORBIT7`, `ORBIT8`, `ORBIT9`,
`ORBIT10`, `ORBIT11`, `ORBIT12`, `ORBIT13`, `ORBIT14`, `ORBIT15`, `ORBIT16`,
`ORBIT17`, `ORBIT18`, `ORBIT19`, `ORBIT20`, `ORBIT21`, `ORBIT22`, `ORBIT23`,
`ORBIT24`, `ORBIT25`, `ORBIT26`, `ORBIT27`, `ORBIT28`, `ORBIT29`, `ORBIT30`,
`ORBIT31`, `ORBIT32`, `ORBIT33`, `ORBIT34`, `ORBIT35`, `ORBIT43`, `ORBIT44`,
`ORBIT55`, `ORBIT56`, `ORBIT69`, `ORBIT70`, or `ORBIT73` constants in
`lib/cartan_campaign/known.py`.

For every flat completion in each named family, the corresponding nonzero
right recurrence module specified in the evidence is a direct summand of one
of its first four syzygies. Hence every raw assignment in these 42 exact
orbits is outside the profile or defines an algebra of infinite global
dimension. The other 33 P9666 homogeneous orbits remain outside these
certificates.

Evidence:

- [`2026-07-30-011846-p9666-first-orbit-syzygy-recurrence.md`](notes/2026-07-30-011846-p9666-first-orbit-syzygy-recurrence.md)
- [`2026-07-30-030551-p9666-orbit56-syzygy-recurrence.md`](notes/2026-07-30-030551-p9666-orbit56-syzygy-recurrence.md); [`2026-07-30-042546-p9666-orbit70-syzygy-recurrence.md`](notes/2026-07-30-042546-p9666-orbit70-syzygy-recurrence.md)
- [`2026-07-30-044118-p9666-orbit55-mixed-recurrence.md`](notes/2026-07-30-044118-p9666-orbit55-mixed-recurrence.md); [`2026-07-30-052225-p9666-orbit69-syzygy-recurrence.md`](notes/2026-07-30-052225-p9666-orbit69-syzygy-recurrence.md)
- [`2026-07-30-062422-p9666-orbit2-symbolic-recurrence.md`](notes/2026-07-30-062422-p9666-orbit2-symbolic-recurrence.md)
- [`2026-07-30-073437-p9666-orbit55-controlled-depth.md`](notes/2026-07-30-073437-p9666-orbit55-controlled-depth.md); [`2026-07-30-082210-p9666-orbits13-14-symbolic-recurrence.md`](notes/2026-07-30-082210-p9666-orbits13-14-symbolic-recurrence.md)
- [`2026-07-30-091947-p9666-orbit73-symbolic-recurrence.md`](notes/2026-07-30-091947-p9666-orbit73-symbolic-recurrence.md)
- [`2026-07-30-100412-p9666-orbits5-6-symbolic-recurrence.md`](notes/2026-07-30-100412-p9666-orbits5-6-symbolic-recurrence.md); [`2026-07-30-104710-p9666-orbit23-symbolic-recurrence.md`](notes/2026-07-30-104710-p9666-orbit23-symbolic-recurrence.md)
- [`2026-07-30-114704-p9666-orbit3-coordinate-recurrence.md`](notes/2026-07-30-114704-p9666-orbit3-coordinate-recurrence.md); [`2026-07-30-122931-p9666-orbit24-thin-recurrence.md`](notes/2026-07-30-122931-p9666-orbit24-thin-recurrence.md)
- [`2026-07-30-160816-p9666-orbit4-coordinate-omega4-recurrence.md`](notes/2026-07-30-160816-p9666-orbit4-coordinate-omega4-recurrence.md)
- [`2026-07-30-162143-p9666-orbit7-coordinate-omega2-recurrence.md`](notes/2026-07-30-162143-p9666-orbit7-coordinate-omega2-recurrence.md)
- [`2026-07-30-163636-p9666-orbit8-coordinate-omega2-recurrence.md`](notes/2026-07-30-163636-p9666-orbit8-coordinate-omega2-recurrence.md)
- [`2026-07-30-172701-p9666-orbit9-stratified-recurrence.md`](notes/2026-07-30-172701-p9666-orbit9-stratified-recurrence.md)
- [`2026-07-30-175748-p9666-orbits10-12-coordinate-recurrence.md`](notes/2026-07-30-175748-p9666-orbits10-12-coordinate-recurrence.md)
- [`2026-07-30-182907-p9666-orbits15-16-recurrence.md`](notes/2026-07-30-182907-p9666-orbits15-16-recurrence.md)
- [`2026-07-30-185941-p9666-orbits25-26-recurrence.md`](notes/2026-07-30-185941-p9666-orbits25-26-recurrence.md)
- [`2026-07-30-192126-p9666-orbits27-28-coordinate-recurrence.md`](notes/2026-07-30-192126-p9666-orbits27-28-coordinate-recurrence.md); [`2026-07-30-194328-p9666-orbits29-30-line-recurrence.md`](notes/2026-07-30-194328-p9666-orbits29-30-line-recurrence.md); [`2026-07-30-200535-p9666-orbits31-32-line-recurrence.md`](notes/2026-07-30-200535-p9666-orbits31-32-line-recurrence.md)
- [`2026-07-30-132344-p9666-orbits43-44-recurrence.md`](notes/2026-07-30-132344-p9666-orbits43-44-recurrence.md)
- [`2026-07-30-134907-p9666-orbits17-18-recurrence.md`](notes/2026-07-30-134907-p9666-orbits17-18-recurrence.md); [`2026-07-30-143511-p9666-orbits19-21-recurrence.md`](notes/2026-07-30-143511-p9666-orbits19-21-recurrence.md)
- [`2026-07-30-153151-p9666-orbit22-brick-recurrence.md`](notes/2026-07-30-153151-p9666-orbit22-brick-recurrence.md)
- [`2026-07-30-222952-automatic-line-recurrence-and-checkpointing.md`](notes/2026-07-30-222952-automatic-line-recurrence-and-checkpointing.md)

Dependencies: cartan-determinant-counterexample:44,
cartan-determinant-counterexample:57,
cartan-determinant-counterexample:58, and
cartan-determinant-counterexample:60
````

### Old claim 58 (now in current Claim 52)

````markdown
### 58. Filtered ambient defects and unit-pivot covers control recurrence

Status: proved/agent

Statement: In Claim 57's setup, suppose a flat filtered family has a
common-form minimal presentation of `Omega^2(M_ell)` and compatible
filtrations identify the symbols of its ambient blocks with homogeneous
blocks of ranks `c0,d0,t0`. For `e0=t0-c0-d0>0` and
`delta_C=rank(C_hat)-c0`, `delta_D=rank(D_hat)-d0`,

```text
mult(M_ell,Omega^2(M_ell))>=e0-delta_C-delta_D.
```

After constant unit-pivot reductions
`C_hat~I_c direct_sum S_C`, `D_hat~I_d direct_sum S_D`, and
`T_hat~I_t direct_sum S_T`, the multiplicity is exactly

```text
(t-c-d)+rank(S_T)-rank(S_C)-rank(S_D).
```

For any filtered map `f=f0+f+` with strictly positive shifts,
`rank(f)=rank(f0)+rank(S_f)`, where
`S_f:ker(f0)->coker(f0)` is its Schur residual. Its rank is at most the
maximum matching number `nu_f` allowed by the positive degree-shift
incidence pattern, sharply among bounds using only that pattern. Hence the
coordinate multiplicity is at least `e0-nu_C-nu_D`. On the exact 43-record
positive-budget P9666 checkpoint residual over `GF(2)`, the grading and
formal raw-tail support forms both close zero records.

On an exact Boolean stratum, a complete common unit-pivot basis for
`Omega^r(M)J`, fixed complement generators, an arrow-compatible projective
cover map, and complete arrow-stable unit-pivot kernels certify the actual
minimal cover and `Omega^(r+1)(M)` fiberwise. Claim 57 may then be iterated;
any missing certificate gives no conclusion.

Evidence:

- [`2026-07-30-035446-filtered-ambient-rank-defects.md`](notes/2026-07-30-035446-filtered-ambient-rank-defects.md)
- [`2026-07-30-073437-p9666-orbit55-controlled-depth.md`](notes/2026-07-30-073437-p9666-orbit55-controlled-depth.md)
- [`2026-07-30-100412-p9666-orbits5-6-symbolic-recurrence.md`](notes/2026-07-30-100412-p9666-orbits5-6-symbolic-recurrence.md)
- [`2026-07-30-113214-p9666-support-incidence-boundary.md`](notes/2026-07-30-113214-p9666-support-incidence-boundary.md)

Dependencies: cartan-determinant-counterexample:44 and
cartan-determinant-counterexample:57
````

### Old claim 61 (now in current Claim 48)

````markdown
### 61. Transverse quadratic pairs collapse every line transition

Status: proved/agent

Statement: Let `A<=X tensor Y` and `C<=Y tensor X` be a quadratic pair
over any field with

```text
A intersect tau(C)=0,
```

where `tau` exchanges the tensor factors. Let `U_n(s)` be the universal
window chains generated by `(A,C)`. Fix `n>=3`, let `f` be a nonzero
element of `U_n(1)`, put `F=k f`, and let `E` be an arbitrary subspace of
the degree-`n` source-0 word space; `E` need not lie in `U_n(0)`. Then
the coupled one-letter children

```text
W0=(E tensor V) intersect (V' tensor F),
W1=(F tensor V'') intersect (V''' tensor E)
```

satisfy

```text
dim W0+dim W1<=dim E,
```

over every field, in every characteristic, without scalar extension. The
source-exchanged statement holds verbatim. A violating `f` would satisfy
an overlap equation `f=h tensor m0=m0 tensor g` with a common middle
line, forcing full periodicity of `f`; the adjacent two-letter slices of
a periodic window land in both `A` and `tau(C)`, contradicting
transversality. Without `A intersect tau(C)=0` the bound fails: there is
a nontransverse pair realizing `dim W0+dim W1=dim E+1`.

For a split-basic loopless rank-two algebra of finite global dimension,
the quadratic quotient-dual pair is automatically transverse: Claim 53's
`c_1` equals `dim(A intersect tau(C))` because at degree two the one-step
rotation is `tau` and the two-step rotation is the identity, and Claims
45 and 53 give `c_1<=B_0=0`. Hence, unconditionally, in either
orientation and for every `n>=2`,

```text
h_n(s)=r, h_n(1-s)=1  imply  h_(n+1)(0)+h_(n+1)(1)<=r
```

(`n>=3` by the tensor theorem above, `n=2` by Claim 53's `B_0=0` form).
This supersedes Claim 53's `r+1` total and its `min(1,c_m)` and
`min(1,B_(m-1))` sharpenings at every line transition: those needed a
cyclic-defect hypothesis at the transition degree, while the collapse
only needs degree-two transversality, which is free.

The corresponding product bound for `dim F>=2`, namely
`dim W0+dim W1<=dim E dim F` at `n>=4`, remains open: the cubic
common-middle terminal argument does not transfer, and a palindromic
five-letter window over a general-position transverse pair breaks the
`F_L intersect F_R=0` step used at `n=3`.

Evidence:

- [`2026-08-01-093450-all-degree-transverse-line-collapse.md`](notes/2026-08-01-093450-all-degree-transverse-line-collapse.md)
- [`rank-two-all-degree-transverse-line-collapse.md`](../../results/cartan-determinant-counterexample/rank-two-all-degree-transverse-line-collapse.md)

Dependencies: cartan-determinant-counterexample:45 and cartan-determinant-counterexample:53
````

### Old claim 62 (now in current Claim 54)

````markdown
### 62. An E8 trivial extension refutes the precluster Cartan criterion

Status: proved/agent

Statement: Over every field, let `H=kQ` for a bipartite orientation of the
Dynkin graph `E8`, let `A=T(H)` be its trivial extension, and let `M={}_A A`.
Then `M` is a precluster tilting module and

`det C(End_A(M))=1`,

but `M` is not cluster tilting. Therefore the Cartan-determinant criterion
asked by Marczinzik--Owens, arXiv:2505.12915v1, TeX lines 356--364, is false
in its stated generality. This does not refute the Cartan determinant
conjecture because `End_A(M)=A^op` is nonsemisimple self-injective and has
infinite global dimension.

Evidence:

- [`2026-08-06-090952-e8-trivial-extension-precluster-counterexample.md`](notes/2026-08-06-090952-e8-trivial-extension-precluster-counterexample.md)
- [`e8-trivial-extension-precluster-qpa.md`](../../results/cartan-determinant-counterexample/e8-trivial-extension-precluster-qpa.md)

Dependencies: the standard symmetry of trivial extensions and the determinant
one of the `E8` root Cartan matrix
````

### Old claim 63 (now in current Claim 55)

````markdown
### 63. Auslander--Reiten knitting preserves the Cartan determinant

Status: proved/agent

Statement: Let `Lambda` be a finite-dimensional algebra over an algebraically
closed field. If a basic module `M` is enlarged by one endpoint of an
Auslander--Reiten sequence whose other endpoint and middle term lie in
`add(M)`, then the Cartan determinant of its basic endomorphism algebra is
unchanged. Hence any finite sequence of Auslander--Reiten knitting additions
preserves the Cartan determinant.

If `Lambda` is representation-finite and a generator-cogenerator `M` can be
knitted to the full additive generator, then

```text
det C(End_Lambda(M))=1.
```

This includes every complete-slice resolution algebra in Hu--Yin's
construction. For the self-injective Nakayama algebra with `n` simples and
Loewy length `m`, a complementary-principal-minor calculation additionally
gives

```text
det C(End(S_t^delta))=det C(End(N_t^delta))=1
```

throughout Hu--Yin's stated finite-global-dimension range. Here `S_t^delta`
is obtained from a complete-slice generator by deleting `delta-1` consecutive
vertical summands; the corresponding block of the inverse Hom matrix is unit
triangular when `delta<=n`, and knitting transfers the result from `S` to
`N`.

Evidence:

- [`2026-08-09-234734-ar-knitting-preserves-cartan-determinant.md`](notes/2026-08-09-234734-ar-knitting-preserves-cartan-determinant.md)

Dependencies: cartan-determinant-counterexample:2 and Hu--Yin's
Auslander--Reiten knitting and complete-slice theorems
````

### Old claim 64 (removed)

````markdown
### 64. Canonical completion repairs a negative trivial-Kronecker host

Status: verified-computationally

Statement: Over `GF(2)`, let `H` be the two-arrow Kronecker path algebra,
`T=T(H)`, `P1` the inflated hereditary projective of dimension vector
`(1,2)`, and `X` the inflated regular brick of dimension vector `(1,1)` with
one identity arrow. Then the basic endomorphism algebra of

```text
T direct_sum P1 direct_sum X
```

has four simples and Cartan determinant `-1`, but has infinite global
dimension: one simple satisfies
`Omega^9(S) isomorphic_to (Omega^5(S))^4` with `Omega^5(S)` nonzero.

Among all 256 subsets of the fixed basic completion pool consisting of the
remaining inflated hereditary projective, both inflated hereditary
injectives, and the distinct first syzygies/cosyzygies of these modules and
`X`, exactly three endomorphism algebras have determinant `-1`; all three
have an analogous nonzero four-step fourfold syzygy recurrence and hence
infinite global dimension. The Coelho--Platzeck-shaped full completion, both
without and with `X`, has determinant `1` and global dimension `3`.

Evidence:

- [`2026-08-10-004951-trivial-kronecker-auslander-completion.md`](notes/2026-08-10-004951-trivial-kronecker-auslander-completion.md)
- [`trivial-kronecker-auslander-completion-gf2.md`](../../results/cartan-determinant-counterexample/trivial-kronecker-auslander-completion-gf2.md)

Dependencies: the standard presentation of a trivial extension and exact QPA
Hom, endomorphism-algebra, minimal-resolution, and module-isomorphism
computations
````

### Old claim 65 (now in current Claim 60)

````markdown
### 65. Quadratic descent splits the Cartan determinant into two sectors

Status: proved/agent

Statement: Let `L/k` be quadratic separable and let a semilinear involution
`tau` act freely on the primitive idempotents of a split basic
finite-dimensional `L`-algebra `A`.  In orbit-representative order write

```text
C(A)=[P Q; Q P].
```

For `B=A^tau` one has

```text
C(B)=P+Q,
det C(A)=det(P+Q) det(P-Q),
gldim(B)=gldim(A).
```

Thus sectors with `det(P+Q)=det(P-Q)=-1` would turn a determinant-one split
cover of finite global dimension into a nonsplit counterexample.  Such a
cover cannot have a `tau`-stable positive grading whose positive part is its
radical, nor a `tau`-stable monomial presentation: the fixed algebra then
falls under Saorin's positive-grading theorem or the
Burgess--Fuller--Green--Zacharia left-monomial theorem and has determinant
one whenever its global dimension is finite.

Evidence:

- [`2026-08-10-020209-quadratic-descent-and-first-filtered-obstruction.md`](notes/2026-08-10-020209-quadratic-descent-and-first-filtered-obstruction.md)
- Saorin, *Monoid gradings on algebras and the Cartan determinant
  conjecture*, Theorem 1.8 and Corollary 1.9
- Burgess--Fuller--Green--Zacharia, *Left monomial rings---a generalization
  of monomial algebras*, Corollary 2.4(iv)

Dependencies: standard quadratic Galois descent for finite-dimensional
algebras
````

### Old claim 66 (now in current Claim 61)

````markdown
### 66. The first dimension-40 filtered descent family is universally periodic

Status: proved/agent

Statement: Over every field and for every `a,b,d`, the four-vertex algebra
`A(a,b,d)` presented in the evidence note is a flat 40-dimensional,
involution-equivariant filtered algebra with

```text
C(A)=[P Q; Q P],
P=[2 3; 3 3],
Q=[2 2; 2 3],
det(P+Q)=det(P-Q)=-1.
```

Nevertheless, for right modules it has the parameter-independent
syzygy-summand cycle

```text
S_1 -> [12]A -> S_3 -> [30]A -> S_1.
```

Consequently `S_1` is a nonprojective direct summand of `Omega^4(S_1)`, so
`gldim A(a,b,d)=infinity`.  Every quadratic Galois descent of this family also
has infinite global dimension.  Hence changing coefficients only on these
higher tails cannot produce a counterexample; a successor must destroy the
principal-first-arrow decompositions, for example by coupling different
first-arrow branches while changing the higher relation flags coherently.

Evidence:

- [`2026-08-10-020209-quadratic-descent-and-first-filtered-obstruction.md`](notes/2026-08-10-020209-quadratic-descent-and-first-filtered-obstruction.md)

Dependencies: cartan-determinant-counterexample:65
````

### Old claim 68 (now in current Claim 63)

````markdown
### 68. The rank-three target has a smooth proper generalized Green dg realization

Status: proved/agent

Statement: Let `C=U Pi U^T` be the six-by-six rank-three descent target of
Claim 67, and put `T_ij(epsilon)=I+epsilon E_ij`.  It has the exact signed
elementary factorization

```text
U  =T_20 T_53 T_15 T_31 T_42 T_04,
Pi =W_05 W_23 W_02 W_02,
W_ij=T_ij(+1) T_ji(-1) T_ij(+1),
C  =U Pi U^T.
```

Taking Orlov's generalized Green dg factors `K_ij[d]`, with even `d` for
the positive elementary matrices and odd `d` for the four negative ones,
there is therefore an explicit 24-factor finite-dimensional smooth proper dg
algebra `G` whose standard-projective Euler matrix is `C`.  Its Euler lattice
has invariant and anti-invariant determinants both `-1` for the lattice
involution `q=(0 3)(1 4)(2 5)`.

This is only a dg realization, not a Cartan counterexample.  The involution
`q` has not yet been lifted to an order-two dg autoequivalence, and no
`q`-invariant ordinary tilting generator has been constructed.  Those two
conditions would turn `G` into a split finite-global-dimension cover to which
the quadratic descent of Claim 65 applies.

Evidence:

- [`2026-08-10-024602-generalized-green-dg-realization-of-the-permutation-core.md`](notes/2026-08-10-024602-generalized-green-dg-realization-of-the-permutation-core.md)
- Orlov, *Twisted tensor product, smooth DG algebras, and noncommutative
  resolutions of singular curves*, arXiv:2405.04738v1, Proposition
  `GreenDG`, source lines 1346--1358

Dependencies: cartan-determinant-counterexample:67
````

### Old claim 70 (now in current Claim 63)

````markdown
### 70. The first Green model cannot be made ordinary by its naive compilers

Status: proved/agent

Statement: Give the 24-factor generalized Green algebra `G` of Claim 68
degree zero on its positive factors and degree `-1` on its four negative
factors.  Its ordered-path basis has graded dimensions

```text
dim G^0=66,  dim G^(-1)=128,  dim G^(-2)=160,  dim G^(-3)=64,
```

so `dim G=418` and its Euler dimension is `34`.  The degree-`-1` arrow
quotient `J/J^2` is not invariant under `q`; hence no strict dg automorphism
of this presentation induces `q` on the vertices.  Every standard projective
has a nonidentity degree-`-1` self-map, so no independent shifts of the six
projectives form a tilting object.

Moreover the primitive degree-`-1` arrow `y:3->2` is closed under every
degree-one derivation fixing the vertex algebra, because there is no
degree-zero path from `3` to `2`.  It cannot be a boundary because all
degree-`-2` elements and their differentials lie in `J^2`, while `y` is
nonzero in `J/J^2`.  Thus every differential on this same graded
presentation has `H^(-1) != 0`; it cannot be quasi-isomorphic to an ordinary
algebra.

Evidence:

- [`2026-08-10-031703-the-first-green-model-needs-a-noncellular-compiler.md`](notes/2026-08-10-031703-the-first-green-model-needs-a-noncellular-compiler.md)

Dependencies: cartan-determinant-counterexample:68 and
cartan-determinant-counterexample:69
````

### Old claim 71 (now in current Claim 59)

````markdown
### 71. Equal-rank one-periodic folding preserves the orbit Cartan determinant

Status: proved/agent

Statement: Let `Gamma` be split basic with `n` simples, put
`Lambda=Gamma tensor k[epsilon]/(epsilon^2)`, and let `N_i=Fold(X_i)` for
`m` perfect complexes over `Gamma`.  If the summands are basic with residue
field `k`, then for `A=End_Lambda(Lambda direct_sum_i N_i)` and

```text
T_ji=sum_r dim Hom_D^b(Gamma)(X_j,X_i[r])
```

one has

```text
det C(A)=2^(n-m) det C(Gamma) det T.
```

Indeed, the fold exact sequences replace each fold column by twice itself
minus a projective-column combination, producing the block diagonal factors
`C(Lambda)=2C(Gamma)` and `T`.  For `m=n` and `det C(Gamma)=1`, this reduces
to `det C(A)=det T`.  Moreover `T` is the Cartan matrix of the stable orbit
endomorphism algebra `A/AeA` used in Chen's theorem.

Consequently the standard Han--Chen certification does not lower the Cartan
problem: if `det T=-1`, its finite-global-dimension hypothesis on `A/AeA`
would make that smaller algebra a counterexample already.  For
`Gamma=kA_4`, the generator
`(I_02,I_11,I_13,I_22)` has `det T=-1`, but its orbit endomorphism algebra is
radical-square-zero on quivers containing oriented cycles, hence has infinite
global dimension.

Evidence:

- [`2026-08-10-033803-one-periodic-folding-does-not-lower-the-cartan-problem.md`](notes/2026-08-10-033803-one-periodic-folding-does-not-lower-the-cartan-problem.md)
- Kong--Liu--Shen, *A counterexample to Han's conjecture*,
  arXiv:2608.00177v1, fold exact sequence and partial-resolution construction

Dependencies: the one-periodic folding equivalence and Chen's
partial-resolution theorem in the cited source
````

### Old claim 72 (now in current Claim 68)

````markdown
### 72. The three-Kronecker orientation atom hits determinant minus one but remains periodic

Status: proved/agent (uniform Hom determinant); verified-computationally
(`GF(5)` endomorphism algebra and exact syzygy recurrence)

Statement: Let `T_r` be the trivial extension of the `r`-arrow Kronecker
path algebra, let `P_2` be the inflated sink projective, and let `X` be the
inflated `(1,1)` brick supported on one arrow.  For right modules, put

```text
M_r=T_r direct_sum P_2 direct_sum X direct_sum Omega_(T_r)(X).
```

The five-by-five Hom matrix of its basic summands has determinant `2-r`.
Consequently `End_(T_3)(M_3)` has Cartan determinant `-1`.  Over `GF(5)`, it
is a 31-dimensional algebra with five simples and a complete QPA
presentation, but its first simple satisfies the exact nonzero recurrence

```text
Omega^4(S) isomorphic_to (Omega^2(S))^2,
dimvec Omega^2(S)=(6,2,2,2,4).
```

Hence this first singular-host partial resolution has infinite global
dimension.  The construction remains a distinct live compiler because its
negative orientation lies in the singular host rather than in a smaller
orbit endomorphism algebra whose finite global dimension would already solve
the conjecture.

Over `GF(2)`, independently switching the second term of each of the seven
closing binomial relations produces exactly 128 flat 31-dimensional
presentations with the same Cartan matrix and determinant.  In every cell the
same exact doubling recurrence above survives, so every algebra in this
deformation cube has infinite global dimension.

Evidence:

- [`2026-08-10-035056-three-kronecker-orientation-atom-remains-periodic.md`](notes/2026-08-10-035056-three-kronecker-orientation-atom-remains-periodic.md)
- [`three-kronecker-orientation-atom-gf5.md`](../../results/cartan-determinant-counterexample/three-kronecker-orientation-atom-gf5.md)
- [`three-kronecker-atom-relation-deformations-gf2.md`](../../results/cartan-determinant-counterexample/three-kronecker-atom-relation-deformations-gf2.md)

Dependencies: the standard trivial-extension presentation and exact QPA
Hom, endomorphism-algebra, syzygy, direct-sum, and module-isomorphism
computations
````

### Old claim 73 (now in current Claim 69)

````markdown
### 73. Canonical Kronecker Auslander completion has determinant one uniformly

Status: proved/literature (finite global dimension); proved/agent (uniform
Cartan determinant and brick Schur complement)

Statement: Let `H_r` be the `r`-arrow Kronecker path algebra, `r>=2`, and
`T_r=T(H_r)`.  Coelho--Platzeck's generator-cogenerator

```text
G_r=T_r direct_sum H_r direct_sum D(H_r) direct_sum hat(H_r)
```

has `gldim End_(T_r)(G_r)=3`.  After basicization, the eight-by-eight Hom
matrix of `G_r` has an explicit inverse over `Z[r]` and

```text
det C(End_(T_r)(G_r))=1
```

identically in `r` and over every coefficient field.  If `X` is the inflated
`(1,1)` brick supported on one Kronecker arrow, its added row `a` and column
`b` satisfy `a C(G_r)^(-1)b=0`, so adjoining `X` also leaves the Cartan
determinant equal to `1`.

Thus every canonical completion in this uniform family repairs the negative
orientation of the singular host.  Since standard Auslander-generator
mutations with derived-equivalent endomorphism rings preserve Cartan
determinant, the Claim-72 route requires a nonstandard generator-cogenerator
which absorbs the syzygy-doubling core without lying in the canonical
determinant-one mutation class.

Evidence:

- [`2026-08-10-040724-canonical-kronecker-completion-repairs-orientation-uniformly.md`](notes/2026-08-10-040724-canonical-kronecker-completion-repairs-orientation-uniformly.md)
- F. U. Coelho and M. I. Platzeck, *On the representation dimension of some
  classes of algebras*, J. Algebra 275 (2004), 615--628, Theorem 3.3 and the
  resolution criterion in Section 1

Dependencies: the Coelho--Platzeck first/second-type description of modules
over trivial extensions of hereditary algebras and direct Hom-matrix algebra
````

### Old claim 74 (now in current Claim 68)

````markdown
### 74. The first nonstandard three-Kronecker completion meets an exact orientation wall

Status: proved/agent (uniform Hom determinant); verified-computationally
(`GF(5)` relative resolutions and kernel determinant changes)

Statement: For the trivial extension `T_r` of the `r`-arrow Kronecker path
algebra, let `I_1,I_2` be the inflated hereditary injectives and `X` the
inflated `(1,1)` brick.  The six-summand basic Hom matrix of

```text
N_r=T_r direct_sum I_2 direct_sum X
    direct_sum Omega(I_1) direct_sum Omega(X)
```

has determinant `2-r`.  Over `GF(5)`, `End_(T_3)(N_3)` is 60-dimensional
with Cartan determinant `-1`.  Four of its six simples have projective
dimension `2`.  For the other two, exact QPA relative kernels alternate
between nonzero modules `U,V` as

```text
U,V^2,U^2,V^4,...       and       V,U,V^2,U^2,...,
```

so both projective dimensions are infinite.  Moreover adjoining `U`,
adjoining `V`, or adjoining both changes the endomorphism Cartan determinant
from `-1` to `+1`.  Thus direct closure under either first missing relative
kernel crosses an exact determinant-orientation wall.  The indirect
enlargement `N_3 direct_sum Omega^2(X)` has a seven-by-seven Hom determinant
`-1` and endomorphism dimension `99`, but exact QPA isomorphisms preserve

```text
Omega(U) ~= V^2,       Omega(V) ~= U.
```

Hence this first Schur-factor-`+1` enlargement also has infinite global
dimension: it preserves the sign without changing the bad quotient dynamics.

Evidence:

- [`2026-08-10-044102-the-first-nonstandard-kronecker-completion-hits-an-orientation-wall.md`](notes/2026-08-10-044102-the-first-nonstandard-kronecker-completion-hits-an-orientation-wall.md)
- [`2026-08-18-111050-partial-auslander-sign-termination-boundaries.md`](notes/2026-08-18-111050-partial-auslander-sign-termination-boundaries.md)
- [`three-kronecker-relative-completion-gf5.md`](../../results/cartan-determinant-counterexample/three-kronecker-relative-completion-gf5.md)

Dependencies: Claim 72 and exact QPA Hom, relative approximation, kernel,
direct-sum, and module-isomorphism computations
````

### Old claim 75 (now in current Claim 70)

````markdown
### 75. CM-Auslander determinants compare stable mesh and projective boundary

Status: proved/agent

Statement: Let `E` be a `k`-linear Hom-finite Krull--Schmidt exact category
of finite type with enough projectives and Auslander--Reiten conflations
ending at every indecomposable nonprojective.  Assume each indecomposable has
residue division algebra `k`.  Let `H` be the Hom-dimension matrix of an
additive generator.  Form `U` with one column

```text
[tau X]-[E_X]+[X]
```

for each Auslander--Reiten conflation `0 -> tau X -> E_X -> X -> 0`, and one
standard-basis column for each indecomposable projective.  Then

```text
det(H) det(U)=det(H_PP).
```

Let `M` be the stable mesh matrix with columns
`[tau X]-[nonprojective part of E_X]+[X]`.  Then `U` has block form
`[M,0;B,I]`, and hence `det(U)=det(M)`.

In particular, if `R` is split basic, CM-finite, and Gorenstein, and
`Gamma=End_R(G)^op` is its CM-Auslander algebra, then

```text
det C(Gamma) det(M)=det C(R),
gldim(Gamma)<infinity.
```

Thus opposite orientations of the stable mesh and `C(R)` give a Cartan
counterexample.  The stable triangulated category determines `det(M)`, while
the projective Cartan boundary of its Frobenius model determines `det C(R)`.
Projective summands of the Auslander--Reiten middle terms do not affect
`det(M)`.  If `Gproj R` contains a nonprojective and the Gorenstein
dimension of `R` is at most `2`, then `gldim(Gamma)=2` and
`det C(Gamma)=1`; hence a nontrivial successful host must have Gorenstein
dimension at least `3`.

Evidence:

- [`2026-08-10-052820-cm-auslander-determinant-is-an-exact-boundary-orientation.md`](notes/2026-08-10-052820-cm-auslander-determinant-is-an-exact-boundary-orientation.md)
- [`2026-08-10-054300-stable-mesh-not-projective-corrections-controls-the-ar-relation-sign.md`](notes/2026-08-10-054300-stable-mesh-not-projective-corrections-controls-the-ar-relation-sign.md)
- Beligiannis, *On algebras of finite Cohen--Macaulay type*,
  arXiv:1305.2311v1, source lines 3280--3313

Dependencies: the standard simple-functor resolution induced by an
Auslander--Reiten conflation and cartan-determinant-counterexample:2
````

### Old claim 77 (now in current Claim 76)

````markdown
### 77. Partial generators have complementary AR-relation determinants

Status: proved/agent

Statement: Let `A` be a split basic representation-finite algebra, let `G`
be the sum of all indecomposable `A`-modules, and let `N` be a basic generator.
If `J` is the set of indecomposable summands of `G` omitted from `N`, and
`R[J,J]` is the corresponding principal block of the Auslander--Reiten
relation matrix, then

```text
det C(End_A(N)^op) = det R[J,J].
```

This holds over an arbitrary field with Cartan entries interpreted as
composition multiplicities over the relevant simple residue division
algebras.  Explicitly, if `Delta_a=End_A(G_a)/rad` and
`W=diag(dim_k Delta_a)`, then the raw Hom matrix is `H=W C_G` and every AR
column satisfies `H r_j=W e_j`, hence `C_G r_j=e_j`.  Jacobi's identity
therefore has no residual weight factor.

All omitted modules are nonprojective because `N` contains the projectives.
If `A` is selfinjective and `N=A direct_sum T`, then `R[J,J]` is the stable
mesh block `M_st[J,J]` of the earlier RFS formulation.  Thus a determinant
`-1` principal AR-relation block together with finite `add(N)`-resolution
dimension produces a Cartan counterexample.  Selfinjectivity is required only
for the stable-triangulated interpretation, not for the determinant formula.

Evidence:

- [`2026-08-10-061306-complementary-mesh-minors-turn-pathology-into-relative-resolution.md`](notes/2026-08-10-061306-complementary-mesh-minors-turn-pathology-into-relative-resolution.md)
- [`2026-08-10-100528-partial-generator-compiler-does-not-require-selfinjectivity.md`](notes/2026-08-10-100528-partial-generator-compiler-does-not-require-selfinjectivity.md)
- [`2026-08-18-114218-arbitrary-field-normalization-and-valued-rank-three-closure.md`](notes/2026-08-18-114218-arbitrary-field-normalization-and-valued-rank-three-closure.md)

Dependencies: the global-dimension-two Cartan theorem for the classical
Auslander algebra
````

### Old claim 78 (now in current Claim 79)

````markdown
### 78. The first D4 higher-cluster class excludes all negative mesh minors

Status: proved/literature (derived-equivalence constraint);
verified-computationally (`GF(2)`, exact `D4/<tau^4>` mesh category)

Statement: In a finite Frobenius category, endomorphism algebras associated
with any two stable `d`-cluster-tilting objects are derived equivalent;
hence their Cartan determinants and the complementary mesh minors of Claim
77 are equal.  In the standard mesh category of
`Z D4/<tau^4>` over `GF(2)`, all `C(16,4)=1820` four-subsets have exact
complementary-minor distribution

```text
{-2:8, -1:258, 0:1396, 1:158}.
```

The exact Hom matrix identifies precisely the 50 type-`D4`
cluster-tilting subsets, and every one has complementary minor `+1`.
Explicit negative non-cluster-tilting subsets are `{0,1,2,9}` with minor
`-1` and `{0,2,3,5}` with minor `-2`, using vertex index `4p+i` with centre
`i=1`.  Therefore the live RFS route must give finite relative resolution
dimension to a negative non-cluster-tilting subset; higher-cluster mutation
cannot reach it.  This is a mesh-category screen, not an assertion that
`Z D4/<tau^4>` is the stable category of a standard torsion-one RFS algebra.
The first such standard `D4` host has period five and is treated in Claim 79.

Evidence:

- Bin--Han--Hu, *Higher cluster tilting objects in locally finite
  triangulated categories*, arXiv:2607.19916v1, source lines 2657--2728
- [`2026-08-10-061306-complementary-mesh-minors-turn-pathology-into-relative-resolution.md`](notes/2026-08-10-061306-complementary-mesh-minors-turn-pathology-into-relative-resolution.md)
- [`2026-08-10-065259-the-first-realizable-d4-negative-atoms-force-relative-growth.md`](notes/2026-08-10-065259-the-first-realizable-d4-negative-atoms-force-relative-growth.md)
- [`rfs-mesh-minor-d4-r4-gf2.md`](../../results/cartan-determinant-counterexample/rfs-mesh-minor-d4-r4-gf2.md)

Dependencies: cartan-determinant-counterexample:77
````

### Old claim 79 (now in current Claim 80)

````markdown
### 79. All negative selected sets through size three in the first realizable D4 host force relative growth

Status: proved/literature (standard RFS presentation);
verified-computationally (`GF(3)`, stable AR layout, exact finite orbit census,
and QPA relative recurrences); proved/agent (recurrence implies
nontermination)

Statement: Over `GF(3)`, let `A` be Asashiba's standard representation-finite
selfinjective algebra of type `(D4,1,1)`.  Its stable AR quiver is
`Z D4/<tau^5>`.  Under translation and the three-arm symmetry, its negative
selected singletons form one orbit of size five, with endomorphism Cartan
determinant `-4`.  Its negative selected pairs form exactly four orbits:

```text
two same-slice leaves:             det -1, orbit size 15,
leaf and centre two steps apart:   det -4, orbit size 15,
distinct leaves two steps apart:   det -1, orbit size 30,
two centres two steps apart:       det -4, orbit size 5.
```

For `Gamma_T=End_A(A direct_sum T)^op`, one relative simple resolution for
every orbit representative has a nonterminated kernel `K_i` as a direct
summand of a later kernel `K_j`.  Hence minimal relative syzygy additivity
forces infinite projective dimension.  Translation and arm symmetry close
all five negative singletons and all 65 negative pairs.  The 170 negative
selected triples form exactly eight symmetry orbits: seven
determinant-`-1` orbits of total size 155 and one determinant-`-3` orbit of
size 15.  Every representative again has a nonterminated `K_i` as a direct
summand of a later `K_j`.  Hence all 240 negative selected subsets of
cardinality at most three give infinite global dimension.  In particular,
the natural three-same-slice-leaf completion has determinant `-1` and `K_0`
as a direct summand of `K_2`.

Evidence:

- Asashiba, *On a Lift of an Individual Stable Equivalence to a Standard
  Derived Equivalence for Representation-Finite Self-injective Algebras*,
  Appendix 2, extracted source lines 261--401
- [`2026-08-10-065259-the-first-realizable-d4-negative-atoms-force-relative-growth.md`](notes/2026-08-10-065259-the-first-realizable-d4-negative-atoms-force-relative-growth.md)
- [`2026-08-10-071057-every-negative-d4-triple-also-forces-relative-growth.md`](notes/2026-08-10-071057-every-negative-d4-triple-also-forces-relative-growth.md)
- [`rfs-d4-s1-relative-minor-screen-gf3.md`](../../results/cartan-determinant-counterexample/rfs-d4-s1-relative-minor-screen-gf3.md)

Dependencies: cartan-determinant-counterexample:77
````

### Old claim 80 (now in current Claim 80)

````markdown
### 80. Every negative partial generator in the smallest nonstandard RFS host has infinite global dimension

Status: proved/literature (nonstandard RFS presentation);
verified-computationally (`GF(2)`, complete finite module, all-subset,
quotient-Hom, and transition computations); proved/agent (cyclic transition
implies nontermination)

Statement: Over `GF(2)`, let `A` be Asashiba's nonstandard
representation-finite selfinjective algebra of type `(D6,1/3,1)`.  It has
two simple modules, 18 stable indecomposable modules, and stable AR quiver
`Z D6/<tau^3>`.  Let `P` be the sum of its two indecomposable projectives.
For every subset `S` of the 18 nonprojective indecomposables put

```text
N_S=P direct_sum (direct_sum_(X in S) X).
```

Among all `2^18` basic partial generators, exactly `5,256` have

```text
det C(End_A(N_S)^op)=-1.
```

For every one of those labeled sets, the exact quotient-Hom transition
factorization of Claim 82 has an entrywise nonnegative `F_N` whose support
contains a directed cycle: 189 have a self-loop and 5,067 have a two-cycle.
Claim 81 therefore gives

```text
gldim End_A(N_S)^op=infinity.
```

Thus this host produces no Cartan counterexample from any basic generator;
repetitions are covered by Morita equivalence.  Modules omitting a projective
are outside the partial-generator transition theorem and are not asserted.

Evidence:

- Asashiba, *On a Lift of an Individual Stable Equivalence to a Standard
  Derived Equivalence for Representation-Finite Self-injective Algebras*,
  Appendix 2, extracted source lines 885--897
- [`2026-08-10-074350-the-smallest-nonstandard-rfs-deformation-still-obeys-sign-growth.md`](notes/2026-08-10-074350-the-smallest-nonstandard-rfs-deformation-still-obeys-sign-growth.md)
- [`2026-08-19-061601-nonstandard-d6-all-partial-generators-obey-cartan-sign.md`](notes/2026-08-19-061601-nonstandard-d6-all-partial-generators-obey-cartan-sign.md)
- [`nonstandard-rfs-d6-relative-minor-screen-gf2.md`](../../results/cartan-determinant-counterexample/nonstandard-rfs-d6-relative-minor-screen-gf2.md)

Dependencies: cartan-determinant-counterexample:77,
cartan-determinant-counterexample:81, and cartan-determinant-counterexample:82
````

### Old claim 82 (now in current Claim 78)

````markdown
### 82. The AR-relation sign factors through the complementary quotient category

Status: proved/agent (factorization); verified-computationally (`GF(2)`, all
`5,256` determinant-`-1` partial generators in nonstandard RFS type
`(D6,1/3,1)`)

Statement: In the setting of Claims 77 and 81, let
`X=direct_sum_(j in J) X_j` be the sum of the omitted indecomposables and
define

```text
E=End_(mod A/[add N])(X)^op,
Delta_i=End_A(X_i)/rad End_A(X_i),
L_ij=dim_k Hom_(mod A/[add N])(X_i,X_j),
D_ij=L_ij/dim_k(Delta_i).
```

The factor-through ideal is radical, so the quotient retains residue
division algebra `Delta_i`; hence `D_ij` is its Cartan composition
multiplicity.  Equivalently, if `W_J=diag(dim_k Delta_i)`, then
`D=W_J^(-1)L`.  Thus `D` is the integral Cartan matrix of `E` up to transpose,
and the relative
transition matrix satisfies the exact integral factorization

```text
I+F_N=R[J,J] D.
```

Consequently

```text
det(I+F_N)
 =det C(End_A(N)^op) det C(E).
```

If `End_A(N)^op` has finite global dimension, then `F_N` is nilpotent and
the product on the right is one.  Hence this compiler gives a Cartan
counterexample exactly when the relative support is acyclic and the
complementary ideal quotient has Cartan determinant `-1`.  If a Han--Chen
style certification also assumes `E` has finite global dimension, it merely
transports an already smaller counterexample.

If a column of `R[J,J]` is `e_j+e_i` with `i!=j` and no negative omitted
coefficient, then necessarily `F_N e_j=e_i`; a column `2e_j` forces
`F_N e_j=e_j`.  These are exact realizability conditions beyond the numerical
factorization.

For Asashiba's nonstandard `GF(2)` algebra of type `(D6,1/3,1)`, a complete
all-subset census finds `5,256` determinant-`-1` partial generators in
`1,048` `C3 x C2` orbits.  Exact quotient-Hom computations give `det D=1`
for 5,253 labeled cases and `det D=2` for three, and every transition
support contains a self-loop or two-cycle.  Hence every one of these
endomorphism algebras has infinite global dimension.

Evidence:

- [`2026-08-10-082452-mesh-sign-factors-through-the-quotient-category.md`](notes/2026-08-10-082452-mesh-sign-factors-through-the-quotient-category.md)
- [`2026-08-10-100528-partial-generator-compiler-does-not-require-selfinjectivity.md`](notes/2026-08-10-100528-partial-generator-compiler-does-not-require-selfinjectivity.md)
- [`2026-08-18-114218-arbitrary-field-normalization-and-valued-rank-three-closure.md`](notes/2026-08-18-114218-arbitrary-field-normalization-and-valued-rank-three-closure.md)
- [`2026-08-19-061601-nonstandard-d6-all-partial-generators-obey-cartan-sign.md`](notes/2026-08-19-061601-nonstandard-d6-all-partial-generators-obey-cartan-sign.md)
- [`nonstandard-rfs-d6-relative-minor-screen-gf2.md`](../../results/cartan-determinant-counterexample/nonstandard-rfs-d6-relative-minor-screen-gf2.md)

Dependencies: cartan-determinant-counterexample:77 and
cartan-determinant-counterexample:81
````

### Old claim 83 (now in current Claim 81)

````markdown
### 83. The first nonselfinjective negative host has positive quotient orientation

Status: proved/agent (cluster-tilted `D5` realization from QP mutation);
verified-computationally (`GF(3)`, complete module and partial-generator census)

Statement: Over `GF(3)`, let

```text
A=kQ/(bf,fa,ef,fd,ab+de),
Q=(a:c->x, b:x->z, d:c->y, e:y->z, f:z->c, g:z->t).
```

This is the 15-dimensional Jacobian algebra of the one-step mutation at the
trivalent vertex of an acyclic `D5` quiver, hence a representation-finite
cluster-tilted algebra of type `D5`.  Its 20 indecomposable right modules
consist of five projectives and 15 nonprojectives.  Across all `2^15-1`
nonempty omitted subsets, the complementary principal AR-relation determinant
distribution is

```text
{-2:2, -1:34, 0:482, 1:31481, 2:724, 3:44}.
```

For each of the 34 determinant-`-1` subsets, the exact relative transition
matrix has a directed support cycle and the complementary quotient Hom matrix
has determinant `+1`.  Thus every determinant-`-1` partial-generator
endomorphism algebra has infinite global dimension, and no basic generator of
this host produces a Cartan counterexample.

Evidence:

- Amiot--Oppermann, *Cluster equivalence and graded derived equivalence*,
  arXiv:1003.4916v2, source lines 979--1005 and 1114--1123
- Buan--Marsh--Reiten, *Cluster-tilted algebras*,
  arXiv:math/0402075v2, source lines 425--439 and 658--674
- [`2026-08-10-105602-the-first-nonselfinjective-negative-host-still-has-positive-quotient-orientation.md`](notes/2026-08-10-105602-the-first-nonselfinjective-negative-host-still-has-positive-quotient-orientation.md)
- [`cluster-tilted-d5-relative-minor-screen-gf3.md`](../../results/cartan-determinant-counterexample/cluster-tilted-d5-relative-minor-screen-gf3.md)

Dependencies: cartan-determinant-counterexample:77,
cartan-determinant-counterexample:81, and cartan-determinant-counterexample:82
````

### Old claim 84 (now in current Claim 81)

````markdown
### 84. Every negative D5 near-miss has an injective doubling recurrence

Status: verified-computationally (`GF(3)`, all 34 determinant-`-1`
partial-generator endomorphism algebras); proved/agent (recurrence implies
failure of Iwanaga--Gorensteinness)

Statement: For each of the 34 basic generators `N` in Claim 83 for which

```text
B_N=End_A(N)^op,  det C(B_N)=-1,
```

in one of the two opposite endomorphism-presentation orientations there is
an indecomposable injective module `I` and an `r in {2,3,4}` such that

```text
Omega^(r+4)(I) isomorphic_to Omega^r(I)^2 != 0.
```

The cases `r=2,3,4` occur respectively `2,16,16` times.  Consequently
`pdim(I)=infinity` and none of the 34 algebras is Iwanaga--Gorenstein.  Thus
the negative D5 rings cannot be used directly as inputs to the CM-Auslander
compiler of Claim 75.

Evidence:

- [`2026-08-10-113019-the-negative-d5-rings-are-not-higher-gorenstein-inputs.md`](notes/2026-08-10-113019-the-negative-d5-rings-are-not-higher-gorenstein-inputs.md)
- [`cluster-tilted-d5-negative-gorenstein-screen-gf3.md`](../../results/cartan-determinant-counterexample/cluster-tilted-d5-negative-gorenstein-screen-gf3.md)

Dependencies: cartan-determinant-counterexample:75 and
cartan-determinant-counterexample:83
````

### Old claim 85 (now in current Claim 56)

````markdown
### 85. Canonical mixed trivial extensions preserve the higher Auslander determinant

Status: proved/agent (determinant identity); proved/literature (both finite
global dimensions)

Statement: Let `A` be split basic and `d`-representation-finite, let
`M=A direct_sum N` be its basic `d`-cluster tilting module, and inflate `N` to
the trivial extension `T(A)`.  Then

```text
det C(End_(T(A))(T(A) direct_sum N))
  = det C(End_A(M)).
```

Up to transpose, if `G` is the Hom matrix of `M` and `D` selects its
projective `A`-summands, the first Cartan matrix is `G+G^T D`.  Moreover
`G^(-1)G^T` restricts on those summands to the partial Nakayama permutation
`P -> nu_A(P)`.  Finite global dimension on both sides forces this partial
permutation to be acyclic and its determinant factor to be `1`.  Hence the
canonical mixed-cluster trivial-extension construction gives a counterexample
only if the higher Auslander algebra `End_A(M)` was already one.

Evidence:

- [`2026-08-10-122259-canonical-mixed-trivial-extension-preserves-higher-auslander-determinant.md`](notes/2026-08-10-122259-canonical-mixed-trivial-extension-preserves-higher-auslander-determinant.md)
- Chan--Iyama--Marczinzik, *Dominant Auslander-Gorenstein algebras and mixed
  cluster tilting*, arXiv:2210.06180v3, lines 207--213, 1010--1024, and
  1181--1248

Dependencies: none
````

### Old claim 86 (now in current Claim 72)

````markdown
### 86. Radical-square-zero Nakayama tensor tails have positive CM-Auslander orientation

Status: proved/agent (indecomposable classification and determinant);
proved/literature (Gorenstein-projectives are monic and the CM-Auslander
algebra has finite global dimension)

Statement: Let `A_t` be the split selfinjective radical-square-zero Nakayama
algebra on an oriented `t`-cycle, let `B_L` be the radical-square-zero line
algebra on `L` vertices, and put

```text
R_(t,L)=A_t tensor_k B_L.
```

Then `R_(t,L)` is CM-finite and Iwanaga--Gorenstein of dimension `L-1`.
Its Gorenstein-projective category has `tL(L+3)/2` indecomposables.  If
`G_(t,L)` is their basic additive generator, then

```text
gldim End_(R_(t,L))(G_(t,L))^op < infinity,
det C(End_(R_(t,L))(G_(t,L))^op)=1.
```

The determinant is uniform in `t`, `L`, the field, and the parity of the
host Cartan determinant.  After adjoining a new line layer, the Hom-matrix
Schur complement is `I_t tensor A + P_t tensor E`, where `P_t` is cyclic,
`det A=1`, and `(A^(-1)E)^2=0`; hence every layer contributes determinant
one.  Thus arbitrarily long higher-Gorenstein tails over an additively
semisimple radical-square-zero stable core cannot reverse Cartan orientation.

Evidence:

- [`2026-08-10-130153-radical-square-zero-nakayama-tensor-tails-have-positive-cm-auslander-orientation.md`](notes/2026-08-10-130153-radical-square-zero-nakayama-tensor-tails-have-positive-cm-auslander-orientation.md)
- Luo--Zhang, *Monic monomial representations I: Gorenstein-projective
  modules*, arXiv:1510.05124v3, source lines 284--314, 1056--1066, and
  1128--1155

Dependencies: cartan-determinant-counterexample:75
````

### Old claim 87 (now in current Claim 72)

````markdown
### 87. Derived-trivial Gorenstein tails preserve CM-Auslander orientation

Status: proved/agent (derived invariance and explicit tilting complex);
proved/literature (hereditary-tensor Gorenstein dimension and the finite-type
`k[x]/(x^3)`, four-layer specialization)

Statement: Let `R` and `R'` be split basic, CM-finite,
Iwanaga--Gorenstein algebras which are derived equivalent.  If `G_R` and
`G_R'` are their basic Gorenstein-projective generators, then

```text
det C(End_R(G_R)^op)=det C(End_(R')(G_R')^op).
```

Indeed, derived equivalence preserves the host Cartan determinant and
induces a triangle equivalence of stable Gorenstein-projective categories,
which preserves the stable mesh determinant; Claim 75 then gives the
identity.

Let `B_L` be the radical-square-zero line algebra on `L` vertices and let
`H_L` be the hereditary path algebra of the same line.  If `S_i` are the
simple right `B_L`-modules, then

```text
T_L=direct_sum_(i=0)^(L-1) S_i[-i]
```

is a tilting complex with endomorphism algebra `H_L`, up to reversing the
line.  Hence `A tensor B_L` is derived equivalent to `A tensor H_L` for
every finite-dimensional `A`.  If `A` is split selfinjective and
`A tensor B_L` is CM-finite, its CM-Auslander algebra therefore has Cartan
determinant one, because the hereditary tensor model is at most
1-Iwanaga--Gorenstein.  In particular,
`k[x]/(x^3) tensor B_4` is CM-finite by the uniserial monomorphism-category
classification, but its CM-Auslander determinant is one.

Evidence:

- [`2026-08-10-133040-derived-trivial-gorenstein-tails-preserve-cm-auslander-orientation.md`](notes/2026-08-10-133040-derived-trivial-gorenstein-tails-preserve-cm-auslander-orientation.md)
- Kvamme, *An introduction to monomorphism categories*,
  arXiv:2407.17147v1, source lines 259--272 and 416--435

Dependencies: cartan-determinant-counterexample:75
````

### Old claim 89 (now in current Claim 80)

````markdown
### 89. Every minimal unit atom in nonstandard RFS type `D9` forces relative growth

Status: proved/literature (nonstandard RFS presentation and stable-quiver
type); verified-computationally over `GF(2)` (complete stable AR traversal,
pair-minor census, Hom determinants, and eighty recurrence certificates);
proved/agent (recurrence implies nontermination)

Statement: Over `GF(2)`, let `A` be Asashiba's nonstandard
representation-finite selfinjective algebra of type `(D9,1/3,1)`.  It has
dimension `18`, three projective-injectives, 45 stable indecomposable modules,
and stable AR quiver `Z D9/<tau^5>`.  The complementary stable-mesh minors
selected by pairs have exactly eighty occurrences of determinant `-1`, in
eight `C5 x C2` mesh-symmetry orbits.

For every such pair `{X,Y}`, put

```text
Gamma_(X,Y)=End_A(A direct_sum X direct_sum Y)^op.
```

Then `det C(Gamma_(X,Y))=-1`, but a simple `Gamma_(X,Y)`-module has a
relative kernel `K_e` which is a direct summand of a later kernel `K_l`, with
`l<=5`.  Hence all eighty algebras have infinite global dimension.  The
nonstandard `D9` family member therefore does not decouple negative Cartan
orientation from relative growth at its complete minimal determinant-
compatible level.  Larger selected sets are not covered.

Evidence:

- Asashiba, *On a Lift of an Individual Stable Equivalence to a Standard
  Derived Equivalence for Representation-Finite Self-injective Algebras*,
  Appendix 2, extracted lines 885--897
- [`2026-08-10-145834-nonstandard-d9-minimal-unit-atoms-force-relative-growth.md`](notes/2026-08-10-145834-nonstandard-d9-minimal-unit-atoms-force-relative-growth.md)
- [`nonstandard-rfs-d9-negative-pair-screen-gf2.md`](../../results/cartan-determinant-counterexample/nonstandard-rfs-d9-negative-pair-screen-gf2.md)

Dependencies: cartan-determinant-counterexample:81
````

### Old claim 90 (now in current Claim 80)

````markdown
### 90. Minimal negative quotients in nonstandard RFS type `D9` repair orientation

Status: verified-computationally over `GF(2)` (connected principal-minor
census and exact ideal-quotient Hom matrices); proved/agent (connected
reduction and transition-factor inference)

Statement: In the nonstandard type `(D9,1/3,1)` host of Claim 89, no
principal stable-mesh minor of size at most seven is negative.  At size eight
there are exactly 45 negative principal blocks, all connected and all of
determinant `-1`, in eight `C5 x C2` symmetry orbits.

For every such omitted set `J`, let

```text
N_J=A direct_sum direct_sum_(i notin J) X_i,
Gamma_J=End_A(N_J)^op,
D_J=C(End_(mod A/[add N_J])(direct_sum_(j in J)X_j)^op).
```

Then exact quotient-Hom computation and Claim 82 give

```text
det M[J,J] = -1,
det D_J = 1,
det(I+F_J) = -1,
F_J nonnilpotent.
```

Consequently every one of the 45 rank-40 algebras `Gamma_J` has infinite
global dimension.  Thus the first near-complete-generator regime in this
nonstandard host still pairs negative mesh orientation with positive quotient
orientation.  Omitted sets larger than eight are not covered.

Evidence:

- [`2026-08-10-153131-nonstandard-d9-minimal-negative-quotients-still-repair-orientation.md`](notes/2026-08-10-153131-nonstandard-d9-minimal-negative-quotients-still-repair-orientation.md)
- [`nonstandard-rfs-d9-negative-pair-screen-gf2.md`](../../results/cartan-determinant-counterexample/nonstandard-rfs-d9-negative-pair-screen-gf2.md)

Dependencies: cartan-determinant-counterexample:82 and
cartan-determinant-counterexample:89
````

### Old claim 91 (now in current Claim 80)

````markdown
### 91. Negative nonstandard `D9` unit atoms are not Gorenstein hosts

Status: verified-computationally over `GF(2)` (complete endomorphism
presentations and injective syzygy recurrences); proved/agent (recurrence and
self-injective-dimension implications)

Statement: For every one of the eighty determinant-`-1` pairs `{X,Y}` in
Claim 89, put

```text
Gamma_(X,Y)=End_A(A direct_sum X direct_sum Y)^op.
```

An indecomposable injective over the explicitly constructed endomorphism
algebra has a nonzero syzygy `Omega^e(I)` which is a direct summand of
`Omega^l(I)` for one of

```text
(e,l)=(3,6), (4,6), (4,7), (6,8).
```

The four cases occur respectively `12,32,14,22` times.  Additivity of minimal
syzygy makes the recurrence iterate indefinitely, so that injective has
infinite projective dimension.  Hence every `Gamma_(X,Y)` has infinite
one-sided self-injective dimension and is not Iwanaga--Gorenstein.  None of
the complete minimal negative selected-pair regime can therefore be recycled
as a first-stage host for the CM-Auslander compiler.

Evidence:

- [`2026-08-10-160719-negative-d9-unit-atoms-are-not-gorenstein-hosts.md`](notes/2026-08-10-160719-negative-d9-unit-atoms-are-not-gorenstein-hosts.md)
- [`nonstandard-rfs-d9-negative-pair-screen-gf2.md`](../../results/cartan-determinant-counterexample/nonstandard-rfs-d9-negative-pair-screen-gf2.md)

Dependencies: cartan-determinant-counterexample:75 and
cartan-determinant-counterexample:89
````

### Old claim 92 (now in current Claim 74)

````markdown
### 92. The complete nonstandard `D9` precluster compiler has positive output

Status: proved/literature (precluster correspondence and Cohen--Macaulay
duality); verified-computationally over `GF(2)` (complete precluster
classification and Hom determinants); proved/agent (periodic exhaustion)

Statement: In Asashiba's nonstandard RFS algebra `A` of type `(D9,1/3,1)`,
the stable syzygy permutation has order ten.  Among all `n>=2`, the only
nontrivial `n`-precluster tilting generators are the five `4`-precluster
modules

```text
A direct_sum X_p,  p in Z/5Z,
```

where the `X_p` occupy mesh vertices `0,9,18,27,36`.  They form one
translation orbit and no two can occur together.  There are no nonprojective
precluster summands for `n=2,3,5,...,10`; for `n>=11`, the identity in
`Ext^10(X,X)` forced by `Omega^10 X isomorphic_to X` makes the required
vanishing impossible.

For each of the five generators `M`, Iyama--Solberg's correspondence makes
`Gamma=End_A(M)` minimal Auslander--Gorenstein, and exact computation gives

```text
det C(Gamma)=0.
```

Their category `Z(add M)`, which is contravariantly dual to `CM Gamma`, has
exactly twelve indecomposables and Hom determinant one.  Hence the
CM-Auslander algebra of every `Gamma` has finite global dimension and Cartan
determinant one.  Thus the complete structurally Gorenstein precluster route
inside this nonstandard host repairs Cartan orientation.

Evidence:

- Iyama--Solberg, *Auslander--Gorenstein algebras and precluster tilting*,
  arXiv:1608.04179v2, source lines 911--924, 1430--1475, and 1557--1584
- [`2026-08-10-162221-nonstandard-d9-precluster-compiler-repairs-orientation.md`](notes/2026-08-10-162221-nonstandard-d9-precluster-compiler-repairs-orientation.md)
- [`nonstandard-rfs-d9-negative-pair-screen-gf2.md`](../../results/cartan-determinant-counterexample/nonstandard-rfs-d9-negative-pair-screen-gf2.md)

Dependencies: cartan-determinant-counterexample:75 and
cartan-determinant-counterexample:89
````

### Old claim 93 (now in current Claim 65)

````markdown
### 93. Surface involutions have positive anti-invariant Euler sector

Status: proved/agent

Statement: Let `X` be a smooth projective connected surface and let `sigma`
be an involution.  On the real numerical Grothendieck group, the
anti-invariant subspace lies entirely in `NS(X)_R` and its Euler form is

```text
chi(D,E)=-D.E.
```

An invariant ample class is orthogonal to every anti-invariant divisor, so
the Hodge index theorem makes this Euler form positive definite.  In
particular its determinant is positive in every anti-invariant basis.

Consequently, if a `sigma`-linearized tilting generator has summands in free
pairs and paired Cartan matrix `[P Q;Q P]`, then `det(P-Q)>0`.  It cannot
realize the quadratic-descent target `det(P+Q)=det(P-Q)=-1` of Claim 65.
Thus an honest automorphism of a projective surface cannot supply the
equivariant orientation atom missing in Claims 68--69; a surface-based
successor would have to use a genuinely non-geometric derived
autoequivalence.

Evidence:

- [`2026-08-10-163800-surface-involutions-have-positive-anti-euler-sector.md`](notes/2026-08-10-163800-surface-involutions-have-positive-anti-euler-sector.md)

Dependencies: cartan-determinant-counterexample:65 and
cartan-determinant-counterexample:69
````

### Old claim 94 (now in current Claim 75)

````markdown
### 94. The smallest tensor higher-preprojective precluster compiler is positive

Status: proved/literature (precluster-to-minimal-Auslander--Gorenstein
correspondence and CM duality); verified-computationally over `GF(2)` (exact
algebras, modules, Hom quotients, Cartan determinant, and global dimension);
proved/agent (CM exhaustion from singular generators)

Statement: Let `A=A_2^2=k(0->1->2)/(a_0a_1)` over `GF(2)` and

```text
Gamma=Pi_5(A^op tensor A)
     = direct_sum_(i>=0) Pi_3(A)_i^op tensor Pi_3(A)_i.
```

Then `Gamma` has dimension 26.  Its minimal `2`-precluster closure
`C=P_2 join I_2` has fifteen indecomposables and Hom determinant zero.  For
the corresponding `2`-minimal Auslander--Gorenstein algebra
`B=End_Gamma(C)`, the category `CM B` has exactly 21 indecomposables: fifteen
projectives and six nonprojectives.  The stable Hom matrix of the six is
`I_6`, and syzygy is one 6-cycle.

The CM-Auslander algebra of `B` has dimension 111, 21 vertices, global
dimension 3, and Cartan determinant 1.  Hence the smallest canonical tensor
higher-preprojective/precluster compiler is a positive Cartan instance, not a
counterexample.  Its full CM category is exhausted without relying on a
bounded module census.

Evidence:

- McMahon--Williams, *The combinatorics of tensor products of higher
  Auslander algebras of type A*, arXiv:2001.06662v1, source lines 522--570
  and 572--674
- Iyama--Solberg, *Auslander--Gorenstein algebras and precluster tilting*,
  arXiv:1608.04179v2, source lines 1430--1475 and 1557--1583
- [`2026-08-10-182310-smallest-tensor-precluster-compiler-is-positive.md`](notes/2026-08-10-182310-smallest-tensor-precluster-compiler-is-positive.md)
- [`higher-preprojective-precluster-boundary-gf2.md`](../../results/cartan-determinant-counterexample/higher-preprojective-precluster-boundary-gf2.md)

Dependencies: cartan-determinant-counterexample:75
````

### Old claim 95 (now in current Claim 75)

````markdown
### 95. Downward boundary idempotents of the smallest tensor precluster are trivial

Status: proved/literature (boundary-idempotent preservation criterion);
verified-computationally over `GF(2)` (all 511 vertex quotients and the three
precluster axioms); proved/agent (finite exhaustive reduction)

Statement: Let `Gamma` and its fifteen-object `2`-precluster category `C` be
as in Claim 94.  For every nonempty subset `V` of the nine vertices, set

```text
Gamma_V=Gamma/Gamma(1-e_V)Gamma,
C_V=C intersect mod(Gamma_V).
```

Among all 511 choices, `C_V` is `2`-precluster only for

```text
V={1}, {9}, {1,9}, and {1,2,3,4,5,6,7,8,9}.
```

The first three quotients are semisimple and their Hom determinants are one;
the last is the unchanged algebra and has Hom determinant zero.  Hence no
proper nonsemisimple vertex-idempotent quotient inherits the Claim-94
precluster category, and the downward boundary-idempotent operation produces
no negative CM-Auslander input in this exact scope.  Upward boundary
extensions and non-inherited precluster categories are not covered.

Evidence:

- McMahon, *Boundary Idempotents and 2-precluster-tilting categories*,
  arXiv:2102.01584v2, source lines 108--128 and 225--276
- [`2026-08-10-184128-downward-boundary-idempotents-collapse-to-semisimple.md`](notes/2026-08-10-184128-downward-boundary-idempotents-collapse-to-semisimple.md)
- [`higher-preprojective-boundary-quotients-gf2.md`](../../results/cartan-determinant-counterexample/higher-preprojective-boundary-quotients-gf2.md)

Dependencies: cartan-determinant-counterexample:94
````

### Old claim 97 (now in current Claim 74)

````markdown
### 97. The finite Dynkin and folded RFS precluster census is uniformly positive

Status: proved/literature (RFS stable-quiver types and precluster/CM
duality); verified-computationally over `GF(2)` (complete stable categories,
precluster classifications, Hom matrices, and determinants); proved/agent
(periodic exhaustion)

Statement: In the 27 selfinjective hosts

```text
Pi(A3), Pi(A4),
T(kA_n) for 2<=n<=6,
T(kD_n) for 4<=n<=8,
T(kE6), T(kE7),
and nonstandard RFS type (D6,1/3,1),
M_(p,1) of type (A_(2p+1),1,2) for 1<=p<=5,
type (D_n,1,2) for 4<=n<=8,
type (D4,1,3), and type (E6,1,2),
```

there are exactly 7,501 nontrivial higher-precluster generators over
`GF(2)`.  For every one, if `Gamma` is its minimal
Auslander--Gorenstein endomorphism algebra, then the CM-Auslander algebra of
`Gamma` has finite global dimension and Cartan determinant one.  The
first-stage determinants include `0`, `1`, `2`, and `4`, so positivity appears
only after the complete two-sided orthogonal category `Z(C)` is formed.

The classification is not module-length bounded: each connected stable AR
quiver is traversed completely, every `tau_n`-orbit union satisfying the Ext
vanishing is enumerated, and the stable syzygy period excludes every larger
`n`.  In particular, neither these finite Dynkin singular cores nor the
smallest standard torsion-two and torsion-three foldings provide the required
orientation reversal.  Non-Dynkin finite exact categories and mixed boundary
cells with a negative Schur complement remain outside the scope.

Evidence:

- Asashiba, *The Derived Equivalence Classification of
  Representation-Finite Selfinjective Algebras*, extracted source lines
  873--945, 1072--1137, and 1626--1788
- Asashiba, *On a Lift of an Individual Stable Equivalence to a Standard
  Derived Equivalence for Representation-Finite Self-injective Algebras*,
  Appendix 2, extracted source lines 138--884
- Iyama--Solberg, *Auslander--Gorenstein algebras and precluster tilting*,
  arXiv:1608.04179v2, source lines 911--924, 1430--1475, and 1557--1584
- [`2026-08-10-191702-dynkin-precluster-compilers-repair-orientation.md`](notes/2026-08-10-191702-dynkin-precluster-compilers-repair-orientation.md)
- [`2026-08-10-193014-folded-rfs-precluster-compilers-also-repair-orientation.md`](notes/2026-08-10-193014-folded-rfs-precluster-compilers-also-repair-orientation.md)
- [`dynkin-precluster-compiler-gf2.md`](../../results/cartan-determinant-counterexample/dynkin-precluster-compiler-gf2.md)

Dependencies: cartan-determinant-counterexample:75
````

### Old claim 98 (now in current Claim 58)

````markdown
### 98. Radical-embedding realization is a determinant-one compiler

Status: proved/literature (quasi-heredity and global dimension); proved/agent
(Cartan determinant consequence)

Statement: Let `f:A->B` be a radical embedding of finite-dimensional
algebras with `B` representation-finite.  Let `N` be the direct sum of all
indecomposable `B`-modules, restricted to `A`, and put

```text
C_f=A direct_sum D(A) direct_sum N.
```

Erdmann--Holm--Iyama--Schroer prove that `End_A(C_f)` is
quasi-hereditary and has global dimension at most three.  Its Cartan matrix
therefore has determinant one: the standard-composition and
projective-standard filtration matrices are unitriangular and their product
is the Cartan matrix.  Hence the radical-embedding construction cannot turn
a negative singular host into the first Cartan counterexample; its ordinary
realization step repairs orientation by a highest-weight filtration.

Evidence:

- Erdmann--Holm--Iyama--Schroer, *Radical embeddings and representation
  dimension*, Adv. Math. 185 (2004), 159--177, extracted lines 45--60,
  126--136, 238--318, and 356--451
- [`2026-08-10-201821-theory-compilers-and-asymmetric-descent-target.md`](notes/2026-08-10-201821-theory-compilers-and-asymmetric-descent-target.md)

Dependencies: standard unitriangular filtration matrices for a
quasi-hereditary algebra
````

### Old claim 99 (now in current Claim 66)

````markdown
### 99. An asymmetric dimension-30 descent lattice has a 22-factor smooth dg realization

Status: proved/agent (matrix and signed factorization); proved/literature
(smoothness of generalized Green dg algebras)

Statement: There are explicit `q`-equivariant positive unimodular matrices
`U,V` and a duplicated odd permutation `Pi`, for
`q=(0 3)(1 4)(2 5)`, such that

```text
C=U Pi V^T
 =[1 0 1 2 1 1]
  [0 1 2 2 0 0]
  [1 1 1 1 0 0]
  [2 1 1 1 0 1]
  [2 0 0 0 1 2]
  [1 0 0 1 1 1].
```

The matrix is nonnegative, nonsymmetric, has total dimension `30`, and in
paired form `[P Q;Q P]` satisfies

```text
det(P+Q)=det(P-Q)=-1,
det C=1,
diag(C^(-T))=(1,1,1,1,1,1).
```

Its Coxeter polynomial is `(lambda+1)^6`, but its Coxeter matrix is not
`-I`.  The exact elementary word has 22 factors and four negative factors:
the permutation core is
`Pi=W_02 W_35 W_03 W_03`, where
`W_ij=T_ij(+1)T_ji(-1)T_ij(+1)`.  Hence Orlov's generalized Green
construction gives a finite-dimensional smooth proper dg algebra with Euler
matrix `C`.

This is not an ordinary algebra or a counterexample.  It replaces the
symmetric dimension-34 target of Claim 68 as the preferred descent lattice.
Claim 100 shows that this exact ordered-path dg realization has no ordinary
tilting generator, so the lattice now requires a different dg realization or
a larger differential compiler.

Evidence:

- [`2026-08-10-201821-theory-compilers-and-asymmetric-descent-target.md`](notes/2026-08-10-201821-theory-compilers-and-asymmetric-descent-target.md)
- [`asymmetric-rank-three-descent-target.md`](../../results/cartan-determinant-counterexample/asymmetric-rank-three-descent-target.md)
- Orlov, *Twisted tensor product, smooth DG algebras, and noncommutative
  resolutions of singular curves*, arXiv:2405.04738v1, Proposition
  `GreenDG`, source lines 1346--1358

Dependencies: cartan-determinant-counterexample:65 and
cartan-determinant-counterexample:69
````

### Old claim 100 (now in current Claim 66)

````markdown
### 100. Negative Hochschild cohomology closes the asymmetric Green realization

Status: proved/agent (central class and no-tilting consequence);
proved/literature (dg Morita invariance of Hochschild cohomology);
verified-computationally (768 natural word variants)

Statement: Let `G` be the zero-differential 22-factor generalized Green dg
algebra of Claim 99, with ordered factors `alpha_1,...,alpha_22`.  The
increasing path

```text
z=alpha_1 alpha_9 alpha_10 alpha_22
```

is a nonzero loop at vertex `0` of degree `-1`.  Because it begins with the
first factor and ends with the last, the graded radical annihilates it on both
sides.  Hence `z` is graded-central and defines a nonzero class in
`HH^(-1)(G)`.  Derived Morita invariance and the vanishing of negative
Hochschild cohomology for an ordinary algebra imply that `Perf(G)` admits no
ordinary tilting generator.

The same obstruction occurs in all 768 natural variants obtained from every
ordering and orientation of the four signed-swap blocks that still multiply
to `Pi`, together with both orders of the commuting arrows in each of the five
paired shears.  Every such word has a negative-degree central socle cycle; the
minimum number is four.  This closes the displayed Green realization and its
natural reorderings, not the asymmetric Euler lattice or all dg realizations
of it.

Evidence:

- [`2026-08-10-204643-negative-hochschild-center-closes-the-asymmetric-green-word.md`](notes/2026-08-10-204643-negative-hochschild-center-closes-the-asymmetric-green-word.md)
- [`asymmetric-rank-three-descent-target.md`](../../results/cartan-determinant-counterexample/asymmetric-rank-three-descent-target.md)
- Toen, *The homotopy theory of dg-categories and derived Morita theory*,
  arXiv:math/0408337v1, source lines 2144--2178 and 2182--2205

Dependencies: cartan-determinant-counterexample:99
````

### Old claim 102 (now in current Claim 59)

````markdown
### 102. One-periodic Han folding cannot create the first counterexample

Status: proved/agent

Statement: Let `Gamma` be a split basic finite-dimensional algebra with `r`
simples, put `Lambda=Gamma tensor k[epsilon]/(epsilon^2)`, and let
`N_1,...,N_s` be pairwise nonisomorphic indecomposable nonprojective
one-periodic folds of bounded projective `Gamma`-complexes. For

```text
A=End_Lambda(Lambda direct_sum N),
C=A/AeA=stable-End_Lambda(N),
```

one has the exact Cartan formula

```text
det C(A)=2^(r-s) det C(Gamma) det C(C).
```

If `Gamma`, `C`, and `A` all have finite global dimension, then `r=s` and

```text
det C(A)=det C(Gamma) det C(C).
```

Consequently this one-periodic partial-resolution construction cannot make
the first Cartan counterexample: a finite-global-dimension output of
determinant `-1` requires `Gamma` or `C` to have determinant `-1` already.
For the exact Kong--Liu--Shen algebra disproving Han's conjecture, `r=s=13`,
`Gamma` is quasi-hereditary, and `C` is directed, so its Cartan determinant
is exactly `+1`.

Evidence:

- [`2026-08-10-213402-one-periodic-han-folding-is-determinant-one.md`](notes/2026-08-10-213402-one-periodic-han-folding-is-determinant-one.md)
- Kong--Liu--Shen, *A counterexample to Han's conjecture*,
  arXiv:2608.00177v1, source lines 767--783 and 856--1053

Dependencies: the one-periodic fold exact sequence and the standard Cartan
unit theorem at finite global dimension
````

### Old claim 103 (now in current Claim 82)

````markdown
### 103. Partial-Auslander complements through rank three have positive orientation under termination

Status: proved/agent

Statement: In the setting of Claims 77, 81, and 82, let `r` be the number of
indecomposable modules omitted from the basic generator, and write

```text
I+F=RD
```

for the nonnegative relative transition `F`, principal AR-relation block
`R`, and residue-normalized nonnegative quotient-Hom matrix `D` with
`D_jj>=1`.  If `F` is nilpotent, then `det R=det D=1` whenever

```text
R has nonpositive off-diagonal entries;
r<=3.
```

For the first assertion, put `y=D1>0`; then the matrix `R diag(y)` is strictly
row-diagonally dominant with positive diagonal and nonpositive off-diagonal
entries.  The
small-rank assertion uses the zero column in a topological order of `F`, the
universal AR-entry bounds `R_jj in {1,2}` and `R_ij<=1`, and nonnegativity of
`D=R^(-1)(I+F)`.

The only rank-three shape not covered by elementary sign inequalities has,
after ordering, `Y=tau X!=X` and `tau Z=Z`.  Valued translation-quiver
identities force

```text
R=[[1,a,-u],[1,1,-v],[-t,-t,2]],
det R=(1-a)(2-tv).
```

If `det R=-1`, then `a=0,tv=3`, and every column of `R^(-1)` has a negative
entry.  Nilpotent `F>=0` has a zero column `j`, so
`D e_j=R^(-1)e_j`, contradicting `D>=0`.

Consequently a counterexample from this compiler must omit at least four
objects and contain a distinct omitted pair `X_i=tau X_j`; its off-diagonal
quotient-Hom support must contain a directed cycle.  Claim 104 closes rank
four; the next unresolved compiler rank is five.

Evidence:

- [`2026-08-18-111050-partial-auslander-sign-termination-boundaries.md`](notes/2026-08-18-111050-partial-auslander-sign-termination-boundaries.md)
- [`2026-08-18-114218-arbitrary-field-normalization-and-valued-rank-three-closure.md`](notes/2026-08-18-114218-arbitrary-field-normalization-and-valued-rank-three-closure.md)

Valued translation-quiver input: Iyama, *The relationship between
homological properties and representation theoretic realization of artin
algebras*, arXiv:math/0307392v1, source `TAU4new.tex`, lines 818--826.

Dependencies: cartan-determinant-counterexample:77,
cartan-determinant-counterexample:81, and
cartan-determinant-counterexample:82
````

### Old claim 104 (now in current Claim 82)

````markdown
### 104. Partial-Auslander complements through rank four have positive orientation

Status: proved/agent

Statement: In the residue-normalized setting of Claims 77, 81, and 82,
assume at most four indecomposables are omitted and `F>=0` is nilpotent:

```text
RD=I+F,       D>=0,       D_ii>=1.
```

Then

```text
det R=det D=1.
```

Equivalently, a terminating determinant-negative partial-Auslander
complement must omit at least five indecomposable modules.  The result is
valuation-aware, applies over arbitrary residue division algebras, and has
no coefficient bound.  At rank four, the fifteen restricted-`tau` patterns
are first reduced by valued determinant and inverse-column signs; the five
sharp single-column survivors are then excluded by a nonpositive row of
`R^(-1)` or categorical deletion of an isolated terminal column to Claim
103's rank-three theorem.

Evidence:

- [`2026-08-18-121704-rank-four-valued-patterns-reduce-to-five-terminal-forests.md`](notes/2026-08-18-121704-rank-four-valued-patterns-reduce-to-five-terminal-forests.md)
- [`2026-08-18-132638-partial-auslander-rank-four-exact-closure.md`](notes/2026-08-18-132638-partial-auslander-rank-four-exact-closure.md)

Valued translation-quiver input: Iyama, *The relationship between
homological properties and representation theoretic realization of artin
algebras*, arXiv:math/0307392v1, source `TAU4new.tex`, lines 818--826.

Dependencies: cartan-determinant-counterexample:77,
cartan-determinant-counterexample:81,
cartan-determinant-counterexample:82, and
cartan-determinant-counterexample:103
````

### Old claim 105 (now in current Claim 83)

````markdown
### 105. Sixteen omission-rank-five partial-Auslander patterns are impossible

Status: proved/agent

Statement: In the residue-normalized partial-Auslander setting of Claims 77,
81, and 82, suppose five indecomposables are omitted and

```text
RD=I+F,       F>=0 nilpotent,       D>=0,       D_ii>=1.
```

Among the exactly thirty restricted-`tau` component patterns containing a
distinct internal translate, a determinant-negative branch is impossible in
the following sixteen, without any middle-multiplicity or transition-
coefficient bound:

```text
C5, C4+C1, C3+C2, C3+C1+C1, C2+C2+C1,
C2+C1+C1+C1, C4+L1, L3+C2,
C2+C2+L1, C2+C1+C1+L1, L3+C1+C1,
L5, L3+L2, L4+C1, C3+L2, L4+L1.
```

Here `C_m` is a closed restricted-translation cycle and `L_m` a terminal
chain.  The theorem is valid for arbitrary residue division algebras.  It
uses the exact valued mesh block, topological columns of `RD=I+F`,
nonpositive inverse rows or coordinate Farkas certificates, and categorical
deletion of a terminal identity column to Claim 104.  The remaining exact
analytic frontier has fourteen patterns; none is known to admit a full
factorization or a host realization.  Bounded cap-one and cap-two cone
diagnostics do not shrink this universal frontier.

Evidence:

- [`2026-08-18-144134-rank-five-partial-auslander-eleven-pattern-gate.md`](notes/2026-08-18-144134-rank-five-partial-auslander-eleven-pattern-gate.md)
- [`2026-08-18-160908-rank-five-l5-cap-free-closure.md`](notes/2026-08-18-160908-rank-five-l5-cap-free-closure.md)
- [`2026-08-18-160928-rank-five-l3-l2-cap-free-closure.md`](notes/2026-08-18-160928-rank-five-l3-l2-cap-free-closure.md)
- [`2026-08-18-171449-rank-five-l4-c1-cap-free-closure.md`](notes/2026-08-18-171449-rank-five-l4-c1-cap-free-closure.md)
- [`2026-08-18-180331-rank-five-c3-l2-cap-free-closure.md`](notes/2026-08-18-180331-rank-five-c3-l2-cap-free-closure.md)
- [`2026-08-18-195213-rank-five-l4-l1-cap-free-closure.md`](notes/2026-08-18-195213-rank-five-l4-l1-cap-free-closure.md)
- Exact symbolic verifier:
  `experiments/cartan-determinant-counterexample/verify-rank-five-analytic-gate.py`
- `L5` symbolic verifier:
  `experiments/cartan-determinant-counterexample/verify-rank-five-l5-closure.py`
- Complete `L3+L2` verifier suite:
  `experiments/cartan-determinant-counterexample/rank-five-l3-l2/`
- `L4+C1` symbolic verifier:
  `experiments/cartan-determinant-counterexample/verify-rank-five-l4-c1-closure.py`
- `C3+L2` symbolic verifier:
  `experiments/cartan-determinant-counterexample/verify-rank-five-c3-l2-closure.py`
- `L4+L1` symbolic verifier:
  `experiments/cartan-determinant-counterexample/verify-rank-five-l4-l1-closure.py`

Valued translation-quiver input: Iyama, *The relationship between
homological properties and representation theoretic realization of artin
algebras*, arXiv:math/0307392v1, source `TAU4new.tex`, lines 818--826.

Dependencies: cartan-determinant-counterexample:77,
cartan-determinant-counterexample:81, cartan-determinant-counterexample:82,
cartan-determinant-counterexample:103, and cartan-determinant-counterexample:104
````

### Old claim 106 (now in current Claim 84)

````markdown
### 106. Closed translation components have nonnegative orientation

Status: proved/agent

Statement: In the residue-normalized partial-Auslander setting of Claims 77,
81, and 82, suppose

```text
R=I+P-Q,       RD=I+F,       D>=0,       D_ii>0,       F>=0.
```

For every union `K` of closed restricted-translation components,

```text
det R[K,K]>=0,
```

with strict inequality whenever `R[K,K]` is nonsingular.  No nilpotence
hypothesis on `F` is needed for these sign statements.  If the entire omitted
set is closed under translation and `F` is nilpotent, then
`det R=det D=1`.  Consequently every determinant-negative terminating
partial-Auslander complement, at every omission rank, contains a terminal
restricted-translation chain.  The theorem is valuation-aware and valid for
arbitrary residue division algebras.

Evidence:

- [`2026-08-18-184301-closed-translation-components-have-nonnegative-orientation.md`](notes/2026-08-18-184301-closed-translation-components-have-nonnegative-orientation.md)

Valued translation-quiver input: Iyama, *The relationship between
homological properties and representation theoretic realization of artin
algebras*, arXiv:math/0307392v1, source `TAU4new.tex`, lines 818--826.

Dependencies: cartan-determinant-counterexample:77,
cartan-determinant-counterexample:81, and
cartan-determinant-counterexample:82
````

### Old claim 107 (now in current Claim 85)

````markdown
### 107. Terminal chains compress to a boundary Green matrix

Status: proved/agent

Statement: In the residue-normalized partial-Auslander setting of Claims 77,
81, and 82, conjugate by the positive square root of the residue-weight
matrix so that `P^T R=E R^T`, where `E=P^T P`.

Suppose the restricted translation graph has `c` terminal chains.  Let `U`
and `V` embed their aligned initial and terminal vertices, put
`Pbar=P+UV^T`, `A=R^(-1)`, and `H=V^T R^T A U`.  Then

```text
A U=A^T V H,       det H=det Pbar in {+1,-1}.
```

Thus all endpoint Green-column freedom is concentrated in the `c x c`
boundary matrix `H`.  For a single even terminal chain, its initial vertex
cannot be a zero column of a terminating transition `F` in
`RD=I+F`.  If the representation-finite host is selfinjective, the opposite
factorization additionally gives a nonnegative nilpotent `G` with

```text
D R=I+G,            D F=G D.
```

For a pure chain `L_n`, the Toeplitz relation determinant has the all-rank
integral splitting
`det R_n=(-1)^(n(n-1)/2) det K_n det K_(n-1)`,

where `K_n,K_(n-1)` are adjacent reciprocal/antireciprocal Hankel
restrictions in a universal unimodular integral basis.  Hence
`det R_n=-1` forces both restricted determinants to be units.  These
statements reduce but do not solve the several-chain or odd pure-chain sign
problem; in the valued case `det H=+-1` does not by itself assert that the
entries of `H` are integral.

Evidence:

- [`2026-08-18-195005-terminal-chains-compress-to-a-boundary-green-matrix.md`](notes/2026-08-18-195005-terminal-chains-compress-to-a-boundary-green-matrix.md)
- Exact pure-chain regression and bounded-box verifier:
  `experiments/cartan-determinant-counterexample/verify-pure-terminal-chain-toeplitz.py`

Valued translation-quiver input: Iyama, *The relationship between
homological properties and representation theoretic realization of artin
algebras*, arXiv:math/0307392v1, source `TAU4new.tex`, lines 818--826.

Dependencies: cartan-determinant-counterexample:77,
cartan-determinant-counterexample:81, and
cartan-determinant-counterexample:82
````

### Old claim 110 (now in current Claim 88)

````markdown
### 110. The natural Krah bounded unrolling is hereditarily unitriangular

Status: proved/agent, with verified-computational exact integer matrix

Statement: Let `X` be the blow-up of `P^2_C` at ten general points and use
the full strong collection

```text
T=(O,O(E_1),...,O(E_10),O(H),O(2H)).
```

Transport Krah's presilting object

```text
O plus O(D_i)[2] (1<=i<=10) plus O(F)[4] plus O(2F)[6]
```

to `A=End_X(T)^op`, and apply the Chang--Tang construction over
`B=A tensor R_6`.  Let `M` be the resulting basic module: its summands are
the thirteen transported line bundles and the 78 disk projectives.  For
every nonzero basic direct summand `U` of `M`,

```text
det C(End_B(U)^op)=1.
```

Indeed, the explicit right dual of `T` gives the exact minimal Betti table of
the thirteen complexes.  Chang--Tang's canonical projective-class recursion
then produces a `91 x 91` Hom matrix with diagonal one and an acyclic
932-edge Hom graph.  In a topological ordering it is unitriangular, and every
principal submatrix is unitriangular in the induced order.  Thus the literal
Krah construction cannot produce a Cartan determinant counterexample by any
deletion of disk or pathological summands.  This claim does not cover a
different tilting generator or geometric autoequivalence, because those
change the termwise minimal projective models.

Evidence:

- [`2026-08-24-223943-krah-bounded-unrolling-is-hereditarily-unitriangular.md`](notes/2026-08-24-223943-krah-bounded-unrolling-is-hereditarily-unitriangular.md)
- [`krah-bounded-unrolling-orientation.md`](../../results/cartan-determinant-counterexample/krah-bounded-unrolling-orientation.md)
- Exact verifier:
  `experiments/cartan-determinant-counterexample/verify_krah_bounded_unrolling_orientation.py`

Dependencies: cartan-determinant-counterexample:108 and
cartan-determinant-counterexample:109
````
