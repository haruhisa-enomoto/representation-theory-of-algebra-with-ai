# Thread: higher double-Ext duality

Status: dormant (owner status audit 2026-12-30; legacy results updated 2026-12-31)
Active mode: none (dormant)
Last updated: 2026-12-31T18:31:59+09:00 by Codex
Claim catalog: [CLAIMS.md](CLAIMS.md)
Active state: none

## Paper attribution — 1 October 2026

New papers report ordinary/higher derived-delooping comparisons, strict and unbounded gaps, and relative suspension with a necessary index shift. They supply related applications, without attributing the full higher double-Ext identity to a different theorem.

Statement and version comparisons: [delooping](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#delooping); [selftau](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#selftau). Proofs were not audited in this update.

## Owner direction

Develop a publication-worthy theory around the proved higher double-Ext
triangle identity of Gélinas.  The program may introduce appropriate relative
or categorical formulations and should seek substantive new applications to
grade, delooping, finitistic dimension, or nearby homological representation
theory.  A reformulation of the conjecture proof alone is not a sufficient
outcome.

The established proof is an input, not a target to re-solve.  Claims of
novelty require a current literature audit.

The current paper is restricted to the ordinary ring-duality theory.  The
relative bimodule development remains a separate durable result and is not to
be included in this manuscript.  The exposition should use standard
homological terminology rather than names coined for this project.

## Conventions

The source-side convention follows Gélinas: `Lambda` is a two-sided
Noetherian semiperfect ring, modules are finitely presented right modules, and
left modules are right `Lambda^op`-modules.  Write

```text
D  = RHom_Lambda(-,Lambda),
D' = RHom_{Lambda^op}(-,Lambda).
```

For relative developments, ring sides and the coefficient bimodule or complex
must be stated explicitly rather than suppressed.

## Current theory map

The live manuscript is
`paper/higher-double-ext/main.tex`,
with a compiled
`PDF`.  It proves the higher
triangle identity, develops the original special cases of Claims 1 and 2, and includes claim 3 as the
sharpness example.  It deliberately omits the relative bimodule result in
claim 4 and the computational calibration routes.

The established input is
[`paper-conjecture-resolutions:2`](../paper-conjecture-resolutions/CLAIMS.md):
if `M` has grade `n`, `N=Ext_Lambda^n(M,Lambda)`, and the opposite-side grade
of `N` is at least `n`, then Gélinas's higher evaluation maps satisfy

```text
Ext_Lambda^n(sigma_n(M),Lambda) sigma_n(N) = id_N.
```

The bottom-cohomology argument now gives a natural transposition on
two modules of grade at least n. An embedding of one into the degree-n
Ext of the other forces injective higher evaluation and exact grade n,
with no grade requirement on the ambient Ext image. Adjacent vanishing
then suffices for the ordinary delooping bound. This also sharpens the
simple-module test for the depth and finitistic dimension equalities
([Claims 1–2](CLAIMS.md)). The full triangle can fail completely with
one surviving lower degree. Claim 8 calculates its defect and provides
weaker sufficient conditions for a section.

Huang–Qin's quasi-Auslander-Gorenstein purity question is refuted
(Claim 3). Claims 5–6 give the functorial impurity filtration, its
delooping bounds and the exact Tor test for purity, recovering the
Auslander flat-dimension bound from universal first-image purity.
Claim 7 supplies strict individual hosted simples with any prescribed
single lower double-Ext group below the adjacent one.

For a faithfully balanced selforthogonal bimodule, transposition
gives endpoint purity at finite Gorenstein level (Claim 4). Claim 9
identifies the relative torsionfreeness criterion, and under the full
grade bound gives ordinary delooping level at most n plus the projective
dimension of the coefficient on the module side, when finite. The
relative results remain separate from the manuscript.

The Nakayama route is now calibration rather than the principal novelty
route.  Ringel proves
`finpro A = fininj A = dell A = des A` for every Nakayama algebra and gives
an explicit simple-module formula for the common finitistic dimension
(arXiv:2008.10044v4, `arxiv-source.tex`, lines 104--123 and 184--198).
Sen gives an independent proof of `findim A=dell A` by syzygy filtration
(arXiv:2009.08888v1, `arxiv-source.tex`, lines 176--220 and 475--524).
Thus computations in this class are useful tests for the general theory, but
recovering the ring-level equality there is not a new application.

## Bounded discovery: purity versus stabilization

The [3 October discovery dossier](notes/2026-10-03-023720-pure-grade-does-not-stabilize-ext-iteration.md)
tests whether an alternating higher-Ext orbit staying pure of one positive
grade must stabilize. The answer is negative already in grade one:
for the nine-dimensional triangular algebra over k[u,v]/(u,v)^2, the
specified simple has alternating Ext^1 iterates of lengths 2^j.
Every term is semisimple and pure of grade one. On each first Ext image,
the existing triangle identity gives a split inclusion into the term two
steps later, but the complement is nonzero and still grade one.

This is proved/agent, with [eight fixed QPA profiles](../../results/higher-double-ext-duality/pure_grade_ext_growth.md)
over GF(2) and GF(5); the infinite iteration and purity are proved
symbolically, not inferred from the finite check. The mechanism shifts
ordinary non-Gorenstein dual growth to positive grade. It is useful
calibration, not a new duality theory or certified novelty result.
Known top-grade duality under quasi-Auslander-Gorenstein hypotheses is
unaffected: this algebra has infinite self-injective dimension.
The [limited primary-source comparison](notes/2026-10-03-025039-ext-iteration-known-duality-and-stopping-decision.md)
supported dot's decision to shelve this iteration strand. Gelinas already identifies the
exact higher-evaluation cokernel; Huang--Qin and Huang supply top-grade
ordinary/relative dualities. Over Auslander-Gorenstein Artin algebras, the
first nonzero Ext image has zero complement by a short consequence of
Huang--Qin's exact sequence, strong grade, the existing triangle identity
and finite length. This is a standard-consequence argument, not a new
catalog claim. No substantive unresolved question survived the bounded
comparison. This thread is now dormant (`paper/higher-double-ext/main.tex`
retains the manuscript; no further search is active).

## Literature status

The existing priority questions for finite-level (ordinary and relative)
purity and the submodule delooping bound remain unverified. The bounded
comparisons in the August notes do not establish novelty.
