# A universal property of the partner and all intermediate choices

Date: 2026-12-29T14:00:57+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Fix a finite deflation-closed T with hull B. Suppose first that
B is exact with enough projectives. Consider all finite additive
subcategories U of B for which there is a triangle equivalence

    G : Kᵇ(T) → Kᵇ(U)

commuting up to natural isomorphism with the two realizations in
Dᵇ(B), and taking T to complexes in degrees −1,0.

**The partner of T is the least of the inflation closures of
all such U.** It occurs as U itself and is the unique
inflation-closed choice of U. The collection always includes T,
via the identity.

Here is an extriangulated version. It also gives an alternative
proof of the bijection. The same minimum property in the opposite
category proves invertibility just by comparing sizes. We explain
all the choices at an arbitrary stage, before imposing closure
on the second family.

## 1. A symmetric condition without closure assumptions

Use essentially small idempotent-complete extriangulated categories
Hom-finite over a commutative Artinian ring with bilinear extensions.
Use full replete additive summand-closed subcategories and count
indecomposable isoclasses. For **any** two finite families T,U,
consider subbifunctors J⊆B(−,−) on Uᵒᵖ×T realized by conflations

    u ─iᵤ→ aᵤ ─fᵤ→ bᵤ,        aᵤ,bᵤ∈T,
    cₜ ─gₜ→ dₜ ─pₜ→ t,        cₜ,dₜ∈U,

such that

    J(u,t) = maps extending along iᵤ = maps lifting along pₜ,
    J(−,aᵤ) → J(−,bᵤ)   and   J(dₜ,−) → J(cₜ,−)   are onto.        (1)

Call this the condition on J. It implies equality of hulls. In
fact it gives the two inverse changes of basis on split Grothendieck
groups

    u ↦ [aᵤ]−[bᵤ],         t ↦ [dₜ]−[cₜ].                            (2)

This is [the common-conflation proof, §1](2026-12-29-133909-recognizing-matched-subcategories-by-a-bimodule-inside-hom.md#1-two-systems-of-conflations).
In particular |ind T|=|ind U|.

**When B is exact**, existence of J is equivalent to existence of
G as in the introduction, still for arbitrary finite T,U in B.
The [bimodule proof, §§2–3](2026-12-29-133909-recognizing-matched-subcategories-by-a-bimodule-inside-hom.md#2-in-an-exact-category-the-bimodule-is-tilting)
proves tilting and the converse directly without using closure
of either input. In particular for the converse the highest and
lowest terms of a minimal complex show that G⁻¹ sends U to
degrees 0,1. Compatibility with the realization turns both sets
of complexes into conflations, using the interpretation of first
extensions in Dᵇ(B). The image of Hom(u,Gt) in B(u,t) gives (1).

Here is a proof of compatibility in the forward direction that
does not require projectives of B to belong to U. Identify
Kᵇ(U) with perfect complexes of contravariant U-modules. The
equivalence induced by J sends a bounded complex X of T to
the complex J(−,X). Choose any bounded projective replacement

    U(−,Y) → J(−,X).

There is one since each term has projective dimension at most one.
Composing with the inclusion in B(−,X)|U gives a chain map Y→X
in B by Yoneda on U. It is natural in the homotopy category.
Indeed maps between the replacements lifting a map on X exist
and are unique up to homotopy, and homotopies after the inclusion
also give homotopies in B. On a stalk t the map is, up to homotopy
equivalence, the map from [cₜ→dₜ] to t in the displayed conflation.
It is an isomorphism in Dᵇ(B). The same holds on complexes by
cones. More explicitly choose a lifted chain map between two
replacements and a homotopy of the comparison square. Their
cones are related by the chain map with that homotopy as the
off-diagonal entry. This is a replacement for the cone, and
Yoneda gives the corresponding comparison of triangles in B.
Thus induction on the number of terms works, proving compatibility.

## 2. Classifying the choices from T

Now take T deflation-closed and B its hull. Write A=mod T for
finite contravariant modules. Use the notation of the
[direct construction](2026-12-29-133909-a-direct-bijection-by-iterating-the-defect-of-a-conflation.md)

    M_f = coker T(−,f),              V = {M_f | f a deflation in T},
    F(M)(t) = D Hom_A(M,𝔼_B(−,t)|T),            D Artin duality.

The criterion for membership of M_f in V is that f itself
be a deflation. For a conflation X→a→b with second map f put

    H_X = B(X,−)|T,              N_f = im(T(a,−) → H_X).

Then F(M_f)=D(H_X/N_f). Write Θᵛ=D(Θ^⊥) for the torsion class
in the covariant modules corresponding to a torsion class Θ in A.
Perpendicularity uses Hom. Denote its radical by t_{Θᵛ}.

**Theorem.** There is a bijection

    functorially finite torsion classes Θ⊆V with FΘ⊆Θ
                 ↕
    pairs (U,J) with U finite and J satisfying (1).

Here U can be any full additive summand-closed family in B.
No finiteness condition on V is required. Write U_Θ,J_Θ
for the forward assignment. It satisfies

    Θ ⊆ Θ′    ⇒    S(U_Θ′) ⊆ S(U_Θ),                                (3)

where S denotes closure under inflation sources and finite sums.

**Construction.** Select the arrows f:a→b in T satisfying

    M_f∈Θ,        M(b)→M(a) onto for every M∈Θ.                      (4)

Take their first terms for U_Θ. For u in this family put

    J_Θ(u,−) = t_{Θᵛ} H_u.

For (4), N_f belongs to Θᵛ by its presentation and
H_X/N_f belongs to DΘ by FΘ⊆Θ. Thus N_f is exactly this
radical. In particular the first terms determine the selected
arrows up to identity summands. A minimal generator of the radical
gives the first map of the conflation, and any other generator
just adds a zero component. This assignment respects decompositions
in both directions. For a summand of X the corresponding summand
of the radical still has all values on the injectives of B.
Its minimal generator is an inflation by cancellation. The direct
sum of the resulting completions gives back the reduced arrow
by uniqueness. Its summands satisfy (4).

By [§§2 and 4 of the direct construction](2026-12-29-133909-a-direct-bijection-by-iterating-the-defect-of-a-conflation.md#2-a-change-of-basis-for-a-torsion-class)
there are |ind T| indecomposable types, and both systems of
conflations in (1) exist. Indeed the change of basis uses only
functorial finiteness of Θ. The second system uses a left
Θ-approximation of T(−,t) presented by c:A₀→B₀ with lift w:t→B₀.
Both c and (c,w) satisfy (4), and their first terms give cₜ,dₜ.
The proof of (1) there needs just (4) and the description of
the radical on selected first terms.

**Recovery.** Given (1), write J_u=J(u,−). Then

    Θ = Fac{M_{fᵤ}} = {M | M⊗_T J_u=0 for all u},
    Θᵛ = Fac{J_u} = {N | M_{fᵤ}⊗_T N=0 for all u}.                  (5)

Here Fac is closure under finite sums and quotients. To check
the first equality, the generators pass by (1). Divide a passing
module by the trace of the generators. The quotient still
passes, so evaluation on every fᵤ is onto. It is also injective.
Here is the lifting step implicit in the [earlier calculation,
(9)](2026-12-29-133909-a-direct-bijection-by-iterating-the-defect-of-a-conflation.md#5-why-the-opposite-construction-returns-t).
An element at bᵤ in this kernel lifts to an element whose
restriction at aᵤ belongs to the trace. The trace itself passes,
being a quotient of sums of generators. Thus we can subtract
a member of the trace so the restriction is zero upstairs.
The corrected element comes from M_{fᵤ}, hence was in the trace
as well. All evaluations of the quotient vanish by (2) applied
to lengths. The other equality
uses the same argument for the presentations of J_u, reversing
the arrows. Both tests define torsion classes by right exactness,
and the second is Θᵛ by duality.

In particular Θ is functorially finite and lies in V.
Every map J_v→H_u/J_u vanishes. It is represented by h:u→aᵥ
with fᵥh∈J(u,bᵥ). Subtract a lift in J(u,aᵥ) by (1). The
difference factors through iᵥ and so also belongs to J(u,aᵥ).
This proves vanishing. Thus D(H_u/J_u)=F(M_{fᵤ}) belongs to Θ
by (5). Right exactness gives FΘ⊆Θ. All the fᵤ satisfy (4),
so U⊆U_Θ. The equal sizes in (2) give equality, with the same J.
Conversely the class obtained by (5) from (4) is contained in
the original Θ by the generators and contains it by the tests.
This proves the bijection.

**Proof of (3).** If u′∈U_Θ′, its row J_Θ′(u′,−) belongs to
(Θ′)ᵛ⊆Θᵛ, so by (5) it is generated by the J_Θ(u,−). Every
map from such a row to H_{u′} comes by precomposition with a
map u′→u, by the presentation of the row and the conflation
for u. The inflation i_{u′} thus factors through a sum of u's.
By cancellation the first factor is an inflation, proving (3).

## 3. The minimum and the inverse

Assume V is functorially finite, equivalently B has enough
projectives. Put R(Θ)=V∩F⁻¹(Θ). Then

    Λ = {M | FʲM∈V for all j≥0}

is the greatest solution of Θ=R(Θ), and contains every class
in §2. It is functorially finite by the [finite iteration
lemma](2026-12-29-133909-when-iteration-of-the-defect-stabilizes.md)
with the [shorter stopping argument](2026-12-29-140057-stopping-defect-iteration-by-exchanging-injectives-and-projectives.md).

For any functorially finite solution of Θ=R(Θ), membership in
U_Θ means precisely

    t_{Θᵛ} H_X agrees with H_X on the injectives of B.               (6)

Indeed a minimal generator of such a radical is an inflation
by the injective test. The fixed point equation now gives the
converse to the radical calculation of §2 for this inflation.
Precomposing the generator by an inflation gives a quotient of
the radical in Θᵛ that still agrees on injectives. This proves
inflation closure.

For Λ, (3) and (6) give the promised minimum

    U_Λ = min { S(U) | (U,J) satisfies (1) for some J }.

Every inflation-closed U in this collection has the same size
as U_Λ by (2), so U=U_Λ. In particular any functorially finite
fixed point gives the same family.

To see the inverse, the dual defect class for U_Λ is functorially
finite since T cogenerates the common hull by inflations.
Indeed the hull has enough injectives. By symmetry T occurs on
the opposite list and is deflation-closed, so the opposite
minimum is exactly T.

Conversely, if the list has even one inflation-closed U, the
common hull is generated by deflations from U. Thus V is
functorially finite by [the hull criterion](2026-12-29-093306-recovering-ar-serre-duality-inside-a-hull-from-deflations.md#1-defects-and-projectives).
This proves existence and uniqueness with exactly the original
finiteness hypothesis. The argument uses neither AR translation
nor a silting theorem. In the exact case §1 gives the stated
interpretation via a triangle equivalence.

## 4. Exactly which J give the partner?

The stronger statement is

    U_Θ is inflation-closed      ⇔       Θ = R(Θ).                   (7)

Only this section uses the comparison with the recursion through
relative categories. In particular it is independent of the
proof of the minimum and the bijection in §§1–3.

It remains to prove necessity. Assume U=U_Θ is inflation-closed.
The two inputs are matched by §3. Write I,P for the injectives
and projectives of B. In particular P⊆U. In the notation of
[the two parts of a defect](2026-12-29-122346-the-two-parts-of-a-defect-and-one-sided-ar-translation.md)
put

    L=V ∩ ker F,      W=V ∩ L^⊥,      A₁={M∈A | M(I)=0}.

The functor F induces an equivalence W→A₁ with exact inverse Ψ,
and ΨF M=M/t_L M on V. We have L⊆Θ. Indeed L is generated by
the defects of the left T-approximation inflations of P, and
J(p,t)=B(p,t) for projective p by lifting across pₜ. These
defects therefore occur among the generators of (5).

Induct on n=|ind T|. If I=0, every X has a conflation X→0→ΣX
with ΣX in T. The extension sequences give
B(X,Y)≅𝔼(ΣX,Y)≅B(ΣX,ΣY). Thus B has finite type and Σ permutes
its indecomposables, so T=B, L=0 and V=A. The functor F is an
autoequivalence. The classes FʲΘ descend and still qualify in §2.
Each gives the whole of B as its family by size. Their radicals
on the finitely many H_u for indecomposable u therefore ascend
and stabilize, so by (5) the classes stabilize. Applying the
inverse equivalence proves FΘ=Θ, as required.

Otherwise form T₁=T/[I] in the relative costable category,
retaining extensions killed by pullback from I. Use the [deletion
calculation](2026-12-29-125106-two-embeddings-and-every-subsequent-deletion.md).
The module category is A₁, the defect class V₁=V∩A₁ and the
operation on these defects is still F. In A₁ put

    Z = FΘ = {N∈A₁ | ΨN∈Θ} ⊆ Θ∩A₁.

The equality follows by applying ΨF and FΨ. Here Z is a torsion
class by exactness of Ψ. It is generated by F of a generator of
Θ by right exactness. Also Z⊆V₁ and FZ⊆Z.

We claim U_Z is the partner of T₁. For clarity we give the
transport argument, indicating where the hypotheses in the
[comparison proof](2026-12-29-133909-comparing-first-terms-of-projective-presentations-with-the-stable-category-bijection.md)
enter. There σ:B→T₁ represents D𝔼_B(−,−)|T in its second variable,
and Ψ is restriction along σ on T. For f selected by (4),

    M_{σf}=F(M_f)∈Z,        N(σb)→N(σa) onto for all N∈Z,

the second by ΨN∈Θ. Thus σf is selected for Z. If u is the
first term of f, the first term of σf is τ_B u, with τ_B the
AR equivalence B/[P]→B/[I]. Indeed the pullback proof there
needs just the two displayed conditions and L⊆Θ. The latter
gives the required surjections on the extensions killed by
pushing to T, hence projectivity of the pullback middle term
for that smaller structure. The first displayed condition makes
σf a deflation for the relative structure, so the exactness
argument of that proof applies. Its other hypotheses hold by
functorial finiteness of V.

Consequently U_Z contains τ_B(U/[P]), which is the partner of
T₁ by the comparison for Λ. The two have equal size by §2.
Thus U_Z is inflation-closed. By induction Z=V₁∩F⁻¹(Z). Since
F(Θ∩A₁)⊆Z we get Θ∩A₁=Z. For M∈V with FM∈Θ we now have
FM∈Z, hence M/t_L M=ΨFM∈Θ. Using L⊆Θ proves M∈Θ.
This finishes (7).

## 5. Parameter space for the choices of maps

Let S∞ be the stationary Serre subcategory in the [stopping
argument](2026-12-29-140057-stopping-defect-iteration-by-exchanging-injectives-and-projectives.md), with autoequivalence F. Suppose V is
functorially finite. For the matched pair T,U, **all** choices
of the subbifunctor J in (1) are parametrized without repetition
by

    functorially finite torsion classes Ξ in S∞ with FΞ=Ξ.

Indeed by (7) we need just the functorially finite fixed points.
Restriction Θ↦Θ∩S∞ gives the claimed parameter by the fixed
point equation. Functorial finiteness passes to a Serre
subcategory by dividing a generator by the trace from omitted
vertices. Conversely view Ξ as a torsion class in A, still
functorially finite by the same generator. Set Θ=Rⁿ(Ξ). After n
successful tests the iterate belongs to S∞, so invariance there
gives both the fixed point equation and the inverse to restriction.
Functorial finiteness follows by preservation under R.

The parameters 0 and S∞ give respectively the greatest and
least choices of J, by containment of radicals in §2. Thus the
maps are uniquely determined exactly when S∞=0. The [graph on
the finite input](2026-12-29-130512-a-partial-serre-functor-and-a-graph-on-the-finite-input.md#3-the-entire-sequence-of-boundary-sizes-by-distances)
recognizes this condition by reachability of all vertices from
the injectives. Here we classify the actual subgroups of
B(u,t) satisfying (1), with no claim about the uniqueness of
an equivalence or of a chosen natural isomorphism of realizations.

## 6. One pair with two choices

Let B=T be the modules over k[ε]/(ε²), with indecomposables
the simple s and the free module p of rank one. The partner is
again B. The stationary category is the modules on the single
vertex s of T/[p], hence finite-dimensional vector spaces.
Indeed I=P=add p, V consists of the modules zero at p, L=0
and F is an autoequivalence on V. Thus there are exactly two
choices for J.

The largest is all of Hom with split conflations. The smallest
is the ideal of maps factoring through p, obtained by using

    s → p → s

in both roles and split conflations on p. All maps from p
lift and all maps to p extend. The two remaining surjectivities
at s have zero target since J(s,s)=0. Thus (1) holds. The two
equivalences over Dᵇ(B) act on the split Grothendieck group as
the identity and the reflection [s]↦[p]−[s], [p]↦[p].
The same family is recovered by either one.
