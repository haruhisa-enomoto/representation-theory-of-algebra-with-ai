# The exchange partner and the Auslander–Reiten translate

Date: 2026-12-30T21:46:57+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Start with a [single exchange](2026-12-30-212220-four-ways-to-recognize-an-adjacent-arrow.md)
A → B. Write A=R ∪ {x} and B=R ∪ {y}. There are two
objects one might associate to x, namely y and its AR
translate in the hereditary category H = H(A,B). Here is
the comparison over the local Artin algebra

    Γ = End(x)/[R](x,x).

After factoring out the injectives of H there is an
equivalence with the category of finite right Γ-modules.
Under this equivalence

    exchange partner y         ↔   regular module Γ,
    AR translate τ_H x         ↔   dual D(Γ) of the left regular module.

Thus the two objects agree precisely when Γ is self-injective.
For the *exchange sequence* to be almost split in H, Γ must
be a division ring. There is also a difference between AR
translation in H and in the ambient category, treated in §4.

## 1. A torsion class for an arbitrary arrow

We treat all [hereditary arrows](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
A → B of an essentially small idempotent complete extriangulated
category C, Hom-finite over a commutative Artinian ring with
bilinear extensions. Write D for Artin duality. Inside its
hereditary category H with extensions E, the injectives are
A and projectives B. Let R=A ∩ B, and use Γ for the additive
quotient A/[R], or for the endomorphism algebra there of the
basic sum of A ∖ R. Write

    M_Z = E(−,Z)|A,             N = {M_Z | Z in H}  ⊆ mod Γ,
    L_X = (H/[R])(X,−)|A.

Thus M_Z is a right Γ-module and L_X a left Γ-module. The
[defect calculation](2026-12-30-211613-simultaneous-mutation-and-the-polygons-between-exchange-sequences.md#2-a-direct-description-by-defects)
gives a torsion class N and an equivalence

    H/[A]  ≃  N,               Z ↦ M_Z.                          (1)

Indeed every defect vanishes on R, and taking the quotient
by [R] simply regards it on its support. Only the injective
copresentations are needed, as explained in the
[arbitrary-type version](2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md#4-simultaneous-exchanges-without-a-greatest-outgoing-arrow).

**The two boundaries in N.** Give N the exact structure
from its module category. Its indecomposable Ext-projectives
are the M_y for y in B ∖ R. Its indecomposable Ext-injectives
are the M_{τ_H x} for x in A ∖ R.

Here Ext-projective means that all short exact sequences in
N ending at the module split. For the first assertion, a
copresentation y → a₀ → a₁ for y in B ∖ R gives a presentation
of M_y over A. For any Z in H we have

    coker(M_Z(a₁) → M_Z(a₀)) = E(y,Z) = 0

by heredity and projectivity, so every extension of M_y by
M_Z splits. Indeed lift the generators from the representable
at a₁, then correct the lift to kill all relations from a₀
using the displayed surjectivity. Conversely let M_y be
indecomposable Ext-projective, choosing y indecomposable
outside A by (1). Take a projective deflation p:b → y in
H with first term z. Then M_b → M_y is onto by heredity
and its kernel is a quotient of M_z, hence in N. Lift a
splitting by (1), obtaining h:y → b with ph equal to the
identity modulo [A]. Since y is outside A and indecomposable,
ph is invertible. Thus y is projective.

For the second assertion put Iₓ = DΓ(x,−) and let t_N denote
the torsion radical. All the t_N Iₓ, for x outside R in A,
are nonzero. Indeed some M_Z has M_Z(x)≠0 since x is not
projective in H. This gives a nonzero map M_Z → Iₓ. Hence
each t_N Iₓ contains the simple socle of Iₓ and they are
indecomposable and pairwise nonisomorphic. They are Ext-injective
in N because maps from members of N to Iₓ land in t_N Iₓ.
Every member of N embeds in a sum of these modules by the
same argument, with cokernel in N. It remains to identify them
with the AR translates.

## 2. A tensor calculation

For all X,Z in H we have natural isomorphisms

    E(X,Z)       ≅ M_Z ⊗_Γ L_X,
    M_{τ_H X}    ≅ t_N D L_X.                                    (2)

The tensor map pulls extensions back along morphisms from X
to the injectives. It is well defined modulo R since these
objects are projective. Choose X → a₀ → a₁ in H with a₀,a₁
injective. There is a presentation

    Γ(a₁,−) → Γ(a₀,−) → L_X → 0.

Indeed the analogous sequence before quotienting is exact,
and any factorization from X through R lifts to one from a₀
through R by injectivity. Tensoring with M_Z gives the first
formula by the extension sequence and heredity. It follows
that

    D E(X,Z) ≅ Hom_Γ(M_Z,D L_X)
             ≅ Hom_Γ(M_Z,t_N D L_X).

By (1) this represents the functor on the left by τ_H X
in H/[A], proving (2). This is the hereditary specialization
of the [one-sided representation formula](2026-12-29-122346-the-two-parts-of-a-defect-and-one-sided-ar-translation.md#2-representability-from-finite-generation).
In particular for x in A ∖ R it gives M_{τ_H x}=t_N Iₓ.

To see explicitly why the latter object is an AR translate
choose its indecomposable representative w outside A. Under
the pairing

    E(x,w) ≅ D (H/[A])(w,w)

take a nonzero functional killing the radical. The corresponding
class δ is killed by pushing out along any nonsection g:w → Z.
Indeed composing g with any map back to w gives a nonunit.
Thus the first map of its row is left almost split. If a
nonretraction f:V → x has f*δ nonzero, the first map in a
realization of f*δ is a nonsection and hence kills δ by
pushforward. Exactness gives δ = h*(f*δ) for some h:x → V.
But 1−fh is invertible, contradicting δ ≠ 0. Thus the row
is almost split in H.

Consequently τ_H takes the changed injectives bijectively
onto the changed projectives, as sets, precisely when N is
Frobenius for its inherited exact structure. Indeed N has
enough Ext-injectives as above and enough Ext-projectives
by applying (1) to projective deflations. The projectives
and injectives must coincide for this assertion, and by §1
that condition suffices.

## 3. Simultaneous and individual mutation

In a [simultaneous mutation](2026-12-30-214458-rigid-completion-and-the-local-silting-orders.md#3-doing-several-exchanges-at-once)
the rows are yᵢ → rᵢ → xᵢ for the retained family R and
rᵢ in R. In (1) they present exactly the indecomposable
projective modules Pᵢ=Γ(−,xᵢ). Thus N=mod Γ. The two
assignments to xᵢ now take the form

    M_{yᵢ} = Pᵢ,                   M_{τ_H xᵢ} = Iᵢ = νPᵢ,

where ν is the Nakayama functor on projectives. Moreover
L_X(xᵢ)=E(X,yᵢ), by applying Hom(X,−) to the exchange row
and using right R-approximation. Under the equivalence between
the two boundaries modulo R the two modules in the tensor
formula are just the two restrictions of E to the boundaries.

Thus the changed objects agree as sets precisely for a
self-injective Γ. The matching by AR translation then differs
from the pairing by rows by the Nakayama permutation. For
one exchange the algebra is local, and the permutation is
necessarily trivial. This proves the assertions at the start
about the objects. The [division ring test](2026-12-30-213511-one-minimal-row-versus-one-nonsplit-indecomposable-sequence.md)
gives the assertion about the sequence.

There is also a test for a particular row in a simultaneous
mutation to be almost split in H. The factor Γ at xᵢ must
be a **division ring direct factor**, namely its endomorphism
ring must be a division ring and all maps in Γ to and from
other indecomposable types must vanish. For necessity, maps
from the other xⱼ into xᵢ must lift and radical endomorphisms
must lift. Dually use maps out of yᵢ and the boundary
equivalence. For sufficiency, M_{yᵢ}=Pᵢ is then also Iᵢ.
The AR row ending in xᵢ has first term yᵢ. All nonzero classes
in E(xᵢ,yᵢ)=Γ(xᵢ,xᵢ) give isomorphic rows by lifting units
to End(xᵢ), which proves the claim. In particular every row
is almost split in H exactly for a semisimple Γ.

## 4. Comparison with the ambient AR quiver

For an individual exchange y → r → x, suppose the ambient
AR conflation ending in x exists. Then

    the exchange is almost split in C
      ⇔  y ≅ τ_C x  and  Γ is a division ring.

Necessity follows by restriction to H. For sufficiency the
ambient AR extension has both end terms in H. Every map
y → A is a nonsection, so the extension vanishes on pushing
to A. By the boundary theorem it therefore belongs to E_H,
including its realization. Now all nonzero elements of
E_H(x,y) give isomorphic conflations by the division ring
condition. This proves the equivalence.

The condition on Γ is essential even when the two objects
agree in the ambient AR quiver. In the [nine-object example](2026-12-30-213511-one-minimal-row-versus-one-nonsplit-indecomposable-sequence.md#2-an-ordinary-module-category-with-nine-indecomposables)
of maps of modules over L=k[t]/(t²), x=(L → 0) and y=(0 → L).
The exchange has the identity map of L as its middle term.
The ambient AR sequence has the same two ends but middle term
multiplication by t.

Here is a direct check. A map from (U ─d→ V) to x is a
map f:U → L. It is a nonretraction precisely when f(ker d)
is contained in tL, since any value which is a unit gives
a section. Equivalently tf vanishes on ker d. Thus tf
factors through d, by injectivity of L, precisely the lift
through the row with middle differential t. Dually a map
from y is a map g:L → V. It is a nonsection precisely when
the induced map to coker d is not monic, again by injectivity
of L. This says gt has image in im d, so it lifts to U by
projectivity of L. This gives the desired extension along
the first map. In contrast, in the component omitting one
indecomposable the [ordinary AR rule](2026-12-30-163321-omitting-one-indecomposable-gives-the-auslander-reiten-chains.md)
already gives the exchange itself.

## 5. Relation to existing descriptions

* For the module quotient and the identification of the
  two boundaries in the 0-Auslander case see Gorsky,
  Nakaoka and Palu, [Hereditary extriangulated categories](https://arxiv.org/abs/2303.07134v2),
  source,
  lines 1342–1366. They credit the reduced version to Padrol,
  Palu, Pilaud and Plamondon. For the latter authors' analysis
  of AR conflations and mutation in two-term complexes see
  [arXiv:1906.06861v3](https://arxiv.org/abs/1906.06861v3),
  source,
  lines 4055–4067, 4176–4187 and 4284–4297. In particular
  they encounter injective modules at translates of shifted
  projectives. Their question there concerns when given
  almost split conflations are mutation conflations.
* The projective presentation of νP as AR translate of
  (P → 0) in the category of maps of projectives, and the
  row in the whole morphism category using the map from
  the top of P to the socle of νP, already appear in Rasool
  Hafezi and Jiaqun Wei, [The Auslander-Reiten theory of
  the morphism category of projective modules](https://arxiv.org/abs/2307.10715v1),
  source,
  lines 563–580 and 1091–1117. In the commutative dual-number
  example the relevant map is multiplication by t. The
  comparison in §§1–3 starts with an arbitrary hereditary arrow
  and works intrinsically with its extensions.

## Canonical implications

The two lists of changed summands give the two exact boundaries
of a torsion class after applying AR translation on the injective
side. For simultaneous mutation the passage from the exchange
partners to the AR translates is the Nakayama functor of the
quotient algebra. The ambient criterion further distinguishes
agreement of objects from agreement of sequences.
