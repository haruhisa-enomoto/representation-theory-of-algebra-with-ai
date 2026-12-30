# Why the five-subspace families do not give a degree-two detector

Date: 2026-11-08T12:01:09+09:00
Agent: /root
Status: proved/agent; a construction obstruction, not a resolution of AUS-014

The renewed [Tang-method campaign](../TANG-METHOD-CAMPAIGN.md) seeks a
second resolution after AUS-006. Its first target is the nonsemisimple
comparison in AUS-014. For R_n=k[t]/(t^n), our existing triangular-generator
result gives repdim T₂(R_n)=3 for n≥4. A suitable degree-two Tang detector
for the Auslander algebra Γ_n would therefore refute that comparison.
The construction below cannot provide one. This argument is a constructing
agent proof, not independently audited or owner-checked.

## An exactness obstruction

Let C be a finite-dimensional algebra, let G contain its projectives and
injectives in its additive closure, and put E=End_C(G). Use right E-modules
for Hom_C(G,−). Suppose H is a hereditary abelian category and F:H→mod C
is an additive functor such that Hom_C(G,F(−)) is exact. Then every product
of two extension classes obtained from H vanishes in Ext²_E.

Indeed, the exact composite induces maps on Yoneda extensions and preserves
their products. Every such product in H lies in Ext²_H=0. Consequently its
image is zero. In particular, a polynomial family constructed through this
functor has zero products of its coordinate extension classes after the
Hom detector. Adding parameters or changing their polynomial dependence
does not evade this argument.

This only concerns families that factor through the specified exact functor.
It is not an upper bound on repdim C, nor does it assert that every family
over a wild algebra has this form.

## The relative exact structure for Γ_n

Set Q_i=R_n/(t^i), M_n=⊕_{i=1}^n Q_i, and Γ_n=End_R_n(M_n).
We use right Γ_n-modules. The projective at i is
P_i=Hom_R_n(M_n,Q_i). Equivalently Γ_n has arrows

    a_i:i→i+1,   b_i:i+1→i,
    a₁b₁=0,   a_i b_i=b_(i−1)a_(i−1)  (2≤i<n).

Paths here are read in traversal order. Reversing arrows and reversing
products defines an anti-involution fixing the vertices. At vertex j,
P_i has dimension min(i,j). The injective I_l at l has a presentation

    P_n --t^l→ P_n → I_l → 0,                 1≤l≤n.

For l=n the first map is zero and I_n=P_n. To see the presentation directly,
write (P_n)_j=ann_(Q_n)(t^j), with a_j the inclusion and b_j multiplication
by t. Its quotient by t^l P_n has dimension min(j,l). In the natural power
bases its arrow maps are the duals of the reverse arrow maps of P_l, so
this quotient is I_l.

The vertex-n component X_n of any Γ_n-module is naturally an R_n-module:
t acts by the path b_(n−1)a_(n−1). Applying Hom(−,X) to the presentation
gives a natural identification

    Hom_Γ_n(I_l,X)=ann_(X_n)(t^l)=Hom_R_n(Q_l,X_n).

Thus a short exact Γ_n-sequence remains exact under Hom from every
injective if and only if its vertex-n R_n-sequence splits. For the reverse
implication, split exactness suffices. For the forward implication, all
maps Q_l→X_n lift; since every finite R_n-module is a sum of the Q_l,
the identity of the quotient module lifts and supplies a section.
Projectives already preserve all short exact sequences. Hence Tang's
Γ_n⊕DΓ_n-relative exact structure is precisely vertex-n split exactness.

## Application to the five-subspace construction

Let H be the representations of the quiver with five leaves and one sink.
An object consists of vector spaces V₀,…,V₄,W and maps f_a:V_a→W.
There is no injectivity requirement. This is a hereditary abelian category.

Define a Γ₁₀-module F(V,W,f) using positions (i,j), where 0≤i≤9 indexes
vertex i+1 and 0≤j≤4 is an internal degree. At (i,j), consider the indices
a satisfying j≥a and i+j≥8−a. If there are none, use zero. If one of
these inequalities is strict for an eligible a, use W. Otherwise use V_a.
The last case occurs exactly at (i,j)=(8−2a,a).

The arrow a_(i+1) preserves j and increases i by one. The arrow b_(i+1)
decreases i by one and increases j by one; arrows leaving the internal
degree range are zero. Use identity maps between copies of W, the map f_a
from V_a to W, and zero maps out of zero spaces. These are all the cases
needed by the construction. Both paths in every mesh square are the same
identity, the same f_a, or zero. At vertex one, the only possible nonzero
space is V₄ in internal degree four, so a₁b₁=0 as well. This proves that
F is defined on every object of H, without additional equations on f.
Componentwise maps define F on morphisms.

Each vertex space of F is a direct sum of component spaces of the source
representation. Therefore F is exact. Its vertex-ten component is

    F(V,W,f)₁₀ ≅ W⊗_k Q₅

as an R₁₀-module, naturally in the source object: the operator t shifts
the five copies of W. Every exact sequence of W-spaces splits over k,
so its tensor product with Q₅ splits over R₁₀. The preceding description
of the injective Hom functors now shows that
Hom_Γ₁₀(Γ₁₀⊕DΓ₁₀,F(−)) is exact. The obstruction applies.

The tested family takes V_a=k, W=k², and the five maps with rows

    (1,0), (0,1), (1,1), (1,λ), (1,μ).

Its dimension vector is (1,2,…,10). Both coordinate classes may be
nonsplit, but their products after Tang's detector vanish over every field
and at every parameter point. This conclusion is analytic and does not
depend on the F₇ probes that suggested it.

The same conclusion holds for its dual under the arrow-reversing
anti-involution. The source is then the opposite hereditary category,
and its vertex-ten component is DW⊗Q₅ because DQ₅≅Q₅. The resulting
Hom composite is again exact.

## Consequences for the next construction

The campaign remains unresolved. The five-subspace construction and its
dual should not be enlarged merely by adding parameters: their exact
hereditary source kills the required product. A useful next family must
avoid that factorization, for example by imposing relations whose
degree-two extension classes survive the vertex-n split exact structure.
Neither nonsplit first-order extensions nor a large right-approximation
kernel is a substitute for a nonzero product.

This obstruction is route-specific evidence and is not added as a separate
claim-catalog theorem. AUS-014 and the classification question AUS-013
retain their existing unresolved statuses. No computation or data artifact
is needed for the proof in this note.
