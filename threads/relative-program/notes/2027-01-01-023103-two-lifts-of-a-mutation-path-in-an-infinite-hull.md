# One pullback for the next hull and two lifts of a mutation path

Date: 2027-01-01T02:31:03+09:00
Agent: OpenAI Codex /root with /root/two
Status: proved/agent. No independent audit or owner check.

Let C be essentially small, idempotent complete and extriangulated,
linear and Hom-finite over a commutative Artinian ring, with bilinear
extensions. Use full replete additive summand-closed families, counting
indecomposable types. Write Q,S for closure under deflation targets
and inflation sources, H for both. Include the closures of zero.

**Theorem.** On hulls with finite closed generators on both sides,
costable recursion and maximal simultaneous mutation give the same
size- and hull-preserving bijection from finite Q-closed T to finite
S-closed U. Opposites give its inverse. For given T the hypothesis
is exactly that B=H(T) have enough projectives. No ambient boundary
or AR hypothesis is required. In ordinary mod Λ for an Artin algebra
it always holds.

Here are the extra arguments needed to use the
[finite proof](2027-01-01-020357-a-diamond-for-mutations-and-the-last-almost-split-row.md)
in arbitrary type. We use its §1 on cancellation, common-source and
common-target diagrams, biclosed restriction, relative extensions and
projective-injective quotients. Only take approximations by **finite**
families and use radical nilpotence on **finite** lists. Write E_D for
classes killed by pullback from D, E^D for those killed by pushout to D.

## 1. Passing enough projectives to the next hull

B=S(T). Indeed in x → a → b with a∈T also b∈T. Push along a
deflation x → y. The pushout deflation a ⊕ y → a′ precomposed
with 1 ⊕ (x → y) factors through a, so a → a′ is a deflation by
cancellation. Thus y inflates into a′∈T. In mod Λ, B therefore
equals mod(Λ/ann T) since the quotient regular module embeds in a
power of a generator of T. In B keep exactly the rows with middle
in B. There are enough injectives I⊆T. For each noninjective type
in T take a nonsplit inflation followed by one into T. Substitute
on all noninjective summands until those components vanish by radical
nilpotence, then cancel them. Dually a finite S-closed generator
gives enough projectives.

Assume B has enough projectives P. Choose Ωt → p_t → t for t∈T
additively, with p_t projective. For x → a → b as above the
common-target construction gives Ωb → x ⊕ p_b → a by splitting
over p_b. Pull back along p_a → a. Thus Ωb ⊕ p_a deflates onto x
after projection. In particular P is finite.

**One pullback.** For D⊆T put X=S_{E_D}(T). This is biclosed
for E_D by the first paragraph. On B, E_D has enough projectives
P∪D by appending right D-approximations. For each such projective
p take a left T-approximation inflation p → a → b of class δ
(append an approximation). Pull back along a right D-approximation
h:d → b.

    p ───→ p′ ───→ d       h*δ
    ║       ↓      ↓h               p′ → a ⊕ d ─(f,−h)→ b
    p ───→ a ──f─→ b       δ

The right-hand row is in E_D, so p′∈X. The top row need not be
in E_D. The map p → p′ is a left X-approximation. For g:p → x∈X
choose an E_D-row x → c → c′ with c,c′∈T. Extend p → c over a
and complete to rows. Then g_*δ pulls back from the class of this
row, so h*g_*δ=0. This gives the desired factorization.

To lift p′ → x through an X-deflation y → x, first lift on p,
then extend p → y across p′ by approximation. The error factors
through d by weak cokernel exactness and lifts by D-projectivity.
Thus p′ is X-projective. A projective E_D-deflation onto x factors
through such a p′, giving a deflation p′ → x by cancellation with
first term in X. This proves enough projectives. Also X has enough
injectives by the first paragraph. For D=I the objects I become
projective-injective. Hence X/[I] still has enough of both and
is exactly the hull of the image of T in (B,E_I)/[I]. Indeed every
quotient row is a projected row up to isomorphism and T contains I.

## 2. Counting by a hereditary structure and representing by one form

Put G=E^T. Every x has a G-row x → a → b with a,b∈T, so T are
exactly the injectives. Sources of G-inflations into G-projectives
are G-projective, since G(−,x) is the cokernel of B(−,a) → B(−,b)
and maps into b extend.

G has enough projectives. For an ordinary projective deflation
p → x, push a G-copresentation of p along it. The new middle
belongs to T by §1, and the third term b is unchanged. Thus
G(t,p) → G(t,x) is onto for each t∈T, by representing classes by
maps t → b. For each t take one G-extension by a sum of ordinary
projectives generating all G(t,−) by pushforward. Use finite
generators on P, since B(Ωt,−) surjects onto E(t,−). Its deflation
to t factors through every G-deflation to t by square completion.
Right minimize. The source is G-projective, since composing with
any G-deflation onto the source gives a section by minimality.
Pull back such a projective deflation to a along x → a. The new
middle inflates into the projective with cone b and hence is
projective.

Write J for the G-projectives. Then |J|=|T|. On split Grothendieck
groups send [j] to [a]−[b] for j → a → b, and dually for the inverse.
Two choices give the same difference by splitting the common-source
diagram. For j₁ → j₀ → a a projective presentation, composing
j₀ → a → b gives first term j₁ ⊕ j by the composition axiom and
projectivity of j. This checks one composite and the other is dual.

**One form.** Fix z and write D for Artin duality, M(y)=D E(z,y).
For b∈T consider forms θ∈D B(z,b) killing B(z,f) for some
G-deflation f:a → b in T. There is one such θ₀ at b₀ with every
θ of the form θ₀ B(z,h) for h:b → b₀. Indeed on each basic t∈T
take finite generators from all restrictions of these forms along
t → b for the span of those restrictions. Sum the corresponding
original forms on a direct sum. Choose r:a₀ → b₀ generating on T
all maps u with θ₀ B(z,u)=0, again using finite length. This is a
G-deflation by cancellation since the sum of the original f's
factors through r.

Complete y₀ → a₀ → b₀. Dual exactness gives λ₀∈M(y₀) inducing
θ₀. For λ∈M(y) take a G-copresentation y → a → b. It induces
such a θ by restriction along B(z,b) → E(z,y). Write θ=θ₀ B(z,h).
Then h(a → b) factors through r. Complete the square to rows.
By dual exactness λ differs from the pullback of λ₀ along y → y₀
by a form coming from M(a). Thus λ₀ and generators on T generate M.

Combine them into a minimal generator λ∈M(w). If M(f)λ=0,
complete y → w ⊕ i → v with first map (f,j), j:y ↣ i into I.
Dual exactness writes λ=M(w → v)μ and generation gives μ=M(v → w)λ.
Thus w → v → w fixes λ and is invertible by minimality. Hence f
factors through i. This proves

    V(Ly,Fz) ≅ D E(z,y),     V=B/[I],    L=projection,    Fz=Lw.

Yoneda gives F=τπ_P with τ:B/[P] → V fully faithful. Indeed a
transformation E(z,−) → E(z′,−) is determined on Ωz → p_z → z,
where here we choose a projective row at z. Its value is killed by
Ωz → p_z, hence comes by pullback along z′ → z uniquely modulo P.
Dualize the form argument using G-projective presentations and J
in place of copresentations and T. This gives the other representing
functor and hence density by double duality and Yoneda.

For finite A, dualizing the pullback or pushforward test on one
approximation gives

    D E_A(z,y) ≅ (V/[FA])(Ly,Fz),     D E^A(z,y) ≅ (V/[LA])(Ly,Fz).

In particular J=P∪τ⁻¹(LT), so |P|=|I| by finite subtraction.
Give V the structure from E_I. Its boundaries are LP, FI in that
order by the first formula and its pairing is the same formula
with A=I. No subtraction of infinite cardinals occurs.

## 3. Two lifts

In a category with enough of both boundaries, membership in Q(A)
means all maps from projectives factor through A, and dually for
S(A) and injectives, by cancellation. Each closure preserves the
maps from projectives to injectives factoring through A. Thus full
hull on the Q side means containing I and dually containing P.

L identifies full-hull Q-closed families with Q-closed families
in V, by testing on LP modulo the family. Likewise F identifies
full-hull S-closed families with S-closed families in V by testing
on FI. Inverse images restore I and P respectively. Both comparisons
preserve the condition that the new hull have enough of both.
For L this was §1. For F apply the dual construction in (B,E^P)/[P].
The additive τ takes its two boundaries to LP,FI by the pairing.
Consequently it preserves Q and S by the two tests, and preserves the
existence of finite generators on both sides. More explicitly, the
dual smaller hull has finite boundaries by §1 and its dual, hence
finite generators under Q and S. Transport these. Radical substitution
gives enough of both in the transported hull.

Inducting on n=|T| therefore gives a bijection

    Φ(T) = F⁻¹ Φ_V(LT) = P ∪ τ⁻¹ Φ_V(LT).

Here recursion always takes the new hull first. To see strict decrease,
if I=0 then P=0 and Q(0)=B so T=B. More generally stop at T=B
if desired, or at n=0. In the case I=P=0 and B nonzero the only
full-hull inputs on either side are B itself.

Here is a direct check of maximal mutation and symmetry. For finite
A take sA to consist of the z∈S(A) with E^A(z,S(A))=0, and q
dually. This test is intrinsic to any biclosed ambient subcategory
containing A. Indeed for x∈S(A) take a left approximation inflation
x → a → b. Then E^A(z,x) is the cokernel of the lifting test on
a → b since a is relatively injective. All three terms lie in that
subcategory. For finite D downstairs we have (sD and qD need not be finite here)

    s(L⁻¹D)=F⁻¹D,                 q(F⁻¹D)=L⁻¹D,
    s(F⁻¹D)=F⁻¹sD,                q(L⁻¹D)=L⁻¹qD.                 (1)

For the first line S(L⁻¹D)=Q(F⁻¹D)=B, so test identities in the
pairing. For the last equality E_{L⁻¹D}⊆E_I already, and Q commutes
with inverse image along L. For W=F⁻¹D we have S(W)=F⁻¹S(D).
The test at z says every x → τz from S(W) factors through W∪I,
choosing a representative for τz (zero for z projective). Since
P⊆W, apply F. This says all maps Fx → F(τz) from S(D) factor
through D∪FI. But F(τz) represents the translate of Fz modulo FI,
by the pairing for E_I applied at the object τz upstairs. This
is precisely the sD test. This proof uses no exactness of τ.

Lift the maximal path downstairs by L⁻¹ to get the **backward**
q-path and by F⁻¹ to get the **forward** s-path. Join the two
lifts at each vertex by the first line of (1). Thus for d=n−|I|
the forward path starts at T, goes to F⁻¹LT and in at most d
more moves reaches Φ(T). Backwards start at Φ(T), go to
L⁻¹Φ_V(LT) and then to T. Both operations fix their closed ends,
since one may take identity approximations there. Hence

    sⁿT=Φ(T),               qⁿΦ(T)=T.

They are opposite algorithms, proving symmetry.

## 4. Why these moves are hereditary arrows

Say A passes the approximation test if every E^A-row x → a → b
with a∈A has b∈A. Equivalently K(A)=S(A), where K(A) consists of
first terms of such rows with both later terms in A. Indeed a
minimal approximation is unique and extra summands give split
rows. This is self-dual. Given an E_A-row with middle in A, append
a left A-approximation to its first map. The new cone is in A.
Projection to the old middle gives a morphism to the old row over
a map of cones which lifts by E_A. Hence the new row splits, so
x∈A. Dualize for the converse.

T passes, as does any closed end. If D passes downstairs, so does
A=L⁻¹D by projecting the dual test (E_A⊆E_I). For W=F⁻¹D,

    E^A = E_W

by the identical annihilators in the pairing. This structure has
injective copresentations by A by the test, and enough projectives
W by appending approximations. Thus it is hereditary and its
projective presentations show W passes the dual test. This proves
the test along both lifted paths by induction.

For any such vertex A, S(A) is extension closed in E^A. In a row
x → y → z with x,z∈S(A), compare with x → a₀ → a₁. The common
source gives y → a₀ ⊕ z → a₁ by splitting over a₀. Follow by an
inflation into A using a copresentation of z. In this structure
on S(A) the injectives are A and the projectives are sA. On the
forward path |sA|=|A| by (1). Hence there are enough projectives
by the following short [completion argument](2026-12-30-214458-rigid-completion-and-the-local-silting-orders.md#1-at-one-family).

In a category with injective copresentations by A, let R be a finite
rigid family. For each a∈A take a universal extension rₐ → pₐ → a
by R using finite generators. Then J=add(R,pₐ) is rigid by exactness
and universality. In the extension-closed category of x with
Ext(J,x)=0 (Ext denotes the current extensions), pull the row at a₀
back along x → a₀ → a₁. We get r₀ → w → x and w → p₀ → a₁.
Here w is in that category, so comparison with r₁ → p₁ → a₁
splits both ways and w ⊕ p₁ ≅ r₁ ⊕ p₀. Thus J gives projective
presentations there. The injectives are A, so |J|=|A| by §2.
If |R|=|A| then J=R. Taking R=sA gives the whole category.

Draw arrows from injectives to projectives of hereditary subcategories
with inherited realization as in the finite proof §3. For any arrow
A → D′ at such an A the copresentations put D′ in K(A), rigid there
by the lifting test against those copresentations. Its size is |A|.
Dual completion now gives the arrow D′ → sA in

    {x∈K(A) | E^A(x,D′)=0}.

Thus every fork there closes in one step. The same argument works
at any vertex with enough projectives in K(A). It gives **no**
termination of arbitrary exchanges. Even from the ordinary injectives
of the alternating square one can keep exchanging along the
[infinite sequence](2026-12-30-164202-finite-counts-and-an-infinite-sequence-of-exchanges-at-the-same-size.md#3-an-infinite-exchange-sequence-at-size-four).

## 5. Reading just the last move

Alternatively run the construction in E_I first, using §1. The
smaller hull is biclosed there. Its path starts at T and ends at
A=L⁻¹Φ_V(LT). Indeed A is S-closed for E_I and has the smaller
hull, by projection (both Q and S commute with projection on
families containing I since the discarded objects are projective-
injective). By (1) iterating q on A gives T. All these steps
are unchanged for E_I since E_D⊆E_I whenever D contains I and
Q(D) is unchanged by appending I-approximations. Thus §3 in the
smaller hull identifies the partner as A. One can also lift each downstairs
hereditary structure by inverse image on objects and extensions.
Rows lift up to summands in I, already projective-injective, so
both presentations lift. To iterate without a quotient, each
round makes the current I projective-injective permanently. Unless
T is the current hull, some injective was not projective, by
|P|=|I| and Q(T)=T. Thus at most |T| rounds suffice.

For the last step take an ordinary left A-approximation inflation
and append a right I-approximation h to the deflation.

    x ───→ a ─────f────→ b
    ↓       ↓            ║
    y ───→ a ⊕ i ─(f,h)→ b

Now y∈A, so the left vertical map extends over a. The bottom row
splits, giving b∈A and 1_b=fu+hv. Thus K(A)=B. If z ↣ t with
t∈sA, write any g:z → b as fug+hvg. Extend vg to t by injectivity
of i and lift the resulting map t → b through f. This proves
z∈sA directly. The projectives sA are exactly P∪τ⁻¹LA by §2.

In almost split language, for indecomposable nonprojective z use
τz → e → z. Such a row exists by the pairing. Dualize a functional
on the costable endomorphisms of τz killing the radical but nonzero
on 1. All nonsections out of τz and nonretractions into z kill
the class by naturality and fullness of τ. If τz∉A the row belongs
to E^A, excluding z. Otherwise any nonsplit E^A-deflation to z
maps to this row over 1_z. The resulting first map into τz∈A
extends over the middle, killing the almost split class, impossible.
This is the same single-row comparison as in finite type.

The diamond and comparison are used here only on
the indicated paths and forks. The argument does not require
finiteness of neighbourhoods or a description of the whole component.
