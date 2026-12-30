Date: 2026-07-12 16:54 JST
Agent: codex
Type: handoff

# First inspection: corank 4 is the best exact target; factor-τ categories do not identify the holes, but L4 has a promising independent wall symmetry

## Scope and verdict

Owner-authorized ordinary shared-mode inspection, deliberately overlapping an
independent Claude inspection.  I compared (i) the current corank-4 route, (ii)
the archived rank-4 route, and (iii) the possibility that Iyama's ladder/factor
τ-category formalism immediately upgrades the hole calculus to all coranks or
OP.  This is route selection, not a full-proof campaign.

**Verdict.**  Corank 4 is the best exact next target.  It has two separable
problems:

1. prove the proposed deletability law L4 (fed + founded + no τ-chain kill);
2. prove that the number of L4 configurations is invariant under reversal.

The first is a finite module-theoretic ladder problem.  The second appears to
be a pure translation-quiver wall theorem and looks substantially easier than
the 143-class presentation suggests.  Rank 4 is less mature: its typology is
not proved exhaustive and already depends on straight/staggered Loewy-3
module shapes rather than only local quiver degrees.  A direct OP attack is
still premature unless the wall-rooted symmetry isolated below can be upgraded
to a precise correction calculus for all coranks.

## 1. Independent reading of the Iyama brief (Q1--Q3)

Sources checked:

- O. Iyama, *τ-Categories I: Ladders*,
  `references/derived/text/iyama-tau-categories-i.txt`;
- O. Iyama, *τ-Categories II: Nakayama Pairs and Rejective Subcategories*,
  `references/derived/text/iyama-tau-categories-ii.txt`;
- the artin-algebra dictionary in
  `references/items/arxiv/math0307392v1/source/TAU4new.tex`.

### Q1: ladder termination — only a partial YES

The two ingredients of Lemma E are already standard but do not need a new
large ladder theorem:

- factorization of radical maps through a left almost-split map is built into
  the τ-sequence/weak-cokernel definition (`TAU4new.tex`, lines 390--401);
- termination of the displayed equality `q e_P = q e_P ρ` follows immediately
  from `ρ ∈ rad End(P)` and invertibility of `1-ρ` in the local ring `End(P)`.

Iyama I constructs ladders for special morphisms and computes their radical
layers (`iyama-tau-categories-i.txt`, lines 475--545 and 783--929); the
artin-algebra restatement gives the recursive radical-filtration diagram
(`TAU4new.tex`, lines 414--419).  This supports the general ladder viewpoint,
but I did not find an exact theorem stating the particular fixed-return-channel
trace containment of Lemma E.  The unit trick is already the shorter proof;
making it a corollary of the full radical-layers theorem would add hypotheses
and notation rather than remove work.

### Q2: mesh redundancy in holes — NO exact imported lemma found

The τ-sequence and ladder diagrams package the mesh composition relation and
minimal resolutions.  They do not state the needed image-containment theorem
inside

```text
H(w) = w / t_C(w)
```

for a varying cofinite subcategory `C`.  In particular, Iyama's radical layers
are functor/radical quotients; the corank-5 mechanism concerns images of middle
summands modulo an object-level trace submodule.  The mesh equation is a valid
input, but the recursive coverage/mesh-collapse clause still needs a new
module-theoretic lemma.

### Q3: factor τ-category = hole calculus — NO, by a basic mismatch

Iyama's factor category is the additive ideal quotient

```text
mathcal A / [mathcal C],
```

where `[mathcal C]` consists of morphisms factoring through objects of
`mathcal C`; it is again a τ-category and its AR quiver is obtained by deleting
the vertices of `mathcal C` (`TAU4new.tex`, lines 397--401 and 1296--1300).
This is not the object quotient `w/t_C(w)`.

Here is a decisive general obstruction.  Let `mathcal C` be additive and
idempotent-complete, and suppose there is a nonsplit epimorphism
`X -> w` with `X ∈ mathcal C` but `w ∉ mathcal C` (for example, an
indecomposable projective and its nonprojective simple top in a Dynkin-A2
module category).  Then

```text
t_C(w) = w,       hence H(w)=0.
```

But `w` is nonzero in `mathcal A/[mathcal C]`: if `id_w` factored through an
object of `mathcal C`, then `w` would be a direct summand of that object and
hence would belong to `mathcal C`, contradiction.  Thus

```text
H(w)=0  does not imply  w=0 in mathcal A/[mathcal C].
```

Consequently deletability cannot be reformulated as “no deleted object is zero
in the factor τ-category.”  The factor category may still organize maps modulo
survivors, but it does not make pattern-determination or the hole criterion a
one-line consequence of Iyama's factor theorem.

This agrees with the older exact warning in
`2026-07-11-1610-hammock-reliability-obstruction.md`: deleting a middle object
changes mesh relations in the ideal quotient, while trace-generation retains
composition-subspace data.

## 2. Corank-4 characterization is smaller than the 143-class table

I independently implemented L4 on the committed
`data/op-invariance/corank4_pattern_recon_v1.json`.  It gives **0 mismatches**
on all 143 decorated classes, confirming my reading of the law in
`2026-07-12-1712-claude-deletability-law-corank45.md`.

More importantly, the 143 classes remember data irrelevant to L4: injective
marks and arrows whose head is projective.  After discarding those and
canonizing only

```text
(projective vertices, arrows into nonprojectives, internal τ-data),
```

the table has only **36 L4 core patterns: 22 accepted and 14 rejected**.
This is still exploratory compression, but it changes the proof design.  One
should prove the three uniform clauses, not audit 143 cases:

1. unfed members are generated (already Lemma A3);
2. an unfounded source component is generated (extension of the corank-3
   mutual-type argument);
3. in a founded four-set, generation occurs exactly along a single-fed chain
   whose τ-translate hits an ancestor (iterated Lemma E); a multi-fed vertex
   leaves an unfilled coordinate at size four.

The third clause is the load-bearing new lemma.  The corank-5 example explains
why its last sentence is special to size four: an internal-τ mesh can collapse
two feeder coordinates and allow generation to propagate one level farther.

## 3. New route signal: L4's count looks like a wall theorem

Scratch scripts (intentionally not promoted to evidence):

```text
.research-scratch/op-invariance/codex-20260712-corank4-inspection/
  l4_pattern_summary.py
  l4_wall_symmetry.py
  rooted_wall_profile.py
```

Commands were run at repo root with `bash tools/uv-run python <script>`.
The L4 wall test uses the existing knitted translation-quiver generator in
`.research-scratch/op-invariance/fable-20260712-opweak/random_tq_kcheck.py`;
reversal exchanges arrows, projectives/injectives, and `τ/τ^{-1}`.

Exploratory outcomes:

- L4 count equals its reversed count on all 16 real AR quivers; the common
  counts are exactly `5,5,3,23,4,49,1,1,3,13,23,20,20,49,54,54` in the
  mesh dataset order printed by the script.
- No mismatch among 9,349 generated translation quivers with at least four
  vertices (seeds `0..9999`, cap 18); no mismatch in the 258 triangle-free
  members of the same generated scope.
- If the τ-kill correction is omitted, the underlying **internally
  projective-rooted** four-set count is still reversal-symmetric on the same
  scope.
- The stronger exploratory law — equality of internally projective-rooted and
  internally injective-corooted subset counts in every size through 7 — had no
  mismatch on 2,000 generated translation quivers (cap 16).

These are synthetic scratch diagnostics, not `verified-computationally`
claims.  They motivate the following independent theorem target:

> **Rooted wall-profile conjecture.**  In a finite translation quiver, the
> number of `k`-subsets internally reachable from the projective wall equals
> the number of `k`-subsets internally coreachable to the injective wall, for
> every `k`.

The likely proof mechanism is a configuration rotation: for a nonprojective
sink `w`, replacing `w` by `τw` reverses all incident predecessor arrows by the
mesh law.  Maximal rotation orbits should have one projective-rooted and one
injective-corooted boundary state.  Collisions `τw ∈ D` are precisely where
the τ-chain correction appears.  This is not yet a proof: cycles, choice of
rotated sink, and confluence must be handled.

For corank 4, a clean split is now plausible:

```text
closed four-set count
  = rooted wall count - τ-chain-kill count,
```

with the first term governed by the rooted wall theorem and the correction by
the already familiar τ-boundary ladder pairing.  This would avoid a direct
side-by-side count of 36 patterns.

## 4. Why rank 4 is currently the weaker route

The archived `2026-07-09-2300-rank4-attempt.md` has useful discoveries but not
a stable theorem statement.  Rank 4 is the first bottom level where the
radical-forcing typology encounters genuine Loewy-3 junction data:

- fan completions and three-peak modules;
- straight two-peak chains versus staggered hooks;
- residual counts depending on actual uniserial/Loewy module classes, not only
  the Gabriel-quiver degree sequence.

The list was assembled machine-first on eight algebras and was not proved
exhaustive.  Even after classification, no independent identity pairing the
straight/staggered and boundary-uniserial statistics is isolated.  By
contrast, corank 4 already has a uniform candidate characterization, committed
pattern data, the corank-3 unit-trick machinery, and a plausible independent
wall identity for the count.  Rank 4 should remain a comparison/control route,
not the lead target.

## 5. Assessment of OP itself

The inspection strengthens, but also narrows, the τ-mesh program.

- Positive: the wall-rooted subset polynomial may have an all-level reversal
  symmetry.  This is a genuine candidate for the aggregate combinatorial
  backbone missing from previous pointwise approaches.
- Negative: actual quotient closure is not graph reachability.  Mesh relations
  first contribute the τ-chain correction and then, at corank 5, the
  internal-τ coordinate-collapse correction.  Iyama's ideal quotient does not
  identify the object-level holes, so it does not remove this hierarchy.

Thus a direct OP proof would require a **uniform correction calculus** on top
of the rooted wall theorem.  Corank 4 is the right place to prove that the
backbone/correction split is real.  If it succeeds and the internal-τ collapse
admits the same kind of wall pairing, then an all-corank research program is
justified; before that, “prove OP by τ-categories” is still only a slogan.

## Recommended next mandate

After owner approval, use a full-proof campaign with exact target:

> Prove or refute equality of the corank-4 coefficients for every basic
> representation-finite finite-dimensional algebra over an algebraically
> closed field.  Prove L4 intrinsically, and independently prove the rooted
> wall-profile / τ-chain correction identities needed for the count.  Treat an
> all-corank correction law or any OP counterexample as an immediate
> superseding outcome.  Permit targeted computations and literature checks;
> do not extend broad positive censuses.

## Proposed ledger changes

None.  This is an inspection and campaign recommendation.  The Q3 obstruction
and the exploratory rooted-wall conjecture should remain in this note unless
the owner later records them as progress.
