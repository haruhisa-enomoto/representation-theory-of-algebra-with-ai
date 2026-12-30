# The universal exact category of a hereditary extriangulated category

Date: 2026-12-29T14:56:22+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

For a hereditary extriangulated category with enough projectives,
the part detectable by exact categories has a simple description.
Evaluate at projectives and divide out maps killed by an inflation.
With enough injectives this just means taking the nondegenerate
part of the composition pairing

    C(P,X) × C(X,I) → C(P,I).

This explains why passing to the two faithful quotients of
[the common maps](2026-12-29-145622-classical-tilting-on-the-quotients-acting-faithfully-on-the-common-maps.md) works. In the application it also avoids a
realization question about the category of compatible pairs.

## 1. The theorem

Let C be essentially small and extriangulated. Assume that every
object X admits a conflation

    P₁(X) ─g_X→ P₀(X) ─p_X→ X                                         (1)

with both P's projective. This is the hereditary case with enough
projectives in [Gorsky–Nakaoka–Palu](https://arxiv.org/abs/2303.07134v2)
(equivalent conditions and the diagram for two successive
extensions,
lines 686–787). No finiteness or enhancement is required.

Let P be the projective subcategory. Write

    I(A,B) = {h:A→B | j h=0 for some inflation j:B→B′},
    P′ = P / I,          QX = C(−,X)|P / I(−,X)|P.

I is an ideal. Postcomposition uses cobase change of an inflation
along the given map. To kill a sum, kill one summand first and
then the image of the second, using composition of inflations.
Precomposition is immediate. Thus Q takes values in additive
contravariant modules on P′. Let D be the full essential image.

**Theorem.** D is extension-closed with the inherited exact
structure, hereditary with enough projectives. Q sends conflations
to short exact sequences. For any exact category E, precomposition
with Q is an equivalence

    exact functors D → E
                ≃
    additive functors C → E taking conflations to conflations,

with all natural transformations. Moreover the comparison

    𝔼_C(Z,X) → Ext¹_D(QZ,QX)                                         (2)

is surjective. Its kernel consists of pushes of (1) for Z along
maps in I(P₁(Z),X).

**Exactness.** Take a conflation X ─i→ Y ─q→ Z. On evaluation at
P∈P, surjectivity on the right follows by projectivity and
injectivity on the left by composition of inflations. Suppose
r:P→Y has j q r=0 for an inflation j:Z→W. Use a diagram

    X  ──i─→ Y ──q─→ Z
    ‖        ↓ k     ↓ j
    X  ─ki─→ V ──v─→ W

with conflation rows and k an inflation. Indeed complete j by
W→A, lift its extension through q, and use the composition axiom
on i,k. The pushforward along q is the prescribed extension,
so we may identify its middle term with W. The lift exists since
extensions of A by Z are represented by maps P₁(A)→Z using (1),
and these lift to Y. Now v k r=0, so k r=k i s for some s:P→X.
Thus r−i s is in I, giving exactness in the middle.

**The image.** Applying Q to (1) gives a projective resolution
of length one by representables. Every extension of QZ by QX in
the module category is obtained by pushing out this resolution
for Z along a map QP₁(Z)→QX. By definition this map lifts to
a map P₁(Z)→X. Push the conflation forward in C and apply Q.
The comparison diagram of short exact sequences gives the
desired extension. Hence D is extension-closed, (2) is onto and
the resolutions prove the assertions on projectives and heredity.
The indicated kernel follows by the same cokernel computation,
since maps from QP₀(Z) lift as well. The comparison is natural
and additive by the diagrams for morphisms of extensions, direct
sums, diagonals and codiagonals.

**Universality.** Let G:C→E be as on the right. Since inflations
in E are monic, G kills I. On P it therefore descends to P′.
Use the presentations Q(1) and assign QX the object GX, the
cokernel of Gg_X. A module map QX→QY lifts to a map between the
two projective resolutions. The square on the first two terms
is over P′. Applying the descended G gives an induced map on the
cokernels. Any two lifts give the same map, since the difference
on degree zero factors through Qg_Y, a factorization in P′.
This proves functoriality, also giving the canonical comparisons
for different presentations of the same module. On actual arrows
of C we obtain G, by lifting to a diagram of (1) using projectivity
and the square axiom. The functor thus constructed is exact by
surjectivity in (2), since every short exact sequence in D is
isomorphic to one coming from C. Natural transformations extend
uniquely by the same presentations, as the last maps are epic.
This proves the equivalence.

The arrows f:X→Y killed by all these functors satisfy the single
test

    j f p = 0    for some deflation p onto X and inflation j out of Y.

Indeed Qf=0 implies this with p=p_X by evaluation at P₀(X). The
converse follows from epicity and monicity in any exact target.

## 2. When there are also enough injectives

If there are enough injectives, a map is in I precisely if every
postcomposition to an injective kills it. Thus QX is exactly the
image of the pairing at the start. D also has enough injectives
by applying §1 in the opposite category and using the universal
property. Indeed C has injective coresolutions of length one,
since 𝔼_C(A,−) sends deflations to surjections by (1). The two
descriptions agree up to equivalence with the indicated functors.

Suppose now C is idempotent-complete and Hom-finite over a
commutative Artinian ring with bilinear extensions. Write S₀
for the objects which inflate into zero, and Q₀ for the objects
which are deflation targets of zero. S₀ consists of projectives, since applying 𝔼_C(−,Y) to X→0→Z gives
a surjection 0→𝔼_C(X,Y) by heredity. Dually Q₀ consists of
injectives. Among projectives the objects killed are exactly
S₀, since a zero inflation splits off the redundant summand
at the second term. Dually the injectives killed are Q₀.

**The objects killed by Q are precisely the middle terms in**

    P → X → J,                   P∈S₀, J∈Q₀.                     (3)

One direction follows by exactness. Conversely choose (1) with
g_X radical by removing split pairs. If QX=0, Qg_X is invertible.
It is also radical, since the quotient P→P′ preserves radical
maps and Yoneda is fully faithful. Thus P₁(X),P₀(X) both lie in
S₀. Push the conflation P₁(X)→0→ΣP₁(X) along g_X. The resulting
conflation P₀(X)→X→ΣP₁(X) follows by the common first term
construction, giving (3). More explicitly, complete the identity
on P₁(X) and the map P₀(X)→0 between the two conflations by
a good last map X→ΣP₁(X). The resulting conflation has first
map P₀(X)→0⊕X up to sign. This is the same completion used in
[§3 of the extension calculation](2026-12-29-145622-first-extensions-from-both-resolutions-of-a-compatible-pair.md).

When P and the injective subcategory T have finite additive
generators, take U=P and K(u,t)=C(u,t). Equations (1) and their
duals give the [two systems for K](2026-12-29-145622-classical-tilting-on-the-quotients-acting-faithfully-on-the-common-maps.md). Indeed all maps extend
to injectives and lift from projectives, and heredity makes the
end terms of the resolutions projective or injective. There is
a single compatible pair over each object. The module categories
of §2 there give the following explicit description. With
U₀=U/Ann_U K and T₀=T/Ann_T K we have

    D ≃ {N∈mod U₀ | pd N≤1, Ext¹(N,K(−,t))=0 for all t}.

In fact any arrow c→d of U surjective on K(−,t) contravariantly
for every t is an inflation by factoring an inflation c→I with
I injective and cancelling. Its cokernel term gives the desired
object, as in the density proof there. The dual description
interchanges T and U. K is a classical tilting bimodule on these
quotients. In particular the equality of the numbers of types
of projectives and injectives splits into ordinary tilting and
[partial suspension](2026-12-27-165731-closed-singletons-and-simple-objects.md).

### An example where Q is not full

Take projectives P₁,P₂ of the quiver 1→2 over a field k with a nonzero map
a:P₂→P₁. In the homotopy category of projectives take all two-term
complexes in degrees −1,0 with degree −1 in add P₂. This is
extension-closed by the triangular differential. Its indecomposables
are P₁,P₂, P₂[1] and X=[P₂→P₁] with differential a. Indeed one
first removes identity summands and then reduces a matrix over
the field to its rank. The stalks P₁,P₂ are projective and give
(1). The injectives are X and P₂[1], since the two stalks receive
nonzero maps from P₂ and the other two objects receive none.
Explicitly Ext¹(P₂[1],Y)=Hom(P₂,Y) and Ext¹(X,Y) is a quotient
of this space. There are enough injectives by the triangles
P₂→0→P₂[1] and P₁→X→P₂[1].

The only nonzero entry of K is Hom(P₁,X)=k, so D is finite
dimensional vector spaces. The map P₁→X becomes invertible, but
Hom(X,P₁)=0. Thus even in this example the universal functor
cannot be described by just dividing the original Hom groups by
an ideal.

### The converse for an exact category

These formulas recover all idempotent-complete hereditary exact
categories in this setting with both finite generators from
classical tilting bimodules of projective dimension at most one.
Indeed, in an exact category I is zero and Q is an equivalence
by universality applied to the identity. Conversely start with
two idempotent-complete Hom-finite additive categories U,T
of finite type over the Artin base and a classical tilting bimodule K between them.
Use the convention that the columns give T equivalently as
a tilting subcategory of mod U and the rows give Uᵒᵖ as a
tilting subcategory of covariant T-modules. Require projective
dimension and the coresolution lengths of representables to be
at most one on both sides. In the displayed module category D
take U₀=U and T₀=T. The proof of duality by Hom into K in
[§2 on faithful quotients](2026-12-29-145622-classical-tilting-on-the-quotients-acting-faithfully-on-the-common-maps.md) only uses these tilting properties.
It gives both resolutions and identifies the projectives with U,
the injectives with T and their Hom with K by Yoneda. This
recovers the given data up to equivalences.

## 3. Application to matched families in arbitrary extriangulated categories

Let H be the category of maximal compatible pairs over the hull,
with the least K. Give H the pairs of arrows X→Y→Z underlain
by hull conflations such that L_Y→L_X and R_Y→R_Z are onto.
Use [the exact category D_U](2026-12-29-145622-classical-tilting-on-the-quotients-acting-faithfully-on-the-common-maps.md) and the [two calculations of
first extensions](2026-12-29-145622-first-extensions-from-both-resolutions-of-a-compatible-pair.md).

**Theorem.** The dense functor H→D_U, X↦R̄_X, has the same
universal property as in §1 for these pairs. This holds whether
or not one has constructed an extriangulated realization on H.

Indeed u⁺ are projective for these pairs and the maps to t⁻
extend along their first arrows. The chosen resolution and
coresolution of every object are such pairs. Thus on maps
u⁺→X the kernel of reduction consists exactly of those killed
by i_X:X→a_X⁻. Every functor to an exact category preserving the
pairs kills these maps. On the u⁺ it descends to U₀. All maps
Q(u⁺)→QX lift, where here QX=R̄_X. The resolutions reduce to
projective resolutions of length one. Actual arrows lift to
squares by projectivity followed by the weak kernel property.
Finally every short exact sequence of D_U is obtained up to
isomorphism from such a pair by the surjectivity of λ in §4 of
the extension calculation, which does not use joint injectivity.
Equivalently lift the map out of the first syzygy and use the
dual of the diagram (3) there. Now the cokernel construction of
§1 and its proof apply word for word.

Thus even for an arbitrary extriangulated input there is a
canonical hereditary exact category common to the two families.
In the exact case the category of pairs itself has this property.
