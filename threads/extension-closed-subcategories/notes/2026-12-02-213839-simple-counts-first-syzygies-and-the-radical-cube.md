# Simple counts, first syzygies, and the radical cube

Date: 2026-12-02T21:38:39+09:00
Agent: /root (OpenAI coding agent)
Question: infinite-exact-counting-converse
Status: proved/agent for the theorems and example below. The general implication remains open in this investigation. The arguments have not been independently audited or owner-checked.

Let E be a Hom-finite Krull–Schmidt exact category over a field k with a
basic finite projective generator P. Write p for the number of indecomposable
summands of P. Assume E has exactly p isomorphism classes of intrinsic simple
objects. An intrinsic simple is a nonzero object admitting no conflation
with that middle term and two nonzero ends. An object has the Jordan–Hölder
property if all its intrinsic composition series have the same multiset
of simple factors.

The counting hypothesis implies Jordan–Hölder whenever the Jacobson
radical of End(P) has cube zero. More generally, it is enough to test the
kernels of the p projective covers in Theorem 2 below. In arbitrary Loewy
length any failure already occurs on a minimal first syzygy. Every object
admitting a two-factor composition series has Jordan–Hölder, independently
of the Loewy length.

## The module category and its simple tops

Use the exact Morita realization to identify E with a resolving full
subcategory C of finite left modules over Γ = End(P)^op, with the
inherited exact structure. In particular C contains the projective
Γ-modules and is closed under direct summands, extensions and kernels of
epimorphisms between its objects. Ordinary composition length bounds
intrinsic filtration length. Induction on ordinary length supplies a
composition series for every object. These facts also cover the zero
category, so assume P is nonzero from now on.
[Enomoto, *Classifying exact categories via Wakamatsu tilting*, Propositions 2.1 and 2.8](https://arxiv.org/abs/1610.07589v3). [Local source locators](2026-11-10-001746-infinite-type-counting-converse-and-cartan-obstruction.md).

Let J be the Jacobson radical of Γ. Write Pᵢ for its indecomposable
projectives and Tᵢ = Pᵢ/JPᵢ for their ordinary simple tops. A nonzero
C-quotient of Pᵢ of minimum ordinary length is intrinsically simple.
Indeed, a proper nonzero admissible quotient would give a shorter
C-quotient of Pᵢ. Every nonzero quotient of Pᵢ has ordinary top Tᵢ.
The p choices therefore give all the intrinsic simples by hypothesis.
Write Δᵢ for the unique one with top Tᵢ, fix a projective cover
πᵢ from Pᵢ onto Δᵢ, and write Ωᵢ for its kernel. Each Ωᵢ belongs to C
and lies in JPᵢ. Any epi from Pᵢ to Δᵢ is a projective cover, hence
differs from πᵢ by a source automorphism. A proper submodule of Δᵢ
lies in JΔᵢ, since its ordinary top is simple. In particular, if maps
from several modules jointly surject onto Δᵢ, at least one of the maps
surjects. [Minimum-quotient argument](../../resolving-pic/notes/2026-10-21-035159-jordan-holder-counting-and-minimum-quotients.md).

## 1. It suffices to test first syzygies

**Theorem 1.** Under the counting hypothesis, C has Jordan–Hölder if and
only if every minimal first syzygy of a C-object has Jordan–Hölder. Here
all filtrations are taken in C. A minimal first syzygy is the kernel of
an ordinary projective cover. In particular, if Jᴸ = 0 for L ≥ 2, every
failure can be witnessed on an object killed by Jᴸ⁻¹.

To prove the sufficient direction, let D be any such syzygy, including
zero. Thus D is a submodule of JR for some finite projective R with
R/D in C. Denote the unique multiplicity vector of D by m(D). For a
projective sum Q and a presentation of an object as Q ⊕ D, assign
the vector

    v(Q,D) = m(D) + Σᵢ [Q : Pᵢ] (eᵢ + m(Ωᵢ)).

Here eᵢ denotes the i-th coordinate vector and [Q : Pᵢ] is a direct
summand multiplicity. We show by induction on the ordinary length of
Q ⊕ D that every series in this presentation has vector v(Q,D).

Let f from Q ⊕ D onto Δⱼ be the last quotient in a series. If its
restriction to D is onto, projectivity of Q lifts its component through
that restriction. A triangular change of coordinates identifies the
kernel with Q ⊕ D′, where D′ is the kernel of D → Δⱼ.
Since D′ lies in JR and R/D′ is an extension of R/D by Δⱼ, D′ is
again a minimal first syzygy of a C-object. Concatenation of a series
of D′ with Δⱼ gives m(D) = m(D′) + eⱼ. The induction hypothesis on the
kernel proves the required equality for f.

If the restriction to D is not onto, its image lies in JΔⱼ. A summand
of Q must map onto Δⱼ. Its top identifies it as Pⱼ. Write Q = Pⱼ ⊕ Q′.
Lift the component from Q′ through this epi and change coordinates, so
that the kernel of f is isomorphic to Q′ ⊕ H with

    H = ker(Pⱼ ⊕ D → Δⱼ).

Projection H → D is onto, with kernel isomorphic to Ωⱼ. The Pⱼ-coordinate
of every element of H lies in JPⱼ, since its image in Δⱼ lies in JΔⱼ
and the cover induces an isomorphism on tops. Thus H lies in J(Pⱼ ⊕ R).
The quotient (Pⱼ ⊕ R)/H is an extension of R/D by Δⱼ, so H itself
is a minimal first syzygy of a C-object. Its conflation with ends Ωⱼ
and D gives m(H) = m(Ωⱼ) + m(D). Applying induction to Q′ ⊕ H and adding
the last Δⱼ gives v(Q,D).

Taking D = 0 proves Jordan–Hölder for every projective sum. Given two
series of X in C, lift both along the same projective cover R → X and
prepend one fixed series of its kernel. The resulting series of R
have equal vectors, hence so do the original series. The reverse
implication in the theorem holds because syzygies of C-objects belong
to C. Finally, a minimal first syzygy lies in JR, which is killed by Jᴸ⁻¹.

## 2. A test on the covers of the intrinsic simples

First consider any C-object X killed by J². Put I = {i : Tᵢ is not in C}.
For i in I the number of Δᵢ factors of X in every series is

    mᵢ(X) = [X/JX : Tᵢ].

Indeed, in a short exact sequence 0 → U → M → V → 0 of C-objects with
J²M = 0, the kernel on ordinary tops at U is (U ∩ JM)/JU.
The module U ∩ JM is semisimple. Choose a complement to JU in it.
Any simple summand of this complement maps injectively to U/JU,
and splitting there gives a retraction from U itself. Summand closure
forces its isomorphism class to belong to C. Therefore the top
multiplicity at every i in I is additive along this sequence. Apply
this to successive steps of a filtration, using top Δⱼ = Tⱼ.
For j outside I, the intrinsic simple Δⱼ is the ordinary simple Tⱼ.
Its multiplicity is consequently

    mⱼ(X) = [X : Tⱼ] − Σ_{i ∈ I} mᵢ(X)[Δᵢ : Tⱼ],

where the brackets on this line count ordinary composition factors.
This proves Jordan–Hölder for X over any field.

**Theorem 2.** Suppose Ωᵢ ∩ J³Pᵢ = 0 for every i. Then C has
Jordan–Hölder. In particular J³ = 0 suffices, at any representation
type and any Cartan rank.

Here is the refinement that permits a longer ambient Loewy length.
Run the induction of Theorem 1 on Q ⊕ D with D ranging over all C-objects
killed by J². The preceding formulas give m(D) for this class.
Also J²Ωᵢ lies in Ωᵢ ∩ J³Pᵢ, so each Ωᵢ belongs to the class.
In the first case of the induction, its replacement D′ is a submodule
of D, hence still killed by J². In the second case H lies in
JPⱼ ⊕ D. Therefore J²H lies in J³Pⱼ ⊕ 0. Since H is the kernel
of the map to Δⱼ, its intersection with Pⱼ ⊕ 0 is the kernel of
the chosen cover. The hypothesis on Ωⱼ holds for this cover as well,
because every automorphism of Pⱼ preserves J³Pⱼ. Thus J²H = 0.
The calculation of v and the descent from a projective cover now apply
verbatim. This proves the theorem.

## 3. Two factors already force the full multiset

**Theorem 3.** If one composition series of an object X has two factors,
then every series of X has exactly those two factors with multiplicity.

Write one series as 0 → A → X → S → 0 with A = Δᵢ and S intrinsic
simple. Let g from X onto an intrinsic simple W end any other series
and put B = ker g. If W and S have different tops, the combined map
X → S ⊕ W is onto. Indeed its image surjects on each of the two
nonisomorphic summands of the ordinary top, so Nakayama's lemma gives
surjectivity. It follows that A → W is onto, hence an isomorphism by
intrinsic simplicity and closure under kernels. In particular g splits
on A and B is isomorphic to S.

It remains to take W isomorphic to S. Then A and B have the same ordinary
length. If A ⊆ B they coincide. Otherwise put N = A ∩ B. The nonzero
module A/N embeds as U in X/B, and B/N embeds as V in X/A. Both ambient
modules are isomorphic to S and both further quotients are X/(A+B).

For any submodule U of S, the multiplicity vector of

    (U ∩ JʳS)/(U ∩ Jʳ⁺¹S)

is the difference between the r-th radical-layer vectors of S and S/U.
This follows by taking the kernel of the induced surjection between the
r-th radical layers. Hence U and V have the same vector at every layer
of their respective copies of S. Choose r so that U lies in JʳS and has
nonzero image in JʳS/Jʳ⁺¹S. Its image there is Tᵢ, since U is a nonzero
quotient of A and has simple top Tᵢ. The earlier layers vanish for V
as well, so V lies in JʳS and has a quotient Tᵢ at the same layer.
Consequently B surjects onto Tᵢ. In any intrinsic filtration of B,
the first term on which that quotient map is nonzero exhibits an
intrinsic factor with ordinary top Tᵢ. This factor must be Δᵢ = A.
Its ordinary length already equals the whole length of B, so B is
isomorphic to A. This also excludes competing series of greater length.

## Why radical truncation loses the induction hypothesis

The category of objects annihilated by a lower radical power can have
no nonzero projectives, even under the original counting hypothesis.
Here is an example with a single intrinsic simple.

Take k algebraically closed of characteristic two and A = k[x,y]/(x²,y²).
For λ in k let Bλ be the subalgebra generated by x + λy, isomorphic to
the dual numbers. Let C consist of the finite A-modules free over every
Bλ. The algebra A is free over each Bλ on the basis 1,y. Restrictions
of short exact sequences with free quotient split over Bλ, and finite
projective Bλ-modules are free. This proves that C is resolving and that
A is its projective generator.

For completeness, every module free over B₀ is a direct sum of copies
of A and a module M(T) with underlying free k[x]/(x²)-module of rank n
and y acting by xT for a k-matrix T. Indeed, whenever xym is nonzero,
m generates a copy of A, since every nonzero ideal meets its
one-dimensional socle kxy. This copy splits because A is self-injective
(the coefficient of xy gives a nondegenerate associative pairing).
After all such copies have been removed, y maps into ker x = xM and
kills xM. This gives the asserted matrix. A change of k[x]/(x²)-basis
reduces on M/xM to a similarity of T, and any similarity lifts.
This uses the module description from the
[earlier two-parameter example](2026-11-09-224345-infinite-type-jhp-with-one-projective-and-two-simples.md).

On M(T), freeness over Bλ is equivalent to invertibility of 1 + λT.
Over k this holds for every λ exactly when T is nilpotent. Write Mₙ
for the module of one nilpotent Jordan block of size n. Its Jordan
flag gives a filtration by M₁, and 0 → (y) → A → A/(y) → 0 filters
A by two copies of M₁. The module M₁ is simple in C by its ordinary
length two, since every nonzero free B₀-module has length at least two.
Thus the simple and indecomposable-projective counts are both one.

Here J² = (xy). The objects killed by J² are precisely the sums of the
Mₙ. Each Mₙ is indecomposable: a decomposition would give a nontrivial
direct-sum decomposition of its Jordan block by the description above.
The quotient Mₙ₊₁ → Mₙ with kernel M₁ is therefore nonsplit. For each
n it is a conflation in the smaller category with its inherited
short exact sequences over A/J². This rules out every nonzero projective
there. In particular the syzygy reduction does not supply projective
generators at the successive Loewy lengths.

## Remaining case and canonical implications

Together with the [Cartan theorem](2026-11-10-001746-infinite-type-counting-converse-and-cartan-obstruction.md),
the results require a counterexample to have singular Cartan matrix and
a nonzero intersection Ωᵢ ∩ J³Pᵢ for some i. It must have a first
syzygy with nonunique filtrations, every one of which has at least three
factors. In particular the syzygy has Loewy length at least three.
With ambient Loewy length four this locates the problem on a syzygy of
Loewy length exactly three. At these lengths a submodule of the radical
of the middle term can have a generator below the top that survives
multiplication by J. The semisimple-complement argument of Section 2
no longer controls its top. No proof or counterexample for this remaining
case is established here.

Add the first-syzygy reduction and projective-cover criterion to the
thread catalog. The unrestricted owner question stays live.
