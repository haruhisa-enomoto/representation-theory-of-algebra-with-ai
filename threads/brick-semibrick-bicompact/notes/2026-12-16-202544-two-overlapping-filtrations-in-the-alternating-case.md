# Two overlapping filtrations in the alternating case

Date: 2026-12-16T20:25:44+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use an E-finite rank-three algebra B over ℂ at a non-functorially
finite cut. Take the [alternating case](2026-12-16-191016-a-dimension-test-for-alternating-suppliers.md)
with a=0, b=1, d=0 on a tail. Thus there is one chain of
negative labels N_i, and the two positive chains supply the
successive quotients P_i alternately. The rules on the tail are

    0 → N_i → N_(i+1) → P_i → 0,
    0 → N_i → P_(i+1) → P_(i−1) → 0.                             (1)

Every late positive occurs, since the second sequence is the
single advance to the next term of that chain. Write

    R=N_(i−1),   U=N_i,   L=N_(i+1),   Z=N_(i+2),
    D₀=P_(i−2),  A=P_(i−1),   D=P_i,    A'=P_(i+1).

## The second filtration

For every sufficiently late i the following hold.

* U,D₀ are Hom-orthogonal. In Filt(U,D₀) the module Z is uniserial
  with top D₀ and **three** further factors U. In particular
  hom(U,Z)=1.
* The ordinary module E=Z/U is the pullback
  (D ⨿_R U) ×_A A', with the pushout taken along the two
  embeddings of R. The inverse image of U⊂A' under E→A' is D⊕U.
* Ext¹(A',U)=0. The two Ext¹ spaces between A and D in opposite
  directions both have dimension one.

These tests require no incompatibility hypothesis on successive
upper boundaries.

Indeed consecutive positive labels are Hom-orthogonal. The
[consecutive negative units](2026-12-16-154754-consecutive-negative-units-at-a-pair-of-positive-labels.md)
at the common stability weight of A,D include R,U,L by the
[switch basis](2026-12-16-154702-unimodular-switches-and-the-two-boundary-weights-at-each-run.md).
Thus L/R is a nonsplit extension of D by A. It follows that
Hom(L,A)=0. In fact any map must kill R since its restriction
to U is a multiple of U→A, and the nonsplit extension and
orthogonality preclude a nonzero map on the quotient. Shift the
index back to obtain Hom(U,D₀)=0. Use the signs for the reverse
map. Shift forward to obtain Hom(Z,D)=0 and that E is a
nonsplit extension of A' by D.

Put M=D ⨿_R U. This is a nonsplit extension of A by D since
Hom(U,D)=0 and R→D is nonzero. It is also an extension of D₀
by U. Each of the nonzero first extension spaces between
orthogonal bricks just used has dimension one by the
[equal-class test](2026-12-16-141633-filtrations-and-lifting-at-a-unit-column-of-the-induction-matrix.md#independent-pullbacks).
Since Hom(U,D)=0 again, pullback along A'→A is injective on
Ext¹(A,D). So the two extensions of A' by D agree up to scalar
on an end, proving the pullback description and the direct sum.

Consequently there are successive surjections

    Z → E → M → D₀

with all kernels U. The negative label Z has no map to U.
The [one-top-factor argument](2026-12-16-195632-the-shortest-enlargements-of-a-wall-label-by-orthogonal-pairs.md#the-construction-in-the-wide-category)
now gives uniseriality and dim Ext¹(E,U)=1. This uses only
orthogonality, the equal-class test and the absence of maps to U.
Restriction to D is nonzero because the preimage of D in Z is
L. Pullback from Ext¹(A',U) is injective by Hom(D,U)=0, so
this space vanishes.

## The two possible lists at a stage

Now also assume the setup of the
[simple target](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
over B. Every sufficiently late finite stage S has exactly one
negative simple, say U=N_i. Its simple restrictions and all the
positive labels admitting S are as follows.

    simple list         surviving positives
    U, D, A              P_j for j≥i−1
    U, D, A'             P_j for j≥i

In each case the surviving negatives are exactly N_j for j≥i.
Thus the complete surviving lists are tails in the order of
decreasing absolute weight. This does not say that every place
in that order occurs.

For the order check, the classes N_i satisfy the recurrence with
characteristic polynomial t³−t²−2t+1, directly by (1).
The roots are in (−1.3,−1.2), (0.4,0.5) and (1.7,1.9).
The ratio of successive ordinary lengths tends to the last
root, by positivity and unbounded growth. In particular

    |P_i|<|N_i|<|P_(i+1)|

eventually, and the positive lengths strictly increase. The
negative absolute weights p(N_i) tend to zero so their ratio is
exactly the middle root on the tail. Thus p(N_i)>p(P_i)>p(N_(i+1)).

The regular module of S is in f, so a negative simple exists.
There is only one by the chain and fullness of restriction on
maps with target in f. Every later negative label admits S by
the [largest stage test](2026-12-15-235429-the-largest-stage-acting-on-one-label-and-a-quadratic-bound.md#the-maximum).
Earlier ones cannot since they would be proper submodules of U
over S. All positive P_j with j≥i therefore admit S by taking
the first quotients of (1), using the same fullness.

Use h,g dual to D,A in the signed basis D,A,−U. Both vanish
on U and are nonnegative on all positive labels. The two S-simple
positive restrictions must have respective (h,g)-values (1,0)
and (0,1), by decomposing D and A' over S. Indeed a nonzero
positive cannot have both entries zero, by ordinary lengths
and the sign on U. Thus D has just one positive factor and
cannot have a U-factor by length. Similarly A' either is simple
or has just one U-factor, since |A|<|U|. In the latter case its
positive factor has class A and hence equals A by the equal-class
test and epicity. Earlier positive labels are too short for any
positive simple quotient. This proves the lists.

## Relative derivations required by the lists

Let Ω=ker(S⊗_B S→S), with outer S-actions. We write V* for
the k-dual. In the first list Ω has a quotient of the form

    H ⊗ U*,            0 → D → H → A → 0

over S, possibly with the displayed sequence split. In the
second list Ω surjects onto A'⊗L*. In that case there is always
a nonzero element of

    ker(Ext¹_S(L,A') → Ext¹_B(L,A')).

Here the assertions about the two lists concern the indicated
stage. No assumption about an elementary step ending there is
needed.

For the verification, a B-map a:X→Y of S-modules defines
the derivation s↦a s_X−s_Y a vanishing on B and hence an
S-bimodule map Ω→Homₖ(X,Y). Likewise an S-extension of X by Y
split over B gives such a derivation via a B-splitting, nonzero
if the extension does not split over S. These use the universal
derivation s↦1⊗s−s⊗1. A nonzero derivation to a simple bimodule
therefore gives a surjection from Ω.

In the first list all the maps of (1) on U,L,Z and A',A,D used
to form E→A'→A are S-linear. For the first sequences this
follows by taking quotients of successive negatives and uniqueness
of actions on labels. Use the positive source for A'→A. The
kernel of E→A is thus an S-extension of U by D which splits
over B. If nonsplit over S this gives a quotient D⊗U* of Ω.
The ordinary projection U→A gives a second one A⊗U*, since
the S-simples are distinct. Together they give the direct sum.
Otherwise divide E by the splitting copy of U. This gives the
S-module H, isomorphic over B to M by the pullback description
and Hom(U,D)=0. The B-map U→H coming from U→M projects onto A.
Its derivation generates H⊗U* as a bimodule, since the projection
onto A⊗U* is nonzero and this is the simple top by nonsplitting.
This proves the first assertion.

For the second list apply the pullback assertion **one index
later**. Write Q=P_(i+2). The module N_(i+3)/L is an S-extension
of Q by A'. The surjection Q→D has S-kernel L by (1), since
its source is positive. The inverse image of L is therefore an
S-extension of L by A' split over B. If it does not split over
S we have the required relative class. If it splits, divide by
the splitting copy of L. The resulting S-module Y is an extension
of D by A' isomorphic over B to A' ⨿_U L. Indeed the B-splitting
was unique since Hom(L,A')=0. The canonical map L→Y is not
S-linear since it restricts to the nonzero map U→A' of two
distinct S-simples. Its composite to D is S-linear. The
derivation just constructed thus takes values in Homₖ(L,A').
It is nonzero and cannot be inner there, since a B-map L→A'
must vanish. This again gives the relative class.

In both cases any nonzero B-relative derivation into Homₖ(L,A')
has nonzero restriction to U. Otherwise it factors through
Homₖ(D,A'), where it vanishes. Indeed any such derivation
vanishing on B factors through (S/B)⊗_B D=0 on evaluation at D,
by the stage signs. Since L is a nonsplit S-extension of D by U,
restriction to U gives the simple top of A'⊗L*. This proves
surjectivity from Ω as claimed.

The stage tests strengthen the requirement of a single defect
on the simple list. They leave open whether infinitely many
such lists can occur.
