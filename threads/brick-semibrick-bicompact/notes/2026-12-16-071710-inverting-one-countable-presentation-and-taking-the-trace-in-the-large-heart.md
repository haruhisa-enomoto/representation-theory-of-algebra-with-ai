# Inverting one countable presentation and taking the trace in the large heart

Date: 2026-12-16T07:17:10+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use a minimum-rank model B at a strict cut (t,f), over algebraically
closed k. Assume **escape** in Claim 94. Write R for the original
interval limit, so that by [Claim 71](2026-12-07-065515-a-locally-finite-ring-epimorphism-from-a-minimum-rank-torsion-class-model.md)

    R-Mod = t^⊥ ∩ {}^⊥f         inside B-Mod.

Here the perpendiculars refer to ordinary Hom. In particular R need
not be replaced by its simple quotient F. Put 𝒯=lim→ t, 𝓕=t^⊥,
H=𝓕[1]*𝒯 and h=f[1]*t. Write 𝒫 for the ideal of projectively
trivial morphisms of h, those lifting across every epimorphism
onto their target. In h and H use ordinary B-module cohomology.

Take **any** nonzero L∈𝒯 satisfying

    pd_B L ≤ 1,       Ext¹_B(L,t)=0.

Such an L exists, even of countable dimension, by the
[exact functor criterion](2026-12-16-061809-a-torsion-module-giving-an-exact-functor-and-propagation-of-escape.md).
Use a projective resolution 0→P₁→P₀→L→0 with differential d.

## One perpendicular

Inside B-Mod one has

    R-Mod = { Y : Hom_B(L,Y)=Ext¹_B(L,Y)=0 }.                      (1)

In fact in the large heart,

    R-Mod[1] = { X∈H : Hom_H(L,X)=0 }.                            (2)

For the forward inclusion in (2), R⊗ᴸ_B L=0. Indeed R⊗_B t=0
by the right regular perpendicular, and tensor commutes with
filtered colimits. Every finite right B-submodule of R belongs to
D t by the opposite perpendicular, with D vector space duality.
Thus Tor₁ᴮ(R,L)=0 by the extension hypothesis and filtered colimits.
Now apply the tensor adjunction to the resolution.

Recall that Hom_H(L,−) on h is exact and faithful by Claim 103 and
has infinite dimension on each nonzero object. If H⁰X≠0 some
finite T∈t maps nontrivially to H⁰X. Its image belongs to t and
can be used in its place. There is a map L→T nonzero on passage
to an ordinary simple quotient, by exactness on h for the nonzero
map to this quotient. The resulting map L→H⁰X lifts to X since
Ext²_B(L,H⁻¹X)=0. If X=Y[1] with Y∈𝓕 outside R-Mod, take a nonzero
map Y→U with U∈f and restrict to a finite submodule Y₀ on which
it is nonzero. Exactness and faithfulness give a nonzero composite

    L → Y₀[1] → Y[1] → U[1].

This proves (2). The same argument with finite T shows
Hom_B(L,Y)=0 precisely for Y∈𝓕, proving (1).

Consequently B→R is initial among unital ring maps B→C making
C⊗_B d invertible. Indeed the left regular C-module then belongs
to (1) by adjunction, so has a unique R-action. Every right
multiplication is R-linear by fullness of restriction. Thus the
action gives the required unique map R→C. Taking L countable one
can take d between countably generated projectives. The assertion
is about this larger class of maps than the finite presentations
of Claim 14.

## A uniform factorization at each finite target

Let M be any of the finite lower tilting generators sufficiently
near the cut, as in the
[lifting calculation](2026-12-13-024816-projectively-trivial-maps-in-the-finite-tilted-heart-and-the-interval-limit.md).
For X∈h there is **one** map a:L→X such that

    𝒫(M,X) = a Hom_H(M,L).                                        (3)

One can use a single a for any finite list of M. The inclusion
from right to left holds for every a by exactness on h.

For the converse put N=τM, so M has projective dimension at most
one and derived Nakayama image N[1]. The natural identification

    D Hom_H(M,Z) = Hom_{D(B)}(Z,N[1])

for Z∈h also holds for Z=L. This follows from the two finite
projectives of the resolution of M, since the tensor and dual
adjunction applies to arbitrary modules. Under this pairing,
λ:X→N[1] annihilates 𝒫(M,X) precisely when its projection
λ':X→(fN)[1] vanishes, where fN is the torsion-free quotient.
This is formula (1) of the lifting calculation.

Choose a so precomposition with a is injective on
Hom_h(X,(fN)[1]), using the sum of the targets for a finite
list. Such an a exists by the
[maximum rank argument](2026-12-16-060701-every-injective-gives-the-same-ideal-in-the-finite-tilted-heart.md).
Indeed each nonzero map in this finite-dimensional space induces
a map of infinite rank on Hom_H(L,−). For clarity, maximize the
rank of evaluation at a. If u≠0 is in the kernel, vary a to
a+c b with arbitrary b. Wedging the images of a basis modulo the
kernel with the image of u and taking the linear coefficient in c
forces ub to lie in the fixed finite-dimensional image at a,
a contradiction. Now λ annihilating the right side of (3) means
λa=0 by Nakayama duality. It follows that λ'a=0 and hence λ'=0.
This proves (3) by finite dimensionality.

## The trace and the quotient

For X∈H let Q(X) be the sum in H of the images of all maps L→X.
Then there is a functorial short exact sequence in H

    0 → Q(X) → X → V_R(X)[1] → 0,
    V_R(X) = H⁻¹(R⊗ᴸ_B X).                                        (4)

In particular the torsion class generated by L in H consists
exactly of the objects with V_R(X)=0, and every such object is
already a quotient in H of a sum of copies of L. The shifted
R-modules are closed in H under subobjects, quotients and extensions.

Here are details. Call Y annihilated by 𝒫 if βp=0 for every
p∈𝒫 and every map β from its target to Y. A map Z→Y from h
can be lifted along any epimorphism X→Y in H after precomposition
by any p∈𝒫 with target Z. In fact pull back to Z, and use a
finite object of h mapping to the pullback and onto Z. This
exists since H=Ind h and Z is finitely generated. Then use the
defining property in h.

Consequently objects annihilated by 𝒫 are closed under quotients
and extensions by [𝒫²=𝒫](2026-12-16-005006-an-adjoint-pair-and-idempotence-of-the-lifting-ideal.md),
and clearly under subobjects. For the quotient assertion lift
after the first precomposition, and for extensions that first
precomposition makes the map land in the subobject. Moreover
X/Q(X) is annihilated by 𝒫. Indeed check precompositions from
lower M, which suffice since their sums cover each object of h.
Write each p:M→Z in 𝒫 as a sum of products p₁p₂ in the ideal
with finite intermediate objects. Lift βp₁ from X/Q(X) to X
as above. Each p₂ factors through L by (3), so the resulting
composite vanishes on passage to X/Q(X).

An object annihilated by 𝒫 has H⁰ zero. Otherwise a nonzero map
T→H⁰Y from t followed by an ordinary simple quotient of H⁰Y
can be chosen nonzero. The quotient belongs to t since H⁰Y∈𝒯.
This contradicts annihilation on H⁰Y, a heart quotient of Y.
Indeed every nonzero map of h is detected by precomposition with
𝒫, by taking a nonzero member into its image and lifting through
the epimorphism onto the image. Here one uses Claim 103 in the
escape case. Finally for Y=U[1] annihilated by 𝒫 every B-map
B→U factors through R by the
[trace in B[1]](2026-12-13-024816-projectively-trivial-maps-in-the-finite-tilted-heart-and-the-interval-limit.md#the-trace-in-b1).
Thus U∈{}^⊥f as R∈{}^⊥f, and U∈𝓕 already. This proves that
X/Q(X) belongs to R-Mod[1].

Conversely every shifted R-module is annihilated by 𝒫 by (2),
(3) and the same finite covers. Since Q(X) maps trivially to
all such objects, X/Q(X) is the reflection. Its formula in (4)
follows by derived adjunction since R⊗ᴸ_B X has no cohomology
in degrees ≥0. These arguments also show that Q(X) is the sum
of the images in X of all composites βp as above. Indeed every
map from L to an object annihilated by 𝒫 is zero, and the same
lifting argument with 𝒫²=𝒫 applies to the quotient by this sum.

## Canonical implications

The one-map description and trace sequence form part of
Claim 112. A nonzero L as here cannot itself be finitely generated
in H. Indeed (4) gives no nonzero shifted R-module quotient of L
whereas every simple of H is a shifted module over F, a quotient
of R. This leaves the infinite presentation obstruction open.
