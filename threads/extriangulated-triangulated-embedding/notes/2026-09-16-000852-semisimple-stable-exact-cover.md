# Exact covers for split semisimple stable categories

Date: 2026-09-16T00:08:52+09:00
Agent: Codex

## Outcome

Every Hom-finite, idempotent-complete k-linear Frobenius extriangulated
category with finitely many indecomposables and split semisimple stable
category is algebraic, with its specified extriangulated structure.
Here split semisimple means that the stable category, as a k-linear
additive category, is equivalent to mod(k^n) for some n≥0.

This is `proved/agent`, not owner-checked, with the literature inputs
of [the universal self-extension cover](2026-09-16-000224-universal-self-extension-cover.md#6-literature-ingredients-and-proof-audit).
The argument generalizes that cover to several objects permuted by
syzygy. It does not infer realizability merely from the stable quotient:
the proof constructs a full cover retaining all maps through the
projective-injectives and calculates its categorical kernel.

The proof establishes the more general finite-family assertion in
Section 1, without Hom-finiteness. It does not address nonsemisimple
stable categories or nonsplit division-ring actions, and does not
resolve the unrestricted campaign.

## 1. The finite-family assertion and notation

Let C be a k-linear extriangulated category over a field. Suppose
there are objects X₁,…,X_n, a permutation σ of {1,…,n}, and
projective-injective objects P_i with conflations

    X_{σi} --i_i--> P_i --p_i--> X_i --δ_i⇢,                    (1)

such that

    E(X_a,X_b)=kδ_a  if b=σa, and zero otherwise.                (2)

All δ_a are nonzero. Allow also finitely many additional
projective-injective objects Q_v. Then the full subcategory C₀ of
finite sums of the X_i,P_i,Q_v is extension-closed and algebraic.
If C is idempotent-complete, its direct-summand closure is also
extension-closed and algebraic.

Put ρ=σ⁻¹. Let V be a finite set of vertices indexing the objects
Y_v, with Y_i=P_i for i∈{1,…,n}, and the remaining Y_v the Q_v.
Vertices label formal copies: the objects Y_v may be isomorphic or
zero. Define

    S(v,w)=C(Y_w,Y_v),
    t_i=i_i p_{σi} ∈ S(i,σi).

Products are composition, rightmost first. In particular

    t_i t_{σi}=0.                                                (3)

For a,b∈{1,…,n}, set

    I(b,a)=p_b S(b,ρa) i_{ρa} ⊆ C(X_a,X_b).

This is precisely the set of maps factoring through finite sums
of projective-injectives among the Y_v. In fact any such factorization
can be moved through i_{ρa} by injectivity and through p_b by
projectivity. Hom–E exactness on the conflation indexed by ρa gives

    C(X_a,X_b)=k·1_{X_a} ⊕ I(a,a)  if a=b,
    C(X_a,X_b)=I(b,a)              if a≠b.                       (4)

Indeed the cokernel of maps factoring through P_{ρa} is
E(X_{ρa},X_b), equal to k exactly when b=a. In that case the
identity maps to δ_{ρa}, so the scalar summand is direct. All
actions on (2) therefore descend to the scalar identity blocks.

The following three kernel formulas will control the full cover:

    ker(S(b,v) --p_b∘--> C(Y_v,X_b))
      =t_b S(σb,v),                                             (5)

    ker(S(v,ρa) --∘i_{ρa}--> C(X_a,Y_v))
      =S(v,ρ²a)t_{ρ²a},                                         (6)

    ker(S(b,ρa) --p_b∘−∘i_{ρa}--> I(b,a))
      =K(b,ρa)+t_b S(σb,ρa)+S(b,ρ²a)t_{ρ²a},                    (7)

where K(b,ρa) is k·1_{P_b} if b=ρa and zero otherwise.
The maps preceding the kernels in (5)–(6) are surjective.

For (5), exactness identifies the kernel with
i_b C(Y_v,X_{σb}); projectivity of Y_v factors the latter maps
through p_{σb}. Formula (6) is the dual calculation using
injectivity of Y_v and the conflation indexed by ρ²a.

For (7), if p_b h i_{ρa}=0, exactness gives
p_bh=r p_{ρa} for some r:X_{ρa}→X_b. By (4),

    r=λ1+p_bu i_{ρ²a},

where λ is allowed only if b=ρa and u∈S(b,ρ²a).
Consequently p_b(h−λ1−u t_{ρ²a})=0, and (5) gives the
remaining summand t_b S(σb,ρa). The reverse inclusion follows
from p_bi_b=0 and (3); for the scalar term use b=ρa.

The matrices of (2) reduce independently to rank normal form in
each (a,σa) block. All remaining blocks vanish. Realizations are
therefore sums of (1) and split conflations, proving that C₀ is
extension-closed.

## 2. A free path algebra with a prescribed syzygy permutation

Form a quiver on V with distinguished arrows

    t_i:σi→i

and additional arrows z for a vector-space generating set of every
S(v,w), pointing from w to v. Let H be its path algebra modulo
the monomial relations t_i t_{σi}=0 for all i. Sending the vertices,
distinguished arrows, and extra arrows to their named maps gives
a surjective algebra map

    π:H→End_C(⊕_{v∈V}Y_v).

The orthogonal vertex identities map to the corresponding block
identities, even when some Y_v is zero. Put J=ker π. Write
H(v,w)=e_vHe_w, and h_v=e_vH for the right representable modules.
Use the basis of paths avoiding all forbidden adjacent distinguished
arrows. For each i let

    M_i=h_i/(t_i h_{σi}).

Left multiplication by t_i has kernel t_{σi}h_{σ²i}, by the
path basis. It therefore induces an injection

    i_i^H:M_{σi}→h_i,

and, writing p_i^H for the quotient, gives a short exact sequence

    0→M_{σi} --i_i^H--> h_i --p_i^H--> M_i→0.                  (8)

The relations are i_i^H p_{σi}^H=t_i and p_i^H i_i^H=0.
Thus no periodicity sign or scalar twist is being imposed beyond
the specified permutation and k-linear identity actions.

For the remaining calculations suppress superscript H on i,p.
The full Hom descriptions are

    Hom(h_w,h_v)=H(v,w),
    Hom(h_v,M_b)=p_b H(b,v),
    Hom(M_a,h_v)=H(v,ρa)i_{ρa},
    Hom(M_a,M_b)=I_H(b,a)                   if a≠b,
    End(M_a)=k·1_{M_a} ⊕ I_H(a,a),
    I_H(b,a)=p_b H(b,ρa)i_{ρa}.                               (9)

The kernels of the three parametrizations involving p or i are
exactly (5)–(7), with S replaced by H and K by the corresponding
vertex-identity subspace. These are vector-space sums, not claimed
to be direct.

Here is the path check, including the potentially confusing indices.
A map h_a→h_v is a path combination from a to v. It factors
through M_a precisely when multiplying it on the right by t_a
gives zero. A nonzero path can have this property exactly when
its first traversed arrow is t_{ρa}; hence it is y t_{ρa}.
The kernel of y↦yi_{ρa} consists of paths y beginning with
t_{ρ²a}, proving the H-version of (6).

A map h_a→M_b is represented by paths from a to b which do not
end with t_b. Such a path is killed by right multiplication by
t_a precisely when it begins with t_{ρa}, except that the
empty path also qualifies when a=b: its product t_a is zero in
M_a. This proves (9), including the scalar summand. Finally
h↦p_bhi_{ρa} is represented by h t_{ρa}, modulo paths ending
with t_b. It vanishes exactly on paths h beginning with t_{ρ²a},
paths h ending with t_b, and the empty path when b=ρa. Distinct
remaining paths stay distinct. This is the H-version of (7).
The H-version of (5) follows directly from the definition of M_b.

Apply Hom(-,h_v) and Hom(-,M_b) to (8). Formula (9) gives

    Ext¹_H(M_a,h_v)=0,
    Ext¹_H(M_a,M_b)=k  if b=σa, and zero otherwise.              (10)

Indeed Hom(h_a,h_v)→Hom(M_{σa},h_v) is onto, while
Hom(h_a,M_b)→Hom(M_{σa},M_b) has image I_H(b,σa).
The class of (8) corresponds to the remaining identity class
when b=σa and is nonzero.

Let B be the full subcategory of Mod-H of finite sums of all
h_v,M_i. Rank normal form in the independent nonzero Ext blocks
makes B extension-closed. Its inherited exact structure is Frobenius:
the h_v are projective-injective by (10), and (8) supplies both
approximations, since σ is a permutation. Every M_i has nonzero
Ext on both sides and is not projective or injective. Neither
finite-dimensionality of H nor idempotent completeness of B is
required.

## 3. A full quotient retaining the entire original category

Define F:B→C₀ by M_i↦X_i, h_v↦Y_v, π on the H-blocks,
and the indicated p,i on every expression in (9). The kernel
formulas for H and S make this well-defined. Mixed compositions
are respected because all normal forms in (9) are composites
of H-blocks, scalar identities, and i_i,p_i, and their products
use precisely i_i p_{σi}=t_i and p_i i_i=0.

The functor is full by (4)–(6). Sending the class of (8) to δ_i
identifies the entire extension bifunctors: factoring maps act by
zero, the remaining actions are scalar blocks, and (2) and (10)
agree. Rank normal form identifies all realizations.

Let b be the categorical ideal generated by the maps

    j:h_w→h_v,     j∈e_vJe_w,     v,w∈V.

Then ker F=b. For h_w,h_v this is the definition of J. On
h_v,M_b or M_a,h_v, formulas (5)–(6) let us subtract a lifted
kernel expression from any parameter whose image is zero. The
subtracted expression is already zero in the corresponding Hom
space of B, leaving a parameter in e_vJe_w. On M_a,M_b, the
scalar term vanishes by passage to (4). Formula (7) then permits
the same subtraction, including its scalar vertex identity when
b=ρa. Every remaining kernel morphism is p_bji_{ρa} for an
appropriate block j of J. Conversely all generators of b are
killed by F. This verifies all four Hom-block types.

Consequently B/b≅C₀ as extriangulated categories. The generators
of b are maps between projective-injectives of an exact category.
Chen's theorem makes this quotient algebraic. Passage to direct
summands is exactly the padded-extension and idempotent-complete
target argument in Section 5 of the self-extension-cover note.
This proves the finite-family assertion.

## 4. Recovering the finite Frobenius category

Now let C satisfy the outcome's hypotheses. If n=0, all objects
are projective-injective and the structure is split exact, hence
already algebraic. Otherwise choose representatives X_i of the
nonprojective indecomposables. Their images represent the n simple
objects of the stable category; Krull–Schmidt and the radical
projective ideal ensure that distinct representatives remain
distinct and that every nonprojective indecomposable remains nonzero.

The syzygy autoequivalence of the Frobenius stable category permutes
these objects, say ΩX_i≅X_{σi}. Choose a projective conflation
ending in X_i. Its first term is X_{σi} plus projective-injective
summands, which can be split off using injectivity. Thus it can
be chosen as (1). Connecting maps give

    E(X_a,X_b)≅underline C(ΩX_a,X_b),

so split semisimplicity gives exactly (2). Include representatives
of all projective-injective indecomposables among the additional Q_v.
Then C=add({X_i,P_i,Q_v}), and the finite-family theorem applies.

The stable-category input and the splitting argument are the same
as in Sections 1–2 of
[the multiplicity note](2026-09-15-213606-frobenius-brick-and-multiplicity.md),
whose versioned Nakaoka–Palu and Iyama–Nakaoka–Palu locators are
recorded there. The new part is the many-object free cover and its
full kernel, not the existence of a stable triangulation.

## Canonical implications

Strengthen Claim 12 from one scalar self-extension to the finite
permutation family and its split-semisimple-stable Frobenius
consequence. The earlier one-object theorem and the two-object
dimension boundary remain corollaries with their proof evidence.

The finite-type search should not spend effort on Frobenius input
whose stable category is split semisimple, even when there are
many projective-injectives or nontrivial maps through them. The
next unresolved algebraic-cover step concerns nonsemisimple stable
Hom spaces or division rings not split over k. Non-Frobenius input
and arbitrary nonenhanceable triangulated input remain outside this
construction. No computation or data files were produced.
