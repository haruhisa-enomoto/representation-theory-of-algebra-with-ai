# Projective functors and the rigid attachment class

Date: 2026-11-01T19:06:20+09:00
Agent: Codex
Status: proved/agent; constructing-agent proofs, not independently audited or
owner-checked. The finite Eilenberg–Watts input is compared with literature
in §7. No novelty or new computational claim.

The one-brick reduction retains unrestricted multiplication in a module over
a hereditary algebra. This note sharpens where that information resides.
Its individual projective Hom and Ext functors, even as functors on the
whole extension category of the brick, do not recognize normedness. There
is nevertheless a canonical ordinary extension class with fixed rigid
end terms which retains the multiplication. The latter gives a concrete
remaining recognition problem, not a solution of it.

## 1. Notation and the canonical projective submodule

Use the construction of
[the one-brick note](2026-11-01-184848-one-brick-reduction-and-extension-invisibility.md).
In particular A is nonzero, split basic and finite-dimensional over a field k,

    J=rad A,    r=dim J=d−n,    rᵢⱼ=dim eᵢJeⱼ,
    cᵢ=dim Aeᵢ,    mᵢ=cᵢ−1.

The hereditary quiver H has vertices w,z,2ᵢ,3ᵢ,4ᵢ and arrows

    w→2ᵢ→3ᵢ→4ᵢ,    arrow space Jᵢⱼ:2ᵢ→4ⱼ,    z→4ⱼ.

Write P_v=e_vH for right projectives and P=P_w. The brick N has spaces
k at w, J at z and Aeᵢ at each of 2ᵢ,3ᵢ,4ᵢ. Its maps are the
identities, unit inclusions, radical right multiplications and endpoint
projections specified in the preceding note.

The map P→N determined by 1∈N_w is injective. At 2ᵢ and 3ᵢ its
image is keᵢ. At 4ⱼ it is the evaluation isomorphism
H(w,4ⱼ)→Aeⱼ, and at z its domain is zero. Therefore its quotient is

    Q = ⊕ᵢ Tᵢ^{mᵢ} ⊕ S_z^r,                            (1.1)

where Tᵢ has k at 2ᵢ and 3ᵢ, identity on their connecting arrow,
and zero elsewhere. Consequently there is a canonical image submodule
P⊂N and an exact sequence

    0 → P → N → Q → 0.                                   (1.2)

Here “canonical” refers to the image of the one-dimensional space
Hom_H(P,N); identifying that image with P involves a scalar. H, P
and the isomorphism type of Q depend only on the corner dimensions of A.

The modules Tᵢ and S_z are pairwise Hom-orthogonal bricks. Their
projective resolutions have kernels supported on the sinks 4ⱼ.
Since every Tᵢ and S_z vanishes at those sinks,

    Ext¹_H(Q,Q)=0,
    Hom_H(P,Q)=Hom_H(Q,P)=0,
    Ext¹_H(P,Q)=0.                                       (1.3)

For Hom(Q,P), use injectivity of the path maps of P from 3ᵢ to
4ᵢ, and P_z=0. Thus both end terms of (1.2) are rigid. This is
compatible with N itself being nonrigid whenever J≠0.

## 2. Vanishing against projectives and a fixed projective presentation

Suppose J≠0. Then

    Hom_H(N,P_v)=0 for every v.                           (2.1)

Indeed, if v≠w, the w-component of P_v is zero. Naturality along the
paths from w forces any map f:N→P_v to vanish at every 4ⱼ, since
those paths generate N₄ⱼ. Path concatenation along
2ᵢ→3ᵢ→4ᵢ is injective on P_v, so f also vanishes at 2ᵢ and
3ᵢ. The maps from the z-component of P_v to its 4ⱼ-components
are jointly injective, so f_z=0.

For v=w, write f_w=λ. Evaluation along the w-to-4ⱼ paths gives
f₄ⱼ=λ id under the above identifications. But (P_w)₂ᵢ=k, and
its path to 4ᵢ has image keᵢ. Naturality along this path forces
λAeᵢ⊂keᵢ. Some cᵢ exceeds one when J≠0; hence λ=0. The
same injectivity argument proves f=0.

Induction along extension filtrations now gives

    Hom_H(X,P_v)=0 for every X∈Filt_H(N).                  (2.2)

As H is hereditary, Ext¹_H(-,P_v) is consequently an exact
contravariant functor on Filt_H(N). Hom_H(P_v,-) is exact covariant,
Ext¹_H(P_v,-)=0, and all higher Ext groups vanish.

The minimal projective presentation of N has the fixed terms

    0 → P₁ → P₀ → N → 0,
    P₀=P_w ⊕ ⊕ᵢ P₂ᵢ^{mᵢ} ⊕ P_z^r,
    P₁=⊕ⱼ P₄ⱼ^{κⱼ},
    κⱼ=r+mⱼ+Σᵢ mᵢrᵢⱼ.                                (2.3)

To see this, take the top of N. It has multiplicity one at w,
mᵢ at 2ᵢ and r at z, and zero at 3ᵢ and 4ᵢ. The resulting
projective cover is an isomorphism at w,z,2ᵢ,3ᵢ. Its kernel is
supported on the sinks. At 4ⱼ the excess dimension is
r+Σᵢmᵢ(δᵢⱼ+rᵢⱼ), giving the displayed formula. The kernel
lies in the radical of P₀, so the presentation is minimal.

The differential, unlike its two terms, need not be constant. Applying
Hom_H(-,P_v) and using (2.1) shows that

    dim Ext¹_H(N,P_v)
      =dim Hom_H(P₁,P_v)−dim Hom_H(P₀,P_v)
      =−⟨dim N,dim P_v⟩.                                (2.4)

This depends only on the corner dimensions of A.

## 3. Exact vector-space functors on a one-simple extension category

Let Λ=k⟨⟨t₁,…,t_ℓ⟩⟩, let I be its augmentation ideal, and let
C be the category of finite-dimensional left Λ-modules killed by some
I^a. Thus the loop operators are jointly nilpotent. Let U:C→vect_k
be the ordinary forgetful functor.

**Lemma.** Every exact k-linear functor F:C→vect_k is naturally
isomorphic to U^{⊕s}, where s=dim F(k).

Put R_a=Λ/I^a. On the full subcategory mod R_a, finite
Eilenberg–Watts gives

    F(V)≅B_a⊗_{R_a}V,    B_a=F(R_a).                     (3.1)

Here B_a is a right R_a-module via right multiplications on the
regular left module. For completeness, the natural map sends
b⊗v to F(f_v)(b), where f_v(x)=xv. It is an isomorphism on finite
free modules and then on every finite module by a finite presentation
and right exactness. Exactness of F makes B_a flat and hence projective.
Since R_a is local Artinian, B_a is free of rank s.

The quotient R_{a+1}→R_a induces

    B_{a+1}⊗_{R_{a+1}}R_a ≅ B_a.

Choose a basis of B₁ and lift it successively through these quotient
maps. Nakayama's lemma makes every lifted set a basis of the free
module of rank s. These compatible bases make the isomorphisms
F|mod R_a≅U^{⊕s}|mod R_a compatible. Every object and every morphism
of C belongs to some such subcategory, proving the lemma.

The natural transformations carry substantially more data than the
isomorphism classes of these functors:

    Nat(U^{⊕s},U^{⊕t}) ≅ Mat_{t×s}(Λ).                   (3.2)

On mod R_a a transformation of U is determined by its value at 1
in the regular module; naturality with right multiplications and with
the maps f_v says it acts as left multiplication by an element of R_a.
The compatible elements form Λ. Applying this entrywise proves (3.2).
No continuity hypothesis on the transformation is missing: compatibility
on all the finite quotient categories produces the inverse-limit element.

The lemma holds over any field. The choices producing the functor
isomorphisms do not identify arbitrary natural transformations between
different functors.

## 4. Separate projective Hom and Ext functors still do not distinguish normedness

Let A,A' be nonsemisimple inputs with the same corner dimensions,
identify their hereditary algebras H, and put N=N(A), N'=N(A').
Claim 111 gives an exact k-linear equivalence

    E:Filt_H(N) → Filt_H(N')

taking N to N', through the common nilpotent ℓ-loop category.

For each vertex v the exact functors Hom_H(P_v,-) on these two
categories have the same rank on their distinguished simple. By §3,
there exist natural isomorphisms

    Hom_H(P_v,-) ≅ Hom_H(P_v,E(-)).                        (4.1)

Likewise D Ext¹_H(-,P_v) is exact covariant by §2, where
D=Hom_k(-,k). Formula (2.4) gives the same rank on N and N'.
Apply §3 and dualize to obtain natural isomorphisms of contravariant
functors

    Ext¹_H(-,P_v) ≅ Ext¹_H(E(-),P_v).                      (4.2)

The remaining projective Hom/Ext functors are zero. One fixed
equivalence E supports all these isomorphisms, each natural in every
object and morphism of the extension category. This is stronger than
agreement of dimensions on N or on all its iterated extensions.

No compatibility is imposed with maps between distinct projectives,
nor with mixed Yoneda pairings such as

    Ext¹_H(N,P_v)⊗Hom_H(P_v,N) → Ext¹_H(N,N).              (4.3)

Such compatibility has not been proved and must not be inferred.
In particular the fully enriched embedding of Filt_H(N) in mod H
is not identified. Already the natural transformations induced by
maps among projectives reconstruct the represented module on the
distinguished simple.

Apply this to the normed/non-normed local four-dimensional input pair
in Claim 82. Its source extensions have dimension 35, and the common
H has dimension 18. In vertex order (w,2,3,4,z), the ranks of the
nonzero functors on N are

    Hom_H(P_v,N):        (1,4,4,4,3),
    Ext¹_H(N,P_v):       (56,57,15,15,12).

Here P₀=P_w⊕P₂³⊕P_z³ and P₁=P₄¹⁵ in (2.3).
The ranks follow directly from the path counts in (2.4); no finite
computer search is being asserted. Both extension categories are the
nilpotent 39-loop category, and all the separate functors (4.1)–(4.2)
match, while normedness differs.

## 5. The rigid attachment classes are subspaces of fixed Ext spaces

The positive datum in (1.2) can be described without choosing a basis
of A. Put

    Eᵢ=Ext¹_H(Tᵢ,P),    E_z=Ext¹_H(S_z,P).

Their projective resolutions give

    Eᵢ ≅ [Aeᵢ ⊕ ⊕ⱼ Hom_k(Jᵢⱼ,Aeⱼ)] / kηᵢ,
    ηᵢ=(eᵢ, b↦b on each Jᵢⱼ),
    E_z ≅ ⊕ⱼ Aeⱼ=A.                                    (5.1)

For Tᵢ the resolution is
0→⊕ⱼP₄ⱼ^{δᵢⱼ+rᵢⱼ}→P₂ᵢ→Tᵢ→0.
The image of Hom(P₂ᵢ,P)=k is precisely kηᵢ. The resolution of
S_z has kernel ⊕ⱼP₄ⱼ, and Hom(P_z,P)=0. These prove (5.1).

In particular

    hᵢ:=dim Eᵢ=cᵢ−1+Σⱼrᵢⱼcⱼ,    dim E_z=d.             (5.2)

Write Q=⊕α V_α⊗T_α, with T_α running through the Tᵢ and S_z,
dim Vᵢ=mᵢ and dim V_z=r. An extension class is a collection

    φ_α:V_α → E_α.

For any middle term X of an extension 0→P→X→Q→0,
Hom(P,X)=k by (1.3). Every endomorphism of X therefore preserves P.
As Hom(Q,P)=0, the usual morphism criterion for extensions identifies

    End_H(X)
       ≅ {(a,(b_α)): a∈k, b_α∈End_k(V_α),
                       aφ_α=φ_αb_α for every α}.          (5.3)

If every φ_α is injective, (5.3) is k. If some φ_α has a
nonzero kernel, there is a nonzero b_α with image in that kernel.
With a=0 and all other b-components zero it gives a nonzero
endomorphism not proportional to the identity. Thus

    X is a brick ⇔ every φ_α is injective.                (5.4)

It follows that isomorphism classes of brick middle terms, with these
fixed H,P,Q, are classified by tuples of subspaces

    (Wᵢ,W_z) ∈ ∏ᵢ Gr(mᵢ,Eᵢ) × Gr(r,A),                 (5.5)

where W_α=im φ_α. Indeed Aut(Q) changes only the bases of the
multiplicity spaces and Aut(P)=k× scales the maps without changing their
images. Conversely an isomorphism of middle terms preserves their
unique P-image and induces precisely these endpoint automorphisms.
This is a classification of these extension classes; it is not a
classification modulo automorphisms of H.

For the particular N(A), choose the complements Jeᵢ to keᵢ only
to calculate the extension class. Formula (5.1) then gives

    W_z=J⊂A,
    Wᵢ={[(a,(b↦ab)_j)]: a∈Jeᵢ} ⊂ Eᵢ.                 (5.6)

The maps in (5.6) are injective: if the first component a lies in
keᵢ as well as Jeᵢ, then a=0. Their other components are the
actual right multiplication maps. Thus the marked ordinary Ext class
retains the multiplication that the individual projective functors lose.
Under the displayed identifications it recovers each product ab.

The dimension of the product of Grassmannians is

    Σᵢmᵢ(hᵢ−mᵢ)+r(d−r)
      =Σᵢⱼ(cᵢ−1)rᵢⱼcⱼ+nr
      =ℓ.                                                (5.7)

The last equality follows from the formula in Claim 111 and
Σᵢrᵢⱼ=cⱼ−1. For the local four-dimensional inputs this space is
Gr(3,15)×Gr(3,4), of dimension 36+3=39.
The associative algebra inputs occupy the particular graph locus (5.6);
no assertion that every point of (5.5) comes from an associative input
is made.

## 6. What this changes in the recognition problem

The canonical attachment sequence also exposes a mixed Yoneda map.
Applying Hom_H(-,Q) to (1.2), and using (1.3), gives

    Hom_H(N,Q)=End_H(Q),    Ext¹_H(N,Q)=0.

For J≠0, applying Hom_H(N,-), using Hom(N,P)=0 and End(N)=k,
therefore gives

    0 → k → End_H(Q) → Ext¹_H(N,P)
      → Ext¹_H(N,N) → 0.                                 (6.1)

The final arrow is pushout along the canonical P→N. The first arrow
sends λ to λ id_Q. The middle connecting map and the final pushout
map are genuine composition data. In the four-dimensional example,
their dimensions are 1,18,56,39. Recording only the source and target
spaces or the separate functors discards these maps.

A full-scope positive recognition criterion can now be sought for the
attachment subspaces (5.6), retaining the action of automorphisms of H
and the intrinsic composition operations on their Ext spaces. A criterion
which simply asks whether these graphs admit compatible bases, or recovers
A from them and repeats the original question, would not meet the goal.
No acceptable criterion for the general attachment subspaces is proved here.

## 7. Classical inputs and scope

The exact-functor mechanism is finite Eilenberg–Watts, followed by
projectivity over a local Artinian ring and compatible lifting. The
source checked is Jürgen Fuchs, Gregor Schaumann and Christoph Schweigert,
*Eilenberg-Watts calculus for finite categories and a bimodule Radford
S⁴ theorem*, arXiv:1612.04561v3, revised 2019-11-14, Transactions of the
AMS 373 (2020), 1–40:

https://arxiv.org/abs/1612.04561v3 .

Local source:
references/items/arxiv/1612.04561v3/source/arxiv-source.tex.
Lines 562–606 specify finite-dimensional module conventions and state
the right-exact-functor equivalence with G(A)⊗_A−, clause (R3).
The source assumes an algebraically closed field in its overall setup;
the finite-presentation proof in §3 supplies the any-field version used here.
The inverse-limit compatibility argument is given in full above rather
than attributed to that source.

The extension-category equivalence from Keller and the original
normed/non-normed pair remain exactly the dependencies recorded in the
one-brick note. The extension-orbit and Grassmannian descriptions use
the classical Yoneda classification of extensions and elementary
linear algebra; no new general moduli theorem is claimed. The source
and precedent check is not an exhaustive priority audit.

## Canonical implications

- Strengthen Claim 111 from internal extension theory and dimensions to
  the separate projective Hom and Ext functors, with the precise exclusion
  of interprojective natural transformations and mixed Yoneda products.
- Refine the one-brick entrance in Claim 110 by the canonical extension
  with fixed rigid end terms, and retain its Ext-space description as the
  next concrete attachment problem.
- Keep the full intrinsic characterization goal active and unresolved.
