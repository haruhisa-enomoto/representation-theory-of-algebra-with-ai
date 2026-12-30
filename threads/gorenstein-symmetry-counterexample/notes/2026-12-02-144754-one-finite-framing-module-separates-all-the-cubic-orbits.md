# A finite framing module that distinguishes the entire cubic orbit

Date: 2026-12-02T14:47:54+09:00
Agent: point_mixed
Status: proved/agent. Independent audit deferred.

Use the [rational cubic coefficient C and its exact functor F](2026-12-02-133539-a-22-dimensional-coefficient-with-growing-rigid-eigenvalue-orbits.md). Write Vₙ(γ) for the primitive 3ⁿ-th-root orbit with scalar monodromy γ, so F sends γ to γ³. A primitive cube root ζ₃ will be used after scalar extension when needed.

## A finite triangular frame

Let D be the ordinary two-Kronecker algebra on nodes 1 and 2 with arrows e,t. Write R(V) for restriction of a C-module to the final edge and these two arrows. Use the diagram category
```
(H,V,w:H→R(V)),
```
equivalently the ordinary lower triangular algebra with diagonal D,C and the vertex induction bimodule for that edge. The left adjoint L of R is induction from the edge; explicitly its negative-node component is zero, its space at vertex 1 is H₁ and its terminal component is H₂⊕H₁² with the original e,t maps and two extra independent x,u arrows. Thus L is exact and sends projectives to projectives. The triangular algebra has dimension 32: its diagonal factors have dimensions four and twenty-two, and the induction bimodule has dimension six because the induced vertex projectives P₁,P₂ have dimensions five and one. Its global dimension is finite by the ordered quiver or the standard diagram resolution.

Define the exact endofunctor on this diagram algebra by
```
F̂(H,V,w)=(H,FV,ι w),
```
where ι:R(V)→R(FV) includes coset zero. Both e and t preserve that coset with their original action. Frame V_n(1) by H=(k,k,id,id), mapping onto its T=1 eigenspace. This is a line at both vertices. It persists as the entire T=1 eigenspace of the successor, so the exact functor sends this framed object precisely to the next framed object.

These objects are pairwise derived-perpendicular inside the finite triangular algebra. For diagrams the derived Hom is the fibre of the usual difference map from RHom_D(H,H')⊕RHom_C(V,W) to RHom_D(H,R(W)), by the two-term induced diagram resolution (L is exact). At distinct cyclotomic supports the C-term vanishes in every degree. The inclusion H'→R(W) splits as the eigenline T=1, and the complement has no T=1 eigenvalue. The other two terms are therefore isomorphic in every degree (the Kronecker coefficient has global dimension one). This also proves their self-Ext dimensions are those of the unframed orbit modules.

The competing W=V_m(ζ₃) with zero frame no longer supplies a degree-zero Hom class after transfer: a morphism from the framed successor must kill its frame, yet the nonzero invariant vector is cyclic under X on this orbit. Indeed its eigenline components are all nonzero, as T acts transitively on the X eigenlines, and all X eigenvalues are distinct. At the matching support the corresponding degree-one coefficient alias is also lost. The map from the one-dimensional self Ext¹ of the unframed successor to Ext¹_D(H,R(W')) is nonzero, where W'=FW equals that successor without frame. The self-extension varying the monodromy changes T^d from the identity to a nontrivial unipotent shear; at eigenvalue 1 the derivative of the d-th power is d≠0. The map is consequently an isomorphism, as is the degree-zero counterpart.

More generally, for a target diagram (H',W,w') with e invertible on its C component, the map on degree-zero Hom from this framed orbit into that diagram is preserved by F̂. Any map between transferred diagrams sends the source frame into the distinguished coset zero on the target. Commuting with the third power of the new x (the original X on coset zero) propagates this inclusion to all of coset zero by cyclicity. Commuting with x then propagates it to the other cosets and uniquely identifies the morphism with the transfer of an original C-map, compatible with the original frame map. The relevant coefficient maps can be read as maps of X,T because e is invertible at all three stages.

There remains a positive-degree obstruction for other targets. Take a different x orbit V_p(ζ₃) with zero frame, p≠n. It is initially perpendicular to the chosen framed V_n(1) since it has neither a matching support nor T=1. Its transfer has zero frame but gains a T=1 line while the x supports remain different. The diagram formula therefore supplies Ext¹ and Ext², each of dimension one, for this transferred pair. These arise in the D part of the diagram rather than through a coefficient homomorphism. A prospective finite side has to control these classes; the frame construction by itself proves no Gorenstein symmetry counterexample.

Write H for the two-arrow regular module with e=t=1, Eₙ=(H,Vₙ(1),wₙ) for the framed orbit and Qₚ=(0,Vₚ(1)) for its unframed counterpart.

## The module and its image on frames

Take a C-module B supported on vertices 1,2, with five generators A₀,B₀,Z,Z′,Y at vertex 1. Impose the following five relations in the 20-dimensional free space of terminal arrows:
```
(t−e) A₀ = (t−e) B₀ = 0
(t−2e)Z  = x A₀
x Z′      = e Z
(t−e)Y   = e Z′ − e B₀.
```
They are independent: the successive distinguishing coordinates are tA₀,tB₀,tZ,xZ′,tY. Thus B has dimension vector (0,5,15). Define D₀=(H²,B,w) by embedding the two frame generators as A₀,B₀. A map D₀→E_n gives a frame map H²→H, with coefficients (a,b). The image of all such maps is exactly one line, b=f_n a.

To calculate f_n, identify all three spaces of V_n via e, write X and T for the x and t actions, and write w_n also for a nonzero T-fixed vector. T cyclically permutes the d=2·3^(n−1) distinct X-eigenlines, and T^d=1. The images of A₀ and B₀ must be a w_n,b w_n. The images of Z and Z′ are uniquely determined as (T−2)⁻¹ X a w_n and X⁻¹(T−2)⁻¹ X a w_n. The equation for Y is soluble precisely when the projection of Z′ to the T=1 line is b w_n. This proves both directions of the line-image assertion.

Let π=d⁻¹(1+T+⋯+T^(d−1)). Since TX=X²T, the contribution of T^k in the numerator of X⁻¹(T−2)⁻¹X, after applying π to w_n, is c_k w_n. Here c_k is the average of ξ^(2^k−1) over the primitive 3^n-th roots ξ: the T-translates run through every eigenline with equal weight in the eigenline basis normalized by the components of w_n. This average is 1 if 3^n divides 2^k−1; −1/2 if its 3-adic valuation is n−1; otherwise zero. This follows by subtracting the sum over all 3^(n−1)-th roots from the sum over all 3^n-th roots. For n≥2 and 0≤k<d the only nonzero values are c₀=1 and c_(d/3)=c_(2d/3)=−1/2; use that the order of 2 modulo 3^j is 2·3^(j−1). For n=1, c₀=1 and c₁=−1/2. Expanding the inverse gives
```
(T−2)⁻¹ = (Σ_(k=0)^(d−1) 2^(d−1−k) T^k)/(1−2^d).
```
Consequently f₁=−1/2, and, with s=2^(d/3), for every n≥2 one has
```
f_n = −s(2s+1)/(4(s²+s+1)).
```
For s>0, the rational function s(2s+1)/(s²+s+1) has positive derivative (s²+4s+1)/(s²+s+1)² and is less than 2. It follows that all f_n are pairwise distinct.

## The extent of the extension obstruction

For p≠n the unframed C-modules V_n,V_p are derived-perpendicular. Consequently Ext¹_A(E_n,Q_p) is the frame connecting line Hom_D(H,RV_p)≅k from the diagram resolution. Its nonzero member is a short exact sequence whose coefficient extension splits, with a nonzero off-diagonal map from the source frame to RV_p. On pulling it back along a map D₀→E_n with frame (1,f_n), one obtains the connecting class of the vector (1,f_n) in Hom_D(H²,RV_p). A vector here maps to zero precisely if some coefficient map B→V_p restricts to that vector. Its image is exactly the computed line of slope f_p, since the T=1 line in RV_p is the entire space of maps from H. Thus the pullback is nonzero. In particular Ext¹ in the exact structure requiring Hom_A(D₀,−)-surjectivity is zero for every one of these pairs. The same fixed detector works for arbitrarily large n and p. The statement about Ext¹ here refers to the coefficient category.

The detector itself has projective dimension at most one over A. Indeed the map L(H²)→B adjoint to w is injective. At vertex 1 the two generators are independent, and at vertex 2 the six vectors eA₀,xA₀,uA₀,eB₀,xB₀,uB₀ remain independent, by the five distinguishing coordinates in the displayed relations. This gives a short exact sequence
```
0 → (H²,L(H²),unit) → D₀ → (0,B/L(H²)) → 0 .
```
The first term has projective dimension at most one since Kronecker induction to the diagram category is exact and sends projectives to projectives. The second outer term has a projective presentation on the last edge, which is hereditary and has the same vertex-1,2 projectives as C. Induction into the C slot again preserves projectives. Hence Ext²_A(D₀,Q)=0 for every target Q.

For p≠n, the ordinary Ext²_A(E_n,Q_p) is one-dimensional from Ext¹_D(H,RV_p). Every map D₀→E_n pulls that degree-two class back to zero. Thus this detector supplies no corresponding pullback exclusion in degree two. This calculation leaves open whether that class has a representative in the indicated relative exact structure. It gives neither finite opposite regular dimension nor a Gorenstein symmetry counterexample.

## Moving the five generators to vertex zero

A second test puts the five generators at vertex 0 and imposes the identical five linear relations at vertex 1. Denote the resulting full three-layer C-module by B′. Its Kronecker frame starts at eA₀,eB₀ in vertex 1; et=te makes these T=1 frame generators. Maps to the affine orbit modules satisfy the same system and yield exactly the same lines b=f_n a.

There are no second syzygies of the five displayed relations. The degree-two multiplication table embeds in the skew polynomial algebra with e=1,u=xt,tx=x²t, since the eleven distinct normal monomials at degree two are linearly independent. This skew algebra is a domain by the leading t-power argument and the injectivity of x↦x². Thus for multipliers h₁,…,h₅ in span(e,x,t,u), the generator components of a relation dependency give, successively from Y,Z′,Z,A₀,B₀,
```
h₅(t−e)=0,  h₄x=0,  h₃(t−2e)=0,  h₁(t−e)=0,  h₂(t−e)=0
```
after the previous multipliers vanish. All five are zero. The presentation of B′ is therefore 0→P₁⁵→P₀⁵→B′→0. Writing each defect as a vector δ_i at vertex 1 of V_p, arbitrary five defects give an extension of B′ by V_p. On restriction to its two Kronecker frame generators the defects are eδ₁,eδ₂, because (t−e)e=e(t−e). As e is invertible, these may have arbitrary components along the T=1 eigenspace, and gauge changes by (T−1)V_p vanish there. The map Ext¹_C(B′,V_p)→Ext¹_D(H²,RV_p) is surjective. Thus the framed shifted module has Ext²_A((H²,B′,w′),Q_p)=0 by the diagram long exact sequence for every p. It again excludes the pure-frame Ext¹ and leaves the pure-frame Ext² pullback zero.

Moving the same five generators to coefficient level zero and imposing the same five linear relations at level one leaves the displayed line tests on e-invertible targets intact. It also leaves the ordinary degree-two pullbacks zero. Indeed any tuple of degree-one multipliers giving a relation among the five defining rows is zero. Looking successively at Y,Z′,Z,A₀,B₀ gives products by t−e, x, t−2e, t−e, t−e in the skew-polynomial domain, forcing each multiplier to vanish. Hence every assignment of defects of those five relations in a target Vₚ lifts to a coefficient first-extension class (adding coboundaries does not affect its image in frame Ext). The frame at eA₀,eB₀ sees the two defects in the first two rows multiplied by e. Since e acts invertibly, restriction surjects onto the two-dimensional frame Ext¹. The connecting class in Ext² from that frame is therefore zero after the shifted pullback also.
