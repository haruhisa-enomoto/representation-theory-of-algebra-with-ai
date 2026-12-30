# What happens to the limiting class after tilting

Date: 2026-12-29T03:57:04+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. A necessary condition on the face

Let W be a sincere module over a finite-dimensional algebra, and use
ordinary composition vectors. Put

    K = {z : z[N]≤0 for every N ⊆ W},      V = {}^⊥W.

Write T_z for nonnegative weight on all quotients. The weight z
can be real. Take a nonzero z in K and write G for the face with z
in its relative interior. Suppose there are nonzero Xⱼ in V ∩ T_z
such that

    [Xⱼ]/ℓ(Xⱼ) → b,       b ∈ cone{[N] : N ⊆ W, z[N]=0}.            (1)

Here ℓ denotes composition length. This forces G proper since b
has sum of coordinates one. We show that one of the following holds.

* Some nonzero modules X in V and Y in Filt Sub W have the same
  class and are both z-semistable.
* The [perpendicular on G](2026-12-29-011905-the-perpendicular-attached-to-a-face-of-the-submodule-inequalities.md)
  is noncompact.

Indeed let L be the largest z-tight submodule of W, let C be the
sum of its distinct stable factors and put

    V_G = {}^⊥(C ⊕ W/L),         J = Filt C.

Suppose V_G is compact. In the finite tilt at V_G all summands
of C[1] are simple by the face result. Thus J is a finite module
category by shifting into this Serre subcategory. Its simple classes
are independent in the ambient class space. Give those shifted
simples size zero, all others size one, getting a weight w as
in the face result. It is zero on J and uniformly positive on
V_G after length normalization, by finite generation and the
finitely many quotient classes of a generator.

Decompose Xⱼ by V_G into a submodule Aⱼ in V_G and a quotient
Qⱼ in Filt Sub(C ⊕ W/L). Then Qⱼ belongs to J. Indeed z is
nonnegative on the quotient while every piece of the filtration
by submodules of individual summands has weight at most zero.
Equality allows only whole stable factors from C, since all
nonzero submodules of W/L have strictly negative weight. Hence
w[Xⱼ]=w[Aⱼ]. All the tight submodules of W belong to J, so w[b]=0
and ℓ(Aⱼ)/ℓ(Xⱼ) tends to zero.

Now Qⱼ belongs to the internal left perpendicular of L in J.
It has normalized classes tending to b, with the same convergence
in the internal class space if still normalized by ordinary length.
This uses independence. The b in (1) belongs to the internal
submodule cone of L, since tight submodules of W are subobjects
of L in J. The internal perpendicular is therefore noncompact by
strict separation for a compact perpendicular, which would be
uniform by finite generation. By
[the equal-class criterion](2026-12-29-020045-equal-classes-at-one-semistable-weight.md#1-the-criterion)
there are nonzero internal modules of the same class, one in the
perpendicular and the other in the internal Filt Sub L. They remain
z-semistable with equal classes in the ambient category. The first
has no maps to W/L by the weights, hence lies in V. The second
belongs to Filt Sub W. This gives the first alternative.

## 2. Producing (1) on a smaller algebra

Use the setting and notation of the
[limiting class result](2026-12-29-035704-a-limiting-class-in-the-span-of-the-test-semibrick.md).
Let U be any functorially finite torsion class contained in V
making all Sᵢ[1] simple in the tilt H. Take a maximal M(x) containing
U. Such a choice is possible by taking the ordinary weight from
the size zero on the Sᵢ[1] and positive on the other simples, and
then maximizing. The Sᵢ belong to U^⊥, so the weight lies in D
and is nonnegative on U.

Apply [tilted deletion](2026-12-29-003955-three-surviving-vertices-by-tilting-and-deleting-a-simple.md)
to the heart H=U^⊥[1] ∗ U. Write E for the restriction to the
corner Γ deleting the Sᵢ[1], I for an ordinary injective cogenerator,
and

    W′=E(t_U I),        V′={}^⊥W′.

Then Γ has rank d, W′ is sincere and there is a unique z with
x=−z E on the heart lattice. This z belongs to K(W′), since
x is nonnegative on U. There is no pair in the first alternative
of §1 for W′ at any nonzero point of that cone, by
[the tilted obstruction](2026-12-29-020045-equal-classes-at-one-semistable-weight.md#3-the-minimal-face-version-and-tilted-deletion).

Take the modules Yⱼ in M(x) of the limiting class result and
decompose by U as

    0 → Tⱼ → Yⱼ → Rⱼ → 0,        Tⱼ ∈ U,       Rⱼ ∈ U^⊥ ∩ M(x).

Put Xⱼ=E(Rⱼ[1]) and Zⱼ=E(Tⱼ). Tilted deletion gives Xⱼ in V′.
Also Zⱼ embeds in a sum of W′ by the embeddings in the tilted
heart. We have Xⱼ in T_z. Indeed a quotient of Rⱼ[1] in H has
the form R′[1], where the ordinary cokernel of Rⱼ→R′ belongs to U.
Thus x[R′]≥0, and restriction takes these quotients onto all
quotients of Xⱼ by lifting submodules and quotienting. Moreover

    ([Zⱼ]−[Xⱼ])/ℓ(Yⱼ) → 0

by the class identity in the tilt, since the class map E kills
exactly the span P under that identification.

The lengths of the two images together are bounded below by a
positive multiple of ℓ(Yⱼ). In fact Tⱼ in H has no subobject
among the Sᵢ[1], and Rⱼ[1] has no quotient among them by Rⱼ in V.
In the finite heart their lengths are bounded by a constant
times the lengths of the restrictions, using respectively
injective envelopes and projective covers at the retained vertices.
Ordinary lengths are bounded by a constant times the heart lengths
for these objects, using the finite list of simple classes.
The earlier convergence now shows that Xⱼ has length at least a
fixed positive fraction of ℓ(Yⱼ) for large j.

Pass to a convergent subsequence of normalized Xⱼ classes with limit
b. This is also the limit for Zⱼ, so b lies in the closed polyhedral
cone of submodule classes of W′. Indeed submodules of sums have
filtrations by submodules of the individual copies. On the other
hand z[b]≥0 by membership of Xⱼ in T_z. Hence z[b]=0 and the
cone can be restricted to the tight rows. This proves (1) for W′.

## Canonical implications

For **every** such finite tilt the selected maximal class therefore
gives a nonzero proper face of K(W′) with noncompact perpendicular.
It contains a solution of the ordinary missing-weight test by the
minimal dimension d, since the face has dimension at most d−1.
The issue is the inequality on tight rows in the
[stronger lifting test](2026-12-29-003955-three-surviving-vertices-by-tilting-and-deleting-a-simple.md#statement).
The argument forces actual noncompactness on this face without
assuming that the asymptotic equality of classes is attained.
