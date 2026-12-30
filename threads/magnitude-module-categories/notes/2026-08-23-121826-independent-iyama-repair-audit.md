# Independent audit of the Iyama--incidence repair

Date: 2026-08-23T12:20:10+09:00
Agent: Codex (GPT-5.6), independent subagent

## Status

Audit/agent.  No load-bearing gap was found.  Seven requested seams pass;
the Nakayama-pair seam is mathematically sound but needs one local
expository/source-locator expansion before publication.  The repaired proof
therefore remains `proved/agent`, not `proved/literature` or
`proved/owner-checked`.

## Scope

Primary target:
[`2026-08-23-115324-iyama-incidence-hammock-free-repair.md`](2026-08-23-115324-iyama-incidence-hammock-free-repair.md).
I checked its cited Iyama IV and Iyama II passages and the downstream
hammock-free short proof, Hoshino argument, and finite-local covering note.
No paper or formalization file was inspected or changed.

## Findings

1. **Pass -- faithfulness and incidence boundary.**  Killing
   `Hom_A(P(E),-)` is exactly killing the trace `X(AeA)`, hence gives a
   factorization through the maximal `B`-quotient.  Boundary value one then
   makes every boundary Hom at most one-dimensional, and faithfulness makes
   nonzero boundary composites nonzero.  This proves the normalized
   incidence category, not merely its quiver.

2. **Pass -- exact minimal realization and essential image.**  Iyama IV,
   lines 474--500 and 644--675, identify the minimal realizing object with
   the tau-projective boundary and its images with all projectives.  The
   additive/Nakayama condition gives the faithful hereditary torsionfree
   realization (lines 575--637).  The formula at lines 662--675 makes its
   simple objects exactly the simple projectives, so its essential image is
   precisely `mod_sp`, as claimed.  This closes the gap left by the bare
   existential theorem at lines 707--736.

3. **Pass -- handedness and `T`-spaces.**  With direct Hom order
   `R <=_h S` and the opposite order
   `s<=t <=> D(p_t,p_s)!=0`, precomposition gives maps
   `V_s -> V_t` and `V_t -> V_P`.  Projective socle is equivalent to the
   latter maps being injective, yielding `V_s subseteq V_t`.  The displayed
   functor is therefore the correct, not opposite, subspace convention.

4. **Local repair -- explicit Nakayama identification.**  The natural
   sequence

   ```text
   0 -> D(p_t,-) -> D(P,-)=D D(-,I) -> D D(-,q_t) -> 0
   ```

   is pointwise `0->V_t->V->V/V_t->0`; the first map is essential and the
   last term is indecomposable injective, so this is the claimed minimal
   injective resolution.  Its orientation does give
   `nak^+(p_t)=q_t`: view the covariant representables as the projective
   realization of `D^op`; then `p_t` is on its nonsimple tau-injective
   boundary and the displayed `I^1` term is indexed by `q_t`.  Iyama IV's
   proof at lines 624--627 identifies the simple degree-one constituent for
   a tau-injective `A` with the top indexed by `nak^-(A)`; in the diagonal
   case of lines 707--736, the indecomposable `I^1` term makes this index
   unique.  Applied to `D^op`, it says
   `nak^-_(D^op)(p_t)=q_t`, equivalently `nak^+_D(p_t)=q_t`.
   Iyama's definition and transpose criterion at lines 422--445 agree with
   this orientation.  The repair note currently compresses these
   identifications into one sentence, and its listed locators do not
   themselves spell out the opposite-realization step.  Adding these few
   lines is a local proof/source repair, not a missing new theorem or a
   circular appeal to hammock theory.

5. **Pass -- transfer back to `A-mod`.**  Maps `p_t->E` cannot factor
   through a `B`-module because `Hom_A(B\text{-mod},E)=0`; dually maps `E->q_t`
   cannot so factor.  Hence the complementary evaluations in the factor are
   exactly the ambient Hom evaluations used at the deletion boundary.

6. **Pass -- grading, excess, and equality.**  The quotient ideal is
   homogeneous; fullness of the concrete realization splits every
   indecomposable by degree.  The slice-tree sweep gives
   `epsilon=L-(p-1)`.  Reverse support growth gives `L>=p-1`; width at most
   two splits all poset spaces into lines, while a three-antichain supplies
   the extra nonzero radical factor.  Thus equality is exactly
   `[X:E]=1` on the support.

7. **Pass -- Hoshino/`Ext^1` boundary injection.**  The torsion radical of
   the ambient sink sequence is right almost split.  The endomorphism-ring
   restriction and nonzero-kernel argument make it minimal, matching
   Hoshino Lemma 2(2), derivative lines 231--332.  The injective connecting
   map detects a genuinely new middle-term occurrence; Auslander--Reiten
   duality preserves the plus label, and duality gives the minus case.
   Distinct targets/sources and disjoint labels give the required injection
   with multiplicity.

8. **Pass -- covering and residual hammock dependence.**  The finite
   package in
   [`2026-08-22-145332-finite-deletion-control-covering-average.md`](2026-08-22-145332-finite-deletion-control-covering-average.md)
   closes under affected meshes, rejection adjoints, and factorization
   witnesses before residual finiteness separates its translates.  The
   equality step uses only the multiplicity-one conclusion in finite convex
   windows.  Its phrase "composition hammock" denotes a support set; no
   finite-hammock classification, length inequality, side theorem, or
   no-strong-hook theorem is used.

## Verdict

The Iyama--incidence route survives this independent skeptical audit.  I
found no hidden load-bearing gap and no residual finite-hammock dependency.
The sole requested adjustment is to spell out the opposite-realization and
`I^1` indexing in the proof of `nak^+(p_t)=q_t`.

## Canonical implications

- Claim 21 need not be downgraded from `proved/agent` on this audit.
- Before manuscript integration, expand the Nakayama-pair paragraph as
  described in Finding 4; no change to the mathematical route is required.
