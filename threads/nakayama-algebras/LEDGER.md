# Thread: Nakayama algebras

Status: complete (initial overview 2026-11-11, legacy results updated 2026-12-31)
Active mode: none
Last updated: 2026-12-31T20:43:31+09:00 by Codex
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
- [Piecewise heredity for general linear relations](notes/2026-12-31-203404-an-integer-mutation-criterion-for-piecewise-hereditary-linear-nakayama-algebras.md) is independent of the field. Integer mutations from oriented trees and three-arm canonical algebras give a classification. A search for paths between a shifted projective and itself over the binary field supplies the negative branch of a terminating decision algorithm (Claim 9, proved/agent).
- Stable Auslander algebras now have audited Gorenstein-symmetry and
  dimension formulas, with a forest finiteness criterion and simple-module
  attainers ([claims 2–4](CLAIMS.md), [v1 audit](notes/2026-11-11-230937-stable-auslander-gorenstein-paper-audit.md)).

The [cyclic count](notes/2026-12-31-201247-counting-cyclic-nakayama-algebras-of-finite-global-dimension.md) for finite global dimension is 4ⁿ/2−binom(2n,n) on the numbered n-cycle over every field in the split scope. The proof includes the nonsincere cases, a refinement by the number of simples of projective dimension one, an explicit Auslander-regular recurrence and the conversion to rotation classes (Claims 5–6, proved/agent).

The [higher shod classification](notes/2026-12-31-202356-a-forbidden-configuration-for-every-higher-shod-pair.md) uses two rooted trees on the Kupisch series for every (n,m), also in the strong version. Ordinary pattern avoidance in the specified permutation model fails for every positive pair beyond (1,1) (Claim 8, proved/agent).

## Durable claims

[CLAIMS.md](CLAIMS.md) records the checked global-dimension equidistribution
theorem, cyclic counts and the stable Auslander dimension package. The latter is stated for
split connected nonsemisimple Nakayama algebras over arbitrary fields and
uses right modules. Existing results retain their primary ownership:

- [linear-nakayama-enumeration:1](../linear-nakayama-enumeration/CLAIMS.md):
  explicit Auslander-regular linear enumeration, `proved/agent`.
- [odd-ext-nakayama:1](../odd-ext-nakayama/CLAIMS.md): the split-case odd-Ext
  multiplicity bound, `proved/literature`.

## Extended module categories

For arbitrary split Nakayama relations a [finite-type test](notes/2026-12-31-203903-deciding-finite-type-of-windows-for-arbitrary-nakayama-relations.md) computes the entire initial interval of finite cohomology windows over every field. The interval has no end precisely in the Dynkin cases on the line and the quadratic cases on the cycle. The general bound is large. Rundsveen's homogeneous table and Hiramae's self-injective criterion give more direct answers in their scopes.

The proof also gives a fixed-window Brauer–Thrall theorem over algebraically closed fields. For representation-finite A an infinite window has infinitely many indecomposables even with all cohomology modules fixed (Claims 10–11, proved/agent).

## Joint enumeration

[Claim 12](notes/2026-12-31-204331-joint-counts-by-rank-defect-and-global-dimension.md) gives both linear and cyclic counts by rank, defect, exact global dimension and the Auslander condition. The recurrence uses a marker for cuts surviving expansion. This completes the six items in the original literature map at proved/agent level, with a decision algorithm for the derived-category questions.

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
records local corrections and omitted boundary cases. The [ordinary little finitistic dimension](notes/2026-12-31-201709-little-finitistic-dimension-of-stable-auslander-algebras.md) of B is the same on both sides and exceeds fG(B) by at most one. It is five for the coKupisch series [4,4,4,3], settling the numerical assertion previously withheld in the source audit (Claim 7, proved/agent).
