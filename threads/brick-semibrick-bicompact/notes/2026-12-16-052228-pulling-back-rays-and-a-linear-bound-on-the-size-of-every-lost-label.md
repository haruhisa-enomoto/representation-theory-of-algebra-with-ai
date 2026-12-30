# Pulling back rays and a linear bound on the size of every lost label

Date: 2026-12-16T05:22:28+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [simple target](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
B→F, with B basic over ℂ, in the minimum-rank model. Write K={}^⊥N₀
for the original class, (t,f) for the cut and θ for its nonzero
strict separator. Negative and positive labels are relative simples
of f and t. For a finite stage A take

    M = matrix of the B-classes of the A-simples,
    d = largest ordinary dimension of an A-simple,
    c = ‖Mᵀθ‖₂,      β = Mᵀθ/c,       Ω = ker(A⊗_B A → A).

Use ordinary k-dimension |−|, and A-composition length ℓ_A.
Use the [lattice isomorphism](2026-12-13-050212-long-labels-generate-each-stage-lattice-and-repair-the-rank-comparison.md)
and the [stage torsion pairs](2026-12-13-035704-the-minimum-rank-hypotheses-at-finite-stages-and-on-images-of-tilting-modules.md).
A label is lost at A if it admits no A-action. All uniform
assertions concern sufficiently late stages with basic algebra
dimension at most a fixed D. No elementary exhaustion is required.

## Conclusions

There are constants C,δ>0 independent of these stages such that

1. Every lost negative label embeds in one of at most n A-modules
   restricting into f, of A-length at most C. Every lost positive
   label is a quotient of one of at most n A-modules restricting
   into t, again of A-length at most C. In particular **every**
   lost label W has |W|≤Cd.
2. For each such W and also for any nonzero quotient of A/B on
   the left or submodule of the dual of A/B on the right,

       |θ[W]| ≥ δ c ‖M⁻¹[W]‖₂.                                     (1)

   Thus the least lost weight is comparable to c. In addition

       ‖θ‖₂ ≤ c ‖M⁻¹‖₂ ≤ C.                                        (2)

3. For arbitrary sequences of B-labels W at the stages in question,

       |W|/d → ∞     iff     |θ[W]|/c → 0.

   Either is equivalent to eventual survival with ℓ_A(W)→∞,
   and then all A-simple multiplicities grow proportionally
   to ℓ_A(W).

The key point is that one can test the loss of *all* labels, of
unbounded size in the fixed B-coordinates, by finitely many rays
in the coordinates of A.

## The region in the weight space of A

Write r for restriction to B. Take A sufficiently late that every
A-module restricts into K. With Ω_l its left module and DΩ_r the
dual of its right module, put

    K_A = {}^⊥DΩ_r,        W_A = Ω_l^⊥.

By splitting multiplication on either side, Ω_l≅A⊗_B(A/B) and
Ω_r≅(A/B)⊗_B A as one-sided modules. Hence

    X∈K_A   iff   (A/B)⊗_B rX=0,
    Y∈W_A   iff   Hom_B(A/B,rY)=0.

B-maps between A-modules are A-linear for source in K_A or target
in W_A, by factoring the defect of linearity through this tensor.
In particular r is fully faithful on each class. We have rΩ_l∈t
and rDΩ_r∈f by the stage signs. For instance A⊗_B(A/B) is a
quotient of A/B by the unit, since (A/B)⊗_B(A/B)=0.

In fact Ω≠0 at every sufficiently late stage. Otherwise the n
simples restrict to a semibrick in K. No such simple maps to a
fixed negative B-simple V when A is late, by escape of sizes and
the label tests. Express [V] as a difference of classes of two
sums on disjoint supports of this semibrick by unimodularity.
The first sum is nonzero and has no map to the sum of the second
and V, contrary to the equal-class test. The same argument forces
a non-A-linear B-map between distinct A-simples at every sufficiently
late stage. Its source is negative and target positive by the
stage signs.

Use the following open region in A-coordinates,

    G = { g : g[Q]>0 for all nonzero quotients Q of Ω_l,
              g[L]<0 for all nonzero submodules L of DΩ_r }.

In particular β∈G. Any g-semistable module belongs to K_A∩W_A.
Here semistable means weight zero with nonpositive weights on
submodules. More generally all modules strictly positive on
quotients belong to K_A and all strictly negative on submodules
belong to W_A. These are just image tests for a nonzero map.
In basic coordinates Ω_l,DΩ_r may be replaced by the two modules
of the basic bimodule eΩe and their indicated duals, since the
original tests use sums with positive multiplicities of the same
summands after Morita equivalence.

## A sign test for one ray

Take a primitive ray g of a two-term silting chamber of A with
g∈G. Put u=M⁻ᵀg. Then u is strictly negative on nonzero B-modules
L with Hom_B(rX,L)=0 for all X∈K_A. Dually u is strictly positive
on nonzero B-modules Q in K with Hom_B(Q,rY)=0 for all Y∈W_A.

Indeed there are n−1 g-semistable simples S_j with linearly
independent classes. To recall why, the other n−1 signed chamber
bricks dual to the chamber basis have underlying modules semistable
at g. Use the [two-term evaluation identity](2026-12-12-072118-signed-brick-maps-in-generic-presentation-reductions.md#a-basis-with-dual-signed-modules)
on those simples of the silting heart. They have both shifted
and unshifted Hom zero from the summand for g. Their classes
span the hyperplane, so one can also select independent classes
among their simple factors in the semistable category. The rS_j
are a semibrick over B by full faithfulness. The module Ω_l belongs
to K_A and maps to none of the S_j, also after restriction. Dually
DΩ_r belongs to W_A and receives no maps from the S_j, also after
restriction.

If u[L]≥0, express a positive multiple of [L] as a nonnegative
integer multiple of [rΩ_l] plus an integral combination of the
[rS_j]. This is possible by pairing with u and clearing denominators.
Move the negative terms to the side of L. The source consisting
of copies of rΩ_l and the positive terms has the same nonzero
class as the target on the side of L and has no maps to it.
This contradicts the equal-class test since the source belongs to
K. For Q use rDΩ_r with u[Q]≤0 and reverse the Hom direction.
The assumed membership Q∈K suffices on the source side.

Consequently the two signs hold on submodules of D(A/B) and
quotients of A/B respectively, by the formulas for K_A and W_A.
They also apply to lost negative and positive labels, respectively.
Indeed no A-module maps nontrivially to a lost negative label,
and no lost positive label maps nontrivially to an A-module, by
the [largest stage criterion](2026-12-15-235429-the-largest-stage-acting-on-one-label-and-a-quadratic-bound.md#the-maximum).
The positive labels belong to K. The same negative test applies
to all nonzero submodules of N₀ since all restrictions belong to K.

## Choosing bounded chambers

Here and below we can argue by a cofinal sequence of counterexamples
and a nonprincipal ultrafilter. Use the
[bounded basic algebra and test module construction](2026-12-16-032933-bounded-basic-algebras-and-the-largest-simple-dimension.md#a-bounded-test-module-over-the-basic-algebra).
It gives a basic limit algebra A_* of rank n, the two modules of
the bounded basic bimodule Ω_* and the non-functorially finite cut
t_*⊆K_*={}^⊥D(Ω_*)_r with strict unit separator β_*. In particular
β_* belongs to the region G_* for these two modules.

Full silting chambers arbitrarily near β_* can be chosen with
**every ray** in G_*. In fact take full interiors approaching
β_* within G_* by rational coverage and perturbation in completions.
Each such chamber is in G_* on its interior by the torsion-pair
description. Its closure belongs to the closed weak-inequality
region. Each nonzero boundary point of this region is covered and
has a neighborhood in the cone for K_* meeting only finitely many
full chambers there. Indeed equality in either finite test gives
a nonzero semistable module by considering the submodule or quotient
of weight zero. Use [strict separation and local finiteness](2026-11-18-185913-removing-exterior-semistable-simples-by-tilting-and-deleting-a-heart-simple.md#consequences-of-the-two-hypotheses).
Thus on the unit sphere only finitely many of these closed chambers
can meet the boundary. None contains β_*, a missing weight. This
proves the assertion and allows arbitrary directions of approach.

In particular choose finitely many such chambers whose rays
positively span a neighborhood of β_*. One can take interiors
close to the vertices of a small simplex surrounding β_*.
Also choose one upper chamber with an interior strictly above
β_* coordinatewise, and one lower strictly below, always with
all rays in G_*. The negative chamber bricks of the upper one
are in f_* and the positive chamber bricks of the lower in t_*.

These finite choices transfer back on a set in the ultrafilter.
Silting transfers by the finite complexes and generation witnesses
as in the bounded basic algebra argument. The g-matrices and
signed dual bases are fixed. The chamber simples can be transferred
by their two-term Hom tests against the summands, which identify
the corresponding simple objects in the silting heart. Membership
of the rays in G transfers by the bounded tests. The two strict
coordinatewise comparisons persist as well.

## Uniform estimates

Apply the sign test to the transferred rays. The same strict signs
hold for positive combinations. In particular a ball of fixed radius
δ>0 about β in A-coordinates has these signs after pullback. This
gives (1) by minimizing the absolute pairing on the ball. Every
ordinary B-simple is a label lost at all sufficiently late stages.
Applying (1) to their classes bounds every column of c M⁻¹. The
lower bound of (2) follows from θ=c M⁻ᵀβ. The least lost weight
is at least δ c by integrality and at most 2c by the non-A-linear
simple pair above and the [minimum formula](2026-12-16-043341-uniqueness-at-the-least-weight-of-a-lost-label.md#a-formula-using-only-surviving-labels).

Take the upper chamber chosen above. Write g_j for its rays and
D_j or −E_j for their dual classes, using the positive and
negative chamber bricks. For any lost negative N, all integers

    a_j = (M⁻ᵀg_j)[N]

are strictly negative. Thus over B

    [N] + Σ_positive |a_j| [rD_j] = Σ_negative |a_j| [rE_j].       (3)

There is no B-map from the D-side to the E-side since the positive
bricks belong to K_A, and the corresponding A-Hom vanishes by
the chamber torsion pair. If N∈K the equal-class test now forces
a map from N to some rE_j. It embeds since rE_j∈f. Negative
labels outside K embed in N₀, so they have uniformly bounded size.
In fact they too embed in some rE_j for all sufficiently late stages.
To see this, (3) has a nonempty right side. Choose one of its E_j.
It belongs to f over B and may be filtered by A-relative negatives,
all restricting to B-labels whose sizes escape. Thus it contains
a negative B-label of arbitrarily large size as A goes out the
sequence. Each fixed exterior negative label embeds in every
sufficiently long label by the [label embeddings](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md).
For uniformity choose a countable sequence of growing negative
labels in K. Finitely many of them already suffice as targets to
receive a nonzero map from each exterior label. Otherwise choose
for each initial segment an exterior label missing the segment.
Take the field ultrapower, with fixed bounded dimension selected
by the ultrafilter. The resulting exterior negative label still
misses each fixed member of the sequence. Indeed membership at
these bounded dimensions is a finite matrix test, using the
strict θ-signs on submodules and quotients and the test N₀.
Identify the field ultrapower with ℂ fixing the countably many
coefficients for B, N₀ and the chosen sequence. Both fields are
algebraically closed of transcendence degree continuum over the
countable coefficient field, so this is possible. This contradicts
the fixed-label assertion. Each of the finitely many targets now
embeds in every sufficiently long negative label, giving the
claimed simultaneous bound.

For a lost positive P use the lower chamber. Now all a_j are
positive and the positive sum has class [P] plus the negative sum.
The equal-class test with the positive sum as source forces a map
to P, necessarily epic because the source lies in t. These chosen
chamber bricks have bounded basic length by transfer, giving the
required size bound. The usual subsequence of failures with proposed
bounds tending to infinity or positive constants tending to zero
shows uniformity over all sufficiently late stages under consideration.

Finally the [uniform length and weight estimates](2026-12-16-050658-uniform-length-and-weight-estimates-over-varying-basic-algebras.md#uniform-estimates)
apply to surviving labels. Together with (1) and the size bound on
lost labels they give conclusion 3.
