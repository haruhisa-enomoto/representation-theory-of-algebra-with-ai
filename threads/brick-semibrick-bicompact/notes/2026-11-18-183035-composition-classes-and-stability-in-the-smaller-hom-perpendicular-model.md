# Composition classes and stability in the smaller Hom-perpendicular model

Date: 2026-11-18T18:30:35+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let S be a finite left finite semibrick in mod A over an algebraically
closed field. Put T=T_A(S), F=T^⊥, and write R(S) for the modules
with zero Hom both to and from S. The smaller model identifies R(S)
with a torsion class K in mod B, where B has n−|S| simples if A has
n. An object of K will be written X and its corresponding A-module M_X.
[The heart, corner induction, and equivalence on K](../../brick-conjectures/notes/2026-09-29-062036-hom-perpendiculars-as-torsion-classes-in-smaller-algebras.md#constructing-the-heart-and-the-finite-module).

**Theorem.** There is a surjective integral linear map π from the
ordinary class lattice of A to that of B, with kernel freely generated
by the classes of S, such that [X]=−π[M_X] for every X∈K. Any nonzero
equal-class one-way zero-Hom pair in K gives an infinite common-vector,
common-weight stable brick family in A. If S together with a collection
of lifts M_X is stable for an integral weight θ on A, the corresponding
B-modules X are stable for the unique integral weight η satisfying
ηπ=−θ. In particular, if A is E-finite, every finite semibrick in K
has independent ordinary B-classes and a common integral B-stability
weight. These assertions refer to ordinary classes and all ordinary
quotients of the B-modules.

## Comparing the two lattices

Recall the bounded two-term heart H whose unshifted simple objects
are S, its exact equivalence Φ:H→mod Γ, and the idempotent e retaining
all the other simple labels. Put B=eΓe. The functor L=Γe⊗_B− is
fully faithful and right exact. For X∈K its image in the heart is
Φ⁻¹LX=M_X[1], with eLX=X. The class map K₀(H)→K₀(Dᵇ(mod A)) is
an integral isomorphism, as for every bounded heart. Compose its
inverse with Φ and the class map of the exact functor e(−). On the
basis of Γ-simples the final map omits the labels of S and takes the
others to the distinct B-simples. This gives π with the asserted
kernel. The shift of M_X accounts for the minus sign.

Now take nonzero X,Y∈K of equal B-class with Hom_B(X,Y)=0. Then
[M_X]−[M_Y]=Σᵢ cᵢ[Sᵢ] with integer coefficients. Add the negative
terms to M_X and the positive terms to M_Y, with positive
multiplicities. The augmented modules have equal A-class and retain
the Hom vanishing. Indeed the two lifts belong to R(S), the new
terms on opposite sides use different members of S, and the two
lifts have the same Hom as X,Y. [Stable subquotients of a one-way
zero-Hom pair](2026-11-18-182758-stable-brick-families-from-equal-composition-classes-and-one-way-zero-hom.md) now give the stable family. The
same comparison applied to a dependent semibrick in K produces a
dependence among its lifts and S, which are a single A-semibrick.

## Quotients in the reduced algebra

Suppose θ stabilizes S and some M_X. It kills the kernel of π, so
ηπ=−θ defines an integral weight with η[X]=θ[M_X]=0. All modules
in T have nonnegative θ-weight. More precisely any T-module of
zero θ-weight belongs to Filt(S). Indeed T is the filtration closure
of quotients of finite sums of S. Refining by the images of the
successive summands gives a filtration by quotients of individual
members. A nonzero proper quotient of a θ-stable member has strictly
positive weight. Thus all factors of a zero-weight T-object lie in S.

For a proper nonzero B-quotient X↠Y, the module Y still lies in K.
The corresponding map is an epimorphism in H since L is right exact.
Write Z for its heart kernel. Standard cohomology gives the exact
sequence of A-modules

    0 → H⁻¹Z → M_X → M_Y → H⁰Z → 0,

with H⁰Z∈T. The middle map is nonzero by faithfulness. Its image,
as a quotient of M_X, has nonnegative θ-weight, strictly positive
if it is a proper quotient. Also H⁰Z has nonnegative weight. If it
is nonzero of weight zero, it is filtered by S, giving a nonzero
map M_Y→Sᵢ through its last factor. This contradicts M_Y∈R(S).
If the image has weight zero and H⁰Z=0, the middle map is both
injective and surjective. Full faithfulness and the equivalence on
K would make the original quotient an isomorphism. Consequently
η[Y]=θ[M_Y]>0 for every proper nonzero quotient. This is precisely
ordinary η-stability of X.

When A is E-finite all its finite semibricks are jointly stable.
Indeed failure gives a finite equal-class zero-Hom pair by strict
separation on proper submodules, which the stable-subquotient
theorem excludes. The lifts of any finite B-semibrick contained in
K together with S are an A-semibrick. Apply the preceding quotient
argument and the lattice comparison. In a proposed counterexample
the reduced torsion class therefore satisfies the equal-class test,
the independence condition and simultaneous stability. Its objects
can still have unbounded length, and stable families in mod B may
lie outside K.
