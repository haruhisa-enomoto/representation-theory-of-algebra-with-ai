# Bounded length and almost split maps without a ground ring

Date: 2026-12-27T13:04:44+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let E be a full additive summand-closed extension-closed subcategory
of an abelian length category. Suppose the lengths of indecomposables
in E have a common bound. Then E has almost split conflations ending
at all nonprojective indecomposables and starting at all noninjective
indecomposables. In particular finite representation type gives
equality of the two counts. Neither functorial finiteness nor exact
generators are needed for this first assertion.

Indeed the categorical radical is nilpotent by the length argument in
[ordered quotients](2026-12-27-130002-ordered-projective-quotients-and-additive-functions.md).
For an indecomposable nonprojective X start with a nonsplit conflation
ending at X, projecting the kernel to one indecomposable summand with
nonzero extension. Continue pushing out by radical maps between
indecomposables as long as the extension stays nonzero. This stops
by nilpotence. For the final conflation Y→B→X every nonsection
from Y kills the extension, since each component to an indecomposable
is radical. Thus the first map is left almost split.

For a nonretraction f:Z→X suppose the pullback were nonsplit.
Its first map out of Y would factor through Y→B, giving a map
from the original conflation to the pullback identical on Y. Composing
back gives an endomorphism identical on Y and inducing f g on X
for some g:X→Z. The extension is fixed by pullback along f g,
impossible since 1−f g is invertible. This proves right almost
splitness. Both maps are minimal by Fitting and indecomposability
of the opposite end, since a redundant summand would split off
that end. Minimal almost split maps are unique by factoring in both
directions. The dual construction therefore gives an inverse
bijection between the two complements. Finite type allows cancellation.

## A sufficient condition for finite type

Now assume E is functorially finite and has a finite exact projective
generator P and a finite exact injective cogenerator I. Keep the
length bound. Then E is of finite type if End(P) is right Artinian,
or dually if End(I) is left Artinian. In particular this holds if
every indecomposable projective has height zero as in the linked
note, for example if P consists of ambient projectives. Indeed at
height zero the image of all radical maps from P to P_i is a proper
ambient subobject, so the corresponding Q_i is simple. Thus all
simples of End(P) are finitely presented. Its radical is finitely
generated on the right and nilpotent, giving the Artinian assertion.
For an indecomposable ambient projective a finite sum of radical
maps onto it cannot be epic since that epimorphism would split.

To prove the criterion let JX=E(P,X). The module radical of JP_i
is finitely presented. By the [presentation argument](2026-12-27-130120-free-exact-grothendieck-groups-in-length-categories.md)
the functor Hom(J−,rad JP_i) has a representable cover. It is
exactly the radical subfunctor of E(−,P_i). Indeed a map outside
that subfunctor has a composite from a projective summand giving
a unit at P_i, and a retraction always has such a composite.
Thus all projectives have right almost split maps as well.

Starting with the finitely many summands of I, take the summands
of the domains of right almost split maps, and repeat for as many
rounds as the radical nilpotence index. This reaches every
indecomposable X. Otherwise a nonzero component X→I_l of an
inflation into add I could be expanded through the chosen maps
at every step since no component could be a retraction. It would
lie in the vanishing radical power. The resulting finite list gives
the count by the first assertion.

These arguments do not cancel an infinite set of indecomposables.
They leave open whether a length bound alone suffices with the two
exact generators and functorial finiteness.

## The exact group in finite type

Suppose E has finite representation type and is functorially finite.
Then K₀(E) is free of rank p=i, without assumptions on endomorphism
rings. There are enough projectives and injectives automatically.
For projectives start from any nonprojective indecomposable X,
take a nonsplit deflation onto it and repeat on its nonprojective
source summands, leaving projectives unchanged. All components in
the nonsplit steps are radical. Once the number of steps reaches
the nilpotence index every remaining nonprojective component of the
composite is zero. Removing it leaves a deflation, since the kernel
splits off the discarded summand. The dual gives injectives.

Write n for the number of indecomposables and M for their basic sum.
The category of finitely presented contravariant functors on E is
the category of finitely presented right modules over End(M).
Apply the filtration lemma to E with its split exact structure and
generator M. For every nonprojective X in the original structure
choose the simple functor S_X as ordered quotient. This is allowed
because the right almost split map presents it, and the radical of
the quotient is zero. Thus these n−p simple classes are part of a
basis in the functor Grothendieck group.

Every original conflation X→Y→Z gives a functor F with resolution

    0 → h_X → h_Y → h_Z → F → 0.

It vanishes on all original projectives. Such an F has finite length.
Its top is finite semisimple, supported on nonprojectives and hence
finitely presented. Its radical is therefore finitely presented by
coherence and vanishes on projectives as well. Iterate to the
nilpotence index. Every simple factor has a resolution of the same
displayed form from an almost split conflation. Consequently the
Euler vector [X]−[Y]+[Z] in the split group is a sum of the almost
split vectors, by additivity of projective Euler vectors on finite
resolutions (horseshoe and cancellation of split exact complexes).
These n−p vectors are independent and span a direct summand, since
the map taking an object to its representable class carries them to
the chosen basis elements S_X. Quotienting proves the assertion.
