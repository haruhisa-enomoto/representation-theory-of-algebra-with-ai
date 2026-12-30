# Thread: Nakayama algebras

Status: complete (initial literature overview complete 2026-11-11)
Active mode: none
Last updated: 2026-11-11T23:09:37+09:00 by Codex /root (stable Auslander paper audit)
Claim catalog: [CLAIMS.md](CLAIMS.md)
Active state: none

## Paper attribution — 1 October 2026

Xu–Zhang’s new relative-suspension paper includes twisted Nakayama and tensor-induction applications. The linked comparison records the relative/ordinary index shift; this does not replace the existing Nakayama classifications.

Statement and version comparisons: [selftau](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#selftau). Proofs were not audited in this update.

## Owner direction

Create a thread on recent trends and questions about Nakayama algebras,
including when they are Auslander regular. This thread maintains the broad
mathematical overview and possible directions; no standalone resolution
campaign or theory-development program has been selected.

## Conventions

The overview concerns finite-dimensional basic connected Nakayama algebras
over an algebraically closed field `k`, with finitely generated right modules
unless a source's left-module convention is stated. Linear and cyclic cases
are distinguished. A Kupisch series records the lengths of the indecomposable
projectives in quiver order; cyclic series are considered up to rotation when
counting unlabelled algebras. Higher Nakayama algebras are a separate extension
of the subject, not automatically ordinary uniserial algebras.

## Current theory map

The [initial literature map](notes/2026-09-13-205605-recent-trends-and-questions.md)
covers 2023–2026 work and selected foundations. It separates recognition,
structural classification, and enumeration.

- Auslander regularity has concrete recognition criteria: Coxeter-matrix
  factorisation in the linear case and syzygy-filtration methods for the
  Auslander–Gorenstein condition. Minimal Auslander–Gorenstein and higher
  Auslander conditions impose additional dominant-dimension requirements.
- Recent work connects global dimension and small homological dimensions to
  Dyck-path statistics and pattern avoidance.
- General relations still motivate work on piecewise heredity and derived
  categories. Extended module categories and higher cluster tilting give
  further representation-theoretic directions.
- Stable Auslander algebras now have audited Gorenstein-symmetry and
  dimension formulas, with a forest finiteness criterion and simple-module
  attainers ([claims 2–4](CLAIMS.md), [v1 audit](notes/2026-11-11-230937-stable-auslander-gorenstein-paper-audit.md)).

## Durable claims

[CLAIMS.md](CLAIMS.md) records the checked global-dimension equidistribution
theorem and the stable Auslander dimension package. The latter is stated for
split connected nonsemisimple Nakayama algebras over arbitrary fields and
uses right modules. Existing results retain their primary ownership:

- [linear-nakayama-enumeration:1](../linear-nakayama-enumeration/CLAIMS.md):
  explicit Auslander-regular linear enumeration, `proved/agent`.
- [odd-ext-nakayama:1](../odd-ext-nakayama/CLAIMS.md): the split-case odd-Ext
  multiplicity bound, `proved/literature`.

## Current opportunities

- Classify `(n,m)`-shod linear Nakayama algebras beyond the classical case;
  the exact published question and initial citation screen are in the map.
- Develop explicit cyclic enumeration, distinguishing all finite-global-
  dimension algebras from the Auslander-regular subclass and distinguishing
  labelled series from rotation classes.
- Understand piecewise heredity for general relations, using known positive
  cases and obstruction patterns as the starting point.
- Compare homological dimensions, syzygy filtration, and finite type of
  extended module categories; first determine which statements are already
  covered by the recent classifications.

These are options, not owner-assigned priorities. Current openness of the
cyclic-enumeration and piecewise-heredity questions needs a completed follow-up
literature check: citation providers failed during the initial screen.

## Corrections and durable obstructions

Do not allocate the 2025 survey's linear Auslander-regular enumeration problem
or the 2026 odd-Ext conjecture as fresh unresolved targets: see the existing
threads above. A criterion deciding finite global dimension does not by itself
provide an explicit enumeration. Low global dimension alone is not the
Auslander condition.

For B the stable Auslander algebra of A, fG(B) is the maximum finite
injective dimension among its nonzero projective right modules.
The formula `fG(B)=3 findim A` or `3 findim A+1` assumes
`gldim A=infinity`; fG(B) is not id(B_B) unless the forest finiteness
criterion also holds. The [v1 audit](notes/2026-11-11-230937-stable-auslander-gorenstein-paper-audit.md#corrections-and-completions-in-v1)
records local corrections and omitted boundary cases. Its separate
QPA-only assertion `findim B=5` remains unverified here.
