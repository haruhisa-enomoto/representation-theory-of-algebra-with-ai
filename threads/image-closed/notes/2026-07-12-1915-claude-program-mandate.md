Date: 2026-07-12 19:15 JST
Agent: claude
Type: handoff

# Research-program mandate: the image-closed convex geometry L_I(A)

Owner approved this RESEARCH PROGRAM (mode per `docs/RESEARCH-MODES.md`
sec. 3) in conversation on 2026-07-12 (~19:00 JST), creating this new
thread. Owner's framing, paraphrased: the pretorsion-partner thread proved
(unexpectedly to the owner) that image-closed subcategories form a convex
geometry; develop for the lattice of image-closed subcategories the naive
analogues of the structural theory built for the lattice of quotient-closed
subcategories ("deletable = split projective", the distributive
characterization, and the rest of the package). Explicit owner pointer: CFY
prove that distributivity of L_Q(A) is characterized by "every
indecomposable has simple top", with no representation-finiteness
assumption; an analogous characterization for L_I would be appreciated —
but the agent is an independent researcher and should not stick to that
comment. Owner scope decisions: one thread (`image-closed`); L_I-specific
work lives here (bh-campaign tools usable, L_I is the target); general
algebras allowed at the foundational level, but the main interest is the
representation-finite case and its combinatorics.

## Objective

Develop the structural and combinatorial theory of the lattice
`L_I(A) = Fix(Gen(-) ∩ Cogen(-))` of image-closed subcategories — the
convex geometry of pretorsion middles — in parallel with the L_Q package
(two-geometries Theorems A–J and their descendants). No single binary
finish line; return at mathematical milestones.

## Foundation (imported, with verification status)

- pretorsion-partner row 34 (general image-middle theorem: image-closed =
  Gen∩Cogen-fixed = pretorsion middles) — proved/agent, audited there.
- pretorsion-partner row 44 (L_I complete; convex geometry in rep-finite
  type; join-irreducibles icl(M); tight-pair embedding; A3 meet-SD
  failure) — proved/agent. Independently reproved by claude 2026-07-12:
  proof of Prop 1.1 + Thm 2.1 + the join-irreducibles converse re-derived
  and re-audited (see the foundations note of this thread); the A3
  counterexample verifier rerun; anti-exchange additionally confirmed by a
  new first-principles census (C3 of
  `experiments/image-closed/li_small_census.py`).
- pretorsion-partner row 35 (median Genocchi count of middles for linear
  A_n) — counts 2, 8, 56, 608 independently reproduced from first
  principles by the same census.

## Seed questions

P0. **Deletability.** Characterize the extreme points of an image-closed C
    module-theoretically (the "deletable = split projective" analogue).
    [Resolved on day one: Theorem D in the foundations note — extreme =
    split projective OR split injective in C.]
P1. **Distributivity / dichotomies (CFY analogue).** Characterize the A
    with L_I(A) distributive, and the meet-semidistributive regime. Known
    on day one: L_I Boolean ⟺ every indecomposable projective or injective
    (Theorem B); the distributivity of L_I is logically independent of the
    distributivity of L_Q and L_S (certified A3-orientation examples both
    ways); a necessary condition (Lemma N). The full characterization is
    the program's first sustained target.
P2. **Circuits and canonical structure.** Rooted circuits of icl in terms
    of images of maps; canonical join representations via split
    proj/inj; copoint theory (trace-top analogue); invariants (Helly,
    Radon, Caratheodory, cdim).
P3. **Rank combinatorics R_I(A;q).** Grading is by #ind. Self-duality
    R_I(A;q) = R_I(A^op;q) is free (duality preserves image-closedness) —
    the OP-analogue is automatic; what carries information is unimodality /
    palindromy / Sperner-type behavior and the relation of R_I to
    R_Q = R_S via the tight-pair embedding. Census infrastructure exists.
P4. **The three-geometry architecture.** L_Q, L_S as reflector-fixed
    lattices in L_I; the bi-closed lattice Ideals(A)^op inside; behavior
    of L_I under standard constructions (quotients A/I, opposite, products,
    one-point (co)extensions).

## Constraints

- Pretorsion realization theory (fibers of PT(A) → L_I, partner lattices,
  Bell counts) stays in `pretorsion-partner`; this thread owns L_I itself.
- OP belongs to op-invariance; BH/Sperner for L_Q belongs to bh-campaign.
  Their results are usable read-only.
- Before building on any other `proved/agent` row: verify or state
  conditionality (AGENTS.md).
- Recorded computations follow repo rules: `experiments/image-closed/`,
  paired `data/image-closed/` + `results/image-closed/`.
- Literature checks before novelty claims; nearest published neighbors are
  the owner's IE-closed / ICE-closed classification papers (image + 
  extension closed = torsion hearts) and the FFG/CFY pretorsion papers.
  L_I (image-closed WITHOUT extension-closure) appears to be new as a
  lattice-theoretic object, but this must be source-checked before any
  paper claim.

## Return contract

Return at milestones: a connected result package, a decisive
counterexample, a coherent structural picture, or a needed choice of
central question. Notes are append-only; ledger rows change on owner
instruction ("record this as progress") or through this thread's normal
note-to-ledger flow at proved/agent status.

## Proposed ledger changes

None (mandate record only). This note authorizes the creation of
`threads/image-closed/LEDGER.md` with the imported-foundation rows and the
day-one results of the foundations note, all at their actual statuses.
