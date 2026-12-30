# One direction of approximation suffices on a whole chain

Date: 2026-12-30T15:35:30+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. The statement

Let C be an essentially small idempotent complete extriangulated
category, Hom-finite over a commutative Artinian ring with bilinear
extensions. Use replete additive families closed under summands.
Fix any list

    A₀, A₁, …, A_d = U

of families with the same finite number n of indecomposable types.
Suppose U is closed under inflation sources. Impose the following
condition on **each consecutive pair** A,B in that order.

For every a in A take a conflation

    b₁ ─g→ b₀ ─p→ a,             b₀ in B,                         (1)

where p is a right B-approximation and every map from b₁ to any
member of A extends along g. We impose no condition on b₁.

Equivalently A⊆Q B and every conflation between two objects
of A through whose deflation all maps from B lift is split.
Indeed a right approximation from the finite B exists and is
a deflation by cancellation. Push (1) forward along a map
b₁→A. Its deflation still lifts maps from B, and splitting
is the desired extension. Conversely pull a class in this test
back along p. It vanishes, so the class is such a pushforward.

Let [A] denote the ideal of maps factoring through A, and set

    Kᵢⱼ = [Aᵢ][Aᵢ₊₁]⋯[Aⱼ]        for i≤j,

using composition order. Its maps traverse the list backwards.

**Theorem.** Take any segment i≤j, put A=Aᵢ, B=Aⱼ and K=Kᵢⱼ.

* The right approximations obtained by composing those in (1)
  give conflations with both b-terms in B. The map p generates
  K(−,a) and every K-map from b₁ extends by a K-map along g.
* There are also conflations b→a₀→a₁ with a₀,a₁ in A for each
  b in B. The first arrow generates K(b,−), and each K-map to
  a₁ lifts through a₀ by a K-map.
* A map f:b→a belongs to K precisely when

      f Kⱼd(−,b) ⊆ Kᵢd(−,a).                                      (2)

  In particular these products can be recovered from the products
  ending at U.
* Composition identifies the ordinary tensor product of successive
  Hom bimodules, balanced over all internal families of the
  segment, with K on Bᵒᵖ×A.

No closure assumption is needed at the first family. When it is
closed under deflation targets, the two extremes are matched by
[the symmetric criterion](2026-12-29-133909-recognizing-matched-subcategories-by-a-bimodule-inside-hom.md#1-two-systems-of-conflations).
In particular the theorem applies to **every segment** in the
[products of chains](2026-12-30-152228-multiplying-along-the-paths-between-two-closed-families.md#2-a-single-step).
The intermediate families there can fail both closure properties.

## 2. An elementary fact about two-term complexes

In a finite additive family B of size n write [v→u] for a
complex in degrees −1,0. Work up to homotopy. Call a finite
list P of these complexes presilting when

    Hom(P,P[1])=0,

where the notation means all pairs in the list. A presilting
list contains at most n distinct indecomposable summands. Here
is a reminder of the argument. For a differential g:v→u put
M_g=coker B(−,g). The condition means each M_h(u)→M_h(v)
is onto, for g,h in the list. These surjections persist on
quotients of sums of the M_h. The quotients form a torsion
class. Indeed maps from M_g lift through an epimorphism with
kernel in the class by lifting at u and correcting at v.
This proves extension closure. Thus the differentials all
belong to the [basis of projective presentations](2026-12-29-133909-a-direct-bijection-by-iterating-the-defect-of-a-conflation.md#2-a-change-of-basis-for-a-torsion-class)
for this finitely generated class, after decomposing and
discarding identities. This proves the bound. In particular
a list with n distinct indecomposable summands already contains
up to additive closure any further compatible presilting summand.

For such a full list P, suppose X is two-term with
Hom(P,X[1])=0. If H→X is a right add P-approximation with
H in add P and split epic in degree zero, take its triangle

    D → H → X → D[1].

Then D belongs to add P. Indeed D is two-term after cancelling
an identity at the right. Applying Hom(P,−) gives Hom(P,D[1])=0
by approximation. Applying Hom(−,P[1]) gives Hom(D,P[1])=0
since Hom(X,P[2])=0. Applying Hom(−,D[1]) in the same way
gives Hom(D,D[1])=0. Use the bound. The dual statement uses a
left approximation split monic in degree −1.

## 3. Presenting every vertex at the last one

For any segment the composite p is a right K-approximation
by successive factorization. Its conflation has the extra
extension property even before we know where the first term
belongs. This is the [product argument](2026-12-29-204326-multiplication-of-ideals-with-two-approximation-properties.md#the-product-theorem)
for right approximations. To spell it out, take deflations
u→b→a with the properties for J and I respectively. The
first terms for the two deflations and their composite fit
in a conflation

    v → w → z,           v → u → b,      z → b → a.

For a composite i j out of w with j in J, i in I, extend
the restriction of j to v across u by a J-map. The difference
on w factors through z. After composing the latter factor
with i, extend it from z across b by an I-map and precompose
by u→b. Together these give the required IJ-extension.
The edge conditions give the assertion for [A][B] on arbitrary
targets by factoring through B→A. No condition on w was used.

Write Jᵢ=Kᵢd. For a in Aᵢ we get

    vₐ ─gₐ→ uₐ ─pₐ→ a,                 Pₐ=[vₐ→uₐ].                (3)

Now vₐ as well as uₐ belongs to U by closure. For i=d take
the identity deflation. Write Pᵢ for the additive family of
the complexes (3) in Kᵇ(U). It is independent of choices.
Two right Jᵢ-approximations from U agree up to summing with
zero components, by minimizing in the Krull–Schmidt category.
Such components add contractible summands to Pₐ. We can use
any such right approximation that is a deflation.

For j≥i we have

    Hom(Pⱼ,Pᵢ[1])=0.                                             (4)

Indeed a map v_b→uₐ, with b in Aⱼ, gives after pₐ a Jᵢ-map
into a. Every Jᵢ-map out of v_b extends along g_b by a Jᵢ-map,
since Jᵢ=Kᵢⱼ Jⱼ and the extension property holds for Jⱼ.
Lift this extension through pₐ. The difference on v_b factors
through gₐ. This is exactly null homotopy in (4).

In particular every Pᵢ is presilting. It has n distinct
indecomposable types. Indeed each indecomposable a gives a
nonzero indecomposable complex. Split off identity arrows.
Any decomposition of the remaining arrow is a decomposition
into inflations by cancellation, hence decomposes a by the
uniqueness of third terms. A summand with third term zero is
an isomorphism. The third term also recovers a up to isomorphism,
since homotopy equivalent radical complexes are isomorphic.
The last assertion follows by reducing a homotopy inverse
modulo the radical.

If i≤k≤j, **every map P_b→Pₐ in the homotopy category factors
through Pₖ**. To see this take a right Pₖ-approximation H→Pₐ.
We can arrange it split epic in degree zero. Indeed choose pₐ
as the composite of p_c with the successive right approximation
c→a from Aₖ. The composition axiom gives P_c→Pₐ with the
identity in degree zero. Include it and append generators of
the remaining Hom groups. By §2 and (4) the triangle has
first term in Pₖ. Now (4) with j≥k gives the factorization.

## 4. Returning to actual maps

A map f:b→a lifts to a morphism of conflations (3) if and
only if f p_b factors through pₐ, by the axiom for completing
a square. This condition is exactly (2). Conversely any chain
map P_b→Pₐ can be completed to some f by the other square axiom.

Suppose two such diagrams give homotopic chain maps. Their
difference has first component α factoring through g_b. If
the difference at the third terms is e, compatibility of
extensions gives

    e*δₐ = α_*δ_b = 0,

where δ denotes the class of (3) and e* means pullback.
Consequently e factors through pₐ and so belongs to Jᵢ⊆Kᵢⱼ.
This is the control of the ambiguity needed in the proof.

We can now prove (2) by induction on j−i. Membership implies
(2) by multiplication. The converse for zero or one step is
automatic on b,a. Otherwise factor the lifted chain map through
Pₖ for i<k<j by §3. Complete each factor to a morphism of
conflations. Induction puts the resulting maps in Kₖⱼ and Kᵢₖ
respectively. Their composite differs from f by a member of
Jᵢ by the preceding paragraph. This proves (2).

## 5. Where the first term of the composite belongs

Choose the successive right approximation r:b₀→a for Kᵢⱼ
and a conflation z→b₀→a. Choose pₐ=r p_{b₀}. The composition
axiom gives a morphism of (3) with third component r and

    H:P_{b₀}→Pₐ,           H⁰=1,        v_{b₀} ─H⁻¹→ vₐ → z        (5)

where the last sequence is a conflation.

We claim H is a right Pⱼ-approximation. Complete any chain
map P_b→Pₐ to f:b→a. By §4, f=r h. Lift h:b→b₀ between the
presentations (3) since Jⱼ is an ideal. Subtract its composite
with (5). The remaining chain map is part of a morphism of
conflations with zero last component. Its degree −1 component
α has α_*δ_b=0, hence α=t g_b. Subtract the homotopy given
by t. The new degree −1 component is zero, and the degree
zero component kills g_b. This last chain map factors through
H simply because H⁰ is the identity.

Apply §2. The shifted cone of H belongs to Pⱼ and is precisely
[v_{b₀}→vₐ] after eliminating the identity. The conflation
in (5) therefore puts z in Aⱼ. In fact any complex in Pⱼ
comes from a direct sum of (3) at that vertex, up to
contractible summands, which do not change the third term.
This proves the assertion about right approximations.

## 6. The other direction is forced by equal size

Here we only need two families A,B of equal finite size and a
bimodule K inside Hom on Bᵒᵖ×A. Suppose that for every a there
is (1) with both b-terms in B, generating K(−,a) on B and
allowing extension along g by K-maps of all K-maps to members
of A.

The complexes Qₐ=[b₁→b₀] form a full presilting list in Kᵇ(B)
by the same proof as §3 for one vertex. For b in B take a left
approximation from b[0] to this list. It is a map h:b→b₀,
up to maps through g. Its cone

    [b₁ ⊕ b ─(g,h)→ b₀]

belongs to the list by the dual of §2. The degree −1 split
inclusion needed there is automatic since the source in that
degree is zero. Consequently (g,h) is an inflation. Up to
isomorphisms and identity summands it is a differential Qₐ′.
Thus its third term belongs to A and the associated deflation
b₀→a′ generates K(−,a′). Indeed adding or deleting an identity
summand only adds or deletes a zero component of the deflation.

Apply the composition axiom to b₁→b₁⊕b→b₀. It gives a conflation

    b ─p h→ a ─w→ a′

up to a possible sign, and the deflation just obtained is w p.
Maps b[0]→Qₐ in the homotopy category identify by p with
K(b,a), by the weak kernel property. The approximation thus
says that p h generates K(b,−). As w p generates K(−,a′),
the extra lifting property follows as well. This proves the
second assertion of §1 on the two families, and ideal generation
gives it on all objects for the products considered there.

Finally apply the [weak cokernel calculation](2026-12-30-152228-multiplying-along-the-paths-between-two-closed-families.md#5-formal-composites)
successively, using the left systems now proved on all shorter
segments. This proves the tensor assertion. ∎

## Canonical implications

The segment result for ordinary tensors and both approximation
systems holds in the extriangulated setting. There is also a
one-sided recognition test for a matched pair of equal size.
It suffices to exhibit the right system for some bimodule inside
Hom. Membership in any product along the indicated chains is
detected by (2) at the last family.
