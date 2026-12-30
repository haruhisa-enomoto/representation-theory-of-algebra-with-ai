# Thread: higher double-Ext duality

Status: dormant (owner status audit 2026-12-30; last work 2026-10-03)
Active mode: none (dormant)
Last updated: 2026-10-03T03:04:50+09:00 by Codex (iteration strand shelved by dot)
Claim catalog: inline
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
triangle identity, develops claims 1 and 2 below, and includes claim 3 as the
sharpness example.  It deliberately omits the relative bimodule result in
claim 4 and the computational calibration routes.

The established input is
[`paper-conjecture-resolutions:2`](../paper-conjecture-resolutions/CLAIMS.md):
if `M` has grade `n`, `N=Ext_Lambda^n(M,Lambda)`, and the opposite-side grade
of `N` is at least `n`, then Gélinas's higher evaluation maps satisfy

```text
Ext_Lambda^n(sigma_n(M),Lambda) sigma_n(N) = id_N.
```

The proof identifies both higher evaluations with bottom-cohomology edge maps
for the contravariant derived adjunction `(D,D')`; the equation is the
degree-`n` shadow of its triangle identity.  This has three immediate pieces of
unused leverage:

1. the mechanism exists for more general dualizing bimodules and complexes;
2. the identity makes the first Ext image a functorial retract of its third
   iterate and forces exact grade, not merely a nonzero higher evaluation; and
3. the same retraction can detect injectivity of the first evaluation through
   maps induced from simple submodules, which can feed Gélinas's higher
   Auslander--Bridger delooping criterion.

No broader novelty claim has yet been made for these directions.

The first developed consequence is an Ext-host principle.  Naturality of
the higher evaluation transfers the split monomorphism on
`Ext^n(M,Lambda)` to every submodule whose grade is at least `n`.  This
forces exact grade and, after only the adjacent double-Ext vanishing, gives
a module-level delooping bound.  Over an `n`-Gorenstein ring, Auslander's
strong-grade conditions make these hypotheses automatic for every nonzero
submodule of a first nonzero degree-`n` Ext module.

The finite-level strong-grade hypothesis is sharp.  Huang--Qin's own
three-vertex hereditary example is two-sided quasi
Auslander-Gorenstein but has a grade-one simple `S` for which
`Ext^1(S,Lambda)` contains a grade-zero simple submodule.  This negatively
answers their unnumbered purity question and shows that the grade-`n-1`
defect permitted by quasi-Gorensteinness is genuine.

The mechanism is relative: for a faithfully balanced selforthogonal
`Lambda`--`Gamma` bimodule `U`, the two contravariant derived Hom functors
have the same triangle identity.  The resulting degree-`n` relative
evaluation makes every nonzero submodule of `Ext_Lambda^n(M,U)` have exact
`U`-grade `n` when `U` is an `n`-Gorenstein bimodule.  This supplies a
finite-level endpoint purity theorem complementary to Huang's preservation
of monomorphisms in degrees below `n`.  Huang's Lemma 2.2 already forces
the whole nonzero Ext module to have exact `U`-grade `n`; the new content is
that every one of its nonzero submodules also has exact grade `n`, together
with the canonical monomorphism supplied by relative higher evaluation.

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

## Current opportunities

- Determine whether the relative endpoint-purity theorem has appeared under
  another formulation in semidualizing or Wakamatsu-tilting theory, and seek
  a relative torsionfreeness/delooping interpretation.
- Determine whether finite-level purity of `Ext^n(M,Lambda)` under the
  `n`-Gorenstein hypothesis has appeared explicitly in the literature; the
  uniform bound `dell(L) <= n` for all its nonzero submodules is the stronger
  current statement.
- Classify or control the grade-`n-1` impurity layer over quasi
  Auslander-Gorenstein rings.  Its existence is now witnessed at `n=1`; a
  functorial description may extend the higher triangle theory beyond the
  strong-grade regime.
- Find a strict hosted-simple example where the adjacent obstruction vanishes
  but a lower double-Ext group does not.  Small Nakayama and ordered
  quadratic-monomial strata, as well as all four-vertex loopless
  radical-square-zero quivers with source modules of length at most two, were
  negative and are calibration data only.
- Compute the defect of the triangle identity when only part of
  `Ext^{<n}(Ext^n(M,Lambda),Lambda)` vanishes.  A useful defect factorization
  could weaken the grade hypotheses in existing finitistic-dimension criteria.

## Durable claims

### 1. Ext hosts force finite-level delooping purity

Status: proved/agent

Statement: Let `Lambda` be a two-sided Noetherian semiperfect ring, let
`n >= 1`, let `M` be a finitely presented right module of grade `n`, and put
`N=Ext_Lambda^n(M,Lambda)`.  Assume `grade_{Lambda^op}N >= n`.  If a
nonzero finitely presented left module `L` embeds in `N` and has
`grade_{Lambda^op}L >= n`, then its higher evaluation is injective and
`grade_{Lambda^op}L=n`.  If additionally

```text
Ext_Lambda^{n-1}(Ext_{Lambda^op}^n(L,Lambda),Lambda)=0,
```

then `dell_{Lambda^op}L <= n`.  Consequently, over an `n`-Gorenstein
ring every nonzero submodule `L` of the first nonzero Ext module
`Ext_Lambda^n(M,Lambda)` has grade exactly `n` and delooping level at most
`n`.

Evidence:

- [`2026-08-07-085757-ext-host-delooping-purity.md`](notes/2026-08-07-085757-ext-host-delooping-purity.md)

Dependencies:

- [`paper-conjecture-resolutions:2`](../paper-conjecture-resolutions/CLAIMS.md)

### 2. Hosted simples compute finitistic dimension from depth

Status: proved/agent

Statement: Let `Lambda` be two-sided Noetherian semiperfect.  Suppose every
simple left module `S` has finite grade `n_S`.  For each `S` with `n_S>=1`,
assume that `S` embeds into `Ext_Lambda^{n_S}(M_S,Lambda)` for some
grade-`n_S` right module `M_S` whose Ext module has opposite grade at least
`n_S`, and that only the adjacent vanishing

```text
Ext_Lambda^{n_S-1}
  (Ext_{Lambda^op}^{n_S}(S,Lambda),Lambda)=0.
```

holds.  (A grade-zero simple embeds in the left regular module and already
has delooping level zero.)  Then

```text
depth(Lambda^op) = findim(Lambda) = dell(Lambda^op).
```

If `Lambda` is Artinian, these also equal `Findim(Lambda)`.  This is an
alternative to Gelinas's full first double-Ext grade condition: the Ext host
supplies evaluation injectivity, so only the adjacent outer Ext group is
required.

Evidence:

- [`2026-08-07-085757-ext-host-delooping-purity.md`](notes/2026-08-07-085757-ext-host-delooping-purity.md)

Dependencies:

- [`higher-double-ext-duality:1`](notes/2026-08-07-085757-ext-host-delooping-purity.md)

### 3. Quasi-Auslander-Gorenstein first Ext need not be pure

Status: refuted (proved/agent counterexample)

Statement: The unnumbered question following Proposition 3.8 of Huang--Qin,
*Homological Behavior of Auslander's k-Gorenstein Rings*, has a negative
answer.  Let `Lambda=kQ` for the quiver with arrows `1 -> 2` and `1 -> 3`.
This hereditary algebra is left and right quasi Auslander-Gorenstein.  For
the right simple `S_1`, one has `grade S_1=1`, but
`N=Ext_Lambda^1(S_1,Lambda)` has grade one and contains the grade-zero left
simple at vertex `1`.  Hence the first nonzero Ext module is not pure.  The
opposite algebra gives the left-module form of the counterexample.

Evidence:

- [`2026-08-07-090544-quasi-auslander-ext-purity-counterexample.md`](notes/2026-08-07-090544-quasi-auslander-ext-purity-counterexample.md)

Dependencies: none

### 4. Relative endpoint purity for n-Gorenstein bimodules

Status: proved/agent

Statement: Let `Lambda` and `Gamma` be Artin algebras and let
`_Lambda U_Gamma` be a faithfully balanced selforthogonal bimodule.  If a
left `Lambda`-module `M` has `U`-grade `n`,
`N=Ext_Lambda^n(M,U)` has `U`-grade at least `n`, and a nonzero right
`Gamma`-submodule `L <= N` has `U`-grade at least `n`, then the relative
degree-`n` evaluation of `L` is injective and `L` has `U`-grade exactly
`n`.  Consequently, if `U` is an `n`-Gorenstein bimodule, every first
degree-`n` Ext module `Ext_Lambda^n(M,U)` is either zero or `U`-pure of
grade `n`; symmetrically on the other side.

Evidence:

- [`2026-08-07-091115-relative-gorenstein-bimodule-purity.md`](notes/2026-08-07-091115-relative-gorenstein-bimodule-purity.md)

Dependencies:

- [`paper-conjecture-resolutions:2`](../paper-conjecture-resolutions/CLAIMS.md)
