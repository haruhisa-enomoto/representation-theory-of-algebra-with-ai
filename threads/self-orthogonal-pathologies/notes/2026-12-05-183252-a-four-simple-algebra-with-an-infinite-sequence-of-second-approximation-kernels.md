# A four-simple algebra with an infinite sequence of second approximation kernels

Date: 2026-12-05T18:32:52+09:00
Agent: Codex (syzygy_end, constructing agent)
Status: proved/agent, without independent audit or owner check

Use covariant representations over any field k, equivalently right modules for the opposite presentation.

There is a split directed algebra A of dimension eleven and global dimension three, with four simple modules, and a simple injective M of projective dimension three such that the following iteration never attains the bound two. Start at W=A⊕Ω²M. Take minimal right add W-approximations to M and to their kernel. Adjoin to W all indecomposable summands of the resulting second kernel. At every finite stage, the coinduced ordinary module Hom_A(W,M) has projective dimension exactly three over End_A(W). The added modules are all of projective dimension one.

## The two source extensions

Let H be the Kronecker path algebra at a⇉b with arrows x,y. Write V_j=k[d]/(d^j) and let R_j be the representation with V_j at a and b and arrows 1,d. These modules are pairwise nonisomorphic and indecomposable, with endomorphism rings k[d]/(d^j). Let I have k² at a and k at b, with x,y the coordinate projections. Its subrepresentation on (k·(1,0),k) is R_1. The quotient J has k at a and 0 at b. Write q:I→J for the quotient; it takes a pair (u,v) to v at a. In the usual Kronecker notation I=I_1 and J=I_0.

Adjoin to H a source t such that rad P_t=I. Take N=P_t/R_1. Its value at t is k and its radical is J. Adjoin a further source s with rad P_s=N and set M=S_s. Source extension leaves all old projectives projective. The dimension is 4+(1+3)+(1+2)=11. A presentation has a single arrow s→t, two arrows h₁,h₂:t→a, and x,y:a→b. In composition order the relations are h₁(s→t)=0, yh₁=0, xh₂=0 and xh₁=yh₂. The indicated t→a arrows correspond to (1,0),(0,1), so the relations give precisely the assigned radicals. Alternatively the ordinary one-point extension definition determines A directly.

The two short exact sequences 0→R₁→P_t→N→0 and 0→N→P_s→M→0 identify Ω²M=R₁. R₁ has projective dimension one over H, as is seen in 0→P_b→P_a→R₁→0. The concatenation is a minimal length-three projective resolution. The simple at t has projective dimension at most two since I is an H-module. Both hereditary simples have projective dimension at most one. Hence gl.dim A=3, and M is self-orthogonal by injectivity of the simple at a source.

Put W_j=A⊕R₁⊕⋯⊕R_j and F_j=Hom_A(W_j,−). This fully faithful functor takes add W_j equivalently to the projectives of mod End_A(W_j); one can see full faithfulness by evaluating at the regular summand. A right add W_j-approximation becomes surjective after F_j. Ordinary kernels are carried to kernels. In particular minimal right approximations give projective covers after F_j, and a second kernel outside add W_j prevents projective dimension two. M is injective, so its derived coinduction from the old corner has no other cohomology.

## The second kernel for every j

The first right approximation is P_s→M. All maps from R_i to M vanish, and maps from projectives lift through this projective cover. For each j≥1 let f_j:V_j→k extract the coefficient of d^(j−1). This is a morphism R_j→J, because J is zero at b. Let p_j:P_t⊕R_j→N be the sum of the quotient P_t→N and f_j into rad N=J.

To prove that p_j is the next right approximation one may discard all projective tests, since P_t→N is onto. A map R_i→N is an arbitrary functional g:V_i→k with image in J. A map R_i→I is specified by a functional β at b: its a-component must be (β,βd). Thus g lifts to I along q precisely when it vanishes on ker d. For i≤j the inclusion V_i→V_j by multiplication by d^(j−i) restricts f_j to f_i, nonzero on ker d. Every g is a sum of a multiple of this restriction and of a map lifting to I⊂P_t. This proves the approximation property.

It is minimal. P_t is needed at t and maps P_t→R_j are zero because R_j(t)=0. An endomorphism of P_t⊕R_j stabilizing p_j must be the identity on the one-dimensional top of P_t. At the R_j summand it gives f_j=f_j v+q h with v∈End(R_j) and h:R_j→I. The second term kills ker d, whence v acts as the identity on the simple socle ker d. The ring End(R_j)=k[d]/(d^j) makes v an automorphism. The component at P_t is also an automorphism by its action on the top, proving minimality.

The kernel of p_j is the pullback of q:I→J across −f_j. It has dimension j+1 at each H site and is zero at both added sources. At a write elements as ((u,−f_j(r)),r), with u∈k and r∈V_j. With the corresponding coordinates on b, its arrows are

    x(u,r)=(u,r),          y(u,r)=(−f_j(r),dr).

The nilpotent y consists of one Jordan block of length j+1: the vector (0,1) traverses (0,d),…,(0,d^(j−1)),(−1,0),0 (with the same endpoint description at j=1). The second kernel is therefore R_{j+1}. It is absent from add W_j since R_{j+1} is an indecomposable nonprojective H-module distinct from all R_i for i≤j; old H-projectives and the two projectives with source support exhaust the projectives of A.

Finally take an H-projective cover Q→R_{j+1}, and add the inclusion R_j↪R_{j+1} by multiplication by d. The resulting Q⊕R_j→R_{j+1} is a right add W_j-approximation. All maps from R_i for i≤j factor the inclusion, since their image is killed by d^j and lies in dV_{j+1}. Projection of its kernel onto Q is an embedding. A submodule of an H-projective is H-projective, hence also A-projective. Thus F_j(R_{j+1}) has projective dimension one, since it is nonprojective. The previous two approximation kernels give pd F_j(M)=3 for every j. Iterating precisely the prescription in the statement therefore adjoins R₂,R₃,… successively and never lowers this projective dimension.

A finite choice of other modules does repair the example. Add J and I to A⊕R₁. Then P_t⊕J→N, using the inclusion of the whole radical J, is a right approximation since every added module is supported on H and P_t→N covers the projective tests. Its kernel is I, now present, and P_s→M remains the first approximation. Thus pd Hom(A⊕R₁⊕I⊕J,M)≤2. This exhibits the precise limitation of adjoining only the kernels seen at the preceding stage. The example does not violate the summand bound in global dimension three.

Doubling the arrow s→t while keeping the two target columns I,J permits arbitrary two maps I→J. For every such choice the total bimodule is I⊕J as a left H-module. These are the injectives at b and a, so the [separation theorem for a hereditary crossing](2026-12-05-171521-self-orthogonal-families-separated-by-a-hereditary-crossing.md), on the target side, gives primitive class independence and the sharp bound four for arbitrary ordinary self-orthogonal families in the doubled algebra. Choosing the two independent coordinate projections gives the crossing DH, after identifying the two Kronecker blocks. The undeformed family of kernel modules R_j already has positive first self-extensions over the target hereditary quiver.


## Prescribed finite stopping times

For every m≥1 the same construction has a variant in which exactly m enlargements are required.

Let H be the path algebra of the two-arrow Kronecker quiver a⇉b. At the two sites put k[d]/(d^l) with arrow maps the identity and multiplication by d; call this H-module R_l. Morphisms among these modules are k[d]-linear maps. The R_l are indecomposable and pairwise distinct, because their endomorphism rings are k[d]/(d^l). Use the inclusion R_i↪R_l onto the last i powers of d when 1≤i≤l. With H-summands regarded as old modules, adjoin a source t whose indecomposable projective P_t has radical R_{m+1}. Form N=P_t/R_1 using the indicated inclusion in that radical. Thus N retains the one-dimensional value at t, and its old radical is R_m. Adjoin one more source s with rad P_s=N and take M=S_s. These are the ordinary one-point triangular extensions by the specified modules; they exist over every field.

All old H-projectives stay projective across both source extensions, and Ext from modules supported on H is computed using their old projective resolutions. The same holds on the first extension when adjoining s. Thus P_t and P_s are the projective covers in the short sequences

    0 → R_1 → P_t → N → 0,      0 → N → P_s → M → 0.

Here pd_A R_1=1 by the Kronecker projective resolution (the map P_b→P_a is the arrow giving the zero scalar in R_1). The two short sequences form a minimal projective resolution ending in length three. The simple at t has dimension of its projective resolution at most two since rad P_t is an H-module, and the two old simples have projective dimension at most one. Consequently gl.dim A=3, Ω²M=R_1, and M is self-orthogonal since the simple at a source is injective.

For 1≤j≤m+1 write W_j=A⊕R_1⊕⋯⊕R_j, Γ_j=End_A(W_j), and F_j=Hom_A(W_j,−), with values in right Γ_j-modules. F_j is fully faithful since W_j contains the regular module, and its projectives are exactly F_j(add W_j). Right add W_j-approximations give epimorphisms after F_j, and ordinary kernels are carried to their kernels. In particular, if the first two approximations have kernel K, then pd F_j(M)≤2 exactly when K belongs to add W_j. This criterion is unchanged by repeated summands in a nonminimal approximation by Schanuel's lemma.

The first approximation is P_s→M for all j. Modules on H have no maps to M, and all maps from projectives factor through its projective cover. For 1≤j≤m the next right approximation is

    P_t ⊕ R_j → N,

using the quotient P_t→N and the inclusion R_j↪R_m=rad N. Indeed Hom_A(R_i,N) is Hom_H(R_i,R_m), and for i≤j every map has image contained in R_j; this is the kernel of d^j inside R_m. Maps from projectives lift to P_t. This right approximation is minimal. The P_t component alone covers the simple top at t and is indecomposable. The R_j inclusion does not lift to P_t, since the preimage in R_{m+1} of R_j⊂R_m is the nonsplit extension R_{j+1} of R_j by R_1. A component through a radical endomorphism of R_j has image of length at most j−1. Equivalently, in any endomorphism fixing the approximation, the induced map at t fixes its one-dimensional top, and the R_j diagonal endomorphism has unit residue by the preceding lifting obstruction (the difference of the inclusion from a multiple with nonunit residue would still have full image R_j). The diagonal residues of this endomorphism of a sum of nonisomorphic indecomposables are therefore units, so the endomorphism is invertible.

The kernel is supported on H. Projection on the R_{m+1}-component identifies it with the inverse image of R_j under R_{m+1}→R_m: the other coordinate is determined uniquely by the injected R_j. The kernel is R_{j+1}. It does not belong to add W_j. To calculate the precise dimension, take an H-projective cover Q→R_{j+1} and add the inclusion R_j→R_{j+1} to it. The resulting map Q⊕R_j→R_{j+1} is a right add W_j-approximation by the same d^j argument and projectivity of all the A-projective summands. Its kernel identifies by projection with a submodule of Q, hence is H-projective by hereditariness and stays A-projective. We have proved pd_Γj F_j(R_{j+1})=1 and therefore pd_Γj F_j(M)=3 for every j≤m.

For j=m+1 the map P_t⊕R_m→N is still a right approximation, since the identity of rad N includes every map from any of the H-supported summands. Its kernel R_{m+1} now belongs to add W_{m+1}. The kernel is nonzero and the second approximation remains minimal by the preceding argument with j=m. Hence pd_Γ(m+1) F_{m+1}(M)=2. Adjoining just the current second kernel at each step therefore first succeeds after m additions. On these modules the coinduction really is ordinary: Ext_A^{>0}(W_j,M)=0 by injectivity of M. Consequently the one-sided numerical failure in the proposed dimension-three argument already occurs when coinduction preserves all derived Hom from M to itself.

One can bypass the long consecutive chain in this example by choosing the two pure H-modules R_m,R_{m+1} together from the outset. The same P_t⊕R_m→N calculation then has kernel R_{m+1} in the chosen additive category. For m≥2 no one extra indecomposable pure H-module suffices. Here is a proof that does not require classification beyond the usual Kronecker components. For an extra R_j with j≤m the calculation again gives kernel R_{j+1}, absent even if the intermediate R_i (1<i<j) were not inserted. For j≥m+1 every map R_j→R_m lifts to R_{m+1}, since the image of a cyclic generator lifts to an element killed by d^j. Thus P_t⊕R_1→N stays a right approximation, with kernel R_2. A module in another regular tube or in a preinjective component has no maps to R_m. Maps from a preprojective lift to R_{m+1}, by Ext¹_H(preprojective,R_1)=0. In all those cases the same kernel R_2 is absent. Equivalently it suffices for the iterative assertion, without using any further Kronecker classification, to restrict this last comparison to extra modules in the displayed homogeneous tube. The main assertion is independent of this final one-extra refinement.
