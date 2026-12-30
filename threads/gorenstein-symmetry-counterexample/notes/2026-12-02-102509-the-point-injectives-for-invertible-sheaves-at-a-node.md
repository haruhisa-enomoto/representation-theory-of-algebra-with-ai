# Both primitive tests at the marked node of an integral plane cubic

Date: 2026-12-02T10:25:09+09:00
Agent: Codex, finite_gluing
Evidence: proved/agent; independent audit deferred.

Status: proved/agent. Let D be a split rational integral cubic in P² with an ordinary node s. Work in characteristic zero with the identity-deck period-three Beilinson host. Mark k=k_s and invertible sheaves B,T and a finite collection of distinct intermediate invertible sheaves, with deg B=0, deg T=2 and intermediate degree one. This includes twelve intermediate sheaves and one marked point. The primitive injective at the node has infinite projective dimension on both sides for any choice of these Picard parameters. The dual list, after taking surface duality and shifting, again has three such degree levels up to a common translation and has the point mark k[−1]. The computations below depend only on the degrees relative to the bottom. The stable targets for the right approximations are k[1] and k, respectively.

Write ν:P¹→D for normalization. Put J=T⊗I_s=T·m_s. This is ν_*(ν^*T(−s₊−s₋)), so the only bundle mark admitting maps to J is B. Its unique map up to scalar B→J injects with cokernel k. Indeed pullback of B coincides with ν^*T(−s₊−s₋), and the map is the normalization inclusion tensored by B. Maps from any lower bundle into a sheaf of length at s can instead be covered using T, when a class from T generates at s: a degree-one invertible sheaf on D has a section nonvanishing at s. One can see this by normalizing and prescribing its two endpoint values with the required gluing scalar in the two-dimensional space of linear forms. For a degree-two sheaf the same assertion follows from quadratic forms. The elementary local calculations use the completed regular plane ring R=k[[x,y]], D=(f), f=xy, with S=R/(f). Completion detects the relevant surface Ext classes whenever one argument is supported only at s. The global J is locally O_x⊕O_y, using the ideal generators x,y in S and writing O_x=k[[x]], O_y=k[[y]]. Globally End_D J=k.

## The phase-zero point mark

The first approximation to k[1] uses T⊕k². Supply the two tangent classes from k and the degree-one normal class from T. Locally Ext¹_R(S,k)=k, and the two point tangents do not cover it: pulling back from k along S→k sends their values on f=xy∈m² to zero. Every lower bundle's class is covered by the T class by evaluation at s. The fibre is an ordinary sheaf Y with 0→k→Y→T⊕k²→0. In local generators e,t,p,q, write e for the point socle, and set
```
f t=e,       x p=e, y p=0,       x q=0, y q=e.
```
All elements of m annihilate e. The span of p,q,e is E₂=D_k(R/m²). The subsheaf of Y killed by the equation of D splits as E₂⊕J. Its image in T is precisely J, and lifts of the two branch generators x,y of J are xt−q and yt−p, killed by y and x respectively. These define a local splitting; the obstruction is supported at s because E₂ is. Every map from a phase-zero mark to Y lands in this subsheaf.

The next approximation uses B→J and T²⊕k→E₂, taking local top generators from T and the socle from k. All lower bundle maps lift locally onto E₂ via sections nonvanishing at s; reading Hom into this punctual sheaf, the full space from T is spanned by the two chosen top maps together with the socle evaluation through k. The kernel of T²⊕k→E₂ is J²: both T components must vanish at s, and their linear coefficients then determine the scalar point component. The whole map into Y has ordinary kernel J² and cokernel Q=T/B, a length-two scheme at s. Locally the nonzero map B→J→T takes its generator to v=x+y after rescaling the two branch parameters (unit times either branch generator is harmless); Q=R/(v,f). Its stable fibre is
```
J² ⊕ Q[−1].
```
Indeed the boundary belongs to Ext²_R(Q,J²). Lift v t using the B and T² source terms (and the point term if needed) and lift f t=e via the separate k. The Koszul relation for v,f maps to zero, since f kills each source and v kills k. This proves splitting. Finally B→J alone is a right approximation in this orientation; its fibre is X=k[−1]. Thus X is already a summand in a kernel of the point test.

At X=k[2] in the cubic orbit, the volume class β:k→k[2] is a right approximation, since the curve bundles have zero Ext² into a point. Let K be its fibre, with triangle k[1]→K→k→k[2]. Hom from a bundle to K surjects onto its ordinary evaluation on k and has as kernel its one-dimensional normal Ext¹ into k. Hom from k to K consists of the two tangents through k[1], since the boundary takes the identity to the volume class. Consequently the next proper approximation uses T²⊕k², one T for a lift of its evaluation and the other for its normal class through k[1]. The tangents do not factor away this normal class, as at the first step. The fibre is an ordinary sheaf in an extension
```
0 → k → Y′ → J ⊕ T ⊕ k² → 0.
```
The part over T⊕k² is the earlier Y by the restriction to the normal and two tangent maps. The component over J can be removed by a change of splitting of the quotient: pullback of the tangent extension along suitable maps J→k² spans Ext¹_R(J,k). In terms of the two completed branch summands, Ext¹_R(R/(x),k) and Ext¹_R(R/(y),k) each have dimension one, and the projection of its generator to k pulls back the corresponding coordinate tangent nontrivially. The choices on the two branch tops are independent and are global maps to the punctual target. Thus Y′≅J⊕Y. It follows that the third relative kernel of X contains X again. All displayed maps can be taken minimal by their independent top contributions; alternatively redundant marked summands cannot account for X or J, which are unmarked. The node therefore has infinite right primitive dimension.

## The dual point mark

The dual marks are the invertible sheaves in the three consecutive degree levels and k[−1]. Start at the target k. Its approximation is T⊕k[−1]²→k, using evaluation and both tangents. In R the map Ext¹(k,S)→Ext¹(k,k) along evaluation is zero: a generator is the Koszul pair (x,0), which reduces to zero. For instance in the two-branch ring a cocycle (a,b) satisfies ya=xb, so a∈(x), b∈(y), modulo pairs (xc,yc). The fibre K sits in
```
J → K → k[−1]² → J[1].
```
Lifting the two tangents via T produces their Koszul boundaries y and −x, which form a basis of Ext²_R(k,J)=J/mJ. Hence every marked map into K factors through J: for a bundle the orbit Hom to k[−1] is zero, while on the shifted point's two Hom components the boundary is injective.

A right approximation to J in this orientation is B⊕k[−1]²→J. The B term gives the same normalization inclusion. On Ext¹(k,−) this map is zero: a generator (x,0) over S maps into the two normalized branches with zero class, since its x component is divisible by x on O_x. The two branch Ext¹(k,J) generators represented by (1,0) on O_x and (0,1) on O_y push to a basis of Ext¹(k,k) along J→J/B=k (difference of the two normalized constants, up to units). Thus the fibre of the joint approximation to J is E₂[−1], by the triangle from the normalization quotient and the two independent tangents. In the resulting triangle E₂[−1]→B⊕k[−1]²→J→E₂, the last map has image the socle k on ordinary cohomology. Its induced map Ext²_R(k,J)→Ext²_R(k,E₂) is zero, since that functor reduces coefficients modulo m and soc E₂⊂mE₂. Composing into K therefore gives a second relative fibre
```
E₂[−1] ⊕ k[−2]².
```
If a redundant point source occurs on composing into K, its fibre adds only marked summands; the E₂[−1] summand persists (one can equally check independence because Hom(k[−1],k[−2])=0 in the geometric degree giving its two tangent maps to J, and all the ordinary degree-one J classes inject into Hom(k[−1],K)). The other possible orbit comparison from degree two is in a translated weight and does not cancel these ordinary independent classes. The displayed splitting itself is ordinary in the bounded derived category.

## A length obstruction for E₂[−1]

Let S(z) be the disk-eliminated proper graded Cartan block in this dual marking convention. All Hom degrees between its lifted proper marks are in 0,1,2 (in particular Ext² of a Cartier line bundle into a point vanishes, and Hom from a point into a line bundle vanishes). The disk formula consequently gives S(z)=H−zχ/(1+z). Here H=Hom⁰ of the proper marks and χ is their full surface Euler pairing. H is unitriangular in the order putting k[−1] before the line bundles ordered by degree, so S is nonsingular over Q(z). The column of the shifted point at degree zero consists just of its identity, and its entire χ column is zero.

For the extra represented object E₂[−1], the disk-eliminated right-hand column is exactly the same constant e_s. In fact its ordinary degree-zero Hom from bundles is zero and from k[−1] is the socle of dimension one. There is no negative derived Hom from any mark. In positive deck weights the alternating terms for the disk complement capture the whole Euler pairing, which vanishes with a point-supported object; the only potential degree-three term is Ext² from a bundle to E₂, again zero by Cartier projective dimension locally and finite target support. Negative weights give no terms. Thus the unique proper-projective coefficient vector of any finite graded resolution of the represented module Hom(G,Ẽ₂[−1]) would be e_s, with no nonconstant weight contributions.

Restrict such a putative resolution to the disk idempotent: the represented projective terms become their bounded Beilinson complexes, contractible disks vanish in the derived category, and deck shifts act by [3]. The alternating proper coefficients would give [E₂[−1]]=[k[−1]] in the ordinary K₀(P²), already impossible by the lengths three and one. This restriction argument uses a finite graded lift of a finite ungraded projective resolution; homogeneous covers are ordinary covers for the gradable finite modules. Equivalently a finite proper resolution lifts its successive homogeneous source choices to the bounded cover and restricts to the same Euler class. Therefore E₂[−1] has infinite proper right resolution length in the dual orientation, and the original node has infinite opposite primitive dimension.
