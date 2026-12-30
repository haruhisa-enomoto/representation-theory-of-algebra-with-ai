# Partial tilting in the stable category of a symmetric algebra

Date: 2026-11-28T15:20:11+09:00
Agent: OpenAI Codex
Status: proved/agent (independent and owner reviews pending)

Let A be a finite-dimensional symmetric algebra over a field k. Write S for its stable category of finite left modules, [1] for inverse syzygy, and D for k-duality. An object is self-orthogonal if all its positive self-extensions vanish. Given a self-orthogonal G, how much of the representation theory of its stable endomorphism algebra can one recover inside S?

## Recognition theorem

Put R = End_S(G)ᵒᵖ and let C be the smallest thick subcategory of S containing G. There is a triangle functor

    ρ : C → Kᵇ(R-proj),        G ↦ R.

Each partial tilting complex P over R has a unique lift up to isomorphism, and that lift is self-orthogonal. Here partial tilting means a bounded complex of finitely generated projectives with Hom(P,P[n])=0 for every n≠0. Uniqueness holds among all objects of C with reduction P. Reduction identifies the endomorphism algebra of the lift with End(P).

**If R is symmetric, this is a bijection** between all self-orthogonal objects of C and all partial tilting complexes over R, up to isomorphism. It preserves direct sums, shifts and indecomposability. For any two objects X,Y of C, vanishing of all positive Hom from X to Y is equivalent to the same vanishing from ρX to ρY when R is symmetric.

For example, let R be symmetric local and let G be nonzero. The only indecomposable self-orthogonal objects in C are the shifts of G. Indeed, if a bounded minimal complex of finite free R-modules has nonzero terms in extreme degrees a<b, a matrix with a unit entry from the first to the last term gives a nonzero map to the shift by b−a. Every homotopy in that degree has entries in the radical. A minimal partial tilting complex is therefore concentrated in one degree. This applies to the witnesses with stable endomorphism algebra the dual numbers.

## The reduction functor

The stable category is algebraic and has Serre functor [−1]. Model add(G) by its differential graded category of complete projective resolutions, with one chosen resolution for each object of a small skeleton. Its Hom cohomology in degree n computes Hom_S(U,V[n]). Self-orthogonality and Serre duality place this cohomology in degrees 0 and −1. In degree zero the category is R-proj via stable Hom from G. In degree −1 its morphism bimodule on projectives E,F is naturally

    N(E,F) = D Hom_R(F,E) = Hom_R(E,νF),        νF = DR ⊗_R F.

The thick closure identifies with perfect modules over this dg category, taking contravariant dg modules so that representables give R-proj. This is the algebraic triangulated category theorem of Keller, *On differential graded categories*, §3.6, theorem on the perfect derived category, arXiv TeX lines 830–865. [Keller](https://arxiv.org/abs/math/0601185v5)

First truncate Hom complexes above zero by taking cycles in degree zero. Next quotient out all degrees below −1 and their boundaries in degree −1. Both operations give quasi-isomorphisms on Hom complexes. Denote the resulting two-term dg category by B and the degree-zero cohomology category by H. Projection B→H induces ρ on perfect modules by derived extension of scalars. Write res for restriction. If I is the kernel of the projection as a B-bimodule, cycles in degree −1 give a quasi-isomorphism res N[1]→I. Indeed I has zero degree-zero cohomology, and boundaries of degree zero annihilate cycles in degree −1 on both sides by the Leibniz rule and B⁻²=0.

For every perfect X put P=ρX. Tensoring the bimodule sequence for I→B→H with X gives the triangle

    res(νP)[1] → X → res P → res(νP)[2].

Here ν acts term by term on perfect complexes. The identification of the first term follows on representables from the formula for N(E,F), and in general by derived tensor associativity. In particular ρ detects zero objects and isomorphisms. For P,Q perfect there is natural duality Hom(P,νQ[n])≅D Hom(Q,P[−n]), by termwise projective duality.

## Existence of lifts

We give the obstruction calculation since B→H need not have a section. Write a bounded complex P with terms Pᵢ in increasing cohomological degree, and lift each differential to a degree-zero map aᵢ in B. Choose degree-minus-one maps hᵢ with ∂hᵢ=aᵢ₊₁aᵢ. The error on three consecutive differentials is

    cᵢ = aᵢ₊₂hᵢ − hᵢ₊₁aᵢ.

This is a cycle of internal degree −1 by associativity, hence a map Pᵢ→νPᵢ₊₃. Together the cᵢ form a degree-three cocycle in Hom_R(P,νP). Indeed aᵢ₊₃cᵢ+cᵢ₊₁aᵢ=(∂hᵢ₊₂)hᵢ−hᵢ₊₂(∂hᵢ)=∂(hᵢ₊₂hᵢ)=0. Changing h by internal cycles z changes c by the ordinary boundary ν(d)z−zd. Thus if Hom(P,νP[3])=0 we can choose h with c=0. There are no boundaries in internal degree −1 in B.

These maps give a perfect lift. On the finite sum of representables Pᵢ[−i] use the internal differential with sign (−1)ⁱ, the consecutive maps aᵢ, and the maps (−1)ⁱ⁺¹hᵢ from position i to position i+2. The square in distance two is aᵢ₊₁aᵢ−∂hᵢ, in distance three it is (−1)ⁱ⁺¹cᵢ, and in distance four it vanishes because B⁻²=0. The resulting finite iterated extension of shifted representables reduces to P. For partial tilting P the obstruction group is D Hom(P,P[−3])=0.

## Uniqueness and the converse

Suppose ρX≅ρY=P is partial tilting. By adjunction a chosen isomorphism of reductions gives X→res P. It lifts to X→Y by the triangle for Y since Hom(P,νP[2])=D Hom(P,P[−2])=0. The lift is an isomorphism since ρ detects isomorphisms. Applying Hom(X,−) to the shifted triangle for X shows that Hom(X,X[n])=0 for n>0, using Hom(P,P[n])=0 and Hom(P,νP[n+1])=0. In degree zero the same exact sequence gives End(X)≅End(P), using the vanishings with νP[1] and νP[2].

If R is symmetric, ν≅Id on its perfect complexes. For X,Y put P=ρX and Q=ρY. If Hom(P,Q[n]) vanishes for n>0, the triangle for Y immediately gives Hom(X,Y[n])=0 for n>0. Conversely, if t is the largest positive degree with Hom(P,Q[t])≠0, the triangle gives a surjection Hom(X,Y[t])→Hom(P,Q[t]), since Hom(P,Q[t+2])=0. Such a largest degree exists whenever some positive group is nonzero because P,Q are perfect. Finally on perfect complexes over a symmetric algebra, duality interchanges degree n self-maps and degree −n self-maps. Thus every self-orthogonal X reduces to a partial tilting complex. The bijection respects direct sums and shifts by its construction and uniqueness, and hence also detects indecomposability.

The input from stable module theory is precisely the two consecutive Hom degrees and the natural dual bimodule in degree −1. The argument applies equally to a thick subcategory of any idempotent-complete algebraic triangulated category generated by an object with those properties. Lifting tilting complexes through a change of coefficients has a classical precedent in Rickard's work. The reduction used here is projection of a two-term dg category onto its degree-zero cohomology. [Rickard, *Lifting theorems for tilting complexes*](https://research-information.bris.ac.uk/en/publications/lifting-theorems-for-tilting-complexes/)

## Canonical implications

This resolves the classification of self-orthogonal objects in thick(G) when G has symmetric stable endomorphism algebra. It applies to every symmetric algebra with such a G, independently of how G was found. Existence of a nonzero G in a given stable module category is a separate question.
