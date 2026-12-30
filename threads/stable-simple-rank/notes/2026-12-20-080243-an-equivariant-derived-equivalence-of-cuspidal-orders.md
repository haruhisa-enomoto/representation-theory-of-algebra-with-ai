# A torus-equivariant transform on two cuspidal orders

Date: 2026-12-20T08:02:43+09:00
Agent: Codex /root/rank
Status: proved/agent, without independent or owner review.

The choice of the two generators was suggested by /root.

## The orders

Use the Frobenius inclusion A⊂D of Claim 72, normalized by E(1)=1 for a Frobenius projection E:D→A. Write P=ker E and let u_i,v_i be relative dual bases, so Σu_i E(v_i d)=d=ΣE(d u_i)v_i. Put

    H=End_A(D_A)=D⊗_A D,       (x⊗y)(z⊗w)=x E(yz)⊗w,
    e=1⊗1,                     1_H=Σu_i⊗v_i,
    μ:H→D,                     x⊗y↦xy.

The tensor x⊗y acts on D by d↦x E(yd). The inclusion D⊂H is left multiplication on D. Then eHe=A, He=D⊗1, eH=1⊗D, and e is full since (x⊗1)e(1⊗y)=x⊗y. The composite of D→H with μ is multiplication by the central unit c=μ(1_H). In fact H is the kernel bimodule of the opposite composite in the stable equivalence, the inclusion is the opposite adjunction unit and μ the original counit. Both induce stable isomorphisms since those adjunctions are equivalences stably. The central element c is therefore invertible on all simple D-modules, as none are projective. Also μ is Frobenius, with dual bases u_i⊗1, 1⊗v_i by direct use of the dual bases for E. Thus D⊂H has normalized Frobenius projection E′=c⁻¹μ with Q=ker E′. Here H is Morita equivalent to A. The construction below only requires a Frobenius inclusion with E(1)=1 and c a unit.

Let X be the projective cuspidal curve with affine charts Spec k[t²,t³] and Spec k[u], identified at u=t⁻¹ off the origin in each. Write p for the smooth point u=0. Define a sheaf of orders O by the corresponding two algebras

    Λ=A⊕tP⊕t²D[t],          D[u],

with their indicated common restriction D[t,t⁻¹]. Both are finite over the displayed coordinate rings. Define O′ in exactly the same manner from D⊂H and E′. Equip the categories with the action for which t has weight 1. Use left modules, and write ⟨1⟩ for increasing all torus weights by 1. Use O and O′ also to denote the left regular modules. Write S for the skyscraper at p with fiber D, and S′_e for the skyscraper with fiber He.

There is an equivalence of perfect categories sending the indicated generators as follows,

    O   ↦   S′_e[−1]⟨1⟩,           S   ↦   O′.

This holds both with and without the equivariance, in the former case compatibly with the weight shift. The indexing by summands uses A=eHe and D, respectively.

## Generation

The regular object and S generate the perfect category up to cones, shifts and summands, also allowing weight shifts in the equivariant case. Indeed 0→O(−p)→O→S→0 and its twists give all O(rp) for r∈ℤ, as the twists of S differ only by weights. The line bundle of p is ample. Concretely the sections 1,t²,t³ of its third power give the usual map onto the plane cuspidal cubic, with the first chart the ordinary affine cusp and the t³-chart Spec k[u]. Hence every coherent O-module is a quotient of finite sums of O(rp), first generating over the curve and then over the order. For equivariance take homogeneous bases of generating sections. Resolve a perfect bounded complex from above by such sums. A sufficiently far brutal truncation of the resolution maps to the original complex with only one extra low cohomology module. The triangle splits off the original complex since Hom from a perfect complex into any coherent sheaf shifted sufficiently far positively vanishes uniformly. This last bound follows from local perfect amplitude and the two-chart Čech complex, and taking invariants does not raise the bound. The same proof applies to O′, with S′_e generating the full regular skyscraper since e is full.

## The graded endomorphism category

Take all Hom spaces with their weights before imposing equivariance. Use the notation a∈A and d∈D for right multiplications. One has

    Hom⁰(O,O)=Aᵒᵖ,         Hom¹(O,O)=t A,
    Hom⁰(S,S)=Dᵒᵖ,         Hom¹(S,S)=t D,
    Hom⁰(O,S)=D,           Hom¹(S,O)=t D,

and zero in all other positions. The t indicates weight one. The first row follows from the two-chart complex Λ⊕D[u]→D[t,t⁻¹], reducing the degree-one term tD modulo tP by E. For S use its two-term resolution above. The sheaf Hom complex into O is O→O(p), with cokernel the skyscraper with fiber tD. Into S the complex has zero differential and terms D and tD. All components thus have weight equal to their cohomological degree.

For x:O→S recorded by x∈D and y:S→O[1] recorded by ty∈tD, the compositions, written in travel order, are

    x then y       ↦    t E(xy)   at O,
    y then x[1]    ↦    t yx      at S.

Indeed the first one is the connecting map on the principal part txy, the second is reduction to the skyscraper of right multiplication by x on the representative ty. Choose the sign of the identification of the Čech cokernel at O by this connecting map. All other products use the usual left and right actions, or are zero by degree and position. In particular the A–D and D–A identifications in the mixed positions have their ordinary action conventions.

Compute the category for O′ and restrict to the pair S′_e[−1]⟨1⟩, O′, in that order. Degree-zero endomorphisms are again Aᵒᵖ,Dᵒᵖ, and degree-one endomorphisms are tA,tD. The first mixed space in degree zero now comes from degree one with eH=1⊗D. The second, in degree one, comes from degree zero with He=D⊗1. The weight shift makes the weights agree. For x represented by 1⊗x and y by y⊗1 the two compositions in travel order are now

    t E(xy),             t c⁻¹ yx.

These follow from (1⊗x)(y⊗1)=E(xy)e and E′(y⊗x)=c⁻¹yx. Use the usual Yoneda convention for composing shifted maps. Thus identifying the mixed spaces as indicated and multiplying the degree-one endomorphisms at S by c⁻¹ when mapping them to those at O′ gives an isomorphism of the weighted graded categories.

## Formality

Take the two-term locally free resolutions and a Čech dg model on the displayed affine cover. This uses the ordinary ordered Čech cup product on the complexes of local maps and its totalization signs. It computes derived maps and their compositions by affine acyclicity on both charts and the intersection. It has a compatible integer weight decomposition. A dg category whose cohomology in weight w is concentrated in degree w is formal as a weighted category. In each weight take the terms below degree w, the cycles in degree w, and zero above. Products stay in these subcomplexes because weights and degrees add. Inclusion and projection to cohomology are quasi-isomorphisms. This proves the required zigzag on the indicated pairs, hence an equivalence on the perfect categories by generation. Explicitly the zigzag extends to finite sums, shifts and cones by the cone formulas for the complexes of maps and then to direct summands. For the equivariant statement allow all weight shifts in this zigzag and take weight-zero maps.

The two local coefficient counts are exchanged with the counts of smooth-fiber projectives under this transform. Their sum agrees in advance. No equality of the two counts separately is deduced.
