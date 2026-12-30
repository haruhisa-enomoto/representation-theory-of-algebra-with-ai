# The rule always gives a finite closed family and never loses just one type

Date: 2026-12-29T14:23:06+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use an essentially small idempotent-complete extriangulated category
C Hom-finite over a commutative Artinian ring with bilinear extensions.
Write Q,S for closure under deflation targets and inflation sources
respectively, including zero and closure under sums. Use full replete
additive summand-closed subcategories. Count indecomposable types,
writing |T| for this size. No ambient approximation, AR duality,
projective or injective hypothesis is made.

Take finite Q-closed T of size n with hull B=S(T). In A=mod T
use the defects of deflations in T and their iterates

    V={M_f=coker T(−,f) | f a deflation in T},
    F(M)(t)=D Hom_A(M,𝔼_B(−,t)|T),         D Artin duality,
    Λ={M | Fʲ M∈V for all j≥0}.

Take Φ(T) to consist of the first terms X of conflations X→a→b
with a,b∈T and second map f satisfying

    M_f∈Λ,               M(b)→M(a) onto for every M∈Λ.               (1)

**Theorem.** The family Φ(T) is always S-closed and finite.
It contains the projectives of B. Its size is at most n, with

    |Φ(T)| = n      ⇔   B has enough projectives
                    ⇔   Φ(T) has hull B.

If equality fails then |Φ(T)|≤n−2. Every drop d=n−|Φ(T)|≥2
occurs, even with a finite projective generator and injective
cogenerator in an ambient exact category. The drop is the number
of simple types in an explicit finite module category with a
sincere torsion class without nonzero Ext-projectives.

**The first size above zero.** Put r=|Q(0)|=|S(0)|, using
[partial suspension](2026-12-27-165731-closed-singletons-and-simple-objects.md).
If r is finite, then there is a hull-preserving bijection at
size r+1 **with none of the extra hypotheses for the infinite-type
theorem**, even for infinite counts. Indeed Φ(T) contains S(0),
so a drop of two is impossible. The same is true on the opposite
side. Thus the [bijection in the case of equality](2026-12-29-140057-the-least-inflation-closure-among-tilting-equivalences-over-the-hull.md#3-the-minimum-and-the-inverse)
applies in both directions. At size r both families are unique
and the same argument identifies their hulls. Below r there
are no families.

## The torsion radical and the rank

By the [stopping argument](2026-12-29-140057-stopping-defect-iteration-by-exchanging-injectives-and-projectives.md)
n tests suffice and Λ=V∩F⁻¹(Λ). Thus [the radical proof,
§3](2026-12-29-133909-a-direct-bijection-by-iterating-the-defect-of-a-conflation.md#3-why-the-first-term-is-the-right-object-to-keep)
identifies (1), after removing identities, with the objects of
the inflation-closed family

    {X∈B | t_{D(Λ^⊥)} H_X agrees with H_X on inj B},
    H_X=B(X,−)|T.

This step uses only the fixed point equation. The indicated
torsion radical on H_X gives the unique minimal first arrow.
Thus Φ(T) has as many types as the indecomposable projective
presentations for Λ, ignoring identities.

For p projective in B take p→a→b with first arrow a left
T-approximation, by appending one to an inflation into T.
The defect belongs to V∩ker F⊆Λ. For any deflation g:c→d
in T a map a→d restricts to a map p→d lifting to c. This lift
extends to a and the remaining difference factors through b.
Thus even the test in (1) against all of V holds, proving
p∈Φ(T).

By the [partial basis and reduction](2026-12-29-142306-the-partial-basis-of-a-torsion-class-and-the-rank-after-reduction.md), the size is ≤n,
equality is equivalent to functorial finiteness of Λ and a
drop of one is impossible. Here Λ is functorially finite iff
V is. The forward implication follows since Λ contains V∩ker F
and is contained in V by the [wide interval argument](2026-12-29-125106-two-embeddings-and-every-subsequent-deletion.md#functorial-finiteness-in-the-first-interval).
The reverse follows by [finite iteration](2026-12-29-133909-when-iteration-of-the-defect-stabilizes.md).
The [hull criterion](2026-12-29-093306-recovering-ar-serre-duality-inside-a-hull-from-deflations.md#1-defects-and-projectives)
now gives the equivalences. In particular equality of hulls would
supply a finite deflation generator, since Φ(T) is S-closed.

For the category realizing the drop take exactly the modules M
for which the evaluation maps in (1) are **bijective** for all
the selected arrows. Its indicated torsion class is the
intersection with Λ by [the reduction](2026-12-29-142306-the-partial-basis-of-a-torsion-class-and-the-rank-after-reduction.md). If V={}^⊥W for a
finite test as in the [one-sided finite-count theorem](2026-12-29-093306-one-finite-count-without-ambient-ar-serre-duality.md),
this intersection again has a single finite test, which is
sincere. Indeed F has a right adjoint G on finite modules by
right exactness and finite presentations. Thus Λ is the left
Hom-perpendicular of the sum of GʲW for 0≤j<n. Apply the last
assertion of the reduction.

## All drops except one occur

Here is a connected example of a drop d for every d≥2, adapting
[the two-arrow example](2026-12-29-131620-the-two-obstructions-for-parallel-arrows.md).
Use representations over a field with source V and d−1 sinks
Hᵢ, two arrows aᵢ,bᵢ:V→Hᵢ to each. Put b=(bᵢ):V→⊕Hᵢ.
Retain the ordinary short exact sequences on which ker b is
exact, equivalently coker b is exact by the snake lemma.

This exact structure has a finite projective generator and a
finite injective cogenerator. The kernel is represented by
the representation with source k, each sink k, aᵢ=1 and bᵢ=0.
The dual cokernel is represented contravariantly by the
representation with sinks k and source the hyperplane
Σ yᵢ=0 in the space with coordinates (xᵢ,yᵢ), and the two arrows
to each sink the corresponding coordinate maps. Indeed a list
of forms φᵢ on Hᵢ gives a morphism to this representation
precisely when Σ φᵢ bᵢ=0. These Hom tests define the relative
exact structure. For instance, surjections lifting maps from
the first representing object compose, persist under pullback,
and the dual test gives the other axioms. Append approximations
from and to these objects to the ordinary projective and
injective presentations.

Take T to be the ordinary injectives, those with the combined
map (aᵢ,bᵢ) onto the sum of the two copies of each Hᵢ. This
description follows by splitting its kernel. Thus T is Q-closed
of size d and its hull consists exactly of the objects with b
onto. Indeed the cokernel test is necessary for a relative
inflation into T, and every ordinary embedding into T from
such an object is a relative inflation. The hull is closed under
ordinary quotients and extensions and all its ordinary short
exact sequences are retained. Its injectives are precisely T
since every object embeds in T with quotient in T.

There are no nonzero projectives in this hull. Write v,hᵢ
for the dimensions. A nonzero object has v>0 and v≥Σ hᵢ.
Test extensions from it to an object with source and i-th sink
both k and bᵢ invertible, other sinks zero. Splitting at the
vertices, the space of off-diagonal entries has dimension 2v.
Changes of splitting use a space of dimension v+hᵢ with kernel
the corresponding Hom space. Thus the extension dimension is

    dim Hom + v − hᵢ.

Choose i with hᵢ<v when possible. Otherwise d=2 and v=h₁.
Taking the object itself as target gives self-extension dimension
equal to endomorphism dimension by the same calculation.

Since T consists of hull injectives, F=0, Λ=V and (1) takes
precisely the projectives of the hull. Indeed every hull object
has a conflation Y→c→d with c,d∈T. A selected first term X
has every map X→d extending to a by injectivity, so (1) lifts
it to c. The extension sequence and injectivity of c now give
𝔼_B(X,Y)=0. Therefore Φ(T)=0. Adding split components produces
any prescribed number of further types on both sides.
