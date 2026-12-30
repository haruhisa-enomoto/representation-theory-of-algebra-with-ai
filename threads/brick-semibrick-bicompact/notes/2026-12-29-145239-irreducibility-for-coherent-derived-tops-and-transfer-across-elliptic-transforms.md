# Irreducibility for coherent derived tops and transfer across elliptic transforms

Date: 2026-12-29T14:52:39+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Fix an algebraically closed field and a smooth projective elliptic curve C with origin o. Let A be a split basic finite-dimensional algebra. For a perfect complex X over A⊗O_C write X_i for the i-th component of

    (A/rad A) ⊗_A^L X.

These are the derived simple tops, with cohomological indexing. In a family over a finite-type base S use the analogous relative definition on C×S. Denote by M_A(r,d) the class of perfect X for which every X_i is a coherent sheaf in degree zero of specified rank r_i and degree d_i. Ranks are nonnegative, and for r_i zero one requires d_i≥0. Torsion is allowed in every top. We consider isomorphism-invariant properties open in algebraic families.

## Statements

* The class M_A(r,d) is nonempty and irreducible in the following precise sense. Any finite collection of its objects occurs in a single algebraic family over an irreducible base. In particular any finite collection of nonempty open conditions can be satisfied simultaneously.
* In a general member, every top of positive rank is a bundle. Every top of rank zero is a direct sum of distinct skyscraper sheaves at d_i points. These finite supports can be chosen disjoint also between different vertices.
* In a family of perfect complexes the condition that the derived tops of the fibers be coherent in degree zero is open. The ranks and degrees are locally constant there. On this locus the top sheaves and the original sheaf are flat over the parameter base.
* Consequently an invertible family-compatible transform carrying one object of M_A(r,d) to an object of M_B(r',d') transfers general objects in both directions, whenever it and its inverse take perfect families to perfect families and commute with change of parameter. This applies to compositions of derived tilting equivalences given by two-sided tilting complexes, shifts, line bundle twists and the elliptic transform described below. One needs only **one** simultaneous instance of the two top conditions.

## Ordinary sheaves and openness

Put J=rad A. For X with coherent derived tops in degree zero, Y⊗_A^L X is coherent in degree zero for *every* finite right A-module Y. This follows by simple filtrations and triangles. Taking Y=A, we find X is an ordinary coherent A-sheaf M. It is flat over A on every stalk by vanishing of higher Tor against all finite right modules. In particular the top sheaves are its ordinary tops M_i, and the layers J^p M/J^{p+1} M are sums of the M_i with multiplicity spaces (J^p/J^{p+1}) e_i. If all M_i are vector bundles, M is locally a sum of the projectives A e_i tensored with O. Indeed lift local top bases to produce a homomorphism from the prescribed projective bundle. It is surjective by nilpotence and then injective by applying the exact top test and nilpotence to its kernel.

For openness let Y be any of the perfect top complexes on C×S. Suppose its restriction to C×{s} is a sheaf in degree zero. The derived fibers at points of that curve have amplitude in [−1,0], since the curve is nonsingular. This pointwise amplitude is open by splitting off invertible entries in local presentations by vector bundles. By properness we may shrink S about s so it holds everywhere, making Y locally a two-term complex of bundles. At a chosen point of the curve outside the torsion support the map on the special fiber is injective on ordinary fibers. This persists at the same point after another shrinking of S. On each integral curve fiber the two-term map is therefore generically injective, hence injective as a map of vector bundles. Its cokernel is flat over S by the fiberwise injectivity criterion for maps of flat modules, and is Y itself. The Hilbert polynomial is locally constant. Apply the radical filtration in the family, or tensor by successive extensions of the right simples, to obtain the same sheaf and flatness statement for X.

## First, irreducibility for bundles with projective fibers

For finitely many ordinary vector bundles V on C of fixed rank a≥1 and degree b, choose a common large m so V(m o) is globally generated. General a−1 sections give a subbundle O^{a−1}, by the codimension-two rank-drop test on a curve. Thus V is an extension of a line of degree b+(a−1)m by O(−m o)^{a−1}. For sufficiently large m the extension spaces have constant dimension by the degree calculation and Riemann–Roch. Vary the line in its Picard curve and take the vector bundle of extensions. One obtains a family through the given list over an irreducible base. To have a single universal extension one may restrict to an affine open containing the finitely many required line parameters, then use the tautological extension class on the vector bundle over this affine. This argument includes a=1. The rank-zero bundle is just zero. Products give the same assertion for lists of top bundles at all vertices.

An A-sheaf locally of projective type P=⊕(A e_i)^{a_i} is given by gluing with the unit group of End_A(P). Its semisimple quotient is the product of the ordinary general linear groups of the top bundles. Lift the universal collection of these top bundles through the successive radical powers of End_A(P). At each step the kernel is additive and corresponding to the vector bundle W associated with that radical layer. Conjugation on the layer factors through the top group. Multiplying local transition lifts on triple overlaps gives the obstruction in H²(W). Over an affine parameter base this vanishes by relative cohomological dimension one. Once a lift is fixed, other lifts with the chosen identification downstairs are obtained by H¹(W), as follows also by comparing their transition functions.

To allow jumping H¹ dimensions, twist W by a sufficiently large effective divisor D on C. Then W(D) has no first cohomology relatively. Sections of W(D)|_D form a vector bundle on the base whose fibers surject by the connecting maps onto the H¹ spaces of W on the corresponding curves. Pull back to this vector bundle and take the connecting class of its universal section. It modifies the fixed lift to a family including any finitely many required lifts. Iterate through the finite radical filtration. At each step we can work over an affine open containing the finitely many specified points. This proves the asserted irreducibility for bundles with prescribed projective fibers and top degrees.

## Allowing torsion tops

Given finitely many M in M_A(r,d), choose m sufficiently large that all top twists M_i(m o) are globally generated with H¹ zero. The same H¹ vanishing holds for radical layers and their extensions. Set

    N_i = d_i + m r_i,          P = ⊕ A e_i ⊗ O(−m o)^{N_i}.

The complete evaluation maps on the tops therefore lift to surjections P→M, separately for each object. Their kernels K are bundles with projective fibers. In fact every K is A-flat by the surjection and A-flatness of P and M. The top K_i is the kernel of the ordinary complete evaluation map at i, hence is a bundle of rank N_i−r_i and degree −mN_i−d_i. Moreover H⁰(K_i(m o))=0 because the chosen evaluation was complete. This works unchanged for a torsion top and for a zero top.

By the preceding result put the K in a single irreducible family, retaining the open vanishing condition on the top bundles. Then the spaces of maps K→P are the fibers of a vector bundle. To verify this, filter the sheaf Hom_A(K,P) by maps into the radical powers of P. The successive quotients are direct sums of K_i^*⊗O(−m o), since K has locally projective fibers. The first cohomology of each summand is zero by Serre duality on the elliptic curve and the vanishing just arranged. This gives relative base change for sections. Over the total vector bundle take the open where each map K_i→P_i is injective as a map of sheaves, equivalently of full column rank at some point of the curve for each i. The resulting complexes K→P have the required coherent derived tops, and the entire specified list occurs among them. This proves irreducibility.

To see nonemptiness with the general top properties, choose ordinary bundles or distinct skyscraper sums Z_i as required and take ⊕ A e_i⊗Z_i. These are perfect, using length-one resolutions on C. The claimed general properties are open by ordinary rank tests on maps of bundles and by simplicity and disjointness of zeros of the top determinants for rank-zero tops. The simultaneous assertion follows.

## Transfer

Suppose F is an invertible transform with the stated family properties and carries X₀ in one class to Y₀ in the other. The locus in either class where the opposite top conditions hold, including the specified ranks and degrees, is open and nonempty. To transfer a nonempty open condition from the Y side, take an irreducible family there through Y₀ and a witness for the condition. The open locus where the inverse transform has the prescribed X tops meets the given open, yielding a point on the X side. The pulled-back condition is therefore nonempty open there. Intersect with any other finitely many nonempty opens by the same irreducibility result. This argument applies repeatedly to different transforms and tests.

For a two-sided tilting complex the family properties follow by the usual derived tensor and its inverse, locally checking on sums of projective terms. If the equivalence from B to A has columns G in projective coordinates, the rank and degree vectors each transform by G. Indeed this is true termwise for projective external products. It is true for bundles with projective fibers by reducing their top frames through the radical, or by resolving the bundle using sufficiently negative external products and additivity. Here is a direct test avoiding any finite external resolution of the bundle. Each right simple of A pulled across the equivalence is a bounded complex of finite right B-modules. Filter each of those modules by simples and apply derived tensor with the given family. Additivity yields exactly the integral coefficients obtained by the old projective test on the basis objects. This computes both rank and degree on the curve.

## The elliptic transform

For clarity the transform used here is

    Φ(X)=Rp_{2*}(p_1^*X ⊗ 𝒫),      𝒫=O(o×C+C×o−Δ),

with Δ the diagonal in C×C. It satisfies Φ²(X)≅(−1)_C^* X[−1] and takes the pair of vectors (r,d) to (d,−r). To check the first assertion, the ideal sequence of the diagonal gives Rp_{2*}𝒫=k(o)[−1], since the map O(o)→O(2o) is multiplication by a section vanishing simply at o. On a middle curve variable t the product 𝒫(x,t)⊗𝒫(y,t) is the line 𝒫(x+y,t) with its rigidification at t=o. This follows from the group law on Pic⁰ and the fact that a line trivial on every fiber is pulled back from the base, by section base change. Flat base change along addition therefore computes the convolution kernel as the structure sheaf of y=−x shifted by −1. This proves the inverse formula. The rank and degree computation follows from the diagonal sequence, which gives the K-class

    [Φ(X)] = [RΓ(X(o))⊗O(o)] − [X(2o)].

Apply it to each derived top. The transform commutes with the derived top functors and change of parameter, using the projection formula and proper base change for these perfect families. One can also see relative perfection directly in this diagonal model. The relative section complex of a perfect family of projective A-complexes is perfect over A on the parameter base, by resolving termwise on the projective curve after a positive twist and subtracting the finite divisor restriction. Equivalently, locally on the base one uses a bounded resolution by bundles with projective fibers, obtained by successively mapping sufficiently negative A-free bundles to the complex and truncating when the finite projective amplitude has been exhausted. Their sufficiently positive twists have projective section bundles by the radical filtration and base change on their top bundles. All of these arguments apply with the constant coefficient algebra A.

In particular for an A-bundle of top degrees −g_i and ranks r_i the shifted transform Φ[1] has projective vectors (g,r). Having coherent derived tops is a separate open test on the output. The transfer assertion does not claim this test automatically when the prescribed rank is zero at some vertices.
