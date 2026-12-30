# A moving exceptional object gives infinite grade without lifting a predecessor

Date: 2026-12-25T11:51:12+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

We give the last step of another construction from a hereditary
quiver. It uses a genuine autoequivalence and two elementary ring
constructions. There is no localization or compact lifting step.
The first ring can already have singularities.

Use left modules over a field k, cochains, derived operations,
D for k-duality and [−,−] for all graded maps. A proper complex has
finite total k-cohomology. A connective algebra has no positive
cohomology. Write Uᵛ=RHom_B(U,B) and call U exceptional if the
unit k→RHom_B(U,U) is an equivalence.

## The input and result

Let B be a proper connective dg algebra, T an autoequivalence induced
by an invertible derived bimodule, and X a proper exceptional complex
with proper Xᵛ. Suppose that for m>0

    [T^m X,X]=0,                 Xᵛ ⊗_B T^m X = 0.                      (1)

Then we can construct a proper connective dg algebra with a
one-dimensional exceptional simple of infinite grade. In particular
there is an ordinary finite-dimensional algebra over k with a
one-dimensional injective simple S satisfying

    Hom(S,regular)=0,             Extⁱ(S,regular ⊕ S)=0  for i>0.

One may use any shift of X. This is a version of the [square-zero
orbit calculation](2026-12-08-201352-two-triangles-from-a-successor-to-an-ordinary-auslander-reiten-witness.md)
for a possibly nonperfect start, followed by the [corner
argument](2026-12-08-192254-an-atlas-of-features-forced-on-an-algebra-with-a-simple-of-infinite-grade.md).
We include the proof. Both related results have status proved/agent.

## 1. Shift the ideal

Shift X to make it connective. Set F=T[h], N=F B with both actions,
and R=B⋉N. Take h large enough that both N and RHom_B(X,N) have
strictly negative cohomology. This is possible since T B belongs
to thick(B), and Xᵛ is proper. An invertible kernel is perfect
on both individual sides by preservation of compact objects by
the equivalence and its right-module counterpart. Use a connective
model up to quasi-isomorphism. Let M be X inflated to R.

For any B-complex Y, writing I for inflation, there is a triangle

    I F Y → R ⊗_B Y → I Y → .

Apply it first to Y=F^i X. For i>0 the middle terms have no maps
to M by (1). Iterating in any fixed degree gives zero maps from
the first inflated iterate to M, since F^i X[i] moves arbitrarily
far into negative degrees. The triangle for i=0 then gives
[M,M]=k.

For the regular calculation use projection π:R→N. The pairing
(r,s)↦π(rs) identifies the left R, right B bimodules

    R ≃ RHom_B(R,N).

Indeed after restriction the two comparisons are the identity on N
and the right action B→RHom_B(N,N), invertible because F is fully
faithful. Thus by coinduction

    Res Mᵛ_R ≃ RHom_B(X,N).

This proves that Mᵛ_R is proper and strictly negative.

We also have

    Mᵛ_R ⊗_R M = 0.                                                    (2)

For each i≥0 its pairing with R⊗_B F^i X is

    RHom_B(X,N) ⊗_B F^i X ≃ Xᵛ ⊗_B F^{i+1} X = 0.

For the isomorphism use Xᵛ⊗_B N≃RHom_B(X,N). This holds without
perfection of X by perfection of N on the left, checking first
on B and then finite cones and summands, with the right action
retained. Now tensor the triangles above with Mᵛ_R. They identify
the left side of (2) with Mᵛ_R⊗_R I(F^i X)[i] for every i. The
upper bound tends to −∞ since tensor over a connective algebra adds
upper bounds, as one sees by a free resolution downwards. This
proves (2).

## 2. A two-by-two matrix

Let A=REnd_R(R⊕M)ᵒᵖ, with e selecting R. This is proper connective:
the four entries, before the opposite, are Rᵒᵖ, M, Mᵛ_R and k
up to cohomology. Put

    S = cone(Ae ⊗_{eAe} eA → A)

as a bimodule. The map is multiplication. The three entries meeting
e cancel, and the fourth has source (2) and target the endomorphisms
of M. Hence S is one-dimensional in degree zero as a left module
and eS=0 in the derived category. It is a simple in the heart.
Mapping the triangle to S gives [S,S]=k. Also the action gives

    A ≃ RHom_{eAe}(eA,eA)

as left A-modules by the definition of A with the appropriate
action by precomposition. In detail eAe=R, eA=R⊕M on the left,
and the map uses right multiplication on eA. Thus adjunction gives
RHom_A(S,A)≃RHom_R(eS,eA)=0.

Use [ordinary realization](2026-12-24-125944-keeping-the-whole-category-of-infinite-grade-in-an-ordinary-realization.md#1-ordinary-realization)
on the left. It retains the exceptional simple and its infinite
grade. If injectivity is desired, add a single source with this
simple as the radical of its projective, as in §2 there. Equivalently
put the source in just before ordinary realization and use [source
preservation](2026-12-25-113249-a-single-comparison-removes-self-extensions-and-keeps-the-source.md#3-keep-the-source). The result
is nonprojective since a nonzero projective has a nonzero map into
the regular module. This proves the claim.
