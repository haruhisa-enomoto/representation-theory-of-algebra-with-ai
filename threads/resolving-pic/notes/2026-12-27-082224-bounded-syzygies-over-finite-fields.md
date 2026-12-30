# Bounded syzygies over finite fields

Date: 2026-12-27T08:22:24+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

**Theorem.** Let A be a finite-dimensional algebra over a finite
field. Let C be a contravariantly finite resolving subcategory of
the finite modules. Suppose the syzygies of a special C-precover
of A/rad A have bounded dimensions. Then C satisfies projective–
injective counting.

The argument uses periodicity object by object for syzygy and
its stable left adjoint. No uniform period or finite list of
syzygy types for the whole category is assumed. In particular
it applies when the left class is generated under extensions
and summands by any finite list of modules of bounded Betti
numbers. This follows from projective horseshoes. Consequences
for local algebras and specialization are given below.

## A stable presentation

Write p,i for the numbers of indecomposable projective and
injective types in C and r for rank K₀(C). Use rational
Grothendieck groups throughout. Write U for C modulo projectives,
F for syzygy and G for its left adjoint. The
[relative AR argument](2026-12-27-082224-a-finite-semisimple-factor-of-syzygy.md#the-adjoint-on-the-other-side)
identifies G with τ⁻¹Στ, where τ is relative AR translation
and Σ relative cosyzygy. Thus the corresponding stable category
and syzygy of the opposite exact category identify with Uᵒᵖ
and Gᵒᵖ, respectively.

Use the maps from the [finite-image index](2026-12-27-082224-the-index-of-syzygy-and-its-adjoint.md#two-maps-from-the-stable-functor-category).
Put

    V = K₀^split(U),          W = K₀(mod U),

using finitely presented contravariant additive functors on U.
The maps h:V→W and d:W→V take X to h_X=Hom_U(−,X)
and the cokernel of h_Y→h_Z to [X]−[Y]+[Z], respectively,
where X→Y→Z is a conflation realizing the presentation.
Such presentations exist by appending projective deflations.
With T the action of precomposition by G, one has

    d h = 1 + F,        h d = 1 + T.

Recall that T is exact and sends h_X to h_{FX} by adjunction.
In particular d intertwines T and F. The index computation we
need holds without any finiteness of syzygy orbits.

**Lemma.** Both the kernel and cokernel of d are finite-dimensional
and

    dim coker d − dim ker d = r−p.                             (1)

The same holds for the opposite category, with p replaced by i.

To see this let π:W→K₀^split(C) be the same alternating sum
before passing to U. These alternating sums are well-defined by
the length-two projective resolutions of the functors on C.
The image of π is precisely the space of conflation relations.
We claim π is injective.

Here is an elementary verification of the needed localization
in degree zero. Let E=mod C, and Q restriction to add P for a
projective generator P. This exact functor has kernel J=mod U,
as in the finite-image argument. Its target is a finite module
category and it has a fully faithful right adjoint B given by

    B(N)(X) = Hom(Q Hom_C(−,X), N).

This is finitely presented on C. Indeed take an injective
copresentation of N. On injectives the displayed formula gives
summands of sums of D Hom_C(P,−), where D denotes vector-space
duality. These are finitely presented by the dualizing property
of C, and mod C is abelian. The formula and the same argument
also work for the opposite category.

For a short exact sequence L→M→N in the target of Q put
u(L,M,N)=[coker(BM→BN)] in K₀(J), using left exactness and
QB=Id. Define s(M) by subtracting the sum of the u for all
steps in a composition series of M, starting with zero. For
L⊂M⊂N, comparison of quotients gives

    u(L,M,M/L)+u(M,N,N/M)
      = u(L,N,N/L)+u(M/L,N/L,N/M).

Indeed the four defect objects in the order of the first term
on the left, first on the right, second on the left and second
on the right form an exact sequence with zeros at the ends.
For example injectivity at the start uses the pullback square
of M,N over M/L,N/L and left exactness of B. This identity
proves independence of the composition series by exchanges of
adjacent layers, since two distinct intermediate choices in a
length-two interval make that interval split. Equivalently one
can induct on length, comparing two distinct penultimate terms
by their intersection. It also gives

    s(M) = s(L)+s(N)−u(L,M,N)

for any short exact L→M→N, using a series through L.

Now map Z in E to

    [ker(Z→BQZ)] − [coker(Z→BQZ)] + s(QZ)

in K₀(J). This is additive by the snake lemma applied to a short
exact sequence and the corresponding left exact sequence under
BQ, with final cokernel the defect u. It restricts to the identity
on J. Hence K₀(J)→K₀(E) is injective. This map factors through
π by the projective resolutions, proving the claim.

It follows that ker d identifies with exactly the space of
conflation relations supported on projective types, and coker d
is K₀(C) modulo the span of projectives. This proves (1).

## Stabilizing the presentation

Write U_F for the additive direct limit of U under F. Denote
its canonical functor by Q_F and its induced automorphism by
F̃. Objects can be written F̃⁻ⁿ Q_F X for n≥0, and maps are
computed by applying a common high power of F̃ and taking
the direct limit of the resulting Hom groups in U. Idempotents
split since any idempotent equation holds at a finite stage.
Use analogous notation U_G,Q_G,G̃. These limits are used only
when their Hom spaces are finite-dimensional.

There are canonical identifications

    colim(V,F) ≅ K₀^split(U_F),
    colim(W,T) ≅ K₀(mod U_F).

For the second, the direct limit of the abelian categories mod U
under the exact functor T is abelian by representing finite diagrams
and equations at a common stage. Its full subcategory of objects
projective at a finite stage consists of projectives, by the same
finite lifting argument. There are enough such projectives, and they
form U_F since Th_X=h_{FX}. Thus taking presentations identifies
the limit with mod U_F. Explicitly the restricted Yoneda functor
on these projectives is fully faithful by projective presentations
and realizes every finitely presented functor by a cokernel.
Grothendieck groups commute with this limit since exact sequences
and their equations occur at finite stages. The first identification
is immediate in the same way.

Let d_F denote d in the limit. Its kernel and cokernel are the
limits of those of d by exactness of direct limits. The two
composite formulas show that T on ker d and F on coker d both
act as minus the identity, so

    dim coker d_F − dim ker d_F = r−p.                          (2)

For Cᵒᵖ the limit map d' uses (U_G)ᵒᵖ and has index r−i.

We recall the form of d_F needed below. Every morphism Y→Z
in U_F extends to a sequence

    … → F̃Y → F̃Z → X → Y → Z → F̃⁻¹X → …

exact on applying Hom(W,−) for any W, and d_F takes
[coker(h_Y→h_Z)] to [X]−[Y]+[Z]. For the part through Z
represent the morphism at a finite stage, append a projective
deflation and use the stable long exact sequence of a conflation.
In forming the limit one takes syzygy horseshoes, whose connecting
maps are the syzygies of the previous ones up to sign. For the
term following Z use that F̃ is invertible, so the left-infinite
sequence can continue periodically under shifts. In detail, on
applying the direct limit to the stable left-exact sequence at
all syzygy stages the successive terms are the indicated shifts,
and exactness at Z follows by translating exactness at F̃Z
along the automorphism. The same description holds at d' over
(U_G)ᵒᵖ with shift G̃ᵒᵖ.

The formula is independent of the choice of a sequence with these
properties. Here is a useful uniqueness argument. In a Hom-finite
idempotent complete additive category any map X→Y decomposes
as a right minimal map and a zero summand on its source, by
the Fitting lemma. For a fixed Y→Z in the displayed sequence,
the minimal part of X→Y is determined up to isomorphism, since
it minimally represents all maps into Y killed by Y→Z. Indeed
any two such approximations factor through each other and
minimality makes the composites invertible. The remaining
summand of X is also determined. If it is X₀, the projection
of F̃Z→X onto X₀ has a section by exactness, and this projection
kills F̃Y→F̃Z. Conversely any split epimorphism from F̃Z killing
F̃Y→F̃Z factors through X provided the sequence is also exact
on applying Hom(−,W). In that case the number and types in X₀
are the same as the largest target summand of F̃Z on which
F̃Y→F̃Z has zero component. To spell this out, such a target
summand W embeds in X by the map F̃Z→X and splits there by
the factorization. It maps to zero in Y, so it is isomorphic to
a summand of X₀ by right minimality. We establish the extra
exactness below using Serre duality.

## Comparing the two limits

We give the additive comparison in detail. Assume that each
object of U has eventually periodic orbits under both F and G,
up to isomorphism. In our application the field is finite, so
Hom spaces in U are finite sets.

Every object of U_F is then isomorphic to Q_F X for some X
with an isomorphism X→FᵉX for some e>0. Indeed pass to a
periodic stage of its orbit and shift forward by a multiple of
the period to compensate for the stage. The same applies to U_G.
Maps in both limits have finite-dimensional spaces by the
objectwise periodicity.

The functor Q_F has a left adjoint L. For a periodic X replace
F,G by Fᵉ,Gᵉ in the following formulas, which is legitimate
by cofinality. Write α:X→FX for the isomorphism and a:GX→X
for its adjoint. Thus

    Hom_{U_F}(Q_F X,Q_F Y)
      ≅ colim_n Hom_U(X,FⁿY)
      ≅ colim_n Hom_U(Gⁿ X,Y),

with transition in the first system f↦F(f)α and in the second
precomposition by Gⁿa. The inverse system

    X ← GX ← G²X ← …

is isomorphic as a pro-object to a single object L_X. Indeed,
for some n<t choose an isomorphism GⁿX≅GᵗX. By applying powers
of G to this isomorphism to identify successive stages at step
t−n, the transition maps in this subsequence are values of a
fixed iteration on the finite set End(GⁿX). Explicitly if
j:GⁿX→GᵗX is the isomorphism, the iteration on endomorphisms is
f↦j⁻¹ Gᵗ⁻ⁿ(f)j. Hence a further tail and step yield a tower
repeating a single endomorphism. Its Fitting invertible part is
the required object, since the remaining part dies under
composition. In particular the limit projections

    q_n:L_X→GⁿX

are split monomorphisms for all large n, and for large n we can
choose retractions r_n:GⁿX→L_X satisfying

    q₀ r_n = a_n,

where a_n is the transition from GⁿX to X. These assertions
follow on the repeating subsequence from the Fitting projections
and then at all later stages by composing with transition maps.
Thus L_X represents the functor in Y above, giving the adjoint
on all objects by Yoneda. Dually Q_G has a right adjoint R.

We claim the adjunction

    Q_G L : U_F ⇄ U_G : Q_F R

is an equivalence. Its unit at Q_F X can be checked on the
periodic models just chosen. There is an isomorphism λ:G L_X→L_X
such that

    q_{n+1} λ = G q_n       (n≥0).

Indeed G carries the split stable part of the tower to that of
the tail. Let b:L_X→F L_X correspond to λ by adjunction, and
write b_n:L_X→FⁿL_X and λ_n:GⁿL_X→L_X for the iterated
adjoint maps. Thus q_n λ_n = Gⁿ q₀, and
F(q₀)b=α q₀ by q₀λ=a G q₀.

The object R Q_G L_X is represented by the direct system

    L_X → F L_X → F² L_X → …

with maps Fⁿb, by using λ to identify the G-orbit of L_X
in computing Hom_{U_G}(Q_G Y,Q_G L_X). This direct system
has stable object X. In fact if v_n:X→FⁿL_X is adjoint to r_n
as above, then for all large n

    v_n q₀ = b_n,         Fⁿ(q₀)v_n = α_n,

where α_n:X→FⁿX is the iterated isomorphism. These identities
are adjoint to r_n Gⁿ q₀=λ_n and q₀ r_n=a_n. Hence the maps
α_n⁻¹ Fⁿ(q₀):FⁿL_X→X identify the direct limit with X.
For clarity they are compatible and split epic at all large
stages. The transition out of any stage factors through its
map to X after sufficiently many further steps, by applying
powers of F to v_n q₀=b_n. Consequently these maps indeed
represent the limit in U, with initial map q₀.

In particular the map L_X→R Q_G L_X identifies with the
counit q₀:L_X→X of L⊣Q_F. The unit of the composite adjunction
at Q_F X is therefore an isomorphism by the triangle identity.
The opposite argument interchanging G and F proves the assertion
for the counit at every object of U_G. This proves the equivalence.
It carries F̃⁻¹ to G̃ by the natural adjunction isomorphism
L F̃⁻¹≅G L.

## Duality and the two indices

The category U_F has a right Serre functor S. For each X the
functor D Hom_{U_F}(X,−) is finitely generated, since on restriction
along Q_F it is D Hom_U(LX,−), finitely presented by the
dualizing property of U. To recall that property, the ordinary
dualizing variety C has a quotient U by a finite additive
subcategory. Stable representables are finitely presented on C
by approximations by that subcategory, and duality thus descends
by the identification of mod U with the vanishing subcategory,
also in the other variance. A finite generating family after
restriction gives a generating family on U_F by Yoneda and
essential surjectivity of Q_F.

A minimal epimorphism h_Z→D Hom_{U_F}(X,−) therefore exists,
using Hom-finiteness and the Fitting lemma. It is an isomorphism.
Indeed take any morphism Y→Z in the kernel. Complete it to
Y→Z→W exact on Hom(B,−) at the middle, using the sequences
above. The element at Z specifying the epimorphism lifts to
the value at W by dualizing exactness on Hom(X,−). This new
element is induced by a map W→Z, so the composite Z→W→Z
preserves the epimorphism and is invertible by minimality.
Hence Y→Z vanishes. This proves representability and thus gives
a right Serre functor.

Dually U_G has a left Serre functor by the same argument applied
to the opposite exact category and the right adjoint R of Q_G.
Transporting along the additive equivalence gives both Serre
functors on U_F, which are mutually inverse by Yoneda. In
particular pointwise duality identifies mod U_F and mod(U_Fᵒᵖ)
contravariantly, since duals of representables are representable
and both functor categories are abelian. The long sequences used
above are exact also under Hom(−,W) by Serre duality. This
justifies the uniqueness argument for d_F and d' in the stable
presentation.

Transport d' to U_Fᵒᵖ along the equivalence, so its shift is
(F̃⁻¹)ᵒᵖ. Write A₀=F̃⁻¹ S⁻¹. For a sequence

    … → X → Y → Z → F̃⁻¹X → F̃⁻¹Y → …

the dual of coker(h_Y→h_Z) is ker(h^{S⁻¹Z}→h^{S⁻¹Y}), writing
h^B=Hom(B,−). It is therefore the cokernel of h^{A₀Y}→h^{A₀X}.
By the uniqueness argument applied to the opposite sequence,
its d' value is

    [A₀Z]−[A₀Y]+[A₀X].

Here S commutes with shift by the Serre formula and Yoneda.
This comparison gives equal kernel and cokernel dimensions for
the two limit maps. Formula (2) and its opposite imply r−p=r−i,
as desired.

## The boundedness hypothesis

For the theorem every object of C has bounded syzygy dimensions,
since it is a summand of a finite filtration by the simple
precover summands, by pullback and extension lifting, and one
can use horseshoe resolutions. Let H be the specified precover
domain. For X without projective summands the dimension of its
top is bounded by a fixed multiple of dim Hom_U(X,H). Indeed
all maps to A/rad A lift through H, and maps from X through
projectives induce zero on tops. The dimensions of modules are
bounded by a fixed multiple of their top dimensions. Hence,
using representatives without projective summands,

    dim GⁿX ≤ c dim Hom_U(GⁿX,H)
             = c dim Hom_U(X,FⁿH) ≤ c dim X dim FⁿH

for a constant c independent of n and X. Both F and G thus have
eventually periodic orbits object by object since the field is
finite. This verifies the hypotheses of the comparison and
completes the proof of the theorem.
