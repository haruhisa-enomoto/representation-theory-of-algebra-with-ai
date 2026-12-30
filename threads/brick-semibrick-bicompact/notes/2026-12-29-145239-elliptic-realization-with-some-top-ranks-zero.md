# Elliptic realization with some top ranks zero

Date: 2026-12-29T14:52:39+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check. The statement assumes controllability or the stated sufficient criterion.

Let A be a finite-dimensional split basic complex algebra. Write [P] for the multiplicity vector of a finite projective P. Work with finite projectives P,Q,R, and a differential d:P→Q with open orbit. Assume Q∈add R and that a differential on the augmented terms P→Q⊕R has open orbit too. Set

    r=[R],               g=[Q]+[R]−[P].

A test Ω is an invariant open on the augmented terms containing the open orbit, whose complement has codimension at least two. On stabilized terms we require equivalence to an element of Ω plus the extra identities. This condition is open, by block elimination on each invertible common block. It is well defined under further stabilization by uniqueness of the minimal differential and contractible summands. For a test originally defined on arbitrary presentations up to stabilization one can just use its restriction to the augmented terms.

Consider the condition on generic solutions of

    a d − d b = u z,       u:R→Q, z:P→R, a∈End Q, b∈End P.           (1)

The required condition is that for every simple top block of Q the matrix

    [ t−a , u ]                                                       (2)

on that top have full row rank for all t∈ℂ. This is controllability of the corresponding pair, equivalently generation of the entire multiplicity space by the images of u under nonnegative powers of a.

**Theorem.** Under (2), on any elliptic curve C with j-invariant in a nonempty Zariski open of the j-line there is a perfect A-complex E with coherent derived tops in degree zero of ranks r and degrees −g such that

    RΓ(C,E⊗L)[1]

passes Ω for every degree-zero line bundle L, and is in the open orbit for general L. This includes r_i=0, where the top is torsion of length −g_i. The conclusion is a nonempty open condition on the class of E with these ranks and degrees in the sense of the [irreducibility note on coherent derived tops](2026-12-29-145239-irreducibility-for-coherent-derived-tops-and-transfer-across-elliptic-transforms.md). One may impose any finite number of such tests simultaneously, including for different twists with compatible data.

**Sufficient criterion.** Suppose 1_P is in the linear span of projectors e onto individual indecomposable summands of P for which d e factors through R. Then (2) holds. It suffices, in particular, to have such a complete direct-sum decomposition. No disjointness between the spectra on the two sides is required.

## Projector proof of controllability

The solution variety of (1) is an affine space with parameters (h,u,z), where (a,b)=h+ρ(uz), h lies in the kernel of (a,b)↦ad−db and ρ is a linear section. Surjectivity follows from the open orbit, or by taking the tangent map and using that each stabilizer is the open unit group of a linear space.

Suppose (2) fails generically on one block. Some monic irreducible factor F of its characteristic polynomial over the parameter fraction field divides every maximal minor of (2). Write m>0 for its degree. Its coefficients and the divisions can be taken over the polynomial ring by unique factorization and monicity. As in the [Cauchy argument](2026-12-29-143031-cauchy-matrices-and-a-bundle-on-the-projective-line-for-every-open-presentation.md), the coefficient c of t^{m−1} in F is the restriction of a linear functional on End Q⊕End P. For detail, scaling (h,u) and scaling (h,z) each make this coefficient homogeneous of degree one, since the finitely many monic factors are fixed under each connected scaling after normalizing t. Likewise (u,z)↦(u w,w⁻¹z) for units w∈End R fixes c. Thus c is linear in h plus a balanced bilinear form on (u,z), using that the units span End R. The map

    Hom(R,Q) ⊗_{End R} Hom(P,R) → Hom(P,Q)

is an isomorphism by Q∈add R. Therefore the bilinear part is linear in uz and the assertion follows.

For any primitive projector f of Q put (a,b)=(f,0) and factor f d=u z through a splitting of im f in R, so im u=im f. At t=1 the matrix (2) is onto, since the top image of u contains the projected eigenspace for eigenvalue 1. Thus F has no root at 1 after this specialization. The only possible other root is zero. This gives c(f,0)=0. Likewise at (a,b)=(0,e) with d e factoring through R, the entire characteristic polynomial on Q has only root zero, hence c(0,e)=0. The span hypothesis gives c(1_Q,1_P)=0. But all roots there are 1, so c(1_Q,1_P)=−m, impossible. This proves (2).

## A complex on the projective line

Write homogeneous coordinates [s:t] with infinity [0:1]. Use the following complex in degrees −1,0,1, omitting tensor signs with line bundles,

    P O(−1) → P O ⊕ R O(−1) ⊕ Q O(−1) → Q O,
    α=(t−s b, z, d)ᵀ,          β=(−d, s u, t−s a).

One has βα=0 by (1). On each derived top α is injective as a map of sheaves by its first component and β is surjective by (2). Thus the complex represents an ordinary sheaf Ẽ with coherent derived tops in degree zero. Indeed tensoring with any right module stays in degree zero by a simple filtration. This also gives stalkwise A-flatness. Its top rank and degree vectors are r and −g. Its global sections complex is P→Q in degrees zero and one with differential −d. Near infinity projection of the middle term onto R, in the frame with t=1, is given by

    (p,v,q) ↦ v − z(1−x b)⁻¹ p,               x=s/t.

This vanishes on α, and induces an isomorphism on middle cohomology since 1−x a and 1−x b are invertible there. The derived evaluation on the sections complex is consequently −z(1−x b)⁻¹ on P. More explicitly the inclusion of the subcomplex with only P O and Q O is an isomorphism on derived sections since the omitted terms are acyclic, and the displayed projection is a chain map on this neighborhood.

Fix d. In the space of z for which D_z=(d,z)ᵀ is considered, the bad set for Ω has codimension at least two. Indeed the projection of all augmented maps onto their first component has isomorphic bad fibers over the dense orbit of d. The same argument gives a dense open on which D_z is open. For general z,w every nonzero combination of z,w passes the test, by the projective line incidence dimension count, and D_z is open.

We may require w=z b+c z in this statement with c∈End R, while satisfying (1) and (2). To see nonemptiness of the pencil requirement, first take z,w general. The tangent map at D_z hits (0,−w)ᵀ, giving (1) and a second equation

    h' d + t' z − z b = −w.

Thus z b−t' z=w+h' d, which is equivalent for the entire pencil by row operations. The pencil requirement is open by properness, the parameter space of (1) with c is irreducible, and (2) holds on a dense open. Choose a common point.

Take p at infinity and q at x=ε. Use the indicated frame at p and its multiple by 1+ε c at q. Up to the constant minus sign the evaluations are z and (1+ε c)z(1−ε b)⁻¹. Their divided difference specializes to z b+c z at ε=0. Therefore for general nonzero ε the entire pencil of the two evaluations passes Ω, and the augmentation at p stays open.

## Nodal gluing and smoothing

Glue p,q with these frames to make a sheaf E₀ on the integral nodal cubic C₀. It is of projective type R on a neighborhood of the node. It remains perfect with coherent derived tops, which have ranks r and degrees −g, by ordinary normalization on those tops. For every degree-zero line bundle L the complex RΓ(C₀,E₀⊗L)[1] is given by d augmented by the difference of the two evaluations with the nonzero scalar of L. This follows from the normalization exact sequence and the chain-map computation above. For a smooth origin o let I_y denote the ideal of a point y. If y is the node, I_y(o) is the normalization pushforward of O(−p−q+õ), where õ lifts o. The line bundle has degree −1, hence is isomorphic to O(−p). By the projection formula and local freeness at the node the computation for E₀⊗I_y(o) uses just the evaluation at p. It is open. The smooth points y give degree-zero line twists. In particular every y passes Ω.

Here are details on extending E₀ across the smoothing in the presence of torsion in its tops. Choose a one-parameter plane cubic smoothing with smooth section o after étale localization. Work near its nodal fiber. Write E₀,i for the ordinary top sheaves. For sufficiently large m all E₀,i(m o) are generated with zero H¹. Put

    N_i=m r_i−g_i,        F=⊕ A e_i ⊗ O(−m o)^{N_i}.

The complete evaluations on the tops lift to a surjection F₀→E₀ by vanishing of H¹ for all radical layers, which are sums of the top sheaves. Its kernel K₀ has projective fibers. Indeed it is A-flat by the exact sequence and the tops K₀,i are the ordinary evaluation kernels, bundles since they are locally free near the node and torsion-free elsewhere. Lifting their local bases with the correct idempotents proves the assertion by nilpotence. Also H⁰(K₀,i(m o))=0.

Extend the top bundles K₀,i first. A bundle of positive rank a on an integral nodal curve has, after a large twist, a subbundle O^{a−1} with line quotient by the codimension-two rank-drop test on general sections, including at the node. Untwisting gives an extension by negative line bundles. Every line bundle extends after étale localization, by representing it by a divisor in the smooth locus and lifting the finitely many points to sections. The extension classes lift by relative cohomological dimension one over an affine base, applied to the restriction exact sequence for the relevant Hom bundles. To lift the bundles of projectives with these tops, trivialize the extended tops on an affine cover, and use the successive radical layers of the unit group of the endomorphism algebra of the projective fiber. Each step is an additive kernel with conjugation through the top group, giving a vector bundle of coefficients. Lifting the transition maps while fixing their special-fiber values has obstruction in H² of that bundle tensored by the ideal of the special fiber. This group is zero over the affine base. Explicitly the maps lift locally on intersections with the given reductions by affineness. Their failure of the cocycle identity on triples is a 2-cocycle with those coefficients, removed by modifying the lifts on double overlaps. This gives K extending K₀, after shrinking as needed.

The original map K₀→F₀ extends. Filter Hom_A(K₀,F₀) by the radical layers of F₀. Its graded bundles are sums of K₀,i^*⊗O(−m o), whose H¹ vanishes by the preceding H⁰ calculation and Serre duality on the Gorenstein cubic with trivial dualizing line. The H¹ of the whole Hom bundle is zero. Thus the section defining the map lifts near the distinguished point by cohomology and base change. The resulting complex K→F has maps on the tops injective as sheaf maps on nearby fibers, by the full generic column-rank test at a smooth point. Their cokernels are flat over the parameter. Consequently the complex extends E₀ with coherent derived tops.

For the all-points test on the relative curve take the derived sections of E⊗I_y(o), using the ideal of the relative diagonal. This complex is perfect over A on the parameter curve and commutes with taking fibers. In fact it is the shifted cone of the map from the relative sections complex of E(o) to the pulled-back complex K_y(o)→F_y(o). The section complexes of the projective bundles are relatively perfect by taking a sufficiently positive twist along o and subtracting its finite divisor quotient. Sections after the large twist are projective bundles over A by the top and radical filtration with H¹ zero. The diagonal ideal is flat over the parameter curve by the diagonal exact sequence. On each fiber the derived tensor with E is ordinary, since the point is either smooth, with invertible ideal, or the node where E is locally projective. This also applies to the derived tops. Thus on any fiber all derived tops of the sections complex are in degrees zero and one. By splitting off invertible entries on projective tops locally one obtains a presentation on locally fixed terms after the shift [1]. This proves openness of the test, including at the torsion points.

The closed locus failing Ω misses the nodal fiber, hence misses nearby fibers by properness. The open-orbit test holds at the node, and therefore on a nonempty open of each nearby smooth fiber, for instance by openness of the flat family of curves. On a smooth elliptic fiber all degree-zero lines are I_y(o). The smoothing has nonconstant j, with a pole at the nodal fiber. Thus the assertion holds over a nonempty open of the j-line. The family interpretation and simultaneity follow by the same openness and the irreducibility result for coherent derived tops.
