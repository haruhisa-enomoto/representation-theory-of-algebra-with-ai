# Three outgoing Loewy layers give finite detection at every preprojective index

Date: 2026-11-18T19:18:59+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

For a geometric canonical scalar pair with isotypic shared image, pass to the basic corner of its common simple type. Write Λ for the local action on the outgoing coefficient T, and I=soc T=kʳ for the shared image. On the preprojective branch the central tests are sums of P_t and P_(t−1) on the r-arrow Kronecker quiver. Set a₀=0, a₁=1, a_(i+1)=r a_i−a_(i−1).

**Theorem.** Three outgoing Loewy layers suffice for finite detection at every preprojective index, with unrestricted incoming coefficient. The dual gives finite detection at every preinjective index with three incoming Loewy layers. Consequently an arbitrary cross-orthogonal pair with geometrically isotypic shared image has finite detection over the starting field if both separate coefficient modules have Loewy length at most three.

More generally, on the preprojective branch a failure requires the algebra acting on T/soc² T to have dimension strictly greater than a_t². At four outgoing Loewy layers this requires at least a_t² linearly independent radical operators on that quotient. For the two-arrow pair P₃,P₂ the lower bound is nine radical operators. Here soc² T is the inverse image of soc(T/soc T).

## The action on a projected kernel modulo its socle

Consider a true positive-source upper label whose central restriction consists of b>1 copies of one brick Y₀ with nonzero semisimple sink, of dimension d in copies of the basic old simple. Write its source as N=N₀⊗B₀ with dim B₀=b. Let P be its attachment kernel projected from T⊗N to (T/I)⊗N. The algebra 𝒜 of source endomorphisms preserving the central kernel and P acts on the copy space B₀: preserving the central kernel puts the endomorphism in End(Y₀ᵇ)=Mat_b(k). With m=dim top P, the [affine family of lifts](2026-11-18-191600-the-affine-space-of-kernel-lifts-and-the-size-of-the-outgoing-action.md#an-affine-family-with-fixed-intersection-and-projection) gives

    dim 𝒜 = 1 + d b m,        m < b/d.                                    (1)

The second statement follows from 𝒜⊆Mat_b(k). For each line kℓ⊂B₀, P contains a nonzero vector supported on that copy line, provided the central incoming test has zero Hom to Y₀. Indeed projection away from kℓ would otherwise give a proper quotient of the canonical upper whose new kernel meets I precisely in the original projected central kernel. The quotient would be torsion-free. This is the [copy-line quotient argument](2026-11-18-191429-maps-from-the-outgoing-coefficient-modulo-its-socle-detect-kronecker-pairs.md#quotients-by-lines-in-the-space-of-copies). The submodule of P supported on that line is finite and nonzero, so it contains a nonzero vector of soc P on the same line.

Let X=P/soc P and m_X=dim top X. Denote by L⊂B₀ the span of the multiplicity contractions on B₀ of rad P⊂(T/I)⊗N₀⊗B₀. An element of 𝒜 acting as zero on X sends P to soc P. Since it commutes with the old action, it annihilates rad P. Its matrix on B₀ therefore kills L. The image of 𝒜 on X has dimension at most dim End_Λ(X)≤m_X dim X, because old maps out of X are determined by their values at m_X generators. Hence

    dim 𝒜 ≤ m_X dim X + b(b−dim L).                                      (2)

Choose b−dim L copy lines whose images form a basis of B₀/L. The nonzero socle vectors of P on these lines are linearly independent modulo rad P: in the tensor quotient using B₀/L they are nonzero vectors in independent coordinates, whereas rad P maps to zero. Their classes belong to the image of soc P in top P. That image has dimension m−m_X, by the right exact quotient to top(P/soc P). Thus b−dim L≤m−m_X. Combining this with (1) and (2) gives

    m_X(dim X−b) ≥ (d−1)bm + 1.

In particular m_X>0, dim X>d b, and dim X/m_X>d². For the last inequality use m_X≤m<b/d. This proves that X is nonsemisimple, and quantitatively excludes any acting image of dimension at most d²: an m_X-generated module over that image would have dimension at most d² m_X.

## The outgoing coefficient and the starting field

In an isotypic preprojective failure at least one true upper on the common corner has b>1 copies of P_(t−1), by the [canonical copy bound](2026-11-18-191233-endomorphisms-of-the-central-upper-label-bound-the-outgoing-kernel-on-the-top.md#the-number-of-copies-of-a-preprojective). Its central sink has d=a_t and its central cross Hom is zero. The argument above applies to every such repeated upper. Since P embeds in (T/I)⊗N, its socle is its intersection with soc(T/I)⊗N. Therefore X embeds into (T/soc² T)⊗N. If T had Loewy length at most three, this last tensor power would be semisimple, in contradiction with the inequality on X. In arbitrary Loewy length, the image algebra on T/soc² T must have dimension greater than a_t². At four layers its radical is square zero and its scalar quotient is k, so the dimension of its radical is at least a_t².

This excludes in particular the [three-layer coordinate form at the smallest next socle](2026-11-18-191751-the-top-of-a-three-layer-outgoing-coefficient-at-the-smallest-next-socle.md), regardless of its coupled top-to-bottom generators. Transposing kernels exchanges the branches and the outgoing and dual incoming coefficients. For arbitrary initial scalar tests, replacement by canonical labels restricts B to a submodule and T to a quotient and takes a subquotient of the shared image. Geometric isotypy and the bounds on both Loewy lengths persist. The common primitive corner also preserves the bounds since its radical is the corner of the old radical and its powers are contained in the corresponding old radical powers. A zero or simple canonical shared image is already excluded in a failure; for multiplicity at least two the consecutive Kronecker theorem gives one of the two branches, both now covered. Algebraic scalar extension and finite restriction return the assertion over the starting field.
