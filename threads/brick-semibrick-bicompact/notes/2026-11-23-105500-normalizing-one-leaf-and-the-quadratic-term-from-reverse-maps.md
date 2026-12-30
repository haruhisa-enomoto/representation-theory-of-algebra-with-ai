# Normalizing one leaf and the quadratic term from reverse maps

Date: 2026-11-23T10:55:00+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be basic of rank three over an algebraically closed field. In an orthant with one negative label write a two-term complex as

    X(h,L) = [V → Q⊕E],     differential (h,L).

Here V,Q,E are sums of copies of the common projective, the first leaf and the second leaf respectively. The opposite algebra treats the other orientation. The aim is to fix the differential L on the second leaf and retain *all* changes between the leaves.

Under E-finiteness the pure (V,E) orthant has only finitely many chambers. Its differential spaces and two-term rigid objects agree with the corresponding idempotent corner, which has rank two and is E-finite. An upstairs open orbit meets the dense locus on which L belongs to its pure open orbit. We can put L in that orbit using only bases of V and E. We do not assume the projection of the full orbit to L is equivariant. In a closed pure chamber L is a sum of at most two fixed compatible indecomposables, with the two multiplicities varying freely. Write the same letter for its two-term complex.

## A rectangular formula

Take two objects X(h,L), X(h′,L′) above one such chamber. Use V′,Q′,E′ for the terms of the latter. Put

    W(L,Q′) = Hom(V,Q′) / Hom(E,Q′)L.

This is Hom in the homotopy category from L to Q′[1]. Write N(h,h′) for its quotient by the images of

    a h,              a:Q→Q′,
    h′ c₀,            (c₀,b₀):L→L′ a chain map.

These images depend only on the classes of h and h′ in W. A homotopy changes c₀ by a map factoring on the right through L. The other checks follow from b₀L=L′c₀. The space N is the rectangular degree-one cokernel for the linear action with high leaf bases and pure low chain automorphisms.

Choose a linear section of (b,c)↦bL−L′c from Hom(E,E′)⊕Hom(V,V′) onto Hom(V,E′). It exists since [L,L′]¹=0. For f:Q→E′ write (b,c) for the image of fh under this section and set

    κ(h,h′)(f) = class of h′c in N(h,h′).

Then there is an isomorphism

    Hom_K(X(h,L), X(h′,L′)[1]) ≅ coker κ(h,h′).

For the proof the full rectangular boundary is

    (a h + u L − h′v,      f h + b₁ L − L′v),

with u:E→Q′. Compatibility of L,L′ eliminates the entire second component. To keep that component zero, one must have (b₁,v)=(b₀,c₀)−(b,c) with (b₀,c₀) a chain map. The first component gives precisely the claimed quotient. Changing the section changes c by a pure chain map. If h is replaced by h+uL, use (fu,0) for the new part of the lifting equation. If h′ is replaced by h′+u′L′ the extra term is u′L′c=u′bL−u′fh and vanishes in N. Finally f=L′v₁ contributes zero by using (0,−v₁h) in the section equation. Thus κ factors through Hom_K(Q,L′). These arguments apply on the chamber boundary as well. With fixed pure summands, choose sections on their finitely many ordered pairs of blocks and amplify by multiplicity matrices. Before taking the indicated linear quotient the formula is bilinear in h and h′ and linear in f.

In particular every integral size in the original orthant is covered exactly when, on each of the pure chambers, the self-map κ(h,h) is onto N(h,h) for general h at every size. Indeed vanishing of the self-cokernel is the open orbit criterion on disjoint signed terms. An open orbit, when present, meets the specified pure open locus, and all points of this locus in the L-coordinate are related by pure bases. This criterion uses arbitrary local rings at all three projectives and both directions of changes between the leaves.

## When the linear problem already gives the full tangent space

For the self-cokernel a sufficient condition for κ(h,h)=0 for all h is

    Hom(Q,E) Hom(V,Q) ⊆ End(E)L,

where products denote their linear span. All reverse discrepancies then have a lift with c=0. This includes an ineffective reverse direction, and also allows nonzero reverse products. The rectangular version uses Hom(E,E′)L in the same way. Vanishing of κ and integral coverage of the full system imply that the linear problem on W(L,Q) has an open orbit at each of these sizes. Its stabilizer is smooth: the equations for a commuting pair are linear and the units form an open set of solutions.

To compare generic decompositions, first hold L fixed and use only u, the high bases and the automorphisms of L. The u-block translates h by the entire denominator defining W(L,Q). The resulting orbits are exactly the Aut(Q)×Aut(L) orbits on W(L,Q). A decomposition of a coefficient matrix in the linear problem lifts by choosing representatives of its diagonal blocks separately. Every further original change preserves that existing decomposition up to isomorphism. When the linear problem has an open orbit, the open orbit upstairs meets its full inverse image over the fixed L: transport the pure L by bases first and then use openness in the fibre. Thus bounded generic summands in the linear problem suffice for the original system.

In terms of the two fixed low types L₁,L₂ and the unit high stalk Q₀, the two coefficient spaces are exactly W(Lᵢ,Q₀). Their endpoint changes are induced by the chain maps of the low types and by End(Q₀). When the latter acts scalarly this is a scalar common-source two-leaf matrix problem after transposition. The original spoke dimensions do not bound the scope of the reduction. If κ vanishes throughout the chamber, the scalar-case proofs for [total coefficient dimension at most six](2026-11-23-091333-four-and-two-spokes-at-a-scalar-common-source.md#transfer-at-a-socle-line) apply there. Their affine alternative would give a rational accumulation direction in the original rank-three fan. The map from the two low multiplicities and the high multiplicity to the original size triple is integral and invertible, by unimodularity of the pure chamber. The inclusions between prefix columns and the other chain maps used in the linear argument are realized by genuine chain maps in the triangular coefficient category. For the finite-type comparison it suffices to transfer its generic direct decompositions as just proved.

There is also a test which dispenses with any restriction on κ. If either W(Lᵢ,Q₀) vanishes, all copies of that Lᵢ split off a generic full differential. Indeed their h-blocks are translations of zero, killed separately by u. The other indecomposables have classes in the rational plane generated by the remaining low type and the high stalk. That plane meets only finitely many cones of the original rank-three E-finite fan. If both W-spaces are lines the two arbitrary scalar matrices on the low multiplicities and the high multiplicity form a representation of the ordinary quiver with two arrows meeting at one vertex. Its Dynkin decompositions lift blockwise, regardless of any further endpoint or reverse changes. Applying either test on every chamber proves finiteness of the entire orthant.

For the unrestricted problem the point is that a missing open orbit in the linear two-label model need not remain missing over A. It survives at the chosen integral size precisely when the quadratic map leaves a nonzero generic cokernel. This gives a finite list of coefficient systems for each fixed orthant. Their multiplicities remain unbounded.
