# Full multiplicities in the weight bounds at all stages

Date: 2026-12-20T05:14:13+09:00
Agent: Codex, geometry discovery agent, demonet-20261219.
Status: proved/agent. No independent audit or owner check.

Use the minimum model B,𝒦,(t,f),θ,F and finite stages S⊂F.
Use the [ordinary](2026-12-20-050045-joint-injectivity-from-variation-of-an-extension.md) and [tilted](2026-12-20-050322-joint-evaluation-in-the-tilted-heart.md) joint evaluations.
Write p(X)=|θ[X]| for X on either side. We use sufficiently late
stages throughout. Thus all their simple restrictions are long
labels, and all labels over them satisfy the length thresholds
in those evaluations (2026-12-12-213539). The statements use
ordinary dimensions, including the original multiplicities at
the idempotents of B.

## Full multiplicities in the elementary-step bound

Choose any exhaustion by the elementary enlargements of
2026-12-12-215101. At each step from S to S′ let T,U be the
positive and negative supplier labels in that construction.
Then

    Σ ( |U| p(T) + |T| p(U) ) < ∞.                                (1)

In particular p(T)p(U)|T||U|→0, and a subsequence of labels
on at least one side has p(X)|X|→0. This replaces the sums
of the dimensions of distinct simple factors in (1) there by
the full dimensions.

Indeed S′/S is a quotient of T⊗D U by a subbimodule I containing
neither a nonzero complete T-slice nor a nonzero complete D U-slice.
If a nonzero Y∈t is a left B-submodule of I, its components into T
span a nonzero subspace of Hom_B(Y,T). Joint epimorphy onto a power
of T shows that its image is T⊗L for a nonzero subspace L⊆D U,
a contradiction. Explicitly choose a basis of the component maps,
then project onto those coordinates. Joint epimorphy holds for
this projection and all other coordinates are scalar combinations.
Thus I belongs to f on the left. Dualize, using the evaluation
for U, to get D(I_right)∈t. Therefore

    θ[{}_{B}(S′/S)] = |U| p(T) + p({}_{B}I),
    −θ[D((S′/S)_B)] = |T| p(U) + p(D(I_B)).

The left and the dual-right regular weights telescope and are
bounded by the stage signs. Discarding an initial finite segment
does not affect (1).

## The product of weight and size on every long label

For a stage S set L_S=(dim e_i S e_j) using the primitive
idempotents of basic B. With b_F the common limiting vector of
2026-12-13-005445, for any sequence of growing labels W of either
sign one has

    limsup p(W)[W] ≤ b_F     coordinatewise.                       (2)

Indeed for any Y∈f and any sufficiently long negative label U,
the heart joint evaluation gives

    hom_B(Y,U) p(U) ≤ p(Y),

by applying the additive length to the joint epimorphism
Y[1]→U[1]^h. Dually hom_B(T,Y)p(T)≤p(Y) for Y∈t and sufficiently
long positive T. For each fixed S, long labels admit S. Use the
first test with Y=S e_i. Since hom_B(S e_i,U)≥dim e_i U,
one gets p(U)[U]≤−L_Sᵀ θ. Dually p(T)[T]≤L_S θ. Pass first
along the labels and then along the stages to obtain (2).

## The stage quadratic controls translations of all labels

For every positive S-label T and every negative S-label U,

    q(S) = θᵀ L_S θ ≥ p(T) p(f τ_S T),
    q(S) ≥ p(U) p(t τ_S⁻ U).                                      (3)

In particular at the elementary pair q(S)≥p(T)p(U), since
τ_S T→U is epic there and factors through f τ_S T with kernel
in f.

For clarity take rational g tending to θ strictly from below,
and write M_g,N_g for the tilting and translated modules over S
using homogeneous multiplicities in the original coordinates.
Take classical full chambers; the assertions about passage
to S are in 2026-12-13-005445. The S-weight on a finite
S-module is g evaluated on the restriction class. Thus M_g∈t.
We have hom_S(M_g,T)=g[T] eventually by strict positivity on
the nonzero quotients of T. By Auslander–Reiten translation,

    hom_S(T,M_g) = hom_S(τ_S T,N_g) = −g[f τ_S T]  eventually.

The first Hom has no maps factoring through projectives since
S∈f. On the translated side there are no maps from injectives
to N_g, since every injective belongs to t and hence to the
chamber torsion class for g sufficiently close. These facts
justify the ordinary Hom dimensions in place of the stable
ones. The second equality is the usual chamber formula at
the fixed module τ_S T: the torsion radical stabilizes at t
by the strict signs on its finitely many quotient and submodule
vectors.

All S-maps M_g→T form a subspace of the B-map space.
The joint epimorphism for T in ordinary modules thus gives
an epimorphism M_g→T^h for a basis of these S-maps after
clearing denominators. Precomposition injects the space of
maps T^h→M_g into End_S(M_g). Thus gᵀL_S g is at least the
product of the two displayed Hom dimensions, by the classical
tilting Euler formula. Let g tend to θ. Apply the same argument
to the opposite algebra with its opposite signs for the other
inequality.
