# Thread: pretorsion-partner

Status: dormant (owner status audit 2026-12-30; last work 2026-12-31)
Active mode: none (dormant)
Last updated: 2026-12-31T18:25:47+09:00 by Codex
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
(13--16). The [relative brick labels](notes/2026-12-31-181342-relative-bricks-labelling-fixed-middle-covers.md)
are exactly the stable bricks satisfying the two image conditions (17).
See also the stable-quotient model (18--19).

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
Ordinary [critical quotients and trace transfer](notes/2026-12-31-180806-critical-quotients-suffice-for-minimum-partners.md)
suffice in two rounds, including with a seed and in arbitrary type (34).
The [intrinsic image test](notes/2026-12-31-181510-internal-obstructions-for-the-minimum-partner-image.md)
uses subsets of ind F (90). In [hub-source D₄](notes/2026-12-31-181731-d4-source-fixed-half-geometry-by-leaf-subsets.md)
leaf sets determine every partner and cover addition (92). Distributivity
does not force simple relative socles even [in split finite type](notes/2026-12-31-180433-split-distributive-fixed-half-with-double-relative-socle.md)
over any field (39).
The defect quotient (54--57) describes every partner of `T` through the
nondefect shadow, and prime roots classify every fixed-half limit
join-irreducible (58--61). [Proper quotient tests](notes/2026-12-31-181644-persistent-kernels-and-prime-roots-on-a-rank-two-tube.md)
recognize persistent kernels, bound the number of prime roots by relative
socle length and distinguish one and two rays of a rank-two tube (91).
Coverage `ind A⊆T∪φ(T)` is a trace dichotomy and
equals objectwise splitness of the stable torsion theory (51, 53).  The
Kronecker algebra is the fully worked infinite model (48--52).

**Models and forcing.**  Linear `A_n` has explicit partner boxes, the Bell
projection `|im φ|=B_{n+1}`, and Genocchi and median-Genocchi counts
(25--28); Nakayama algebras have an exact
head/tail model (29) and arbitrary Kupisch transfers in `enumeration:6–10`.
[Signed forcing](notes/2026-12-31-180924-signed-forcing-order-and-nakayama-shoulders.md) is determined
by copoint rules for **all** representation-finite algebras. All signed
labels are distinct and strict forcing increases composition length.
The shoulder formula and congruence-uniformity hold for every Nakayama
algebra (30–31). [Dynkin leaf rules and the highest root](notes/2026-12-31-181233-dynkin-root-coordinates-and-d4-branch-forcing.md)
give the entire D₄ order, with 103 or 109 strict relations over any
field (32–33). The boundary uses sorting positions. The weak-order
identification already fails in A₂.

**Middle parity.**  For the class `𝔄` reached by deleting simple projective or
injective vertices and socles of projective-injectives, which contains all
representation-finite triangular and Nakayama algebras,
`Σ q^{|T∩F|}=1+(1+q)G_A` with `G_A∈N[q]`, so `|PT(A)|` is odd (62).  Outside
`𝔄` the value at `q=-1` can be `0,-6,-7,-8` (63) and also 1, even
on a connected four-vertex radical-square-zero algebra. A
[proper-subquotient recursion](notes/2026-12-31-182052-middle-parity-by-proper-subquotients-and-four-vertex-counterexample.md)
works for all finite types (93–94). The P₆ numerical application uses the
earlier verified GF(2) input separately.

**Stopped route.**  An image-closed middle need not give the ideal quotient
an extriangulated structure preserving all short exact sequences: the
identity-arrow subcategory of the arrow category of `k[e]/(e²)` is a
counterexample.  See
[the obstruction note](notes/2026-10-03-034330-ideal-quotient-mixed-extension-obstruction.md)
and [the source comparison](notes/2026-10-03-035259-ideal-quotient-short-source-comparison.md).
The published equivalence and novelty were not established; the route is
stopped and has no catalog claim.

## Durable claims

[`CLAIMS.md`](CLAIMS.md) holds 94 claims: pair criterion and
residuals (1--9), global lattice and fixed-middle fibers (10--24), linear and
Nakayama models (25--29), signed forcing (30--33), minimum partners and fixed
halves (34--61), middle parity (62--63), the inherited boundary
geometries (64--89), and image, root, branch and parity results (90–94).  The 2026-10-07 renumbering is resolved by
[the curation note](notes/2026-10-07-080256-claim-catalog-curation.md);
historical notes keep their old numbers.

## Current opportunities

The December 31 results above address the nine October entries.
The forcing formulas are general in finite type. The explicit branch
geometries cover hub-source D₄ and its dual, and the infinite-component
calculation uses a rank-two tube. The intrinsic image test can require
exponentially many subsets. The new results are constructing-agent work
by Codex /root/magnitude without independent audit or owner check.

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
- Stable brickhood alone does not suffice for Claim 17. Check both image
  conditions. The shoulder rule is specific to Nakayama blocks, while the
  general forcing rules use both signs. The congruence order need not split
  as a product of the two boundary orders.

- In infinite type, do not infer a finite seed, an extreme-point basis, or
  one-point covers for an individual fixed-half partner (claim 37's Kronecker
  partner).  Algebraicity (40) is not a finite basis theorem, and claim 42
  classifies only completely join-irreducibles.  Fixed-half irreducibility
  does not imply global irreducibility (50).  Finitary anti-exchange alone does
  not imply co-algebraicity (44); claim 45 uses finite module length.
- Simple ordinary socles outside `Z₀` are only sufficient for fixed-half
  distributivity (38); for relative socles distributivity forces only
  isotypicity, and necessity fails even for split algebras (39).
- The nonexistent legacy `pretorsion2.py` is replaced by
  `experiments/pretorsion-partner/pretorsion_residual_qpa.py`.
