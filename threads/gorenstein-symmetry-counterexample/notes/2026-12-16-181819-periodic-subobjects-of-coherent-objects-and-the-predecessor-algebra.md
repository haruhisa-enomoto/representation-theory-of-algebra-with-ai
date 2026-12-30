# Periodic subobjects of coherent objects and the predecessor algebra

Date: 2026-12-16T18:18:19+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Let F=C⊗_A− be exact fully faithful on finite left modules over
a split basic directed finite-dimensional algebra. Use strictly
positive multiplicities with Perron value λ>1 throughout. Write

    𝓗=colim_F A-mod,              Φ=the twist induced by F,
    π_i X=Φ^{−i}π₀ X,             π_i X=π_{i+1} F X.

We call the objects of 𝓗 coherent, using [the projective description](2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md).
There are no simple coherent objects. In Pro 𝓗 there is a natural
class of finite-length objects carrying a return. The projective
geometry gives an intrinsic interpretation of finite presentation
and of higher finiteness over the predecessor algebra.

Use the orbit algebra 𝒟 with C in degree 1, Q its right-module
dual in degree −1, and E=𝒟₀. Write V=T_A C and W=T_A Q. Consider
the following three categories, with maps preserving the indicated
structures.

1. Finite-dimensional left W-modules, modulo those killed by a
   power of the ideal of Q.
2. Left 𝒟-modules which are finitely generated on restriction
   to E. Equivalently take finitely generated E-modules M with
   an isomorphism 𝒟₁⊗_E M→M.
3. Subobjects Z of coherent objects in Pro 𝓗, equipped with
   an isomorphism Z→Φ Z. The chosen embedding into a coherent
   object is not part of the structure.

**Theorem.** These are equivalent abelian categories. For finite
X with α:X→F X specifying the W-action the images are

    M = L X = colim (X → F X → F² X → ⋯),
    Z = Z_X = lim (π₀ X ← π₁ X ← π₂ X ← ⋯),                           (1)

where lim is the pro-object and π_{j+1}α gives its transition.
The returns come from removing the first term. Forgetting the
returns on both sides still identifies all Hom spaces, naturally
and compatibly with composition. Both underlying objects have
finite length, also in their ambient categories.

There is an identity, natural in the coherent target,

    Ext^i_{Pro 𝓗}(Z_X,π₀ U) ≃ colim_m Ext^i_A(X,F^m U),                 (2)

with transition applying F and pulling back by α. Moreover

    M is FP_{r+1} over E
       ⇔ Ext^i_{Pro 𝓗}(Z_X,Y) is finite-dimensional
          for all Y∈𝓗 and 0≤i≤r.                                     (3)

Here FP_s means a projective resolution finite through term s.
It suffices to test Y=π₀ DA, with D vector space duality. For
normalized X as below there is an elementary test at r=0. Put
G₀=Q⊗_A− using ordinary tensor and let g₀:G₀ X→X be adjoint to
α. Then

    M is finitely presented
       ⇔ dimₖ G₀^j X is bounded
       ⇔ G₀^j g₀ is an isomorphism for some j≥0.                       (4)

In particular finite length with a return is quite different from
finite presentation. In the application to the pair of substitution
graphs, the first correction to the diagonal violates (4).

## 1. Generation after forgetting the return

Write A_s=End_{right A}(C^s) with tensor powers. Its image in E is
spanned by C^s Q^s. In a left 𝒟-module generated over E by a finite
A-space B, choose t with Q B⊂A_t B. For s>t we have

    Q A_s B ⊂ A_{s−1} Q B ⊂ A_{s−1} B.

Indeed the initial Q contracts the first C, leaving a rectangle
C^{s−1} Q^s. It follows also that Q A_t B⊂A_t B. Consequently
A_t B is a finite W-submodule generating over V, since every
C^s Q^s can act by first applying Q^s. This puts the module in the
[length category](2026-12-16-165136-a-nondegenerate-zeta-pairing-when-all-ordinary-euler-numbers-are-zero.md#2-the-two-length-categories)
of modules finitely generated over V. Conversely every member
there is of the form L X and has [finite E-length](2026-12-16-175435-forgetting-the-return-preserves-finite-length-and-a-trace-gcd-counts-the-summands.md).
This proves the equivalence of 1 and 2 and the first formula of
(1). Strong grading identifies the return description. As in
the finite-length result, representatives can be normalized to

    α injective,                    Q⊗_A X → X surjective.             (5)

One first divides out the eventually vanishing submodule and then
retains the stable image of all powers of the positive ideal of W.

## 2. Describing a subobject in Pro 𝓗

We give some details since finite generation on one side and
being a **subobject** on the other have opposite directions. Use
the usual abelian pro-category, or the opposite of Ind(𝓗ᵒᵖ).
It has the exact embedding of 𝓗. A subobject Z of π_i B is the
inverse system of its coherent neighborhoods in π_i B, meaning
the coherent subobjects containing Z. Indeed in the opposite
ind-category the kernel of the quotient of a constant object is
the union of the images of arrows to that kernel from constant
objects. These images in the ambient constant object are constant,
by full faithfulness and exactness on the small abelian category.
Taking the quotients proves the assertion.

For n≥i take the smallest A-submodule X_n of F^{n−i}B with
Z⊂π_n X_n. It exists by intersection and finite dimension.
This gives a cofinal presentation of Z, since coherent inclusions
are represented at some finite stage. It satisfies

    α_n:X_{n+1} ↪ F X_n,             Q⊗_A X_{n+1} ↠ X_n.              (6)

The second map is the adjoint. Its image U has α_n factoring
through F U, so minimality gives U=X_n. Conversely such a tower
gives a subobject of the first term, and every X_n is minimal.
In fact containment in π_n U for U⊂X_n implies the map from some
later term to π_n(X_n/U) is zero. The iterated adjoint in (6) is
surjective by right exactness, forcing U=X_n.

Morphisms between towers (6) are precisely eventual sequences of
maps f_n:X_n→X′_n in A-mod commuting with (6), modulo equality
eventually. To prove this, represent the composite to the first
target term by an arrow from one source term. For all sufficiently
large n this yields a map from X_n to the n-th expansion of that
first target. Its composite with the quotient by X′_n vanishes on
Z. By minimality of X_n it is zero. The resulting f_n are compatible
and unique on this tail. Conversely any such tail gives a morphism.
In particular an isomorphism is an isomorphism level by level on a
tail. Two successive inclusions over the same ambient coherent
object are represented by inclusions at each level, and a strict
one gives a strict inclusion eventually. Indeed equality cofinally
would give equality of the subobjects.

The twist Φ moves the tower by one, replacing X_n by X_{n+1}
at level n. Therefore a return identifies all sufficiently late X_n
with the same X, and all the α_n with one α satisfying (5).
The starting index can be changed using the return. This proves
essential surjectivity in (1). A tower with constant terms before
normalization also defines (1). It is exact as a functor of finite
W-modules, by levelwise exactness, and kills nilpotent systems.
Here the isomorphism Z_X→Φ Z_X comes from the identification of
their tails.

For normalized towers a map is a sequence on a tail satisfying

    α′ f_{n+1}=(F f_n) α.                                              (7)

This linear relation in Hom_A(X,X′) is single valued in both
directions on its domain and range by (5) and adjunction. On a
finite-dimensional space the domain admitting infinite continuation
is obtained by iteratively taking the elements with a successor.
At stabilization the resulting map is injective, hence invertible.
Thus every tail extends uniquely to an entire two-sided sequence.
Taking f₀ identifies the maps with exactly the stable space in
[the formula for E-linear maps](2026-12-16-175435-forgetting-the-return-preserves-finite-length-and-a-trace-gcd-counts-the-summands.md#1-a-finite-model-for-unrestricted-maps),
which uses the reverse indexing. This respects composition.
Return-preserving maps are the constant sequences, on both sides.
It proves the claimed equivalences and the statement about
forgetting returns.

Finally any finite chain of subobjects of Z_X is represented inside
the same ambient coherent object by §2. On a sufficiently late level
its strict inclusions remain strict, whereas Z_X has level dimension
dimₖ X for (5). This proves the length assertion inside Pro 𝓗.

## 3. Extensions from the inverse system

For a small abelian category 𝓐 one has

    Ext^j_{Pro 𝓐}((Y_m),U)=colim_m Ext^j_𝓐(Y_m,U)

for U constant. To recall the argument, pass to the opposite
ind-category. The colimit of the Ext functors out of a fixed
small object is a cohomological functor of the target there.
Indeed short exact sequences are filtered colimits of small short
exact sequences. One can express the first arrow as a filtered
colimit of arrows of small objects by factoring maps from the
small stages and imposing the commuting squares at later stages.
Taking images and cokernels gives the assertion by exactness of
filtered colimits. The extended positive-degree functors efface
each element by a monomorphism. Represent it at a small stage,
efface there by the first inclusion of a Yoneda sequence, then
push this inclusion out along the map to the ind-object. This
proves the formula by the universal property of Ext.

Apply this to (1) and compute Ext in the union by finite descent.
The term with pro index m and additional stage l is

    Ext^i_A(F^l X,F^{l+m} U).

Map it to the right side of (2) by precomposing with the l-fold
iterate of α. This is compatible with both kinds of advance.
The inverse uses l=0. Indeed advancing the pro index by l can
be done at the very same common stage m+l by this precomposition.
This proves (2), including the maps in the colimit.

## 4. Projective finiteness

Let G=Q⊗ᴸ_A− be the derived left adjoint of F. Let g:G X→X
be adjoint to α, and J_s induction to E after Morita transport
to A_s. Use homological truncation [−]_r in degrees 0,…,r on
connective objects. Here the finite diagrams are

    U_j=G^j X,                U_{j+1}→U_j by G^j g,
    J_s X≃J_{s+1}G X → J_{s+1} X by J_{s+1}g.                        (8)

The homotopy colimit of the second row is M in degree zero.
In fact on restriction to A take the filtered system indexed
by (s,t) with t≥s, inducing the s-th object only as far as A_t.
In Morita coordinates this gives F^t G^{t−s} X. The maps in
s are (8), those in t use the unit of adjunction. On the cofinal
diagonal one obtains F^s X with steps F^s α, proving the claim.
Translation by the invertible bimodule 𝒟₁ takes (8) to its shift
in s, including the colimit map to M by its return.

We spell out how the [partial resolution argument](2026-12-16-170833-yoneda-finiteness-partial-diagonals-and-the-two-novikov-directions.md#2-two-equivalent-finite-splittings)
applies here. For finite connective perfect Y,Y′ the morphisms
between [J_s Y]_r and [J_s Y′]_r are the colimit of the morphisms
between [G^i Y]_r and [G^i Y′]_r. This is adjunction and filtered
colimits at A_{s+i}, using compactness of Y and omitting truncation
on the source against the truncated target. Thus by the same
finite-diagram argument the following are equivalent.

* M is FP_{r+1}, or equivalently M has a section into [J_s X]_r
  of the colimit map for some s.
* For some i and h>0 a splitting [U_i]_r=P⊕N makes the map
  [U_{i+h}]_r→[U_i]_r invertible from [G^h P]_r to P, zero
  on the remaining blocks.
* The complex colim_j D[U_j]_r has finite total cohomology.

For the first equivalence within the first item, FP_{r+1} is
compactness for filtered colimits in this range, by a resolution
and induction on syzygies as in the cited argument. A section
makes M a retract of such a compact object. For either outer
condition split the finite object off a stage and translate the
splitting. The complement of the stage is killed at some later
stage by compactness. On the induction side descend the finite
diagram by the Hom description above. On the dual side the
translation on the fixed range is the dual conjugate of truncated
G, extended by filtered colimits, since Q is a perfect kernel.
In the finite diagram the transition has an invertible corner,
with the other row or the other column zero. In the column case
change the target first summand to the graph of the remaining
entry times the inverse corner. The corresponding domain change
is in the killed column. In the row case do the dual change at
the next step. This gives the middle condition. Conversely taking
steps of size h in each colimit kills N and retains the isomorphisms
on P, giving both outer conditions.

By adjunction the last condition is just (2) in degrees ≤r for
U=DA. The test for all U follows from this one by embedding U
into a finite sum of DA and using the long exact sequence by
induction on the degree. The return moves every coherent Y to a
target of this form π₀ U. This proves (3). Finally in degree zero
the maps in the dual colimit are injective for normalized X since
G₀^j g₀ is onto. One equality of successive dimensions makes all
subsequent maps invertible by applying G₀. This proves (4).

The statement and proof also hold with a specified period h by
passing to F^h. In (3) the underlying E and the coherent category
are unchanged by the cofinal passage. All statements apply to the
pair construction over Aᵉ as well, by [the rectangle identification](2026-12-16-174806-correspondences-and-matrix-product-operators-on-closed-paths.md#1-the-category-after-inverting-the-substitution)
and full faithfulness of restriction along the two ring epimorphisms
on the two sides.
