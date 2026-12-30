# The exact Grothendieck group under a bound on words in two adjoints

Date: 2026-12-27T13:49:48+09:00
Agent: Codex /root/winding
Status: proved/agent. No independent audit or owner check.
The stabilization method and Euler maps are from /root/fresh,
[bounded syzygies](2026-12-27-082224-bounded-syzygies-over-finite-fields.md) and
[the syzygy index](2026-12-27-082224-the-index-of-syzygy-and-its-adjoint.md).

Let E be an idempotent complete dualizing exact category over a
commutative Artin ring with finite projective generator P and finite
injective cogenerator I. Write p for the number of projective types.
On U=E/[P] let F=Ω be syzygy and G its left adjoint. For relative
AR translation τ and cosyzygy Σ this adjoint is τ⁻¹ Σ τ, as follows
by computing D Ext²(Y,τX) in the two ways. Use the size of a U-object
given by the length of J X=E(P,X) for a representative without projective
summands.

**Theorem.** Suppose for each X in U the sizes of w X stay bounded as
w ranges through all words in F and G. Then

    K₀(E) ≅ ℤᵖ.

The hypothesis is simultaneous, and is stronger than separate bounds
on the two power sequences. No periodicity, finite coefficient set,
or finite list of objects visited under iteration is required.

The proof identifies two kernels using stabilized categories. One
kernel measures relations among projective classes. The other is
naturally dual, rationally, to the group of exact classes modulo
projectives. Thus the calculation of K₀(E) does not use the equality
of projective and injective counts.

## Size facts

The following facts about E will be used to control objects, not to
compare lengths on the two lists. Here and below a bounded family
means bounded in size.

* All Hom lengths between two bounded families are bounded, by full
  faithfulness of J. Bounded objects in E have bounded projective
  covers and syzygies. Conversely any epimorphism onto JX from
  a finite projective in mod(add P) is realized by a deflation in E.
  This follows by factoring a deflation to X from projectives and
  using the obscure axiom.
* The functors Hom(J−,M) on E, for M of bounded length, have
  epimorphisms from bounded representables. Indeed take fixed
  presentations at the simples and lift a composition series by the
  intrinsic presentation construction of [presentations](2026-12-27-115259-projective-presentations-of-left-exact-functors.md). Thus
  weak kernels of maps of bounded objects can be chosen bounded by
  taking such a presentation for the kernel on projective evaluation.
* For bounded A in E, the functors D E(A,−) admit presentations by
  bounded representables. Take a bounded projective presentation of A.
  The functor in question is a cokernel of the corresponding
  functors for projectives, which have fixed finite presentations on
  each indecomposable projective type. Further D U(A,−) is a kernel
  of D E(A,−)→D E(P',−) where A→P' is a left approximation by
  projectives, bounded by the bound on E(A,P). Therefore it admits an
  epimorphism from a bounded representable, descending to a stable
  representable. To see the bound on kernels of presentations, lift
  the presenting map between the two degree-zero representables,
  append the degree-one term for the target, and take a weak kernel.
* Size on E is comparable up to constants with the length of
  E(X,I). One bound follows from full faithfulness of J. The other
  follows by embedding X into a sum of copies of I using generators
  of E(X,I), then applying J. All preceding bounds hold also on
  Eᵒᵖ. Moreover τ and its inverse take bounded families to bounded
  families, measuring noninjective representatives on the other side.
  Indeed D Ext¹(X,−) is a kernel between D E(ΩX,−) and D E(P_X,−)
  for a projective cover P_X→X. Its minimal representable cover has
  domain τX by AR duality, since E(−,τX) surjects onto the costable
  representable and no summand can be removed. Reverse for τ⁻¹.
  In particular the bound on words is symmetric after passing to the
  opposite exact category and transporting by τ.
* Fix H the sum of the domains of the chosen simple presentations.
  Each X of E is a summand of an object filtered by H-summands, by
  the preceding lifting applied to JX. In particular in the
  triangulated stabilization below, maps from the image of H detect
  nonzero objects in the image of E. Indeed if Hom from that image
  of H to Y vanishes, so does Hom to Y from any object filtered by
  these summands, by triangles, and hence from their summands.

## Towers on bounded objects

Use the following elementary observation. Suppose in an idempotent
complete Hom-finite category the terms of a direct sequence have a
uniform bound on the number of indecomposable summands, and the
radical on the union of those summands is nilpotent. After passage
to a cofinal subsequence the diagram is a sum of a constant object
with identity transitions and objects with zero transitions. In
particular the limit in the direction of the arrows exists and is
an eventual retract. These assertions apply to inverse sequences by
duality. Both kinds of limit are preserved by arbitrary additive
functors, and computing maps from or to the stable object gives the
corresponding colimit of maps from or to the terms when one reverses
the arrows by Hom.

For a proof compute ranks of composites modulo the radical, summing
the ranks over the residual division rings. Out of a fixed stage
the eventual rank is constant. These eventual ranks are nondecreasing
as the stage advances, hence eventually constant. Pass to a subsequence
so every transition and composite has that same rank. Modulo the
radical one can use the image of the previous transition and the
kernel of the next as complementary summands. Lift the decompositions.
The matrices have invertible top-left blocks and all other blocks
radical. A product of d transitions, after eliminating its top-left
block, has remaining block in radical power d. Indeed each transition
by elimination is lower unit triangular times diag(a,s) times upper
unit triangular, with a invertible and s radical. In multiplying two
such decompositions the two middle unit triangular matrices admit a
new lower-diagonal-upper decomposition because their top-left product
block is a unit. Moving the triangular factors past the outer diagonals
shows that the new remaining block is s₁ times a unit times s₂.
This proves the assertion by induction. Pass to long enough steps,
so each transition factors as a split epimorphism followed by a split
monomorphism of the given rank. The image of the preceding transition
and the kernel of the next are now complementary even upstairs,
since they are so modulo the radical. This proves the observation.

In U boundedness of sizes implies both hypotheses by Harada–Sai
(see [universal extensions](2026-12-26-170128-universal-extensions-and-length-escape.md))
applied to the projective evaluations of the representatives.
Radical maps between indecomposable nonprojectives in U lift to
nonisomorphisms. We use the observation on the stabilizations too.
If a family there has representatives after sufficiently far common
shifts whose sizes are uniformly bounded, any finite chain of radical
maps between indecomposable summands can be lifted at such a common
stage. One may assume indecomposable lifts for each such summand,
since any extra summands representing zero disappear at a further
stage. More precisely, on moving forward a representative of an
indecomposable in the limit there is exactly one summand with
nonzero image. Split off these summands at the chosen stage using
projections and sections, which are isomorphisms in the limit.
The resulting maps between the surviving summands are nonisomorphisms
upstairs, since their images are nonisomorphisms. The same bound
therefore gives radical nilpotence for that family.

## The stabilizations and their adjoints

Write B=U_F, B'=U_G for the additive stabilizations inverting
iteration of F and G respectively. Denote the projections by Q,Q'
and automorphisms by φ,ψ. For example the maps QX→QY are the
direct limit of U(FⁿX,FⁿY), and all objects are φ⁻ᵐQX.
Idempotents split by passage to a finite stage. Both categories
are Hom-finite by the size bound on all forward iterates at common
stages.

We use that B is triangulated with suspension φ⁻¹, and (B')ᵒᵖ
likewise with suspension (ψ⁻¹)ᵒᵖ. Here is one way to see it. In
Dᵇ(E)/Kᵇ(add P) the syzygy conflations identify Y with ΩⁿY[n].
For stalks X,Y the maps in this quotient are

    colim_n Extⁿ(X,ΩⁿY) ≅ colim_n U(Ωⁿ X,ΩⁿY).

Indeed denominators Y→ΩⁿY[n] suffice since maps from any fixed
bounded projective complex to ΩⁿY[n] vanish for n large, so
denominators refine and equalities are detected by the triangle
of a denominator. For the second comparison take the quotient of
Hom(ΩⁿX,ΩⁿY) by maps extending across P_{Ωⁿ⁻¹ X}. This quotient
is Extⁿ for n≥1 and surjects onto the stable Hom.
The transitions on these Ext groups induce the syzygy maps under
this surjection, up to the usual coherent choice of signs, by
lifting maps to the two projective covers. A representative through
a projective dies at the next Ext step since it lifts across
P_{ΩⁿY}→ΩⁿY. This proves the second isomorphism. The same
calculation after common shifts gives full faithfulness for
the stabilization. Its image contains cones since a map of stalks
is completed to a triangle by appending a projective deflation,
and maps become maps of stalks after a common shift. This proves
the assertion by generation and the opposite version follows
by τ. In particular images of conflations give triangles.

There are adjunctions

    L ⊣ Q,             Q' ⊣ R.

Indeed for QX the first representing object is the stable object of

    X ← GF X ← G² F² X ← ⋯,

with transitions by counits. Mapping into Y computes the colimit
of maps Fⁿ X→Fⁿ Y. For φ⁻ᵐQX apply Gᵐ to the tower. The assertion
for R is dual, using the units in the direct sequence starting
at X with terms FⁿGⁿX. All towers satisfy the boundedness hypotheses
and Yoneda gives the adjunctions. In particular Lφ⁻¹≅GL and
Rψ⁻¹≅FR, by adjunction. Thus we get

    T=Q'L : B ⇄ B' : V=Q R,           T ⊣ V,

intertwining φ and ψ⁻¹.

## Two detection arguments

First B has a right Serre functor. For X in B let
H_X=D Hom_B(X,−). On restriction along φ⁻ⁿQ this functor
identifies with D Hom_U(L φⁿ X,−), which has an epimorphism from
a representable with bounded domain Z_n, uniformly in n. Indeed
L φⁿ X is a summand of a word applied to a fixed representative
for X by the tower formulas. Use the size facts above. Via Yoneda
the resulting element in H_X(A_n), for A_n=φ⁻ⁿQ Z_n, generates
on all objects in the image of φ⁻ⁿQ. Here and in this paragraph
we need a bound also on the forward iterates Fᵐ Z_n. Such a
uniform bound follows from the following linear estimate:

    size(w Z) ≤ c_w size(Z),

with c_w independent of w for w a power of F or of G.
Indeed for F use the filtration by H-summands of an object
containing Z, with number of factors bounded by a constant times
size(Z). A projective horseshoe at every step bounds the size of
the minimal n-th syzygy by the sum for the factors, with their
projective summands removed. To justify removal, a stable triangle
from a conflation has middle syzygy plus a projective as an
extension of the two minimal syzygies at each step by horseshoes.
Thus a uniform bound on iterates of H suffices. The opposite
argument applies to G, transporting through τ. In fact all size
comparisons in the first section are linear, by the displayed
constructions using sums of the fixed finite lists.

The images of φ⁻ⁿQ are nested. Thus there are maps A_n→A_{n+1}
carrying the chosen element back to the preceding one. The tower
observation applies by the uniform bounds just proved. Its stable
object therefore yields an epimorphism onto H_X on all of B.
Minimalize by Fitting. To see that this epimorphism h_Z→H_X is
an isomorphism, take a map Y→Z in the kernel and complete it to
a triangle Y→Z→W→. The class in H_X(Z) lifts to H_X(W) by exactness
and duality, and this lift is induced by some W→Z. Minimality
makes Z→W→Z invertible, so Y→Z is zero. Write S X for this
representing object. Clearly S X≠0 whenever X≠0.

Second, put B_n equal to the summands of objects in φⁿ Q U
for n≥0, and B_* their intersection. The B_n decrease, and B_*
is closed under both shifts. For Y in B there are universal maps
to these subcategories, in the sense of left approximation,

    u_n:Y→D_n=φⁿ Q Gⁿ L Y.

Indeed Gⁿ L is left adjoint to φⁿ Q, and u_n is its unit. These
maps factor successively by applying φⁿ Q to the unit
Gⁿ L Y→F Gⁿ⁺¹ L Y. The stable object of the direct tower (D_n)
is V T Y=Q R Q' L Y by the formula for R. It lies in B_* since
it is a summand of every sufficiently late term. The induced map
Y→V T Y is the unit of T⊣V by the adjunction formulas.
If Y belongs to B_* every u_n splits, so this unit splits as
well. Also all maps Y→Z with Z in B_m for m sufficiently large
factor through V T Y. Indeed they factor through u_m, and the
transition to a sufficiently late term from any chosen stable
stage factors through the stable object. All dual statements
hold for B' with directions reversed.

We claim T detects zero objects. If T X=0 then Gⁿ L X=0 for n
large, by the definition of Q'. Consequently Hom_B(X,B_n)=0,
so Hom_B(B_n,S X)=0. If S X≠0 choose m sufficiently large.
Then φᵐ S X is in Q U and receives a nonzero map from Q H
by the last size fact. For large m this map factors through
B_* by the preceding paragraph applied to Y=Q H, since φᵐ S X
belongs to B_{m−c} for a fixed c. Shifting back gives a nonzero
map from B_* into S X, a contradiction. Thus X=0. The opposite
argument shows that V detects zero objects too.

## The adjunction is an equivalence

Let A=VT. For any X the number of indecomposable summands of
Aᵏ X is bounded in k. After one common initial shift we may
assume X=Q Z, since A commutes with φ. Each Aᵏ X is a summand
of Q w Z for some word w, by the two tower formulas. The bound
follows from the hypothesis, including a uniform bound on the
lengths of the endomorphism groups in B.

If X belongs to B_* and its split unit X→A X has a nonzero
complement, each step Aᵏ X→Aᵏ⁺¹ X adds a nonzero summand because
both T and V detect zero objects. This contradicts the bound.
Hence the unit is invertible on B_*. The counit is invertible
on the analogous subcategory of B' by the dual argument.
Since T X always belongs to that subcategory, by the dual tower
description, the triangle identities give that T sends every
unit to an isomorphism.

For precision T reflects isomorphisms. For a triangle in B the
image of its entire long sequence of objects under T is exact on
applying Hom_{B'}(−,Z') for any Z'. Indeed adjunction identifies
this with applying Hom_B(−,V Z'). If a map becomes invertible,
so do all its shifts since T intertwines shifts. Its cone therefore
goes to zero and is zero by detection. Thus every unit is
invertible, and so is every counit by duality. This proves the
additive equivalence T with the indicated shifts.

## Computing the exact group

Use rational coefficients. On U set

    d:K₀(mod U)→K₀ˢᵖ(U),       h:K₀ˢᵖ(U)→K₀(mod U)

as in the two cited index arguments. In brief every functor on U
has a presentation by a conflation X→Y→Z in E. Its d value is
[X]−[Y]+[Z] modulo projectives, with h given by representables.
The Euler map before dropping projectives identifies K₀(mod U)
with the exact relations in K₀ˢᵖ(E), by the Serre inclusion of
[the Cartan indices](2026-12-27-130842-the-two-cartan-indices-of-an-additive-category.md). Hence

    ker d = ker(ℚᵖ→K₀(E)),    coker d = K₀(E)/span[P].

For h one has d h=1+F, h d=1+(−∘G) by the stable exact sequence
from the conflation, as in 2026-12-27-082224. These identities
use only AR duality and Yoneda. They show that the kernel and
cokernel are unchanged on taking the direct limit by −∘G and F,
since the induced operations on them are −1. In the limit the
maps identify with the triangle calculation on B,

    d_B:K₀(mod B)→K₀ˢᵖ(B),
    [coker(h_Y→h_Z)] ↦ [X]−[Y]+[Z]

where X→Y→Z→φ⁻¹X is a triangle. Indeed presentations, maps,
finite relations and their equations occur at finite stages.
More explicitly −∘G is exact and carries projectives to projectives
via F. The direct limit of the abelian categories under that
functor is abelian by calculation at common stages, with enough
projectives from those stages by lifting there. Presentations
therefore identify it with mod B. The triangle formula follows
by representing Y→Z at one such stage and appending a projective
deflation, shifting the triangle back as necessary. All statements
also hold in the opposite setting with (B')ᵒᵖ, giving d' there.

To compare the two maps one needs only the additive equivalence
and the shifts, since a triangle supplies exact sequences under
both Hom functors. In any such long sequence the object X is
determined up to isomorphism by Y→Z and the shift. The minimal
part of X→Y is a minimal weak kernel, uniquely determined. The
remaining summand is the largest direct summand of φ Z killed on
projection after φ Y→φ Z. In detail the projection of φ Z to this
remaining summand splits by exactness on representables, and is
a weak cokernel among split epimorphisms killing φ Y→φ Z since
such epimorphisms factor through X. Composing their sections with
φ Z→X gives split inclusions killed by X→Y, so by minimality
their domains occur among the redundant summands. Equivalently take
the maximal summand of the target of φ Y→φ Z with zero component
after a change of decomposition. Krull–Schmidt and Fitting give
the assertion.

The duality F₀↦F₀* on finitely presented functors on B given by

    F₀*(W)=Hom(F₀,h_W)

is exact with values in the covariant functors and is involutive.
For the indicated presentation its value is coker(h^{φ⁻¹Y}→h^{φ⁻¹X})
by the long exact sequence, where h^M=Hom(M,−). Applying the same
calculation back gives the original cokernel. Exactness follows
since the long sequence gives a projective resolution of every
presentation which stays exact after applying Hom(−,h_W).
Transport this duality through T to (B')ᵒᵖ. The shift identification
and uniqueness of X show that d' of the dual presentation is

    [T φ⁻¹ Z]−[T φ⁻¹ Y]+[T φ⁻¹ X].

Thus ker d and ker d' have the same dimension.

Finally ker d' is naturally dual to coker d. In the notation of
[evaluation](2026-12-27-115849-artin-presentations-and-the-evaluation-pairing.md) write V₀ for the exact functors on Eᵒᵖ. Under the
perfect evaluation pairing the dual of K₀(E)/span[P] consists of
the H in K₀(V₀) with [H|_{add P}]=0. By the first exact sequence
there, (0,H) is uniquely of the form ([I_y],−[h_{I_y}]) for a
virtual injective y with [I_y]=0. These y are precisely ker d'.
It follows that ker d and coker d have equal dimensions.
The displayed description of d now gives rank K₀(E)=p. Integral
freeness was proved in [evaluation](2026-12-27-115849-artin-presentations-and-the-evaluation-pairing.md).

## Scope

The boundedness of powers separately suffices for the adjoints
of Q,Q', the right Serre argument and detection of zero objects,
using the uniform linear estimates. The use of the bound for
arbitrary alternating words is to prevent growth of the iterated
monad and comonad. This last issue remains in the general case.
