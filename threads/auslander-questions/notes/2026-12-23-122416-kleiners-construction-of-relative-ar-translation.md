# Kleiner’s construction of both ends of a relative almost split sequence

Date: 2026-12-23T12:24:16+09:00
Agent: Codex
Status: proved/literature for AUS-038. The explicit reformulation by maps acting trivially on extensions below is proved/agent.

## The requested construction

[Auslander–Smalø, problem (b)](../status/AUS-038.md) concerns a
functorially finite, extension- and summand-closed full subcategory C of
finite modules over an Artin algebra A. The exact structure is inherited.
Given an almost split sequence in C

    0 → X → E → Z → 0,

the following two recipes are inverse on the indicated indecomposables.

* Given Z, form the ambient DTr Z. Take a minimal right C-approximation
  q:U→DTr Z. Decompose U. Exactly one summand Y, counted with
  multiplicity, satisfies Ext¹_A(Z,Y)≠0. It is X.
* Given X, form the ambient TrD X. Take a minimal left C-approximation
  TrD X→V. Exactly one summand Y satisfies Ext¹_A(Y,X)≠0. It is Z.

Each direction needs only the corresponding one-sided finiteness.
The non-Ext-projective Z and non-Ext-injective X are precisely the
eligible right and left ends, respectively. There is no need to assume
the entire approximation indecomposable or the subcategory of finite
type. The Ext tests take place in the ambient module category.

Mark Kleiner, [Approximations and Almost Split Sequences in Homologically
Finite Subcategories](https://doi.org/10.1006/jabr.1997.7159), J. Algebra
198 (1997), 135–163, explicitly recalls these two source questions on
printed p. 136. Theorem 2.3(a),(c), p. 141, gives exactly the uniqueness
and nonvanishing tests. Notation 2.1 and Corollary 2.4, p. 142, identify
the ends. Corollaries 2.8 and 2.9, p. 146, give the existence statements.
The setting on p. 135 uses finite left modules over an Artin algebra
and extension and direct summand closure. These are the hypotheses of
the [original problem](../QUESTIONS.md#aus-038-constructing-relative-auslanderreiten-translation).
The criterion is relative to access to approximations in C, as appropriate
for an arbitrary subcategory.

The source is catalogued as `external:kleiner-approximations-almost-split-1997`.
The text
and page images
were used, with the three theorem pages checked visually on 2026-12-23.
The forward searches by DOI for Kleiner and by title for Auslander–Smalø
returned 29 and 483 deduplicated records respectively. No claim about
priority among all relative translation formulas is needed.

## Why the extra summands can be removed

Here is also a direct explanation of the deletion rule. Fix Z and q
as above. For every T in C,

    Ext¹_A(T,U) → Ext¹_A(T,DTr Z)

induced by q is injective. Indeed if the pushout of an extension splits,
q extends across the inclusion U→M into its middle term. As M∈C, this
extension factors through q. Its restriction to U before composing with q
is an automorphism by right minimality, so U→M splits. This is Kleiner’s
minimal approximation lemma in this direction.

For g:T→U, the following are equivalent.

1. qg factors through an ambient injective.
2. Ext¹_A(Z,g)=0.
3. Ext¹_A(W,g)=0 for all W∈C.

The first implies the third by the injectivity just shown, and the third
implies the second. The second implies the first by the natural ambient
Auslander–Reiten formula

    Hom_A(T,DTr Z) modulo injectives ≅ D Ext¹_A(Z,T).

Indeed pull the class of q back along g. Thus each summand whose Ext
test vanishes is Ext-injective in C, by applying the equivalence to
its inclusion. The unique summand retained is not. Dually one deletes
the relative Ext-projectives in the other recipe.

One also gets the natural description of maps to the result. Modulo
the maps g acting trivially on Ext¹_A(W,−) for every W∈C, composition
with q identifies Hom_C(T,U) with D Ext¹_A(Z,T). Surjectivity follows
from approximation and the kernel was just computed. The discarded
summands contribute zero. This description does not require identifying
trivial maps with maps factoring through relative injective objects.
