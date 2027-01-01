# Thread: bounded-poset Coxeter converse

Status: dormant (owner status audit 2026-12-30; last work 2026-12-31)
Active mode: none (dormant)
Last updated: 2026-12-31T22:19:34+09:00 by Codex
Claim catalog: [CLAIMS.md](CLAIMS.md)
Active state: [ACTIVE.md](ACTIVE.md)
Strand mandate: [CAMPAIGN.md](CAMPAIGN.md)

## Paper attribution — 1 October 2026

The AR-bijection paper’s v2 includes a Coxeter/Bruhat converse under property ⊛ for naturally labelled algebras. This hypothesis has not been identified here with the full bounded-poset target; no resolution is promoted.

Statement and version comparisons: [armap](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#armap); [purity](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#purity). Proofs were not audited in this update.

## Owner direction

Prove a further conjecture by an idea similar or analogous to the terminal-term
argument of Klász--Kleinau--Marczinzik--Marquardt,
arXiv:2608.03856v1. On 2026-08-05 the owner explicitly authorized a new
durable thread and the full-resolution campaign protocol. The exact target is
the bounded-poset Coxeter converse in [CAMPAIGN.md](CAMPAIGN.md). The owner
then clarified that the campaign may pivot to any conjecture. This thread is
therefore one directed strand of the umbrella
[`terminal-ideas-campaign`](../terminal-ideas-campaign/LEDGER.md), not the
campaign boundary.

## Conventions

- `K` is an arbitrary field, algebras are finite-dimensional, and modules are
  finitely generated right modules unless stated otherwise.
- For a module `M` of finite projective dimension, `P_r(M)` is the term in
  degree `r` of a minimal projective resolution; its terminal term is
  `P_{pd(M)}(M)`, including degree zero.
- Dually, `I^r(M)` denotes a term in a minimal injective coresolution.
- For an incidence algebra `KP`, the vertices are ordered by a linear
  extension and `C = -transpose(omega) omega^(-1)`.
- `C = Pi U` means `Pi` is a permutation matrix and `U` is upper triangular;
  this is equivalent to a Bruhat factorization with left factor `U_1 = id`.

## Current theory map

Question 5.3 of Klász--Marczinzik--Thomas asks whether boundedness plus the
Coxeter condition characterizes Auslander regular incidence algebras. The
forward implication is now literature: every naturally labelled acyclic
Auslander regular algebra has `C = Pi U` (arXiv:2604.02146v1, TeX lines
1319--1369). The converse holds in order dimension at most two. The general converse
remains open.

For candidate pivots p put F_x={p(a) : 0<a≤x}. Test each
F_x∩↑z with z outside ↑x and F_x. [Claim 6](notes/2026-12-31-214643-testing-coxeter-pivots-on-filters-of-matched-labels.md)
identifies the Coxeter condition with Euler characteristic one
on each test, and Auslander regularity with acyclicity on the
same tests. Actual triangular support already forces the terminal
terms. [Claim 7](notes/2026-12-31-214832-gluing-along-two-monotone-maps.md)
preserves and reflects both tests under gluing by equality of
monotone binary maps whose values reverse under the pivots.
[Claim 10](notes/2026-12-31-221659-the-bounded-poset-coxeter-converse-through-height-four.md) proves the converse in all
order dimensions up to height four (strict steps) over every field.

[Claim 8](notes/2026-12-31-215642-minimal-missing-subsets-and-the-boolean-converse-through-rank-seven.md) proves the converse when the
MacNeille completion is Boolean and there are no three pairwise
disjoint minimal missing subsets.
[Claim 9](notes/2026-12-31-220801-the-boolean-coxeter-converse-on-eight-atoms.md) proves the Boolean case through
rank eight over every field. If there are no four pairwise disjoint
minimal missing subsets, the proper Boolean case under the Coxeter
condition has a [deleted join description](notes/2026-12-31-220617-deleted-joins-in-the-boolean-coxeter-converse.md).
The Coxeter criterion uses signed coface sums, and Auslander
regularity uses homology of the links and of the whole join.

The more general Coxeter questions in both versions are refuted
by [PCR Claim 5](../paper-conjecture-resolutions/CLAIMS.md).
The acyclic v2 examples have unbounded dominant dimension. They
do not decide the incidence algebra case.

Claim 1 extracts a strictly weaker hypothesis from the proof of
arXiv:2608.03856v1: an algebra is Auslander--Gorenstein exactly when its
indecomposable injectives have finite projective dimension and their terminal
projective terms collectively cover all indecomposable projectives. No
terminal term need be indecomposable and no chosen assignment need be
injective. The dual form says that, for an incidence algebra, it is enough to
show that every indecomposable injective occurs in the terminal injective term
of at least one indecomposable project's minimal coresolution.

Claim 2 gives an exact topological model for the bridge. Put
`D_x=P minus upward-closure(x)`. The positive-degree multiplicity of `I(y)` in
the minimal injective coresolution of `P(x)` is the reduced cohomology of the
strict upper link of `y` in `D_x`, with a degree shift by two. The corresponding
Coxeter entry is minus the reduced Euler characteristic of that link.

Write `p(x)` for the column of the leftmost nonzero entry in the row indexed
by `x`; `C = Pi U` exactly says that `p` is a permutation. Thus `p(x)` is the
earliest label with nonzero reduced Euler characteristic, whereas the terminal
labels maximize cohomological degree. The present proof target is the coverage
statement:

```text
p bijective  =>  every injective label occurs in some terminal term.
```

[Claims 3–4](notes/2026-12-31-181114-coxeter-support-and-the-converse-in-order-dimension-two.md)
settle independence of the linear extension, force a distributive
MacNeille completion and the 2-Gorenstein condition in general, and
prove terminal-label equality and the full converse for posets of order
dimension at most two, over every field. These are proved/agent by
Codex /root/coxeter, without independent audit or owner check.

[Claim 5](notes/2026-12-31-191828-boolean-completions-and-the-coxeter-converse.md) also proves the converse for Boolean MacNeille completions through rank six, and reduces it to perfection of all simples at arbitrary Boolean rank. The examples include a 32-point nonlattice and families of unbounded order dimension (proved/agent).

Exact `GF(2)` censuses now exclude counterexamples through eleven-element
bounded posets for every linear extension, not only the representative order.
At ten points, 116 of 16,999 posets pass the Coxeter condition; at eleven
points, 265 of 183,231 pass it. QPA verifies all 381 representative survivors
as Auslander regular over both `GF(2)` and `GF(3)`. In every survivor, each row
has a unique terminal label and the pivot equals that label. These are finite
results, not a proof. The maximal-missing-label lemma also holds for every
linear extension of every bounded poset through eleven points. See the
[all-extension computation](../../results/bounded-poset-coxeter-converse/all-linear-extensions-through-eleven.md).

## Durable claims

See [CLAIMS.md](CLAIMS.md).

## Current opportunities

- Prove the maximal-missing-label lemma directly from minimal injective
  coresolutions of incidence-algebra projectives and the Euler formula for
  Coxeter entries; its all-linear-extension verification through eleven
  points makes it the sharpest remaining bridge.
- In order dimension at least three, use a Hall/rank argument to show that bijective
  row pivots force terminal-support coverage.
- Prove a cancellation-free upper-link statement: bijectivity of the earliest
  nonzero reduced-Euler labels forces coverage by the labels attaining maximal
  cohomological degree.
- If the lemma fails, use the failure conditions to drive an exact QPA search
  for a certified counterexample to the campaign target.

## Corrections and durable obstructions

The tempting statement “the row pivot of `P(x)` is its terminal injective
label” is false for general bounded posets without the Coxeter-permutation
hypothesis. A seven-element bounded-poset probe has a minimal injective
coresolution whose label `1` occurs in two degrees and cancels in the Euler
row. The pointwise statement survives all Coxeter-good cases through eleven
points, but a proof must explain why the permutation hypothesis removes such
cancellation.
