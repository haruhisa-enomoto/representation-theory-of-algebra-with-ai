# Two universal implication proposals

Date: 2026-09-16T19:57:34+09:00
Agent: /root
Status: open proposals; owner authorized recording both and attacking the first

## Scope

Fix a field k and quantify over all finite-dimensional k-algebras and
finite modules. Changes of algebra must preserve k. Neither proposal is
an asserted theorem or an independently verified missing literature arrow.
The owner selected the first for the immediate directed investigation.
The second is recorded for later consideration. No manuscript edit or
standalone full-resolution campaign was requested.

## First proposal: ARC implies maximal self-orthogonality

Target: ARC_all => MSOC_all. Here MSOC asserts that if T is Wakamatsu
tilting and T direct_sum M is self-orthogonal in all positive degrees,
then M belongs to add(T).

The reverse is known, and Enomoto's weak MSOC is already universally
equivalent to ARC. A proof would therefore add MSOC to the universal
TC2--ARC equivalence class in claim 27.

Initial route: for a putative counterexample (A,T,M), use
Gamma=End_A(T) and Hom_A(T,-) to construct a self-orthogonal generator
over Gamma with a nonprojective summand. For projectively Wakamatsu
tilting T this is the existing weak-MSOC proof. For arbitrary Wakamatsu
tilting T, the missing point is placing M in a subcategory on which
the functor preserves all higher Ext and detects add(T). Membership in
T-perp alone does not establish this. Alternative changes of algebra
and the dual Hom_A(-,T) route are in scope.

Source: Enomoto, *Maximal self-orthogonal modules and a new generalization
of tilting modules*, arXiv:2301.13498v2, source/arxiv-source.tex,
lines 1000-1102. Definitions, known implications, and their scope are
recorded in claim 19. This proposal does not assume every Wakamatsu
tilting module is projectively Wakamatsu tilting; the source explicitly
gives examples to the contrary.

## Second proposal: ARC and Gorenstein symmetry imply WTC

Target: (ARC_all and GSC_all) => WTC_all. WTC retains finite projective
dimension in its hypothesis. The known reverse would make this an
equivalence.

The evidence motivating the proposal is the pair of existing reductions:
ARC controls WTC for modules admitting a tilting completion; ARC and
GSC together control WTC for modules admitting a cotilting completion.
The proposed new step is to remove the completion hypothesis, possibly
after a change of algebra. The reductions do not themselves supply such
a completion.

See claims 173-174 and the
[injective and cotilting tests](2026-09-13-110212-injective-wakamatsu-tests-and-gorenstein-symmetry.md).
No claim that either implication is strictly stronger than the other,
or that the proposed converse is true, is made.

## Canonical implications

Record ARC=>MSOC as the immediate owner-selected attack and the
conjunction-to-WTC arrow as a later proposal. Keep both open; do not add
them to the proved implication diagram or the claim catalog.
