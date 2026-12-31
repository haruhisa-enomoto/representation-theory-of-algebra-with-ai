# Durable claims: pretorsion-partner

Notation follows the ledger: `L_Q(A)` and `L_S(A)` are the lattices of
quotient-closed and submodule-closed additive subcategories, `t_T` and `r_F`
are trace and reject, `Z=T∩F`, `φ(T)` and `ψ(F)` are the least partners,
and `PT(A)` is the pretorsion lattice ordered by `T⊆T'`, `F⊇F'`.
Identifiers are current catalog coordinates; the 2026-10-07 crosswalk in
`notes/2026-10-07-080256-claim-catalog-curation.md` resolves older numbers.

## Pair criterion, reconstruction, and residuals

### 1. CFY literature baseline

Status: mixed: the definitions, `L_t/L_tf` closure descriptions, appendix
nonemptiness statement, and `kA_2=17` calibration are exact-source matched in
the CFY arXiv preprint; the distributivity/simple-top equivalence is
proved/literature over an algebraically closed field; the bundled
quiver-classification clause is not upgraded by those checks

Statement: In Campanini--Fedele--Yildirim, `L_t(A)=L_Q(A)`; the appendix
builds all pretorsion theories in `mod A` from `L_t(A)×L_tf(A)`, and
`(T,mod A)` and `(mod A,F)` are always pretorsion; the full `kA_2` census is
17; over an algebraically closed field `L_Q(A)` is distributive iff every
indecomposable has simple top (Thm 4.4/Prop 4.20); Thm 4.7 gives a quiver
classification of the distributive algebras.

Evidence:

- `references/items/papers/campanini-fedele-yildirim-lattices-of-pretorsion-classes/source/CampaniniFedeleYildirim.tex`, lines 117--119, 219--240, 262--289, 319--321, 468--475, 1426--1456, 1513--1516
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-06-1200-cfy-correction.md`
- [CFY simple-top source check](notes/2026-09-13-143609-global-pretorsion-lattice-property-classification.md)

Dependencies: none

### 2. Trace/reject pair criterion

Status: proved/agent; independently reproved and independently verified (Q6
audit)

Statement: For `T∈L_Q(A)` and `F∈L_S(A)`, FFG axiom (i), that every morphism
from an object of `T` to an object of `F` factors through `Z`, holds
automatically, and `(T,F)` is a pretorsion theory iff for every
indecomposable `X`, `t(X/r(X))=t(X)/r(X)` and `r(X)⊆r(t(X))`; equivalently
`r(X)=r(t(X))` and the canonical map `f(t(X))→t(f(X))` is an isomorphism,
where `f(X)=X/r(X)`. This reproduces CFY's `kA_2` count 17.

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-12-pretorsion-partner-theorem.md`
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-2223-pretorsion-residual-rigidity.md`
- `threads/result-audit/notes/2026-07-11-1502-q6-pretorsion-criterion-audit.md`
- `experiments/pretorsion-partner/pretorsion_residual_qpa.py`

Dependencies: none

### 3. Canonical Z-exact sequence and functorial flag

Status: proved/agent; independently verified (Q6 audit)

Statement: For a pretorsion theory `(T,F)`, the `Z`-exact sequence of `X`
is forced to be canonical, with `T_X=t(X)` and kernel `r(X)`. Every `X` has a
functorial flag `0⊆r(X)⊆t(X)⊆X` with middle factor
`z(X)=f(t(X))=t(f(X))∈Z`, and `[X]=[r(X)]+[z(X)]+[X/t(X)]` in `K_0`. The
outer factors generate the residuals:
`∇(F)=add{r(T₀):T₀∈T}` and `∂(T)=add{F₀/t(F₀):F₀∈F}`.

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-2223-pretorsion-residual-rigidity.md`
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-12-pretorsion-partner-theorem.md`
- `threads/result-audit/notes/2026-07-11-1502-q6-pretorsion-criterion-audit.md`

Dependencies: 2

### 4. Reconstruction from two of T, F, Z

Status: proved/agent, conditional on claim 2; the bare determination
statement is FFG Prop. 2.7 as quoted in CFY (FFG original not source-checked)

Statement: For a pretorsion theory `(T,F)` with `Z=T∩F`,
`F={Y:t(Y)∈Z}` and `T={X:X/r(X)∈Z}`. Hence any two of `T`, `F`, `Z`
determine the theory, and for fixed `T` the map `F↦T∩F` is an order
isomorphism from the partner poset onto the poset of realized middles. Also
`T∩F` is image-closed for every `T∈L_Q(A)`, `F∈L_S(A)`.

Evidence:

- [Partner intersection theorem](notes/2026-07-11-1700-claude-partner-intersection-theorem.md) §4
- CFY source, approximately lines 1421--1448

Dependencies: 2

### 5. Residual rigidity

Status: proved/agent; independently verified (Q7 audit); also checked in all
ten stored census cases

Statement: Let `A` be representation-finite and `(T,F)` pretorsion. If
`∂(T)=F` or `∇(F)=T`, then `Z=0`, so `(T,F)` is a torsion pair. Consequently
`(T,∂(T))` is pretorsion iff `T` is a torsion class, and dually
`(∇(F),F)` is pretorsion iff `F` is torsion-free; no nonclassical stable
residual pair is pretorsion. Moreover `φ(T)=∂(T)` iff `T` is a torsion class,
and then `φ(T)=T^⊥=∂(T)`.

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-2223-pretorsion-residual-rigidity.md`
- `threads/result-audit/notes/2026-07-11-1510-q7-pretorsion-rigidity-audit.md`
- `results/pretorsion_residual_qpa.md`; `data/pretorsion_residual_qpa.json`

Dependencies: 2, 3

### 6. Nested torsion pairs

Status: proved/agent; independently verified from claim 2 without importing
CF (Q7 audit)

Statement: For nested torsion pairs `(T_2,F_2)`, `(T_1,F_1)` with
`T_2⊆T_1`, the pretorsion theory `(T_1,F_2)` has `∂(T_1)=F_1` and
`∇(F_2)=T_2`, so the residuals recover the interval endpoints. CF's
criterion reads `∇(F_2)⊆T_1` iff `∂(T_1)⊆F_2`.

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-2223-pretorsion-residual-rigidity.md`
- `threads/result-audit/notes/2026-07-11-1510-q7-pretorsion-rigidity-audit.md`

Dependencies: 2

### 7. Partner-map identities

Status: verified-computationally for (a), exact scope: all ten stored census
cases; refuted for (b)--(g), each by a certified stored witness

Statement: (a) `ψ(φ(T))⊆T` holds in every stored case. The following
proposed identities are false: (b) `φψφ=φ` (fails for linear `A_4` and
linear `A_5`); (c) `(T,T^⊥)` is always pretorsion, or `φ(T)=T^⊥`, for
non-torsion `T` (linear `A_3`, `T=add(S_1,S_2)`); (d) the partners of `T`
form the principal up-set above `φ(T)` (`A_2`, `T=add(S_2)`); (e)
`|im φ|` equals the number of torsion pairs (linear `A_3`: 15 versus 14);
(f) `ψ(φ(T))` is the largest torsion class inside `T` (`A_2` and linear
`A_3`); (g) `∂(T)⊆F` and `∇(F)⊆T` are necessary for pretorsion
(`mod k(1→2)`, CFY's `T=add(S_1,P_1)`, `F=add(S_1,S_2)`).

Evidence:

- `data/pretorsion_residual_qpa.json` (fields `partner_relation`, `phi_masks`, `psi_masks`); `results/pretorsion_residual_qpa.md`
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-12-pretorsion-partner-theorem.md` (correction banner)
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-2223-pretorsion-residual-rigidity.md`
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-2320-pretorsion-refactor-handoff.md`
- `experiments/pretorsion-partner/pretorsion_residual_qpa.py`

Dependencies: 2, 10

### 8. Duality and profile asymmetry

Status: proved/agent for the duality clause (Q6 audit; finiteness of counts
needs representation-finiteness); verified-computationally for the
asymmetry clause, exact scope: the ten stored cases and four hereditary `D_4`
orientations over GF(2)

Statement: Module duality `D` swaps the two halves and identifies pretorsion
theories of `A` and `A^op`; the pretorsion count is a self-dual invariant
lying strictly between the torsion-pair count and `|L_Q×L_S|`. This does not
refine to a fixed-algebra symmetry: in the stated scope the joint
`(|T|,|F|)`-profile is swap-symmetric exactly when `A≅A^op`, failing for
fork `A_3`, the lollipop, one-flip `A_4`, and every `D_4` orientation; the
single-variable `|T|=i` and `|F|=i` counts already differ for fork `A_3`.

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-12-pretorsion-partner-theorem.md`
- `threads/result-audit/notes/2026-07-11-1502-q6-pretorsion-criterion-audit.md`
- [Partner intersection theorem](notes/2026-07-11-1700-claude-partner-intersection-theorem.md) §6
- `data/pretorsion-partner/pretorsion_pair_lattice_probe.json`, `data/pretorsion-partner/pretorsion_pair_lattice_probe_d4.json`
- [Middle-parity note](notes/2026-09-23-173637-middle-parity-identity.md), Outcome

Dependencies: 2

### 9. Reference pretorsion census

Status: verified-computationally, exact scope: over GF(2), every
`(T,F)∈L_Q×L_S` for the ten stored cases and the four hereditary `D_4`
orientations; `A_2=17` also exact-source matched to CFY; the `A_3` peak and
valley counts (163 each) are unverified because their script is lost

Statement: Pretorsion counts are `A_2` 17; `A_3` linear 155, fork 163,
`rad²`-zero 91; lollipop `rad³` 91; `A_4` linear 2073, one-flip 2297,
alternating 2441; commutative square 3325; `A_5` linear 38227; hereditary
`D_4` bipartite 6305 and mixed 5353. Torsion-pair counts are 5, 14, 42, 132
for hereditary `A_2`--`A_5` and 50 for `D_4` (orientation-free), and 12, 5,
46 for `A_3` `rad²`, lollipop, and commutative square. `|im φ|` is 5; 15,
14, 13; 9; 52, 46, 43; 62; 203; and 50 (bipartite), 58 (mixed) in the same
order. The pretorsion count depends on orientation and is largest at the
alternating or bipartite orientation in this scope; `|L_Q(D_4)|=192`.

Evidence:

- `results/pretorsion_residual_qpa.md`; `results/pretorsion_residual_qpa_a5_linear.md`; `data/pretorsion_residual_qpa.json`
- `experiments/pretorsion-partner/pretorsion_census_dynkin_d.py`; `results/pretorsion-partner/pretorsion_census_dynkin_d.md`
- [Partner intersection theorem](notes/2026-07-11-1700-claude-partner-intersection-theorem.md) §7
- `threads/result-audit/notes/2026-07-11-1502-q6-pretorsion-criterion-audit.md`

Dependencies: 2

## Global lattice, middles, and fixed-middle fibers

### 10. Complete pretorsion lattice

Status: proved/agent; owner authorized recording; independently audited

Statement: For every finite-dimensional `A`, arbitrary intersections of
partners of a fixed half are partners, so `φ`, `ψ`, and all constrained
minimum partners exist, and `PT(A)` is a complete lattice. Binary meets are
`(T∩T',mp_{T∩T'}(F∨F'))` and joins are dually
`(mp*_{F∩F'}(T∨T'),F∩F')`; the `T`-coordinate preserves meets and the
`F`-coordinate sends joins to `L_S`-meets. A pair `T∈L_Q`, `F∈L_S` with
`r(X)=r(t(X))` for all `X` and `T={X:X/r(X)∈Z}` is pretorsion. Every fixed-`Z` fiber is closed
under nonempty ambient meets and joins.

Evidence:

- [Fixed-middle and global lattice theorems](notes/2026-07-12-0940-codex-fixed-middle-and-global-lattice-theorems.md) §§3--4
- [Complete pretorsion lattice](notes/2026-07-12-1026-codex-complete-pretorsion-lattice.md)
- [Partner intersection theorem](notes/2026-07-11-1700-claude-partner-intersection-theorem.md)

Dependencies: 2, 4

### 11. Image-closed middles

Status: proved/agent; owner-significant; direct proof independently audited;
verified-computationally in the 14-case GF(2) audit

Statement: For every finite-dimensional algebra and every full additive
summand-closed `Z`, the following are equivalent: `Z` is image-closed;
`Z=Gen(Z)∩Cogen(Z)`; `Z=T∩F` for a pretorsion theory. The intrinsic endpoint
pairs `(T⁻,F⁺)` and `(T⁺,F⁻)` bound every realization of `Z`.

Evidence:

- [Image-middle formatting correction](notes/2026-07-12-0907-codex-general-image-middle-formatting-correction.md)
- [Prekernel factorization correction](notes/2026-07-12-0913-codex-prekernel-factorization-correction.md)
- `results/pretorsion-partner/pretorsion_image_middle_general_probe.md`

Dependencies: 2, 4

### 12. Image-closed middle lattice

Status: proved/agent; independently audited and independently reproved; the
`A_3` certificate is exact

Statement: `L_I(A)=Fix(icl)`, `icl(C)=Gen C∩Cogen C`, is complete for every
finite-dimensional `A`. In representation-finite type it is a convex
geometry with `JI(L_I)={Gen M∩Cogen M}`, and `Gen`, `Cogen` give bijections
to `JI(L_Q)`, `JI(L_S)`. The tight-pair map `Δ:L_I→L_Q×L_S` is an
order-reflecting complete join-embedding. The middle map `PT→L_I` is
surjective but neither monotone nor a lattice quotient. `L_I` need not be
meet-semidistributive (equioriented `A_3`).

Evidence:

- [Image-closed convex geometry](notes/2026-07-12-1310-codex-image-closed-convex-geometry.md)
- [Image-lattice audit and counterexample](notes/2026-07-12-1330-codex-image-lattice-audit-and-counterexample.md)
- `results/pretorsion-partner/image_middle_a3_meet_sd_failure.md`

Dependencies: 11

### 13. Fixed-middle concept lattices

Status: proved/agent; owner authorized recording; independently audited; FFG
Prop. 2.7 exact-source checked for the reconstruction input

Statement: For every finite-dimensional `A` and image-closed `Z`, the
relative orthogonals `α_Z(T)={Y:t_T(Y)∈Z}` and `β_Z(F)={X:X/r_F(X)∈Z}`
form an antitone Galois connection between `[Gen Z,T⁺]⊆L_Q` and
`[Cogen Z,F⁺]⊆L_S`, whose concepts are exactly the pretorsion theories with
middle `Z`. Hence the fixed-`Z` fiber is a complete lattice with endpoints
`(T⁻,F⁺)`, `(T⁺,F⁻)`. A given `T` has a partner with middle `Z` iff
`Gen Z⊆T⊆T⁺` and `β_Zα_Z(T)=T`; the partner is then `α_Z(T)`.

Evidence:

- [Fixed-middle and global lattice theorems](notes/2026-07-12-0940-codex-fixed-middle-and-global-lattice-theorems.md) §§1--2

Dependencies: 4, 11

### 14. Outer rectangle and fiber geometry

Status: proved/agent, independently audited (rectangle and interval
statements); proved/agent conditional on claim 10 (sublattice statement);
verified-computationally for the lattice-law profile over all fibers in 14
GF(2) cases

Statement: If `(T₁,F₁)≤(T₂,F₂)` are pretorsion, then `(T₂,F₁)` is
pretorsion. Hence a fixed-`Z` fiber is an ambient interval of `PT(A)` iff it
is a singleton, and for representation-finite `A` every fixed-`Z` fiber is an
ambient sublattice. In the stated scope every fiber is either distributive,
modular, graded, and componentwise, or none of these.

Evidence:

- [Fixed-middle and global lattice theorems](notes/2026-07-12-0940-codex-fixed-middle-and-global-lattice-theorems.md) §§4--5
- `results/pretorsion-partner/pretorsion_fixed_middle_lattice_probe.md`

Dependencies: 10, 13

### 15. Complete semidistributivity of fixed-middle fibers

Status: proved/agent; owner authorized recording; independently audited

Statement: For every finite-dimensional `A` and image-closed `Z`, the
complete lattice `PT_Z(A)` is completely join- and completely
meet-semidistributive.

Evidence:

- [Complete semidistributivity upgrade](notes/2026-07-12-1035-codex-complete-semidistributivity-upgrade.md)

Dependencies: 13

### 16. Fixed-middle irreducibles and congruences

Status: proved/agent; owner authorized recording; independently audited

Statement: In a fixed-`Z` fiber every concept is a join of one-module lifts
`j_M=c_Z Gen(Z,M)`; the completely join-irreducibles are exactly the
surviving lift-equivalence classes, with explicit order, identification,
lower-cover criterion `M∉K_M`, dual classification, and relative `κ`. At
`Z=0` this recovers brick-labeled torsion irreducibles. In
representation-finite type every fixed-`Z` fiber is congruence-uniform. This
is fiberwise, not a classification of global irreducibles.

Evidence:

- [Fixed-middle irreducibles and congruences](notes/2026-07-12-1047-codex-fixed-middle-irreducibles-and-congruences.md)

Dependencies: 13

### 17. Relative brick labels

Status: proved/agent

Statement: In any representation type over a field, for image-closed Z,
the labels of fixed-middle covers are precisely the indecomposables M
outside Z with End(M)/[Z] (M,M) a division ring for which all maps from
or to objects of Z have image in Z. They biject with completely
join-irreducible elements via one-module lift. Each cover P<Q has a
unique such label in Q∩α(P), using the first halves and Claim 13's
polarity. Each surviving lift class has a unique shortest member.
Dropping the two image conditions fails even for Dynkin quivers.

Evidence: [Exact label test](notes/2026-12-31-181342-relative-bricks-labelling-fixed-middle-covers.md),
[shortest members](notes/2026-07-12-2010-claude-relative-brick-label-theorem.md)
and [earlier witnesses](notes/2026-07-12-1930-claude-relative-brick-labels.md).

Dependencies: 2, 10, 13, 16

### 18. Stable-quotient boundary

Status: proved/literature for the stable-quotient theorem (Campanini--Fedele,
Algebr. Represent. Theory 28 (2025), exact source checked); proved/agent for
the non-preabelian witness, with fixed certificate

Statement: The ideal quotient `C/[Z]` sends every additive pretorsion theory
to a pointed torsion theory and its canonical `Z`-exact sequences to
kernel-cokernel pairs. The quotient need not be preabelian: for linear `A_3`
and `Z=add M[1,3]`, the map `M[1,2]→M[1,1]` has no kernel.

Evidence:

- [Stable quotient not preabelian](notes/2026-07-12-0831-codex-stable-quotient-not-preabelian.md)
- `references/items/papers/campanini-fedele-building-pretorsion/source/main.tex`, lines 431--498
- `results/pretorsion-partner/pretorsion_stable_quotient_a3.md`

Dependencies: none

### 19. Stable image theorem

Status: proved/agent for the image, onto, preabelian, and strict-example
clauses; proved/literature for the Campanini--Fedele embedding (exact source
checked)

Statement: `PT_Z(A)` order-embeds into the pointed torsion theories of
`mod A/[Z]`; its image consists exactly of the theories whose inverse first
half is quotient-closed and inverse second half is submodule-closed. The map
preserves nonempty operations, and it is onto iff `Z` is both quotient- and
submodule-closed; then the quotient is preabelian with explicit stable
kernels and cokernels. An abelian quotient may still strictly overcount
(`A_2`, `Z=add P₁`: 4 versus 1).

Evidence:

- [Stable quotient image theorem](notes/2026-07-12-1037-codex-stable-quotient-image-theorem.md)
- [Stable quotient `A_2` certificate](notes/2026-07-12-1038-codex-stable-quotient-a2-certificate.md)

Dependencies: 18

### 20. Lattice architecture

Status: proved/agent synthesis; owner authorized recording; independently
audited

Statement: `L_Q≅[⊥,e]` and `L_S^op≅[e,⊤]` form a complete boundary spine
of `PT(A)` with adjunctions `i_Q⊣π_Q` and `π_S⊣i_S`; fixed halves are
ambient intervals. `tors A≅PT_0(A)` is a bounded complete nonconvex ambient
sublattice, while inside `L_Q` it is only the fixed lattice of torsion
closure. In finite type the boundary CJIs are `(Gen M,mod A)`, but a fiber JI
need not be globally JI (`A_2`, brick `P₁`).

Evidence:

- [Lattice architecture handoff](notes/2026-07-12-1353-codex-lattice-architecture-paper-handoff.md)

Dependencies: 10, 13

### 21. Global irreducibles

Status: proved/agent, conditional on claims 2, 4, 10, 13, 35

Statement: Every element of `PT(A)` decomposes as
`(T,F)=(T,mod A)∨(ψ(F),F)`, and dually. The completely join-irreducibles are
exactly the boundary elements `(T,mod A)` with `T∈CJI(L_Q)` and the section
elements `(ψ(F),F)` with `F∈CMI(L_S)`; the meet-dual statement holds. In
finite type `#JI(PT)=#ind A+#copoints(L_S)`, with an explicit cover fan below
each section element.

Evidence:

- [Global irreducibles theorem](notes/2026-07-12-1900-claude-global-irreducibles-theorem.md)
- `results/pretorsion-partner/pretorsion_global_irreducibles_probe.md`

Dependencies: 2, 4, 10, 13, 35

### 22. Covers, height, and canonical congruences

Status: proved/agent (representation-finite cover, height, and congruence
statements); verified-computationally cover-by-cover in the five small
complete censuses

Statement: For representation-finite `A`, every cover of `PT(A)` changes
exactly one half and adds or deletes exactly one middle indecomposable, so
maximal chains have equally many `+` and `-` steps, and the height of
`PT(A)` is `2·#ind A`. A cover labeled `(+,M)` (respectively `(-,M)`)
generates exactly the canonical boundary congruence `θ_{+,M}` (respectively
`θ_{-,M}`); every join-irreducible congruence is among these `2#ind A` signed
labels.

Evidence:

- [Cover theory and congruence anchoring](notes/2026-07-12-2110-claude-cover-theory-congruence-anchoring.md)
- [Canonical prime selection](notes/2026-07-12-2140-claude-canonical-prime-selection.md)
- [Partner lattice structure](notes/2026-07-11-1730-claude-partner-lattice-structure.md) §2
- `results/pretorsion-partner/pretorsion_congruence_probe.md`

Dependencies: 10, 21

### 23. Global semidistributivity and distributive classification

Status: proved/agent; the CFY distributivity/simple-top input is
proved/literature over an algebraically closed field

Statement: Let `A` be representation-finite. Over any field, simple tops of
all indecomposables imply that `PT(A)` is meet-semidistributive, which
implies that `L_Q(A)` is distributive; dually, simple socles imply
join-semidistributivity of `PT(A)`, which implies distributivity of
`L_S(A)`. Over an algebraically closed field these implications are
equivalences, and `PT(A)` is semidistributive iff `A` is Nakayama. In that
scope the following are equivalent: `PT(A)` is distributive; `PT(A)` is
graded; `PT(A)` is the closed-set lattice of a finite convex geometry; `A` is
Morita equivalent to a finite product of algebras `k[t]/(t^r)`. Such a factor
contributes a chain with `2r+1` elements.

Evidence:

- [SD theorem complete](notes/2026-07-13-0010-claude-sd-theorem-complete.md)
- [Global semidistributivity](notes/2026-07-12-2300-claude-global-semidistributivity.md)
- [Global lattice property classification](notes/2026-09-13-143609-global-pretorsion-lattice-property-classification.md)

Dependencies: 1, 10, 21, 22, 34, 35

### 24. Quotient functoriality

Status: proved/agent, conditional on claims 10, 22, 34

Statement: For every two-sided ideal `I`, restriction to `I`-killed modules
is a surjective lattice homomorphism `res_I:PT(A)→PT(A/I)`; in finite type
its kernel is a congruence. Signed forcing satisfies
`θ_{s,M}≥θ_{s',N} ⇒ ann(N)⊆ann(M)`, so Loewy length is weakly monotone
along forcing and modules with different annihilators never represent the
same signed congruence.

Evidence:

- [Quotient functoriality theorem](notes/2026-07-13-0110-claude-quotient-functoriality-theorem.md)

Dependencies: 10, 22, 34

## Linear and Nakayama models

### 25. Linear `A_n` partner theorem

Status: proved/agent, conditional on claim 2; exhaustive machine checks of
the intermediate lemmas for `n≤4` and samples at `n=5`

Statement: For linear `A_n` over any field and additive `Z⊆T`, `(T,F_Z)` is
pretorsion with `T∩F_Z=Z` iff `Z⊇Z_0(T)` and `Z` is closed under submodules
lying in `T`, where `Z_0(T)=add{M[a,d]∈T: some a'<a has β_{a'}(T)=d-1}`.
Hence `φ(T)=F_{Z_0(T)}` has an explicit column vector, and the partner lattice
of `T` is a product of chains with `|P_T|=∏_d(c_d+1)`,
`c_d=#{a∈E_d:a≤s_d}`.

Evidence:

- [Linear-A Bell theorem](notes/2026-07-11-1810-claude-linear-a-bell-theorem.md) §§2, 7
- [Partner lattice structure](notes/2026-07-11-1730-claude-partner-lattice-structure.md) §3
- `results/pretorsion-partner/pretorsion_linear_a_box_probe.md`

Dependencies: 2

### 26. Bell projection theorem

Status: proved/agent, conditional on claim 2 through claim 25; the
combinatorial half is unconditional and audited

Statement: For linear `A_n`, `|im φ|=B_{n+1}` for every `n`. The fibers of
`β↦α` are closed under coordinatewise maximum, giving a canonical maximal
realization, an exact extension law, the Bell generating tree, an explicit
bijection from `im φ` to restricted-growth strings, and a one-pass
membership test for `im φ`; `#{d:α_d=d+1}` is the number of blocks minus one.

Evidence:

- [Linear-A Bell theorem](notes/2026-07-11-1810-claude-linear-a-bell-theorem.md) §§3, 6
- `results/pretorsion-partner/pretorsion_phi_formula_probe.md`

Dependencies: 25

### 27. Linear-A pair criterion and Genocchi sum

Status: proved/agent, conditional on claim 2 (alpha/beta criterion, sum
formula, Gandhi recursion); verified-computationally for the ORT dictionary
(sorting words `n≤4`, masks `n≤5`); unverified for the literature
identification with Genocchi numbers

Statement: In alpha/beta coordinates, `(T_β,F_α)` is pretorsion exactly when
each column is full or its last excluded interval satisfies the explicit
reach/no-one-short condition, so every fixed-`T` partner poset is a
coordinate box. The weighted sum obeys the Gandhi recursion and equals
`B_{n+1}(1)` for all `n`; the identification `B_{n+1}(1)=|G_{2n+4}|` is a
classical literature leg not locally source-checked.

Evidence:

- [Pair criterion and Genocchi](notes/2026-07-11-1850-claude-pair-criterion-genocchi.md)
- [Genocchi identity proof](notes/2026-07-11-1920-claude-genocchi-identity-proof.md)
- `results/pretorsion-partner/pretorsion_pair_criterion_probe.md`

Dependencies: 2

### 28. Median Genocchi middle count

Status: proved/agent for the representation-theoretic reduction; Pilaud's
bijection exact-source matched in arXiv:2512.05001v1 (preprint, so not
proved/literature); exhaustive census equality for `n=2,…,5`

Statement: For equioriented linear `A_n`, the interval supports of
image-closed subcategories are exactly Pilaud's intersection-closed
subinterval collections. Hence the number of distinct pretorsion middles is
`A005439(n+1)` (`2,8,56,608,9440,198272,…`), and the middles are in Pilaud's
plumbing bijection with Yoshi permutations.

Evidence:

- [Image-closed middle theorem](notes/2026-07-12-0830-codex-image-closed-middle-theorem.md) §§5--6
- `references/items/arxiv/2512.05001v1/source/MarioLuigi.tex`, lines 201--208, 242--261

Dependencies: 11

### 29. Nakayama model

Status: proved/agent for the model foundations; verified-computationally in
the listed census scopes. The general transfer law is proved/agent in
`enumeration:6–10`.

Statement: For Nakayama algebras, quotient and submodule closure and
trace/reject reduce to head/tail rules on uniserials, giving an exact
GAP-free model of `PT(A)` that reproduces the stored linear controls and the
listed linear and cyclic truncation censuses. The radical-square-zero counts
satisfy `x_n=5x_{n-1}+2x_{n-2}` for linear `n≤7` and cyclic `n≤5`.

Evidence:

- [Nakayama model and census](notes/2026-07-13-0230-claude-nakayama-model-and-census.md)
- [Transfer-law confirmations](notes/2026-07-13-0310-claude-transfer-law-confirmations.md)
- [Arbitrary Kupisch transfer](../enumeration/notes/2026-12-31-174925-pretorsion-transfer-for-arbitrary-kupisch-series.md)
- `results/pretorsion-partner/pretorsion_nakayama_model.md`

Dependencies: 2

## Signed forcing

### 30. Signed forcing for every representation-finite algebra

Status: proved/agent

Statement: For representation-finite A over any field all 2|ind A|
signed congruences of PT(A) are distinct. Strict forcing increases
composition length. The exact order is generated by the two copoint
rules of §1 and their duals, using only the two boundary geometries.
For self-opposite A the lattice is self-dual. The order need not be
a product or sign-symmetric.

Evidence: [Forcing theorem](notes/2026-12-31-180924-signed-forcing-order-and-nakayama-shoulders.md),
[boundary examples](notes/2026-07-12-2200-claude-signed-forcing-order-data.md)
and [faithful reductions](notes/2026-07-13-0140-claude-genocchi-congruence-uniform-program.md).

Dependencies: 21, 22, 24, 34

### 31. Nakayama shoulder order and faithful linear deletion

Status: proved/agent

Statement: For Nakayama algebras PT(A) is congruence-uniform. In each
nonlocal connected block every nonsimple indecomposable Y gives exactly
the forcing covers +(Y/soc Y) → ±Y and −(rad Y) → ±Y. There are no
other covers, including on local blocks. For equioriented A_n the two
signs of M[1,n] forget its membership in the corresponding half while
fixing the other half.

Evidence: [Nakayama theorem, §5](notes/2026-12-31-180924-signed-forcing-order-and-nakayama-shoulders.md) and
[faithful deletion](notes/2026-07-20-174118-signed-forcing-linear-a-and-d4.md).

Dependencies: 21, 22, 30

### 32. Hereditary `D_4` signed forcing

Status: verified-computationally, exact scope: GF(2), all four hereditary
`D_4` orientation classes, every element, cover, and signed label;
proved/agent over every field for the forcing orders, strict relation
counts and hub-source annihilator classification

Statement: In every hereditary `D_4` orientation all 24 signed congruences
are distinct, `θ_{+,M}` and `θ_{-,M}` are incomparable for every
indecomposable, and every strict forcing relation increases composition
length. Bipartite orientations have 103 strict relations and mixed ones
have 109. The corresponding congruence counts 5792 and 4632 are verified
over GF(2). For the
hub-source orientation the only distinct modules with equal annihilator are
the faithful roots `(1,1,1,1)` and `(1,1,1,2)`, whose four signed congruences
are separated.

Evidence:

- [Signed forcing for linear `A` and `D_4`](notes/2026-07-20-174118-signed-forcing-linear-a-and-d4.md) §§4--5
- `results/pretorsion-partner/pretorsion_signed_forcing_d4.md`
- [Branch rules, highest root and counts](notes/2026-12-31-181233-dynkin-root-coordinates-and-d4-branch-forcing.md)

Dependencies: 22, 24, 30

### 33. Sorting positions and Dynkin leaf forcing

Status: proved/agent for the corrected dictionary and leaf rule.
The identification with weak order is refuted.

Statement: In Dynkin type over an algebraically closed field, ORT
quotient-closed coordinates order the boundary by reverse inclusion of
the selected sorting positions. It is not weak order already in A₂.
Over any field, signed labels correspond to signed positive roots and
forcing strictly increases height. Into a thin target W the covers are
given by deleting a leaf j to get U. For a sink draw +U → ±W, and also
−U → −W if another sink remains in W besides j. For a source reverse
all signs and use the other-source condition.

Evidence: [Correction of the dictionary and leaf rule](notes/2026-12-31-181233-dynkin-root-coordinates-and-d4-branch-forcing.md).

Dependencies: 30, Oppermann–Reiten–Thomas arXiv:1205.3268v3.

## Minimum partners and fixed halves

### 34. Ordinary critical quotients and two-round partner forcing

Status: proved/agent

Statement: For T quotient-closed and F submodule-closed in arbitrary
representation type, put C(T) equal to the modules outside T all of
whose proper quotients belong to T and define D(F) dually.
The pair is pretorsion iff C(T)⊆F and D(F)⊆T. The least partner of T
containing a seed B consists of the X with t_T(X)∈Cogen(C(T)∪B).
Ordinary criticality, trace transfer and submodule closure stabilize
within two rounds. Dually for the other half.

Evidence: [Critical quotient theorem](notes/2026-12-31-180806-critical-quotients-suffice-for-minimum-partners.md)
and [earlier relative rule](notes/2026-07-12-1910-claude-intrinsic-phi-theorem.md).

Dependencies: 2, 4, 13

### 35. Fixed-half convex geometries

Status: proved/agent; owner authorized recording; fork certificate checked

Statement: For fixed `T`, with `F₀=φ(T)` and `Z₀=T∩F₀`, the realized
middles are exactly the `Z` with `Z₀⊆Z=T∩Cogen Z`, and the unique partner is
`{Y:t_T(Y)∈Z}`; dually for fixed `F`. In representation-finite type these
natural partner lattices are contractions of restrictions of the `L_S` or
`L_Q` convex geometries, hence graded and join-semidistributive; the ambient
fixed-`T` order is reversed. The other semidistributive law can fail (fork
`A_3`).

Evidence:

- [Fixed-half convex geometries](notes/2026-07-12-1044-codex-fixed-half-convex-geometries.md)
- [Fixed-T fork certificate](notes/2026-07-12-1045-codex-fixed-t-fork-certificate.md)

Dependencies: 4, 10

### 36. Minimum-partner `τ` formula

Status: proved/agent; independently audited

Statement: Let `A` be finite-dimensional over any field and `M` the basic
split-projective (Gen-minimal) generator of `T=Gen M`, and put
`W=t_M(τM)`. Then `Z₀(T)=T∩Cogen(τM)=T∩Cogen W` and
`φ(T)={X:t_M(X)∈Cogen(τM)}`. For arbitrary `M` the displayed class is still a
partner. Every second-half partner of a quotient-closed `T` contains `τP` for
every indecomposable split projective `P` of `T`.

Evidence:

- [Minimum-partner `τ` formula](notes/2026-07-20-192123-minimum-partner-tau-formula.md)

Dependencies: 2, 4, 10

### 37. Seeded AR hulls and fixed-half irreducibles

Status: proved/agent; independently audited

Statement: In claim 36's setup put `t=t_M`, `W_T=t(τM)`, and
`Σ_T(B)={X:t(X)∈B}` on `L_S(A)`. Then `Σ_T` is a closure operator and the
partners of `T` are exactly `Fix(Σ_T)∩[Cogen(W_T),mod A]`. For every seed
class `C`, the least partner containing it is
`{X:t(X)∈Cogen(τM⊕C)}={X:t(X)∈Cogen(W_T⊕t(C))}`; dually, for `F=Cogen N`
with `N` Cogen-minimal, `{X:X/r_N(X)∈Gen(τ⁻¹N⊕C)}`. `W_T=0` iff `T` is a
torsion class, iff `Hom(M,τM)=0`. In representation-finite type the
join-irreducible partners are the hulls `φ_X(T)={Y:t(Y)∈Cogen(W_T⊕X)}`,
`X∈ind(T\Z₀(T))`, and a partner with middle `Z` has canonical join
representation over `si(Z)\Z₀(T)`. For the Kronecker algebra the full
preprojective partner of `mod A` has no finite seed or split-injective
extreme.

Evidence:

- [Seeded AR partners and fixed-half irreducibles](notes/2026-07-20-195318-seeded-ar-partners-and-fixed-half-irreducibles.md)

Dependencies: 4, 34, 35, 36

### 38. AR-seed circuits and relative-socle separation

Status: proved/agent; independently audited; verified-computationally in the
GF(2) scope of all 2,108 fixed first halves of the three stored complete
censuses

Statement: Let `A` be representation-finite, `T=Gen M`, `W=t_T(τM)`,
`Z₀=T∩Cogen W`, `E=ind(T\Z₀)`, and for `X,Y∈E` put
`K_Y(X)=soc r_W(X)∩r_Y(X)`. Then `X∈Cogen(W⊕add C)` iff
`⋂_{Y∈C}K_Y(X)=0`, and rooted AR-seed circuits are the minimal
zero-intersection families. `X≼_T Y` iff `K_Y(X)=0` is a partial order equal
to inclusion of one-seed hulls. The fixed-`T` partner lattice is distributive
iff for every `X` all nonzero `K_Y(X)` have nonzero total intersection, and
then it is `Idl(E,≼_T)`. Simple `soc r_W(X)` for all `X∈E` suffices; every
junction stem rooted at `X` has at most `length soc r_W(X)` members. Dually
for fixed `F=Cogen N` with relative tops `top(X/t_V(X))`,
`V=Q_N(τ⁻¹N)`, `Q_N(X)=X/r_N(X)`. Simple ordinary socles are not necessary (split
alternating `A_4` witness).

Evidence:

- [AR-seed circuits and relative socles](notes/2026-07-20-201923-ar-seed-circuits-and-relative-socles.md)
- `results/pretorsion-partner/pretorsion_fixed_t_relative_socle_audit.md`

Dependencies: 35, 36, 37, 82

### 39. Relative isotypicity and the nonsplit `B₂` counterexample

Status: refuted for necessity also in split finite type.
Proved/agent, independently audited (cone restriction and
isotypicity); refuted (necessity of simple relative socles over arbitrary
fields) by an independently audited counterexample verified over `F₂`; the
case `T=mod A`, `W=0` of isotypicity is also proved/literature (Gottwald)

Statement: In claim 38's setup every cone relation `X≼_T Y` restricts to a
monomorphism `r_W(X)→r_W(Y)^n`. If the fixed-`T` partner lattice is
distributive, every `soc r_W(X)` is isotypic; dually for relative tops. So
for squarefree relative socles (tops), distributivity is equivalent to their
simplicity. Simplicity is not necessary in general: for `k=F₂`, `K=F₄`, and
`A=[[K,K],[0,k]]`, the partner lattice of `T=mod A` is distributive while
`soc r_W(P)=S₂²`. Necessity also fails for split
representation-finite algebras over every field, with a double relative
socle at the three-vertex example in the new note.

Evidence:

- [Split counterexample over every field](notes/2026-12-31-180433-split-distributive-fixed-half-with-double-relative-socle.md), refuted by hand without independent audit.
- [Isotypic relative socles and `B₂` counterexample](notes/2026-07-20-204904-isotypic-relative-socles-and-b2-counterexample.md)
- `results/pretorsion-partner/pretorsion_relative_socle_b2_counterexample.md`
- Gottwald, arXiv:1710.06027v3, `references/items/arxiv/1710.06027v3/source/arxiv-source.tex`, label `LemSoc`, lines 422--436

Dependencies: 37, 38

### 40. Algebraic fixed-half partner lattices

Status: proved/agent; independently audited

Statement: Let `A` be finite-dimensional over any field, `T∈L_Q(A)`,
`F₀=φ(T)`, `Z₀=T∩F₀`, `t=t_T`. For every seed class `C`,
`H_T(C)={X:t(X)∈Cogen(Z₀∪{t(C):C∈C})}` is the least partner of `T`
containing `C`, and `H_T` is finitary. Hence the inclusion-ordered fixed-`T`
partner lattice is algebraic; its compact elements are exactly the one-module
hulls `H_T({U})`, `U∈T`, equivalently the compact middles are
`T∩Cogen(Z₀∪{U})`. In the ambient order the fiber is coalgebraic. Dually, for
`F∈L_S(A)`, `T₀=ψ(F)`, `Z₀'=T₀∩F`, and `q_F(X)=X/r_F(X)`, the least
first-half partner containing `C` is `{X:q_F(X)∈Gen(Z₀'∪{q_F(C):C∈C})}`, and the fixed-`F` lattice is
algebraic with compact middles `F∩Gen(Z₀'∪{V})`.

Evidence:

- [Separation polymatroids and algebraic fixed halves](notes/2026-07-20-212944-separation-polymatroids-and-algebraic-fixed-halves.md) §§1--2, 6

Dependencies: 10, 35

### 41. Relative separation polymatroids

Status: proved/agent; independently audited

Statement: In claim 40's setup fix `X`, put `U=t_T(X)`,
`S_X=soc r_{Z₀}(U)`, `K_C(X)=S_X∩r_{t_T(C)}(U)`, and
`ρ_X(C)=length S_X-length(⋂_{C∈C}K_C(X))`. Then `X∈H_T(C)` iff
`ρ_X(C)=length S_X`. Finite restrictions of `ρ_X` are normalized integral
submodular ranks, sums over the isotypic components of `S_X` of
division-ring-representable polymatroids. Every rank attained by any seed
class `C` is attained by a finite `C₀⊆C` with `|C₀|≤ρ_X(C)`. In
representation-finite type rooted circuits are the external minimal full-rank
sets, of size between `⌈length S_X/q⌉` and `length S_X` when singleton
capacities are at most `q`. The fixed-`F` dual uses tops of
`q_F(X)/t_{Z₀'}(q_F(X))`.

Evidence:

- [Separation polymatroids and algebraic fixed halves](notes/2026-07-20-212944-separation-polymatroids-and-algebraic-fixed-halves.md) §§3--6

Dependencies: 10, 35, 36, 37, 38, 40

### 42. Fixed-half completely join-irreducibles and compact bases

Status: proved/agent; independently audited

Statement: For any finite-dimensional `A`, `T∈L_Q(A)` and `Z₀=T∩φ(T)`, the
relative closure `c_T(S)=ind(T∩Cogen(Z₀∪add S))` on `ind T` is finitary and
anti-exchange. `X↦H_T({X})`, `X∈ind(T\Z₀)`, is a bijection onto the
completely join-irreducible partners; these point hulls are compact, the
greatest proper lower partner of `H_T({X})` has middle
`add(ind(T∩Cogen(Z₀∪{X}))\{X})`, and every partner is a join of point hulls.
A compact middle `Z` has the unique finite extreme basis `si(Z)\ind Z₀`, and
its point-hull join is canonical. Dually for fixed `F` with relative split
projectives. Complete irreducibility cannot be weakened to binary: in the
Kronecker fixed-`mod A` lattice the full preprojective partner is
join-irreducible but noncompact and not completely join-irreducible.

Evidence:

- [Infinite fixed-half CJIs and compact bases](notes/2026-07-20-220453-infinite-fixed-half-cji-and-compact-bases.md)

Dependencies: 35, 37, 40, `image-closed:3`, `image-closed:11`

### 43. Point irreducibles of `L_Q`, `L_S`, and `L_I`

Status: proved/agent; independently audited

Statement: For every finite-dimensional `A`, the complete lattices `L_Q(A)`,
`L_S(A)`, and `L_I(A)` are algebraic and spatial; their completely
join-irreducibles are `Gen X`, `Cogen X`, and `icl(add X)=Gen X∩Cogen X`,
`X∈ind A`, pairwise distinct and compact, and the greatest proper lower
element of each is `add(ind J_X\{X})`. Every compact element has a unique
finite minimal basis, `sp(Q)`, `si(S)`, or `sp(Z)∪si(Z)`, whose point
closures give its canonical join representation. Ordinary noncompact
join-irreducibles are not classified.

Evidence:

- [Infinite fixed-half CJIs and compact bases](notes/2026-07-20-220453-infinite-fixed-half-cji-and-compact-bases.md) §§1--2, 5

Dependencies: 42, `image-closed:1`, `image-closed:3`, `image-closed:4`, `image-closed:11`

### 44. Fixed-half copoints

Status: proved/agent; independently audited

Statement: A finitary closure lattice is co-spatial; under anti-exchange each
copoint has a unique root and a one-point upper cover, and the lattice is
co-algebraic iff every copoint is cocompact (not automatic: order-convex
closure on `Z`). For `T∈L_Q(A)`, `Z₀=T∩φ(T)`, and `X∈ind(T\Z₀)`, the
fixed-`T` copoints rooted at `X` correspond to the minimal nonzero
`R∈{r_{Z₀∪C}(X):C⊆ind T}`, via `M_T(X,R)={Y∈ind T:R⊆r_Y(X)}` with upper
cover `add(M_T(X,R)∪{X})`. Dually, fixed-`F` copoints are
`{Y∈ind F:t_Y(X)⊆H}` for maximal proper attained traces
`H∈{t_{Z₀'∪C}(X):C⊆ind F}`.

Evidence:

- [Fixed-half copoints and bialgebraicity](notes/2026-07-20-230453-fixed-half-copoints-and-bialgebraicity.md) §§2--4

Dependencies: 35, 40, 42

### 45. Fixed-half bialgebraicity

Status: proved/agent; independently audited

Statement: For every finite-dimensional algebra over every field, every
natural fixed-half partner lattice is algebraic and co-algebraic. For
finite-length `U∈T` and simple `K⊆r_{Z₀}(U)`, the middle
`D_T(U,K)={Y∈T: every map U→Y kills K}` is cocompact, and every closed
middle is an intersection of such cocompacts; dually with simple quotients
of `U∈F` killing `t_{Z₀'}(U)`. Both ambient fibers are bialgebraic. This
does not assert anything about global `PT(A)`.

Evidence:

- [Fixed-half copoints and bialgebraicity](notes/2026-07-20-230453-fixed-half-copoints-and-bialgebraicity.md) §5

Dependencies: 40, 42, 44

### 46. Module labels for global complete irreducibles

Status: proved/agent; independently audited

Statement: For arbitrary `A`, with `M(X,R)={Y:R⊆r_Y(X)}` for atoms `R` of
`{r_C(X):C⊆ind A}` and `N(X,H)={Y:t_Y(X)⊆H}` for maximal proper members `H`
of `{t_C(X):C⊆ind A}`,

```text
CJI(PT(A)) = {(Gen X,mod A)} ⊔ {(ψ(M(X,R)),M(X,R))},
CMI(PT(A)) = {(mod A,Cogen X)} ⊔ {(N(X,H),φ(N(X,H)))},
```

with `X∈ind A`. The parameter sets may be infinite.

Evidence:

- [Fixed-half copoints and bialgebraicity](notes/2026-07-20-230453-fixed-half-copoints-and-bialgebraicity.md) §6

Dependencies: 21, 43, 44

### 47. Global pretorsion bialgebraicity

Status: proved/agent; independently audited

Statement: For every finite-dimensional algebra over every field, `PT(A)` is
algebraic and co-algebraic. Nonempty directed joins are componentwise,
`⋁_i(T_i,F_i)=(⋃_iT_i,⋂_iF_i)`. `PT(A)` is spatial and co-spatial with the
irreducibles of claim 46; its compact elements are exactly the finite joins
of those CJIs and its cocompacts the finite meets of those CMIs. Uniqueness
of these finite expressions is not asserted.

Evidence:

- [Global pretorsion bialgebraicity](notes/2026-07-20-232435-global-pretorsion-bialgebraicity.md)

Dependencies: 10, 21, 35, 40, 41, 42, 43, 44, 45, 46

### 48. Kronecker effective-divisor copoints

Status: proved/agent; independently audited

Statement: Let `k` be algebraically closed and `A=k(1⇉2)`, with
preprojectives `P_n`, homogeneous regulars `R_{λ,n}`, and preinjectives
`I_n`. Apart from the independent Boolean object `I₀`, every
submodule-closed class is either
`A(p,h)=add(P[≤p]∪⋃_λR(λ,≤h_λ))` with `Σ_λh_λ≤p+1`, or a preinjective tail
`U_a=add(all P, all R, I[≥a])`. The completely meet-irreducibles are the
finite tails `U_a` (`a≥2`), the classes `A(p,h)` with `Σh_λ=p+1` (effective
divisors of degree `p+1` on `P¹(k)`), and the single-tube cuts `A(∞,h)`, each
with `I₀` reinserted. All are cocompact, so `L_S(A)` and `L_Q(A)` are
bialgebraic; the full preprojective class is neither compact nor cocompact.

Evidence:

- [Kronecker coalgebraicity and effective-divisor copoints](notes/2026-07-20-230516-kronecker-coalgebraicity-and-effective-divisor-copoints.md)

Dependencies: 37, 42, 43, 44, 45

### 49. Ordinary global irreducibles and Kronecker limits

Status: proved/agent; independently audited

Statement: For every finite-dimensional algebra over every field,

```text
JI(PT(A)) = {(T,mod A):T∈JI(L_Q)} ⊔ {(ψ(F),F):F∈MI(L_S)},
MI(PT(A)) = {(mod A,F):F∈JI(L_S)} ⊔ {(T,φ(T)):T∈MI(L_Q)}.
```

For the algebraically closed Kronecker algebra put `P=add(all P_n)`,
`P_λ=add(P∪all R_{λ,n})`, `I`, `I_λ` dually, `F_∞=add(P, all regulars, I₀)`,
`T_∞=add(I, all regulars, P₀)`. The noncomplete JIs of `L_S` are `P` and the
`P_λ`, its only noncomplete MI is `F_∞`, dually for `L_Q`, and
`ψ(F_∞)=I`, `φ(T_∞)=P`. Hence the global noncomplete JIs are `(I,mod A)`,
`(I_λ,mod A)`, `(I,F_∞)` and the MIs are `(mod A,P)`, `(mod A,P_λ)`,
`(T_∞,P)`, all noncompact (respectively noncocompact).

Evidence:

- [Ordinary limit irreducibles and global transfer](notes/2026-07-20-233930-ordinary-limit-irreducibles-and-global-transfer.md)

Dependencies: 21, 43, 46, 47, 48

### 50. Interval-saturated fixed halves

Status: proved/agent; independently audited

Statement: If `(T,F₀)` is pretorsion and `ind A⊆T∪F₀`, every submodule-closed
`F⊇F₀` is a partner of `T`; if also `F₀=φ(T)`, the fixed-`T` partner lattice
is `[F₀,mod A]⊆L_S`, and dually. For the algebraically closed Kronecker
algebra, `Partners(T_∞)=[P,mod A]≅K×2`, where `K` is
`(N₀∪{∞})^{P¹(k)}` with a reverse-`ω` preinjective-tail chain above its top,
and `Partners(F_∞)` is the self-dual copy. Their noncomplete irreducibles,
compact and cocompact elements are classified in the evidence; none of the
proper-fiber limit irreducibles is globally irreducible at its fiber
placement.

Evidence:

- [Interval-saturated Kronecker fixed halves](notes/2026-07-21-000212-interval-saturated-kronecker-fixed-halves.md)

Dependencies: 21, 45, 48, 49

### 51. Coverage dichotomy

Status: proved/agent; independently audited

Statement: For `T∈L_Q(A)`, `F₀=φ(T)`, `Z₀=T∩F₀`, and `t=t_T`,
`ind A⊆T∪F₀` iff every `X∈ind A` has `t(X)=X` or `t(X)∈Z₀`; this implies
`Partners(T)=[F₀,mod A]`. For `T=Gen M` with `M` split-projective, the
condition is `t_M(X)=X` or `t_M(X)∈Cogen(τM)`. The defect set
`D(T)=ind A\(T∪F₀)` consists of the indecomposables with proper nonzero
trace outside `Z₀`. Dually, for `F∈L_S(A)` and `Z₀'=ψ(F)∩F`, coverage holds
iff every indecomposable has `r_F(X)=0` or `X/r_F(X)∈Z₀'`; for `F=Cogen N`
the second condition is `X/r_N(X)∈Gen(τ⁻¹N)`.

Evidence:

- [All Kronecker fixed-half limits](notes/2026-07-21-004001-all-kronecker-fixed-half-limits.md) §2

Dependencies: 4, 36, 50

### 52. All Kronecker fixed-half limit irreducibles

Status: proved/agent; independently audited

Statement: For the algebraically closed Kronecker algebra every infinite
quotient-closed class is `Q_h^ε=add(I∪⋃_λR(λ,≤h_λ)∪({P₀} if ε=1))` or
`V_a^ε=add(I∪all regulars∪P[≥a]∪({P₀} if ε=1))`. With
`F_h=add(P∪⋃_{h_λ<∞}R_λ)`, `φ(Q_h^ε)=F_h` and
`Partners(Q_h^ε)=[F_h,mod A]`; `φ(V_a^ε)=add P[≤a-1]` with partner lattice
`[add P[≤a-1],mod A]`, except that `V_1^1=mod A` has `φ=0` and partner
lattice `L_S(A)`. So every infinite Kronecker half
is interval-saturated, and its ordinary noncomplete irreducibles,
compactness, and global survival are classified in the evidence. Every other
quotient-closed class is finite, with no noncomplete irreducibles, but need
not be interval-saturated (`T=add P₀`).

Evidence:

- [All Kronecker fixed-half limits](notes/2026-07-21-004001-all-kronecker-fixed-half-limits.md)

Dependencies: 36, 48, 49, 50, 51

### 53. Coverage as stable splitness

Status: proved/agent; independently audited

Statement: For a pretorsion theory `(T,F)` with `Z=T∩F` and
`π:mod A→mod A/[Z]`, the pointed torsion theory `(πT,πF)` of claim 18 is
objectwise split iff `ind A⊆T∪F`; `ind A\(T∪F)` is exactly the family of
mixed stable indecomposables. If the quotient is abelian, this is equivalent
to `Ext¹_{mod A/[Z]}(πF,πT)=0`. For `(T,φ(T))` it is claim 51's coverage
condition.

Evidence:

- [Defect completion, quotient, and splitness](notes/2026-07-21-013515-defect-completion-quotient-and-splitness.md) §8

Dependencies: 18, 19, 51

### 54. Defect completion and the nondefect-shadow quotient

Status: proved/agent; independently audited

Statement: For `T∈L_Q(A)`, `F₀=φ(T)`, `t=t_T`, `D(T)=ind A\(T∪F₀)`, and
`I_T=[F₀,mod A]`, the least partner containing `G∈I_T` is
`c_T(G)={X:t(X)∈T∩G}=add(ind G∪{X∈D(T):t(X)∈G})`. So `G` is a partner iff
`t(X)∈G⇒X∈G` for all `X∈D(T)`. `c_T` is a surjective complete lattice
homomorphism with `c_T(G)=c_T(H)` iff `ind G\D(T)=ind H\D(T)`, and the
partner lattice is isomorphic to `Fix(κ_T)`,
`κ_T(S)=(ind T∪ind F₀)∩ind Cogen(F₀∪add S)`. For `T=Gen M`,
`D(T)={X:t_M(X)≠X, t_M(X)∉Cogen(τM)}`. Dually for fixed `F`.

Evidence:

- [Defect completion, quotient, and splitness](notes/2026-07-21-013515-defect-completion-quotient-and-splitness.md) §§2--3, 7

Dependencies: 4, 10, 35, 36, 51

### 55. Fiber endpoints and irreducible transfer

Status: proved/agent; independently audited

Statement: In claim 54's setup, put `b_T(P)=Cogen(add(ind P\D(T)))` and
`δ_T(q)=Cogen(add(ind q\D(T)))`. Then `c_T⁻¹(P)=[b_T(P),P]`. A partner `P`
is JI, CJI, or compact iff `b_T(P)` is so in `I_T`, and `c_T(q)` is JI iff
`δ_T(q)` is; completion gives bijections from the `δ_T`-fixed JIs, CJIs, and
noncompact JIs of `I_T` to those of `Partners(T)`. MI, CMI, and cocompactness
transfer literally. If `|D(T)|=d<∞`, every fiber has at most `2^d` elements
and completion bijects the noncompact JIs of `I_T` with the noncompact
partner JIs. Dually for fixed `F`.

Evidence:

- [Defect completion, quotient, and splitness](notes/2026-07-21-013515-defect-completion-quotient-and-splitness.md) §§4--7

Dependencies: 40, 43, 54

### 56. Shadow adjunction and defect-colored covers

Status: proved/agent; independently audited

Statement: In claims 54--55's setup, `b_T⊣c_T⊣inclusion`, so `b_T`
preserves joins and `δ_T=b_Tc_T` is a join-preserving interior retraction;
`b_T(P)=Cogen(F₀∪Z_P)` with `Z_P=T∩P`. Every cover `G≺H` in `I_T` adds one
root `X`; it is contracted by `c_T` iff `X∈D(T)`, and otherwise
`X∈T\Z₀`. Partner covers above `P` biject with the `X∈ind(T\Z_P)` such that
`T∩Cogen(Z₀∪Z_P∪{X})=add(ind Z_P∪{X})`, via
`Q_X={Y:t_T(Y)∈add(ind Z_P∪{X})}`, and
`ind(Q_X\P)={X}∪{Y∈D(T)\ind P:t_T(Y)∈add(ind P∪{X})}`. Each congruence fiber
`[b_T(P),P]` is a finitary anti-exchange geometry on its defects. Dually for
fixed `F`.

Evidence:

- [Shadow adjunction and defect-colored covers](notes/2026-07-21-020431-shadow-adjunction-and-defect-colored-covers.md)

Dependencies: 35, 40, 42, 43, 54, 55

### 57. Compact cofinality for infinite-defect survival

Status: proved/agent; independently audited

Statement: In claims 54--56's setup, a compact `h∈I_T` with relative
split-injective basis `B(h)=si(h)\ind F₀` satisfies `δ_T(h)=h` iff
`B(h)⊆ind(T\Z₀)` ("shadow-clean"). For every `q∈I_T`,
`δ_T(q)=⋁{h≤q: h compact and shadow-clean}`, and `δ_T(q)=q` iff these are
cofinal among the compacts below `q`, iff every `X∈ind q∩D(T)` embeds in
`F_X⊕C₁⊕⋯⊕C_m` with `F_X∈add F₀` and `C_i∈T∩q`. If `q` is a noncompact
binary JI with `δ_T(q)<q`, the failure is infinitary. Dually for fixed `F`
with epimorphisms and split projectives.

Evidence:

- [Compact cofinality for infinite-defect survival](notes/2026-07-21-021842-compact-cofinality-for-infinite-defect-survival.md)

Dependencies: 36, 40, 42, 43, 55, 56

### 58. Persistent reject kernels and prime roots

Status: proved/agent; independently audited

Statement: Let `B∈L_S(A)`, `q∈[B,mod A]`, `X∈ind(q\B)`, `p_X=Cogen(B∪{X})`,
`Γ_X(q)={r_G(X):B⊆G⊆q}`. The following are equivalent: `p_X` is
(completely) join-prime in `[B,q]`; nonzero members of `Γ_X(q)` pairwise
intersect nontrivially; `Γ_X(q)` has a least nonzero member `K_X`; `[B,q]`
has a unique copoint rooted at `X`. Then `K_X⊆r_G(X)` for every `G≤q`
omitting `X`. If prime point hulls are compact-cofinal below `q`, `q` is a
binary JI, noncompact iff the family has no greatest member. Abstract
finitary anti-exchange closures need not have this property. Directed
families of uniform (dually hollow) point hulls stabilize. Dually with
greatest proper attained traces.

Evidence:

- [Persistent reject kernels and distributive defect deletion](notes/2026-07-21-025928-persistent-reject-kernels-and-distributive-defect-deletion.md) §§2--3, 6, 8

Dependencies: 42, 43, 44, 57

### 59. Distributive defect deletion and middle-root posets

Status: proved/agent; independently audited

Statement: In claim 58's setup, `[B,q]` is distributive iff every point hull
is join-prime, iff every root has a persistent reject kernel, iff relative
`Cogen` closure is unary; then `[B,q]≅Down(P_q)` with `P_q=ind(q\B)` and
`X≼Y` iff `X∈Cogen(B∪{Y})`. For `B=F₀=φ(T)` and
`M_q=ind((T∩q)\Z₀)`, defect completion gives
`[F₀,c_T(q)]_{Partners(T)}≅Down(M_q)`, a downset `U` giving the partner
`{Y:t_T(Y)∈add(Z₀∪U)}`. Hence `c_T(q)` is a noncompact binary JI iff `M_q` is
directed without greatest element, and `δ_T(q)=q` iff `M_q` is cofinal in
`P_q`. Dually for fixed `F`.

Evidence:

- [Persistent reject kernels and distributive defect deletion](notes/2026-07-21-025928-persistent-reject-kernels-and-distributive-defect-deletion.md) §§4--5, 7--8

Dependencies: 38, 42, 43, 44, 53, 54, 55, 56, 57, 58

### 60. Finite prime resolution

Status: proved/agent. The original exponential bound was independently
audited three ways. The strengthened bound has no independent audit.

Statement: For any finite-dimensional `A`, `B⊆q` in `L_S(A)`, and
`X∈ind(q\B)`, there are prime roots `Y₁,…,Y_m` (`X` itself if prime,
otherwise iterated proper quotients of `X`) with
`p_X⊆p_{Y₁}∨⋯∨p_{Y_m}⊆q` and `m≤length(soc r_B(X))`. Hence `q=⋁Π_B(q)`, where
`Π_B(q)` is the set of join-prime point hulls, and for `q>B`: `q` is a binary
JI iff `Π_B(q)` is directed; a noncompact binary JI iff it is directed with no
greatest member; a CJI iff it has a greatest member. Dually in `L_Q(A)` with
iterated proper submodules. Primality is relative to the chosen top.

Evidence:

- [Finite prime resolutions and middle-root limits](notes/2026-07-21-033414-finite-prime-resolutions-and-middle-root-limits.md) §§2--4
- [Socle bound, §2](notes/2026-12-31-181644-persistent-kernels-and-prime-roots-on-a-rank-two-tube.md)

Dependencies: 42, 43, 44, 58

### 61. Middle-prime theorem for fixed-half limits

Status: proved/agent; independently audited

Statement: In the fixed-`T` setup, for `q∈[F₀,mod A]` let `Π_T(q)` be the
join-prime point hulls `Cogen(F₀∪{X})` in `[F₀,q]` with
`X∈ind((T∩q)\Z₀)`. Then `δ_T(q)=⋁Π_T(q)`, and `δ_T(q)=q` iff `Π_T(q)` is
cofinal among all prime point hulls. For a partner `P` with `q=b_T(P)`: `P`
is a binary JI iff `Π_T(q)` is directed; noncompact binary JI iff directed
with no greatest member; CJI iff it has a greatest member. Every middle root
`X` resolves into at most `2^(length X−1)` middle prime roots. Dually for
fixed `F` with `Gen(T₀∪{X})`, `X∈ind((F∩q)\Z₀')`.

Evidence:

- [Finite prime resolutions and middle-root limits](notes/2026-07-21-033414-finite-prime-resolutions-and-middle-root-limits.md) §§5--6

Dependencies: 53, 54, 55, 56, 57, 58, 59, 60

## Middle parity

### 62. Middle-parity identity for the reduction class

Status: proved/agent; not independently audited

Statement: For representation-finite `A` over any field put
`H_A(q)=Σ_{(T,F)∈PT(A)}q^{|T∩F|}`. Restriction to `mod(A/AeA)` has the
canonical section `(T',F')↦(T',{X:t_{T'}X∈T'∩F'})`. If `S_v` is simple
injective or simple projective, `H_A-H_{A/Ae_vA}∈(1+q)N[q]`. If `P` is
indecomposable projective-injective and `A'=A/A·soc P`, then
`H_A=H_{A'}+(1+q)N_{11}`, where `N_{11}` counts `(T',F')∈PT(A')` with
`P/soc P∈T'` and `rad P∈F'`. Hence if `A` reaches zero by these moves (class
`𝔄`, containing every representation-finite triangular or Nakayama algebra),
`H_A=1+(1+q)G_A` with `G_A∈N[q]`, so `Σ(-1)^{|T∩F|}=1` and `|PT(A)|` is odd.

Evidence:

- [Middle-parity note](notes/2026-09-23-173637-middle-parity-identity.md)

Dependencies: 2, 36, 37

### 63. Middle parity outside the reduction class

Status: verified-computationally, exact scope: over GF(2), six named algebras
and the 48 connected radical-square-zero algebras `kQ/rad²` with `Q` a simple
digraph (loops allowed) on at most three vertices, Dynkin separated graph,
and at most 18 indecomposables, up to isomorphism

Statement: The radical-square-zero doubled `A_3` algebra and `Π(A_3)` have
`H(-1)=0`. In the stated scope `H(-1)=1` exactly for the algebras in class
`𝔄`; the 18 algebras outside `𝔄` give `H(-1)=0` (12), `-7` (4), `-8` (1),
`-6` (1).

Evidence:

- [Middle-parity note](notes/2026-09-23-173637-middle-parity-identity.md), Section 6
- `results/pretorsion-partner/pretorsion_middle_parity.md`

Dependencies: 62

## Boundary geometries `L_Q` and `L_S`

These claims came from the former `two-geometries` thread. `A` is
representation-finite, subcategories are subsets of `ind A`, and the
convex-geometry foundation is `qh-bridge:1`. QH-1, its counting corollaries,
and word connectivity are owned by `qh-bridge`; the Nakayama meet theorem by
`qh-bridge:9`--`10`; and `cl_Q cl_S=cl_S cl_Q` by `op-invariance:8`.

### 64. Mixed-circuit roots

Status: proved/agent; independently verified with minor proof repair (Q9
audit); refuted for the proposed "sub-mixed root iff not right serial"
(independently verified)

Statement: The sub-mixed circuit roots are exactly the non-uniform
indecomposables and the Fac-mixed roots exactly the non-local ones, so
`μ_mix=#non-uniform+#non-local` measures the distance from Nakayama. The
proposed criterion "sub-mixed root iff not right serial" is false: the `D_4`
subspace quiver is right serial with non-uniform highest root `(2;1,1,1)`.

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-03-2100-mixed-circuit-classification.md`
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-03-2200-interaction-theory.md` §2
- `threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md`

Dependencies: `qh-bridge:1`, `qh-bridge:9`

### 65. Fac-primality and junctions

Status: proved/agent; independently verified, including a field-independent
proof for the displayed Jordan module (Q9 audit)

Statement: `N` is not Fac-prime iff an irredundant junction exists at `N`
iff some circuit rooted at `N` has at least two stems; not Fac-prime implies
that `N` is a Fac-mixed root. The converse fails: the "4.5 module" over
`k(1→2, loop x)/(x²)` is a Fac-mixed root yet Fac-prime.

Evidence:

- `archive/2026-07-11-structural-reset/agents/quotient_convex_geometry_research_brief.html` §§4.3, 4.5, 5.3
- `data/loop_x2_trace_top.json`
- `threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md`

Dependencies: 64

### 66. Image pincer and splitting pairs

Status: proved/agent; independently verified (Q9 audit)

Statement: If `C` is quotient-closed, `D` is submodule-closed, and they are
disjoint, every quotient of an object of `add C` that embeds in `add D` is
zero. Hence partitions `ind A=C⊔D` of this shape are automatically splitting
torsion pairs; the possible `C` are the out-closed sets of the Hom digraph,
and `Spl(A)` is the ideal lattice of the DAG of its strongly connected
components.

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-04-0000-splitting-pairs-theorem.md`
- `threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md`

Dependencies: `qh-bridge:1`

### 67. Interaction diamond

Status: proved/agent; independently verified (Q9 audit)

Statement: The operators generated by `cl_Q` and `cl_S` under composition
and pointwise meet are exactly five: `id<J<P,S<B`.

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-04-0500-geometry-combinations.md`
- `threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md`

Dependencies: `op-invariance:8`

### 68. Traces and relative co-Krein--Milman

Status: proved/agent; independently verified with minor scope repair (Q9
audit)

Statement: The trace of a convex geometry on any subset is a convex
geometry. For nonempty quotient-closed `C`, `coex(C)` is nonempty and
Sub-cogenerates `C`.

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-04-0500-geometry-combinations.md`
- `threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md`

Dependencies: `qh-bridge:1`

### 69. Join geometry

Status: proved/agent; independently verified (Q9 audit)

Statement: The closed sets of the join geometry `L_Q∨L_S` are exactly the
intersections of a quotient-closed and a submodule-closed set; its top
extremes are `proj∪inj`, and join-words always exist. Bipartition words exist iff the Hom
digraph is acyclic (no cycle among distinct indecomposables), and then they
are the linear extensions of the Hom preorder.

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-04-0500-geometry-combinations.md`
- `threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md`

Dependencies: `qh-bridge:1`

### 70. Auslander--Smalø package

Status: proved/agent; the input formula `Hom(X,τY)=0 ⇔ Ext¹(Y,Fac X)=0` is
unverified (known literature, exact source audit pending)

Statement: Input (Auslander--Smalø): `Hom(X,τY)=0 ⇔ Ext¹(Y,Fac X)=0`.
(i) A quotient-closed `C` is a torsion class iff
`Hom(E_C,τE_C)=0`, dually via `τ⁻`. (ii) The relative Ext-projectives
`P(C)` are `τ`-rigid and `tcore(C)=Fac(P(C))` is a torsion class inside `C`;
the extension tower stays quotient-closed and stabilizes at the torsion
closure, with depth `d(C)≤1` iff `C` is torsion, and depth is not bounded by
Sub-side data (for `mod(A/rad)` it equals Loewy length). (iii)
`Ext¹(D,C)=0` iff `Hom(E_C,τY)=0` for all `Y∈D` iff `Hom(τ⁻M,F_D)=0` for
all `M∈C`; only the `Ext¹(Sub-side,Fac-side)` orientation is
cover-reducible.

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-04-0100-torsion-depth-and-tau.md`
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-04-0300-AS-formula-harvest.md`
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-04-0400-mixed-AS-formula.md`

Dependencies: `qh-bridge:1`

### 71. Duality no-go

Status: proved/agent (negative, counterexamples in memos); refuted for the
proposed cover-based `τ̂` formula

Statement: Hom-pairings between `L_Q` and `L_S` collapse to torsion and
torsion-free classes, `τ`-pairings leak (explicit `A_3` counterexamples), and
Ext-pairings round up to maximal rectangles (2 versus 5 on `A_2`); tors/torf
is the unique sharp antitone pairing. The cover-based `τ̂` is not the AIR
torsion-free partner (`A_2`, `T=Fac P_1`: the cover formula gives `∅`, the
truth is `{S_2}`).

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-03-2300-duality-interactions.md`
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-04-0200-tau-hat-resolution.md`
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-04-0400-mixed-AS-formula.md` §3

Dependencies: none

### 72. Supersolvability criterion

Status: proved/agent; independently verified with exact Armstrong input (Q10
audit)

Statement: For any finite convex geometry, the closed-set lattice is
supersolvable iff a minimum-augmentation order exists iff the dependency
digraph `Γ` is acyclic; the minimum-augmentation orders are exactly the
topological orders of `Γ`.

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-04-0700-dependency-criterion-audit.md`
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-04-0800-criterion-proved.md`
- `threads/result-audit/notes/2026-07-11-1620-q10-convex-structure-audit.md`

Dependencies: none

### 73. Left modularity

Status: proved/agent; independently verified with scope repair (Q10 audit)

Statement: A closed set `w` of a finite convex geometry is left-modular iff
no circuit straddles `w` (root outside, a stem inside). Left-modular
elements form a meet-subsemilattice and are exactly the junction-leak-free
elements; splitting pairs are left-modular; dependency cycles obstruct an
all-left-modular maximal chain.

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-04-0900-LM-theorem.md`
- `threads/result-audit/notes/2026-07-11-1620-q10-convex-structure-audit.md`

Dependencies: 66

### 74. Dependency dictionary

Status: proved/agent

Statement: In `L_Q(A)` the circuit roots are the non-projectives;
`Γ_Q⊆TH(A)⊆` Hom digraph; every dependency cycle has a non-local root;
`TH(A)` acyclic implies supersolvable (covering hereditary and Nakayama
algebras), but not conversely (the lollipop is `TH`-cyclic and non-SS).
Non-SS implies Fac-mixed circuits, which imply non-Nakayama, and both
implications are strict (zigzag `A_3` is SS with a non-local `M_{13}`).

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-04-1000-gamma-dictionary.md`

Dependencies: 64, 72

### 75. Lollipop family

Status: verified-computationally, exact scope: QPA/Sage for `r=2,…,12` only;
`r=3` non-SS also by direct left-modular-chain computation

Statement: For `A_r=kQ/(ax,x^r)`, `A_r` has `2r+1` indecomposables,
`(r+1)(r+2)` quotient-closed classes, and rank polynomial
`[r+1]_q[r+2]_q`; for every computed `r≥3` there are dependency cycles, so
`L_Q(A_r)` is not supersolvable, and it is Peck for every computed `r`.

Evidence:

- `results/lollipop_supersolvable_family.md`
- `archive/2026-07-11-structural-reset/agents/codex/2026-06-09-0820-lollipop-nonsupersolvable-peck.md`
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-04-0700-dependency-criterion-audit.md` §3

Dependencies: 72

### 76. Critical circuits and cones

Status: proved/agent

Statement: A junction is critical (Korte--Lovász) iff each stem is not
regenerated after removing the root and hits the root's top irreducibly
through its own top. Via Chalopin--Chepoi--Knauer, `L_Q(A)` is one open cone
intersected with orthants, with at most `crc(A)` facets (Nakayama: the
arc-poset Hasse edges).

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-04-1200-critical-circuits-cones.md`

Dependencies: `qh-bridge:1`

### 77. Tutte polynomial and χ-rigidity

Status: proved/agent

Statement: Let `n=#ind A` and `s` the number of simples. For any antimatroid,
`f(t,z)=Σ_{C closed}t^{|C|}(1+z)^{|C|-#ex C}`. For `L_Q`, `f(t,0)` is the
rank polynomial, `f(t,-1)=(1+t)^s`, and `χ=λ^{n-s}(λ-1)^s` always, so Möbius
data see only `(n,s)`.

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-04-1300-tutte-program.md`

Dependencies: none

### 78. Balance (closed axis)

Status: proved/agent, except that the BAL-3 lollipop dimension step is
verified-computationally for `r=3,4` only; refuted for BAL-2

Statement: If a quiver sink exists, Eppstein's 1/3--2/3 balance holds
(simple projectives lie in no circuit); lollipops (cdim 2, computed
`r=3,4`) and radical-square-zero cyclic Nakayama algebras (height 2) are
balanced; an
automorphism swapping two indecomposables gives exact 1/2. Lollipop ground
truth: 33 words, simples 13/33, projectives 6/11. Cyclic arc posets need not
be 2-dimensional (the cyclic three-vertex radical-square-zero algebra gives
the 3-crown).

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-04-1500-balanced-pairs.md`
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-04-1600-balance-corrections-lollipop.md`
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-04-1700-balance-closeout.md`

Dependencies: none

### 79. Quotient theorem

Status: proved/agent; independently verified (Q10 audit)

Statement: In a finite convex geometry on `E`, all `x`-labeled covers
generate the same congruence; every congruence is the kernel of restriction
to `E\A` for a stable set `A`; `Con(L)` is isomorphic to the lattice of
stable subsets; and `L/θ` is the trace geometry, so quotients of convex
geometries are convex geometries.

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-0000-quotient-theorem.md`
- `threads/result-audit/notes/2026-07-11-1620-q10-convex-structure-audit.md`

Dependencies: none

### 80. Forcing theorem

Status: proved/agent; independently verified (Q10 audit); refuted for
"junction stem implies forcing" (24 of 485 over-predictions)

Statement: Deletion kernels are additive; `a⊢₁z` iff a circuit plus an
isolation condition holds; stable sets are the `⊢₁`-closed sets;
`Con` is the downset lattice of the forcing preorder; singletons never force
(junction purity); forcing is strictly contained in `Γ_Q`, the gap being
isolation. In particular `θ_x≥θ_r` need not hold when `x` stems a junction at
`r` (failures via parallel circuits).

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-0100-forcing-theorem-complete.md`
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-04-2300-congruence-discovery.md` §2
- `threads/result-audit/notes/2026-07-11-1620-q10-convex-structure-audit.md`

Dependencies: 79

### 81. Forcing closed form

Status: proved/agent; independently verified (Q10 audit)

Statement: The minimum launchpad of `a` is its cone boundary `da`, and
`a⊢₁z` iff some circuit `(T,z)` has `a∈T` and `z∉cl((T\a)∪da)`. Hence `Con`
is computable from circuits and cones (for `L_Q`, from trace-top data), and
critical junctions force at every stem.

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1000-forcing-closed-form.md`
- `threads/result-audit/notes/2026-07-11-1620-q10-convex-structure-audit.md`

Dependencies: 80

### 82. Boolean dichotomy

Status: proved/agent; independently verified (Q10 audit)

Statement: For a finite convex geometry, `Con` is Boolean iff the lattice is
distributive iff there are no junctions, and every junction forces.

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-0200-updegree-boolean-dichotomy.md`
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1000-forcing-closed-form.md`
- `threads/result-audit/notes/2026-07-11-1620-q10-convex-structure-audit.md`

Dependencies: 80

### 83. Fringe package

Status: proved/agent

Statement: Every upper cover adds one point. A module `M` lies in the fringe
`O(C)` iff the cone boundary `dM=ind Fac(add M)\{M}` lies in `C` and no
junction fires; `{C:M∈O(C)}≅{D:M∈ex(D)}` for each label; and `C=cl(ex C)`.

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-0200-updegree-boolean-dichotomy.md`

Dependencies: `qh-bridge:1`

### 84. Convex invariants

Status: proved/agent; independently verified with two minor repairs (Q11
audit); refuted for "independence number equals Helly number"

Statement: For `L_Q(A)`, with `s` the number of simples, the Helly number is `s`
(Helly-independent iff pairwise disjoint top supports), the Radon number is
`s+1`, the Carathéodory number is `max(1, maximum circuit-stem size)` (1 iff
distributive), the independence number `α` is the maximum down-degree, and
the convex dimension is the width of the copoint poset (Edelman--Saks). `α`
can exceed the Helly number (`D_4` subspace: `α≥6>s=4`).

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-0300-invariants-package.md`
- `threads/result-audit/notes/2026-07-11-1638-q11-meet-irreducible-invariants-audit.md`

Dependencies: `qh-bridge:1`

### 85. Canonical joins of convex geometries

Status: proved/agent; independently verified (Q10 audit) for Lemma SC,
canonical joins, and SD-join; proved/agent outside that audit for the flag
clause

Statement: No circuit stem lies in `cl({root})`. Every closed set has a
canonical join representation by the cones of its extreme points (for
`L_Q`, cones of split projectives); every convex geometry is
join-semidistributive; the canonical join complex is the independence
complex, and it is flag iff every junction has an echo.

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-0600-cjr-sd-dichotomy.md`
- `threads/result-audit/notes/2026-07-11-1620-q10-convex-structure-audit.md`

Dependencies: none

### 86. SD dichotomy

Status: proved/agent; independently verified (Q10 audit)

Statement: For a finite convex geometry, meet-semidistributive iff
semidistributive iff distributive, and canonical meet representations exist
iff the lattice is distributive.

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-0600-cjr-sd-dichotomy.md`
- `threads/result-audit/notes/2026-07-11-1620-q10-convex-structure-audit.md`

Dependencies: 85

### 87. Copoint bundle and exclusion covers

Status: proved/agent; independently verified (Q11 audit) for the
punctured-cone, MI-fiber, and copoint-count clauses

Statement: Every copoint at `x` contains the punctured cone `cl(x)\{x}`;
`MI(L)=⊔_xCop(x)` with `|Cop(x)|=μ(x)`; minimal meet representations are the
minimal covers of the exclusion hypergraph on `O(C)`, and the meet side is
genuinely non-canonical (a one-junction example has three distinct minimal
representations).

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-0700-copoint-bundle.md`
- `threads/result-audit/notes/2026-07-11-1638-q11-meet-irreducible-invariants-audit.md`

Dependencies: `trace-top-peck:1`

### 88. Meet-irreducibles and fringe presentations of `L_Q`

Status: proved/agent; independently verified (Q11 audit)

Statement: The meet-irreducibles of `L_Q(A)` are the trace-bounded classes
`K(x,H)={M:τ_M(x)≤H}` with `H` a coatom of `Λ_x`, equivalently kernel
classes of `Hom(-,π)` (object-perpendiculars and torsion classes for simple
`x`; only map-perpendiculars otherwise). Every `C` has the canonical fringe
presentation `C=⋂_{x∈O(C)}K(x,τ_C(x))`, and the factor at `x` is droppable
iff `x` contributes to another fringe top over `C`.

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-0800-mi-characterization.md`
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1800-audit-and-reconstruction.md`
- `threads/result-audit/notes/2026-07-11-1638-q11-meet-irreducible-invariants-audit.md`

Dependencies: 87, `trace-top-peck:1`

### 89. Support envelopes

Status: proved/agent; machine-verified on the zigzag example

Statement: Support envelopes `SK(x,T)` are torsion classes, hence lie in
`T_E` for every exact structure; if `x∈cl_E(U)` then `S_U(x)⊇hsupp(x)`.
This is multiplicity-blind and does not yield SP Lemma B.

Evidence:

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-0900-support-envelopes.md`
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1800-audit-and-reconstruction.md`

Dependencies: none

## Minimum-partner image, branch coordinates and parity

### 90. Intrinsic test for the image of φ

Status: proved/agent

Statement: For F in L_S let E=ind F, B=ind(F∩Gen D(F)), with D(F)
as in Claim 34. For S⊆E let q(S) be all members of E that are proper
quotients of members of S and put b(S)=ind(F∩Gen(B∪q(S))).
Then F∈im φ iff some S avoids b(S) and b(S)⊆Cogen S.
For finite E this gives a terminating test inside F, with a first
half recoverable from a witness.

Evidence: [Internal obstruction test](notes/2026-12-31-181510-internal-obstructions-for-the-minimum-partner-image.md).

Dependencies: 34, 36

### 91. Prime-root tests on proper quotients and a rank-two tube

Status: proved/agent

Statement: In Claim 58, for each indecomposable proper quotient Y of X
in q form L_Y=r_B(X)∩⋂_{h:X→Y}ker h. The intersection of the nonzero
L_Y inside r_B(X) is nonzero exactly for prime p_X, and then equals K_X.
For any simple S⊆K_X and Y∈q, p_X⊆Cogen(B∪{Y}) iff some X→Y is nonzero
on S. In the specified rank-two tube of 1→2→3, 1→3, the hull of one
ray gives a directed prime order without greatest member, while the
hull of both rays gives a nondirected order.

Evidence: [Kernel tests and tube](notes/2026-12-31-181644-persistent-kernels-and-prime-roots-on-a-rank-two-tube.md).

Dependencies: 58, 60, 61

### 92. Fixed-first-half geometry for the D₄ hub source

Status: proved/agent

Statement: For any field and hub-source D₄, in the cogeneration test
each rooted thin star with nonempty leaf set J requires selected
substars covering J, or the highest root with |J|≥2. The highest root
requires itself or all three singleton stars. A leaf simple requires
its leaf in a selected support and the hub simple requires itself.
Together with trace and the compulsory base these tests determine every
fixed-first-half partner geometry, circuit and cover addition. Dually
for the hub sink.

Evidence: [Branch formulas](notes/2026-12-31-181731-d4-source-fixed-half-geometry-by-leaf-subsets.md).

Dependencies: 33, 34, 35, 56

### 93. Middle parity by local elimination

Status: proved/agent

Statement: For representation-finite A over any field, H_A(−1) is
computed by eliminating t,f membership bits in decreasing module length
with the proper-subquotient signed moments of §1. For a radical-square-zero
quiver algebra it equals ∑_S (−1)^|S| μ(Qˢ[S⁺∪S⁻]) over vertex subsets,
where μ is the full Boolean coefficient of the nonsimple sum on the
induced separated graph. For the doubled radical-square-zero A₃ the
value is zero over every field.

Evidence: [Recursion and separated components, §§1–4](notes/2026-12-31-182052-middle-parity-by-proper-subquotients-and-four-vertex-counterexample.md).

Dependencies: 34

### 94. Middle parity does not characterize the reduction class

Status: refuted

Statement: The converse to Claim 62 at −1 fails over every field. The
connected radical-square-zero algebra on arrows 1→2, 2→3, 3→2, 3→4,
4→3, 4→1 is representation-finite and has H_A(−1)=1 but admits no
reduction move.

Evidence: [Hand counterexample, §4](notes/2026-12-31-182052-middle-parity-by-proper-subquotients-and-four-vertex-counterexample.md).

Dependencies: 62, 93
