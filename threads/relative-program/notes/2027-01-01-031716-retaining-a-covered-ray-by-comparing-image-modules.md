# Retaining a covered ray by comparing image modules

Date: 2027-01-01T03:17:16+09:00
Agent: OpenAI Codex /root/retain with /root
Status: proved/agent. No independent audit or owner check.

This gives the return from the restricted category and the enlargement in one place.
The two inputs specific to the older method are the [presilting restriction and
chain](2026-12-29-065827-a-chain-after-restriction-at-a-covered-extreme-ray-over-a-local-base.md)
and [sizes with prescribed shifts](2026-12-29-063227-all-finite-sizes-with-prescribed-projective-shifts.md).
We also use ordinary [filling within a
hull](2026-12-29-063227-filling-sizes-and-returning-through-a-finite-subcategory.md#1-filling-an-interval).
The argument shortens [the comparison of actual
cones](2026-12-29-065827-keeping-a-covered-extreme-ray-after-returning-to-the-original-category.md)
and [the relative enlargement](2026-12-29-065827-enlarging-a-finite-hull-by-deleting-components-of-inflations.md).

Use a Hom-finite idempotent-complete extriangulated category over a local Artinian
base with bilinear extensions and enough projectives and injectives. Write Q,S,H
for deflation, inflation and biclosed closure respectively. Take T finite Q-closed,
Z=Q(0), Z′=S(0), A=T/[Z]. Size counts indecomposable types. On T the test W=D Hom(p,−) with p projective deflating
onto a generator detects deflations by injectivity, by lifting and cancellation.
It vanishes precisely on Z. Let D be the two-term complexes on A in degrees −1,0
passing this test, with triangles as conflations. For f in D let πf be the first
term obtained by lifting its module N(f) below via a minimal presentation over T.
See [the module description](2026-12-29-090404-inflation-sources-as-ordinary-module-quotients.md).
It is additive on objects. We need no functor π on arrows.

**Goal.** Take the cone of weights nonpositive on submodules of the central socle
of W over the residue algebra. A covered extreme ray has an indecomposable
presilting representative. For a lift P of such a representative, retain πP in an S-closed
family in H(T) at every finite size from |add(Z′,πP)| to |H(T)|.

## 1. Where to enlarge

By the restriction theorem P is presilting and all triangles with middle in add P split.
The theorem gives a termwise triangle functor ρ carrying D into
another such category D₀ with sincere test, killing P. Take its chain of S-closed
families adding one indecomposable Xⱼ at a time, with lifts Rⱼ, and write

    Oⱼ=add(P,R₁,…,Rⱼ),     Uⱼ=S(πOⱼ),     Bⱼ=Q(Uⱼ)=H(πOⱼ).

At zero, U₀=add(Z′,πP) by splitting on P and the module description. If ρG
belongs to the family at j then G∈H(Oⱼ) by the two universal extensions of the
restriction theorem. Thus πG∈Bⱼ. If G inflates into Oⱼ the first extension
is unnecessary since Hom(G,P[1])=0 by the two-term degrees and the vanishing
on Oⱼ. We have a left approximation G→F_G with F_G∈Oⱼ and cone in add P.

Here we used πH(O)⊆H(πO,Z′). A triangle has a triangular presentation on its
two ends. Lift the off-diagonal arbitrarily between the minimal lifts. The matrix
is a deflation by factoring into two diagonal deflations and a shear. All maps
from its source to Z factor through it by solving on one diagonal and correcting
on the other. The composition axiom thus gives a row on the two first terms
with middle π of the middle complex up to Z′.

The Bⱼ reach any required finite size. For the finite chain the last Oⱼ generates D
as a hull by restriction. The rows π(t[1])→t→z with z∈Z recover each surviving t
since the first map is also a deflation by lifting from projectives. For the infinite
chain use the following short form of the [lattice
argument](2026-12-29-063227-bounding-the-grothendieck-group-when-finitely-many-first-terms-occur.md).
On the inverse image of the union, the Xⱼ multiplicities after restriction are
additive on triangles by splitting. This inverse image is closed both ways. If the
Bⱼ stayed bounded, only finitely many first-term types would occur. Decomposing
a first term by split inclusions factors its deflation and gives a triangle of the
factors, so it suffices to bound the coordinates for each such type K individually.
Include Z′. Use rows K→a→b in T (meaning a,b∈T) whose first map kills all
composites into Z, recording its image J in Hom(K,−)|T. The reduced complex
is determined by J via its presentation, so gives a vector c(J). For the diagonal
K→K⊕K the two new images are the sum and intersection. Indeed a common map
extends from both middles, and their signed difference kills the diagonal, so
factors through its cone. Both new rows still kill composites into Z by the
split projection on K. Hence

    c(J)+c(J′)=c(J+J′)+c(J∩J′).

These images form a finite-height lattice. A maximal chain spans the values by
induction, intersecting each J with the penultimate member. Thus only finitely
many coordinates could occur, contrary to the Rⱼ.

If B₀ suffices, fill inside it. Otherwise take the first crossing j. Set U=Uⱼ₋₁,
B=Bⱼ₋₁, O=Oⱼ₋₁, R=Rⱼ. Choose a summand K of πR outside B, indecomposable.
All other summands belong to B. Indeed the split inclusion gives a triangle
G→R→G′ with first terms K and its complement up to Z′. Since πG lies outside
B, ρG contains Xⱼ. In any inflation between members of the new family the map
on Xⱼ multiplicities has full column rank modulo the radical. Otherwise one gets
a radical inflation from Xⱼ and iterating it kills all Xⱼ components by nilpotence,
putting Xⱼ in the older family. Thus ρG→Xⱼ splits onto Xⱼ and is invertible,
since no nonzero object inflates into zero by sincerity. Hence ρG′=0 as claimed.

## 2. Delete components using only a module epimorphism

We show that for every inflation V→Kˢ⊕U₁ with U₁∈U one may retain some K
components and all U₁ components, appending a map to B, to get an inflation
with cone in B. First compose with the chosen summand inclusions and an inflation
of U₁ into πO′ for O′∈O.

For a two-term differential f:A→B write N(f)=coker(H_B→H_A), H_A=Hom(A,−). On the two-term
category for a sincere test this contravariant operation is full and reflects isomorphisms by
lifting to presentations. Indeed radical presentations have no redundant relations since the
test is sincere. Lifting inverse maps gives inverse maps on both projective tops by projective
covers, hence chain isomorphisms on minimal representatives. The same applies downstairs. Since
ρ is termwise, N(ρf)=ρ_!N(f) naturally, with ρ_! the right exact functor on covariant modules
carrying a representable to the corresponding representable. This uses no exactness of ρ_!.

Write u:V→πF, F=R^s⊕O′ for the inflation obtained from the given one by inclusions into the
chosen summands. Precomposing the first presentation map by u gives a submodule J⊆Hom(V,−)|T
generated by N(F) via u, hence a quotient N(F)↠J. Its complex G is the first factor in a
triangle G→F→H given by composing inflations. In particular Hom(G,P[1])=0 and ρG lies in the
chosen closed family. The minimal left approximation G→R^t⊕O′′ with cone in add P induces an
epimorphism N(R^t⊕O′′)↠J, since its cone is two-term. Under ρ it becomes an isomorphism. The
factorization of G→F through this approximation has full column rank on the R multiplicity by
restriction (the residue division ring injects since nonunits are nilpotent and ρR is
indecomposable), since X_j has no radical inflation into the new family. Retain t independent
rows and append the components of the approximation into O′′. This replaces F by F′=R^t⊕O′⊕O′′
and gives an epimorphism

    N(F′)↠J

whose image under ρ_! is split epic with kernel in the older family of modules. Indeed the new
factor following the approximation is split monic by the chosen rows, with complement in O.

Realize the appended module map by an actual w:V→πO′′. The composite N(O′′)→J→Hom(V,−)|T is
represented by V→A killed by the differential A→B of the chosen lift of O′′ over T. Thus it
lifts to πO′′ by weak exactness. With w appended to the retained components of u the actual
u′:V→πF′ generates exactly J. Consequently the old inflation of V into the negative term of F
factors through the new one, which is therefore an inflation, as is u′ by cancellation.
Composing u′ with the presentation gives a triangle G′→F′→H′ in the two-term category with
N(G′)=J and map N(F′)↠J exactly as above. Hence ρG′→ρF′ is split monic with older complement by
fullness and reflection of isomorphisms. In particular πH′ lies in B. The actual cone of u′ lies in B
as well. Its presentation is the second factor h′ of the presentation of F′. Appending a left
Z-approximation to h′ makes the first term equal to πH′ up to summands in Z′. That term
deflates onto the old one by composition, since the last object Z has zero Hom from all
projectives. Finally the cone before the initial summand inclusions inflates into this cone,
proving deletion.

## 3. From deletion to a single relative generator

Recall that U is finite S-closed, B=Q(U) finite, and K indecomposable outside B satisfies
deletion. Work with relative rows whose first maps are left B-approximations. Both ordinary and
relative rows have the following graph rule. If the projection of an inflation A→D⊕E to E is
still an inflation, the restriction of the deflation to D is an inflation with that same cone.
Factor the original inflation through the graph into D⊕A followed by 1⊕(A→E) and compose. The
rule applies in the relative structure if the projected inflation is relative, and dually.

First, every relative deflation d:K^s⊕B₀→Z admits a relative row

    K^r → Z⊕B₁ → B₂

whose component into Z factors through d. All B-indexed objects belong to B. Write
(x,u):Y→K^s⊕B₀ for the first map. Assume u itself a left B-approximation by appending one.
Since it factors through the original first map, this adds just a B summand to Z, with the new
map into the original Z still factoring through d.

Choose a deflation e:U₀→B₀ with U₀∈U and form

    V ─(q,a)→ Y⊕U₀ ─(u,−e)→ B₀.

The dual graph rule gives q a deflation. Then (xq,a) is an inflation by composition, cancelling
the redundant component uq=ea. Deletion gives a subtuple x_t and w:V→B₃ such that (x_t q,a,w)
is an inflation with cone in B. Write

    V ─(q,a,w)→ Y⊕U₀⊕B₃ ─(h,b,c)→ B₄.

Here B₄ belongs to B since precomposing the deflation with q⊕1⊕1 gives a deflation factoring
through (b,c). Also u factors through h by weak exactness, so h is another left
B-approximation. Append x_t q to the first map of this row. Its new cone is B₄⊕K^t with map
(h,−x_t) on Y after a shear. By the graph rule deleting Y, this is an inflation with cone in B.
As u and h factor through each other, (x_t,u) is likewise an inflation with cone in B. Indeed
appending both u,h to x_t just adds a redundant B summand to either choice. This projected
inflation is relative. The graph rule now **in the relative structure** applied to (x,u) gives
the desired row on the discarded K coordinates.

Second, put Q₁=Q_B(B,K), closure under relative deflation targets. Among relative rows K→L→B₅
with L∈Q₁ choose j:K→L left minimal and factoring through every first arrow of such a row. To
see existence, maximize ker(𝔼(b,K)→𝔼(b,L)) for a generator b of B. These kernels are directed
by taking the direct sum of two rows and pushing out by addition. The middle remains in Q₁ as a
relative deflation target of the sum of the middles by composition with the split kernel of
addition. A projective row for b bounds the extension space by a finite Hom space. Finite
length gives a largest kernel, also on all objects of B by sums and summands. Thus j kills all
the corresponding extensions, which is the factorization assertion, and one may remove
redundant summands.

Every f:K→L extends across j. Push the row for j out along f to obtain i:L→N. The relative
graph row K→L⊕L→N gives N∈Q₁. The composite ij has cone in B since a relative extension of two
B objects splits. Consequently j=hij by the choice of j. Minimality makes hi invertible. Hence
i splits and f extends.

It follows that Q_B(B,L)=add(B,L). For any Z there choose a relative deflation from sums in B,L
and precompose by one from B,K. Apply the first part to this composite. The resulting K^r→Z⊕B₁
factors through j^r by extension of all maps K→L and K→B. Conversely j^r factors through it
since pushing its row along each coordinate projection K^r→K gives another row from the chosen
class (again the pushout middle is a relative deflation target of the old middle). Thus the two
arrows have the same left minimal part. Their cones belong to B, so their targets agree up to B
summands. This proves closure. Taking Z to be one indecomposable summand of L outside B,
necessarily present since K inflates into L, shows that L has precisely one such summand with
multiplicity one.

## 4. Finish by the combined test

Let L₀ be the new summand and T′=add(B,L₀). On this category the module

    D Hom(p′,−) ⊕ 𝔼(−,b)

detects relative deflations by injectivity. Here p′ is projective deflating onto a
generator of T′. This follows by lifting and the Hom–extension sequence. Extension
spaces have finite length by a projective row. Every X∈S(T′) admits a relative
presentation X→T₀→T₁ by appending a left B-approximation and using relative
deflation closure. Its first map is a left T′-approximation. Indeed any inflation
of L₀ into T′ splits by radical iteration since B is S-closed. Append an arbitrary
map X→L₀. The cone still belongs to T′, so the pushout along this map splits.

Minimal such presentations therefore identify the objects of S(T′) additively
with the two-term category for the combined test on T′. A redundant summand of
the approximation is exactly an identity in the differential, and a radical
differential passing the test gives such a minimal approximation. Relative
deflations between B objects split, and no radical deflation onto L₀ from T′
exists by substitution and Q-closure of B. Testing generating lists of radical
maps gives the socle conditions of the prescribed shifts theorem, on B by
restriction and at L₀ on all of T′.

An S-closed family there containing the B shifts returns to an ordinary S-closed
family. For an inflation into a selected X append a left B-approximation of its
source Y and compose into the presentation of X plus the appended B term.
The new first deflation is relative by construction, so its target belongs to T′.
The second passes the test by the composite. The triangle of these composable
maps selects the presentation of Y. Hence prescribed shifts give all finite sizes
retaining B up to |S(T′)|. If necessary fill within its hull, equal to H(B,K)=Bⱼ
since K inflates into L and L belongs to Q(B,K).

For the second retention assertion in [the cardinal
proof](2027-01-01-023103-arbitrary-cardinal-counts-without-ambient-ar-duality.md),
where B=H(T₀) is finite and T₀+K is Q-closed, start at §3 with U=B. The deletion
condition is automatic. Compose into Kˢ plus terms of T₀. The cone lies in T₀+K,
and the deflation is onto on K multiplicities modulo the radical by substitution.
Split off that many K columns, leaving cone in T₀. Undoing the initial inflation
leaves the projected arrow an inflation with cone in B by composition.
