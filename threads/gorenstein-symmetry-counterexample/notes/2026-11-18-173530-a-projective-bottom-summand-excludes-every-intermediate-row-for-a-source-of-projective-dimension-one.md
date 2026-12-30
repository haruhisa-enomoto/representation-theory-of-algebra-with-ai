# A projective bottom summand excludes all intermediate rows at a determinant-one source of projective dimension one

Date: 2026-11-18T17:35:30+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

Keep the rational quadratic row B₀, module V⊂J e₁ and receiver F=coker(P₂→P₄²) of the [three-class lift](2026-11-18-172555-three-relations-of-one-lower-generator-reach-the-upper-receiver-and-preserve-the-ordinary-field.md). Set B=B₀⊕S₀³⊕S₁²⊕S₃⊕S₄, with right simples Sᵢ. Use

    U=F⊕P₃,     M=V⊕F³⊕P₀⁹,
    dim U=(10,25,24,11,2),     dim M=(16,50,58,30,6).

Both M and U have old projective dimension one. The graded determinant can equal one together with an injective first product whose original component detects all three added positive receiver classes. Nevertheless the ordinary left regular injective dimension is infinite for every intermediate row C, every projective P, all row actions and all first products, whenever a source of this same vector contains P₀. This includes every source of the vector of old projective dimension at most one.

## Prescribing the source from the receiver

In the basis (1+x)ⁱ let D denote multiplication by 2(1+x) modulo (1+x)⁵ and set F_y=(1+yD)⁻¹. The Euler row a for B is (4,−9,6,0,0), and the coefficient vector u for U is (0,2,3,3,2). We chose the source by m=Du=(0,0,4,6,6). The contribution of V to its projective class is P₂−3P₀, and that of F is 2P₄−P₂. These give the asserted direct sum because the required class is 6P₀−2P₂+6P₄.

For the intermediate pairing r, the identity yF_y m=u−F_yu and au=0 reduce the [graded determinant polynomial](2026-11-18-172346-shared-bottom-relations-pair-eight-classes-and-the-original-quartic-row-reaches-the-same-eight.md#the-graded-determinant-excludes-every-integral-source-vector-on-this-receiver) to

    1 + y²[(r−a)F_y m − y(aF_y m)(ru)].

Here aF_y m=24. Beyond the zero linear coefficient the remaining coefficients are 4r₂+6r₃+6r₄−24, −8r₃−12r₄−24ru, and 16r₄. All are even, so either regular dimension finite requires determinant one. The equations are r₄=0, 2r₂+3r₃=12 and 6r₁+9r₂+10r₃=0. All integral solutions, written in ordinary dimension coordinates, are

    c = (4,7,3,1,1) + d(1,4,6,4,1) + l(0,7,3,−3,1),       d,l∈ℤ.

In particular d=8, l=0 gives (12,39,51,33,9). Take C=R₀⊕S₀³⊕S₁²⊕S₃⊕S₄ and add simple summands with respective multiplicities (7,27,31,12,0). Use g from R₀ identically into an original coordinate and q from R₀ onto B₀ and from the indicated simple summands identically onto those of B. Use zero on all residual summands. Ordinary q on U is onto, and its first-degree images come entirely from R₀. They cover all three classes of Tor₁(B,F). Thus the original projection detects them.

Set P=P₀⊕P₁³ and use four independent elements of B e₀ for the four added maps into F. Send V to its original J e₁ column and to F via the quadratic lift in the B₀ coordinate. Map each of the three F summands by the identity into its own S₀ coordinate. Embed P₀⁹ into the ten-dimensional bottom of a second J e₁. Use the last P₁ for a nonzero pointing into F and zero into P₃. The joint first product is injective. The three B₀ classes coming from V reach the entire positive receiver group and their original images are independent. With dim P=19, dim JP=76, dim(B⊗P)=25, dim(C⊗P)=129, dim M=160 and dim U=72 the ordinary algebra has dimension 3988. Its right regular dimension is infinite by the same unpointed P₃ summand and Ext²(B₀,S₃) as in the [larger balanced construction](2026-11-18-173530-a-balanced-intermediate-row-preserves-the-quadratic-lifts-and-forces-a-second-tensor.md#the-second-tensor-and-the-regular-resolution).

## The bottom field of every source with a projective summand

Suppose the left regular dimension were finite and P₀ split from M. A kernel in the ordinary field map (g,q) on P₀ splits a copy of the intermediate left simple T from Q(iM). The coefficient complexes split over ℚ and the structural arrow has projective domain P. Since QT=iM[1], this would force dim End(T)=dim End(M) by the [eventual Hom comparison on a recurring summand](2026-11-18-165549-a-mixed-quadratic-product-covers-the-first-tor-and-the-original-column-tests-every-intermediate-row.md#the-first-relations-at-arbitrary-bottom-multiplicity). The source has at least two nonzero direct summands whereas End(T)=ℚ. Hence the map from C e₀ into the original bottom evaluations and B e₀ must be injective. As dim B e₀=4 and dim C e₀=4+d, the rank of g on that space is at least d.

The original right rows have only terminal relations. Any d independent bottom images in them generate 10d independent elements at two and 10d at three. Also c₂+c₃=4+10d gives d≥0 from nonnegativity and integrality. The preceding rank bound now gives 4+10d≥20d, hence d=0. The remaining nonnegativity constraints give l=−1 or zero.

At l=−1 one has c₂=c₄=0, so Tor₁(C,F)=0 while Tor₁(B,F) has dimension three. This contradicts [surjectivity on the receiver](2026-11-18-172346-finite-left-dimension-forces-the-receiver-field-onto-in-every-degree.md). Its hypotheses hold because J⊗P₃=J e₃≠0 and B⊗P₃ has dimension one.

At l=0 one has c=dim B. The bottom map of g is zero since a single nonzero original bottom image already requires ten dimensions at two and c₂=3. Therefore q at zero is an isomorphism. Its images generate B e₂ through quadratic products of B₀. It follows that the bottom-generated space of C at two maps onto B e₂ and exhausts C e₂, since both have dimension three. The map g vanishes on all of C e₂. The presentation P₂→P₄² of F implies that the induced map Tor₁(g,F) is zero. Finiteness requires Tor₁(q,F) onto its three-dimensional target and ker Tor₁(g,F)⊂ker Tor₁(q,F), a contradiction.

Finally, if M has old projective dimension at most one, its minimal generator and first-relation multiplicities at zero have difference six by the displayed projective Euler vector. Thus M has a quotient P₀. This quotient splits since P₀ is the projective simple. The conclusion covers all such sources and does not depend on the individual matrices of the first product.
