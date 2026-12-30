# Thread: pretorsion-partner

Status: dormant (owner status audit 2026-12-30; last work 2026-10-07)
Active mode: none (dormant)
Last updated: 2026-10-07T08:02:56+09:00 by claude (refactor)
Claim catalog: CLAIMS.md
Active state: none
Scope: pretorsion-pair geometry and partner theory

## Owner direction

Develop the structural theory of pretorsion-pair geometry: the ambient
quotient/submodule boundary geometries, their interaction, the exact pair
criterion, image-closed middles and fixed-middle/half fibers, the global
lattice `PT(A)`, minimum partners, and its irreducibles and congruences.  The
program mandate is `2026-07-11-1548-claude-program-mandate.md`; its frontier
is a map rather than a queue.  The old identity `φ∘ψ∘φ=φ` is refuted (claim
7).  Do not extend radical-square-zero enumeration merely for evidence and do
not revive the quiver-free CFY distributivity route.  Class-wide counting
questions belong to `enumeration`; structural `L_I(A)` theory belongs to
`image-closed`.

On 2026-07-21 the owner consolidated the complete closed `two-geometries`
catalog into this thread and made this the sole active routing target for that
mathematics.  Its packages now form the boundary-geometry claims 64--89, except
those owned elsewhere (see the crosswalk note).  The old `two-geometries:*`
IDs remain deprecated compatibility aliases.  This migration does not reopen
the frozen Theorems A--J memo or the owner-declined Auslander--Solberg,
antimatroid-representability, and further balance/probability directions;
their inherited statuses remain binding.  Migration record:
`2026-07-21-070940-two-geometries-consolidation.md`.

The 2026-07-20 full-resolution campaign on the `τ`-description of minimum
partners is resolved by claim 36, and the theory-development program has
resumed.  The owner explicitly authorized using that theorem as a starting
point for further autonomous theory development.

On 2026-08-11 the owner created `type-a-pretorsion-combinatorics` for type-A
graded refinements, orientation spectra and species models, coefficientwise
extremality, and the minimum-middle `n!` theorem.  General partner and fiber
theory, AR formulas, irreducibles, congruences, and signed forcing remain
here; claims used by that program remain primary in this catalog.

Superseded direction text and the old numbering rule are preserved in
[the ledger history note](notes/2026-10-07-080256-ledger-history-before-compaction.md).

## Conventions

- `A` is finite-dimensional, representation-finite unless stated; stored
  computations use QPA over GF(2).
- `L_Q(A)` = quotient-closed additive subcategories (CFY's pretorsion-class
  lattice `L_t(A)`); `L_S(A)` = submodule-closed ones; `L_I(A)` =
  image-closed ones.  `T` ranges over `L_Q`, `F` over `L_S`; `t=t_T` is the
  trace, `r=r_F` the reject, `f(X)=X/r(X)`, and `Z=T∩F` the middle.
- Pretorsion theory is in the FFG/CFY sense; a torsion pair is a pretorsion
  theory with `Z=0`.  `PT(A)` is ordered by `T⊆T'` and `F⊇F'`.
- Residuals (project-internal): `∂(C)=add{X/t_C(X)}`, `∇` dual.  `φ(T)` is
  the least partner of `T` in `L_S`, `ψ(F)` dual; `Z₀(T)=T∩φ(T)`;
  `D(T)=ind A\(T∪φ(T))` is the defect set.
- ORT coordinates: `L_Q(kA_n)↔S_{n+1}`; the `F`-side uses the opposite linear
  orientation.  Intervals are `M[i,j]`, simples `S_i`.
- CFY = Campanini--Fedele--Yildirim, *Lattices of pretorsion classes*,
  arXiv:2511.19223,
  `references/items/papers/campanini-fedele-yildirim-lattices-of-pretorsion-classes/`.
  FFG = Facchini--Finocchiaro--Gran axioms as cited there.
- Archive date prefixes are opaque IDs: the archived
  `2026-07-12-pretorsion-partner-theorem.md` is earlier than the
  `2026-07-10-22xx/23xx` memos that correct it, and its correction banner is
  authoritative.

## Current theory map

**Boundary geometries.**  `L_Q(A)` and `L_S(A)` are convex geometries
(`qh-bridge:1`) whose interaction is now part of this theory: mixed circuits,
splitting pairs, the five-operator interaction diamond, join geometry, and
the abstract convex-geometry tools (supersolvability, left modularity,
congruences as deletion kernels, canonical joins, copoint bundles, and
trace-top fringe presentations) are claims 64--89.  The Nakayama meet theorem
and the QH bridge are owned by `qh-bridge`, and `cl_Q cl_S=cl_S cl_Q` by
`op-invariance:8`.

**Pairs and middles.**  The trace/reject criterion (claim 2) decides
pretorsion pairs and makes the canonical three-step flag functorial (3); two
of `T`, `F`, `Z` determine the third (4).  Pretorsion middles are exactly the
image-closed subcategories (11).  Fixed-middle fibers are complete concept
lattices, completely semidistributive and, in finite type, congruence-uniform
(13--16), with relative brick labels (17) and a stable-quotient model
(18--19).

**Global lattice.**  `PT(A)` is a complete lattice for every `A` (10), with
the `L_Q`/`L_S` boundary spine (20).  Every complete irreducible lies on the
boundary or on the `φ`/`ψ` sections (21, 46), and the same holds for ordinary
binary irreducibles (49).  `PT(A)` is algebraic and co-algebraic in arbitrary
representation type (47).  Restriction to `A/I` is a lattice quotient (24).
In finite type over an algebraically closed field, meet- and
join-semidistributivity correspond to simple tops and socles, and
distributivity, gradedness, and convex-geometry shape all mean products of
local uniserial algebras (23).

**Minimum partners and fixed halves.**  If `T=Gen M` with `M`
split-projective, then `φ(T)={X:t_M(X)∈Cogen(τM)}` over any field and in any
representation type (36).  Fixed-half partner lattices are contracted convex
geometries (35) with an AR seed calculus (37), circuit and relative-socle
tests for distributivity (38--39), algebraic and co-algebraic structure in
arbitrary type (40--45), and separation polymatroids for hull membership (41).
The defect quotient (54--57) describes every partner of `T` through the
nondefect shadow, and prime roots classify every fixed-half limit
join-irreducible (58--61).  Coverage `ind A⊆T∪φ(T)` is a trace dichotomy and
equals objectwise splitness of the stable torsion theory (51, 53).  The
Kronecker algebra is the fully worked infinite model (48--52).

**Models and forcing.**  Linear `A_n` has explicit partner boxes, the Bell
projection `|im φ|=B_{n+1}`, and Genocchi and median-Genocchi counts
(25--28); Nakayama algebras have an exact head/tail model (29).  Every cover
of finite `PT(A)` carries a signed label (22).  For equioriented `A_n` all
signed labels are distinct and `PT(kA_n)` is congruence-uniform (31);
hereditary `D_4` is fully decoded over GF(2) (32).  The central unsettled
structure is the global congruence/forcing order beyond these scopes,
especially equal-annihilator collisions and a module-theoretic explanation of
branch forcing (30, 33).

**Middle parity.**  For the class `𝔄` reached by deleting simple projective or
injective vertices and socles of projective-injectives, which contains all
representation-finite triangular and Nakayama algebras,
`Σ q^{|T∩F|}=1+(1+q)G_A` with `G_A∈N[q]`, so `|PT(A)|` is odd (62).  Outside
`𝔄` the value at `q=-1` can be `0,-6,-7,-8` (63).

**Stopped route.**  An image-closed middle need not give the ideal quotient
an extriangulated structure preserving all short exact sequences: the
identity-arrow subcategory of the arrow category of `k[e]/(e²)` is a
counterexample.  See
[the obstruction note](notes/2026-10-03-034330-ideal-quotient-mixed-extension-obstruction.md)
and [the source comparison](notes/2026-10-03-035259-ideal-quotient-short-source-comparison.md).
The published equivalence and novelty were not established; the route is
stopped and has no catalog claim.

## Durable claims

[`CLAIMS.md`](CLAIMS.md) holds 89 claims in seven groups: pair criterion and
residuals (1--9), global lattice and fixed-middle fibers (10--24), linear and
Nakayama models (25--29), signed forcing (30--33), minimum partners and fixed
halves (34--61), middle parity (62--63), and the inherited boundary
geometries (64--89).  The 2026-10-07 renumbering is resolved by
[the curation note](notes/2026-10-07-080256-claim-catalog-curation.md);
historical notes keep their old numbers.

## Current opportunities

| ID | Question | Current leverage | Exact obstruction | Best next discriminator |
|---|---|---|---|---|
| O1 | What is the global signed forcing order, and when are all `θ_{s,M}` distinct? | Claims 21, 22, 24, 31, 32 reduce covers to signed modules, impose annihilator monotonicity, and settle full injection for equioriented `A_n` and hereditary `D_4`. | Equal-annihilator labels outside those scopes can still collide; no class-wide separation invariant is known. | Seek the first collision in a small non-Dynkin, non-Nakayama equal-annihilator class, or prove a deletion-kernel criterion beyond the unique-longest-module case. |
| O2 | What is the exact shoulder/dependency order of the congruence-uniform lattice `PT(kA_n)`? | Claim 31 gives congruence-uniformity and explicit faithful deletion kernels; claims 27 and 30 give the Genocchi model and the shoulder pattern through `n≤4`. | The forcing covers have no structural derivation from interval coordinates. | Derive the two shoulder cover families from the alpha/beta criterion and show they generate every dependency. |
| O3 | What intrinsically characterizes `im φ` inside `L_S`? | Claims 25--26 give the linear Bell model; claim 34 gives forcing; claims 36--37 give direct and seeded formulas from the split-projective generator. | The formulas still quantify over `M` (equivalently `T`); `W_T` alone cannot recover `φ(T)`, since it vanishes for every torsion class.  Naive idempotence is false (claim 7). | Translate the AR seed closure into a closure/circuit axiom internal to `L_S`, or certify that no proposed local axiom distinguishes the relevant candidates. |
| O4 | How do partner convex geometries look outside equioriented `A`? | Claims 34, 35, 37, 38 give the contracted geometry, AR base, seed order, circuits, and distributivity test; claim 56 gives the algebra-independent cover geometry with defect halos; claims 25--26 give the sharp linear model. | The kernel and halo rules have no type-D or root-coordinate compression, and no analogue of the linear stopper/product-box coordinates is known. | Translate claim 38's circuit kernels and claim 56's cover halos for one hereditary `D_4` orientation into a root- or branch-local rule, without a new broad census. |
| O5 | Which relative bricks occur as fixed-middle cover labels? | Claim 17 proves uniqueness in the labeling direction and gives exact counterexamples to the naive converse. | Stable bricks outside the fiber bottom need not survive the closure polarity. | Express survival through the `c_Z` lift/lower-cover kernel and test it on the stored `D_4` witnesses. |
| O6 | How can persistent prime-root systems be recognized from representation-theoretic or AR data? | Claims 58 and 60 characterize prime roots by a least nonzero attained reject (dually a greatest proper attained trace), prove finite prime resolutions, and identify binary JIs with directed prime-root systems; claim 61 classifies every fixed-half limit JI; claim 52 is the complete Kronecker model. | The criterion scans all closed subcategories below the endpoint, and the finite resolution is existential: no local AR recipe computes the persistent kernel or the directed root order in a general component. | Express the least attained reject through relative socle/radical or irreducible-map data along one infinite AR component, and test whether its prime-root order is directed; avoid a broad census. |
| O7 | Can the Coxeter/root dictionary explain branch forcing? | Claim 32 gives the four-orientation `D_4` forcing orders, strict length monotonicity, and the highest-root/equal-annihilator discriminator; claim 33 supplies the provisional root dictionary. | No representation-theoretic rule explains the 103/109 relations or the orientation-dependent highest-root arrows; the ORT/Gabriel source legs still need exact audit. | Extract a local branch/highest-root circuit rule from the `0`-in and `1`-in transitive reductions, then test it without a new broad census. |
| O8 | When does fixed-half distributivity force simple, rather than isotypic, relative socles? | Claims 38--39 give the common-kernel criterion, cone restriction, isotypicity, the squarefree equivalence, and a nonsplit `F₄/F₂` counterexample.  Simplicity agrees with distributivity in all 2,108 stored split GF(2) fixed halves. | Repeated copies of one shorter quotient seed can separate an isotypic socle `S^m` while remaining a cone; it is unknown whether split representation-finite algebras can realize this. | Use multiplicity spaces of the restricted maps `Hom(X,Y)|_{soc r_W(X)}` to rule out or construct the repeated-one-seed mechanism in the split case; do not repeat a broad census. |
| O9 | For which representation-finite algebras is `Σ(-1)^{|T∩F|}=1`, and what computes this sum otherwise? | Claim 62 proves the value 1 on `𝔄`; claim 63 finds value 1 exactly on `𝔄` in its scope, and `0,-6,-7,-8` outside it. | No reduction move is known for algebras without simple projectives, simple injectives, or projective-injectives.  Simple toggles alone do not match the pairs in `PT(A)` (doubled `A_3`). | Find a restriction or recollement under which `H(-1)` changes by an explicit local term, test it on the doubled `A_3` algebra (value 0) and the `-6` case, and decide whether `H(-1)≠1` for every algebra outside `𝔄`. |

## Corrections and durable obstructions

- The 2026-07-21 migration changed ownership and routing only.  It did not
  upgrade any status, discharge the TG2 caveat, reactivate the closed balance
  axis, or authorize work on the frozen Theorems A--J memo.  Historical
  `two-geometries:*` citations remain valid aliases.
- The inherited refutations remain guardrails; they are now clauses of claims
  64, 71, 78, 80, and 84, and claim 65 keeps only its forward implication.  Do
  not reconstruct these routes from the frozen memo.  Finer antitone
  `L_Q`/`L_S` pairings collapse or leak (71); canonical meet representations
  fail outside the distributive case (86--87), and the meet-side object is the
  trace-top fringe presentation (88).
- Claim 2 keeps its stated source boundary; repeated computation does not make
  the unchecked CFY implications literature-certified.
- `φψφ=φ`, principal partner up-sets, and `ψ(φ(T))` as a largest torsion
  class are false (claim 7).  Use only the retained one-way inequalities.
- Candidatewise quotient tests and componentwise formulas are unsafe.  Test
  `L_Q` membership by the full `Gen` criterion: `T` is closed iff every
  indecomposable with full `T`-trace lies in `T`; closing under single
  indecomposable quotients overcounts.  Componentwise meet/join of `PT(A)`,
  the radical-sum formula `r_{F_1∩F_2}=r_1+r_2`, antitonicity, and
  unconditional upward transfer all have small certified counterexamples
  ([partner intersection theorem](notes/2026-07-11-1700-claude-partner-intersection-theorem.md),
  `results/pretorsion-partner/pretorsion_meet_lemmas_qpa.md`, and the archived
  partner and handoff memos).
- Claim 17 is a one-way relative-brick labeling theorem, not a bijection.
- Signed-congruence injectivity is proved only for equioriented `A_n` (31) and
  hereditary `D_4` (32); equal-annihilator collisions remain possible.  General
  shoulder forcing is false outside the linear controls, and claim 24 gives
  only weak Loewy-length monotonicity.  `PT(A)` is not
  `Con(L_Q)×Con(L_S)`; cross-sign forcing is essential.  Nakayama tables and
  recurrences keep only their recorded scopes.
- In infinite type, do not infer a finite seed, an extreme-point basis, or
  one-point covers for an individual fixed-half partner (claim 37's Kronecker
  partner).  Algebraicity (40) is not a finite basis theorem, and claim 42
  classifies only completely join-irreducibles.  Fixed-half irreducibility
  does not imply global irreducibility (50).  Finitary anti-exchange alone does
  not imply co-algebraicity (44); claim 45 uses finite module length.
- Simple ordinary socles outside `Z₀` are only sufficient for fixed-half
  distributivity (38); for relative socles distributivity forces only
  isotypicity, and unrestricted necessity fails (39).
- The nonexistent legacy `pretorsion2.py` is replaced by
  `experiments/pretorsion-partner/pretorsion_residual_qpa.py`.
