# A shortest quotient exposes the missing weight

Date: 2027-01-01T03:17:16+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

This replaces §2 of [Two simple objects](2027-01-01-025906-two-simple-objects-for-the-missing-end.md).
A shortest failed quotient of value zero belongs to the class we are maximizing.
Polyhedral duality turns that fact into a certificate for the weight. Compactness
is used for chains. Two smaller problems at a face still enter the proof.

## The separation lemma

For finite modules use Tₓ,tₓ for weak and strict positivity on nonzero quotients,
Fₓ=tₓ^⊥ for nonpositivity on submodules and Jₓ=Tₓ∩Fₓ. Take a nonzero pointed rational
polyhedral cone D of weights and a quotient-closed class V. Write M(x)=V∩Tₓ for x∈D∖{0}.
Say A passes at x if A∈tₓ. Suppose a finite list of nonzero modules in V has
these two properties.

* At every nonzero relative boundary weight some module passes.
* At any weight giving an inclusion-maximal M(x) all fail.

Then some rational x in the relative interior satisfies

    M(x) ⊆ M(y)   ⇒   y ∈ ℝ₊x.                                      (1)

Indeed every M lies in a maximal one. For a chain, requiring the union to lie in M(y)
imposes closed inequalities on the compact set of unit directions in D, with the finite
intersection property.

Take the positive dual D* in the dual of span D, using module classes as linear forms
there. Form the cone

    C = ⋂ (D* + cone{−[Qᵢ] : all i}),

over all choices of one nonzero quotient Qᵢ per listed module. There are finitely many
choices of classes. C contains the full-dimensional D* and is proper, since any maximal
weight is nonnegative on C by choosing failed quotients. Choose a facet of C with inward
normal x. One of the finitely many cones in the intersection has this same supporting
hyperplane, by taking a point in the relative interior of the facet. Thus x is rational
up to scale, belongs to D, and fails every test. In particular it is interior to D.

Now choose **shortest** quotients Qᵢ with x(Qᵢ)≤0. For h interior relative to this facet,
write h in the corresponding sum. Since x(h)=0 and x is interior to D, we get

    h = −Σ cᵢ[Qᵢ],       cᵢ≥0,        cᵢ>0 ⇒ x(Qᵢ)=0 ⇒ Qᵢ∈M(x).

The last implication holds because every proper nonzero quotient then has positive value.
For any maximal M(z) containing M(x) this gives 0≤z(h)≤0. Hence z is proportional to x.
This proves maximality of M(x) and then (1) for every y as stated. For the empty list
the intersection consists of the single cone D*.

## The missing-end argument

Use the heart facts and pencils in [§1](2027-01-01-025906-two-simple-objects-for-the-missing-end.md#1-preparing-a-single-simple-object)
over an algebraically closed field. The heart Hₓ is Fₓ[1] ∗ tₓ, with subobject first.
Let S be a sincere sum of distinct Sᵢ stable throughout
the relative interior of D={x : S∈Jₓ}. Put V={}^⊥S. A pencil means two independent
extensions of V₀ by U₀ with x(V₀)>0 and all nonzero combinations having semistable
middles of class b[S], b>0.

Suppose no weight of D gives a pencil. We show there are rational interior weights u,p
with length tilts and

    tᵤ=V,       Tₚ=Filt Fac S,       Jᵤ=Jₚ=Filt S.

Interior always means relative interior. Take a counterexample of least dimension d of
D, allowing all finite-dimensional algebras. Dimension zero gives all ordinary simples.
By duality and sign reversal assume the upper endpoint u fails. Indeed the other
endpoint is the dual upper one, since negation interchanges strict positivity and
the perpendicular of weak positivity, and the two extension ends exchange roles.

**What maximality forbids.** No maximal M(x) admits a weight vanishing on the Sᵢ
uniformly positive on M(x), meaning bounded below by a positive multiple of length.
Otherwise approximate by a rational u preserving the margin and equations. The proper
nonzero quotients of Sᵢ lie in M(x) by stability and Hom-orthogonality, so u
is interior and M(x)⊆tᵤ⊆M(u), giving equality. Subtract a little ordinary length to
give the tilt Hᵤ a positive integral size after scaling. If tᵤ≠V, choose 0≠X∈V∩Fᵤ
and a simple heart quotient C[1] of X[1]. Then C∈V by epimorphy, and every proper
quotient belongs to tᵤ by simplicity. Give C[1] and the Sᵢ[1] size zero and the
remaining heart simples size one. This nonzero weight (a positive ordinary simple
has an unshifted simple subobject) lies in D and adds C while keeping tᵤ, impossible.
Thus tᵤ=V and any additional stable type would belong to V, giving the desired u.

**One test per face.** For a proper nonzero face G of dimension g let B collect
the distinct stable factors of S there. We use minimality twice in complementary spaces.

| Problem | Dimension | Output |
|---|---|---|
| B in the original category | g | p interior to G with Tₚ=Filt Fac B, Jₚ=Filt B and Hₚ length |
| S in Jₚ | d−g | q killing Sᵢ uniformly positive on V∩Jₚ |

Indeed the tight submodules of S show that the cone for B is G. A pencil for B pads
to one for S by the omitted multiplicities. Now Jₚ[1] is Serre in the finite module
category of §1. The B classes are independent as shifted heart simples. Restriction
onto its weight space has kernel span G by the tight equations and carries span D
onto the space killing Sᵢ, the internal span by strict stability. S is sincere there.
An internal pencil lifts by adding a large multiple of p to an extension of its weight,
since only p-tight submodules matter, they are internal, and the classes tested are
finite in number. This proves both applications of minimality.

Extend q to be uniformly positive on V∩Fₚ by giving heart simples outside Jₚ[1]
sufficiently negative values. For R there take the largest Jₚ[1]-quotient Q[1] of
R[1]. Then Q∈V by testing maps to S[1]. The kernel has no simple quotient in Jₚ[1],
so its length is bounded by a constant times its number of outside factors by the
top estimate of §1. This gives the extension, with sign reversed by shift.

Take a generator A of tₚ under quotients of sums, nonzero since p has both signs. It belongs to V since S∈Fₚ. It
passes throughout the interior of G since tₚ is filtered by quotients of Bᵢ and no
nonzero member can be filtered just by whole Bᵢ. If A passes at x, x is uniformly
positive on tₚ by the finitely many quotient classes of A. Thus x+εq is uniformly
positive on M(x) for small ε>0. Split off the tₚ-radical and use q on the quotient,
still in M(x) and now in Fₚ. This excludes maximality, proving both list conditions.

**The contradiction.** At the rational x of (1), any v nonnegative on Jₓ and killing
S preserves M(x) under x+εv by [one-sided perturbation](2027-01-01-025906-generation-modulo-the-semistable-category-by-one-pullback.md).
Indeed v kills all Sᵢ by additivity. Hence v is proportional to x. By separation [S]
is interior to the cone of Jₓ-classes in x=0 (a convex cone contains the relative
interior of its closure). The simple quotient argument in §1 gives a pencil unless
Hₓ is length. In a length tilt the independent stable classes must all occur in S by
interiority. Thus M(x)=tₓ by torsion decomposition, giving the forbidden uniform margin.

## Starting and finishing

For sincere W start with x(L)≤0 for submodules of W. Pass to a face given by a
sincere semibrick S⊆W as in the [elementary reduction](2026-12-29-090404-choosing-the-weight-using-finite-length-tilts.md#reduction-to-simultaneous-stability).
One moves an indispensable submodule inequality to equality at a time, keeping the
proper ones strict. If the upper endpoint exists then {}^⊥W⊆{}^⊥S=tᵤ⊆{}^⊥W,
contradicting failure of functorial finiteness since Hᵤ has length.

Given the resulting pencil, choose an extreme ray θ of simultaneous semistability
of S and the middles with θ(V₀)>0. The common class gives finitely many inequalities.
Any functional nonnegative on Jθ killing S kills the middles and hence all tight
submodules. Their equations determine the ray. Thus [S] is interior in θ=0, and
the pencil excludes length. This is the input to §§3–4 of Two simple objects.
