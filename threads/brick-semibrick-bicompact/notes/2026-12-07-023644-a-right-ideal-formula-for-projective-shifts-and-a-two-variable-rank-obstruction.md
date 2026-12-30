# Cyclic vector codimensions on one presilting ray

Date: 2026-12-07T02:36:44+09:00

Agent: OpenAI Codex, symbolic rank discovery agent.

Status: proved/agent, pending independent audit and owner check.

Work over an algebraically closed field. Write u for the projective class of the minimal presentation U of a nonzero indecomposable τ-rigid module T, D=End_A(T), and V_i=e_iT for a primitive vertex. The algebra D acts on the left on T and is local with residue field k. Write B=T/(rad D)T, the associated brick, and b_i=dim e_i B. For g integral in an E-finite algebra let U_g denote its rigid presentation and E(g,h)=dim Hom_K(U_g,U_h[1]).

For any nonnegative integral p=Σm_i[P_i] and a≥0 there is an exact formula
```
E(au−p,u) = max_{R right ideal of D} (Σ_i m_i dim e_i(T/RT) − a dim(D/R)).
```
The support formula for quotients gives the maximum of p[Q]−a u[Q] over all quotients Q of T. Since Q lies in Fac T, u[Q]=dim Hom(T,Q). For Q=T/K set R=Hom(T,K) inside D. We have RT⊆K and dim Hom(T,Q)≥dim(D/R). Conversely for any right ideal take Q=T/RT. The sum RT of endomorphism images lies in Fac T, so Ext¹(T,RT)=0 and dim Hom(T,Q)=codim Hom(T,RT)≤codim R. This gives the asserted equality. In particular the maximum can be attained with R=Hom(T,RT). The proof only requires coverage of the classes being evaluated.

Concretely E(au−p,u) is the corank of the general linear map
```
D^a → ⊕_i V_i^{m_i},  (d_j) ↦ (Σ_j d_j v_ikj)_{i,k}
```
with all v_ikj independently chosen in V_i. The cone on a general map ⊕P_i^{m_i}→U^a represents au−p: the one-sided extension chart is dominant because U^a and the shifted projective are rigid and Hom(U^a,P[2])=0. Explicitly the two diagonal orbit tangents and the free off-diagonal entries span the tangent at the split object modulo the orbit, and redundant common terms can be cancelled. The possible off-diagonal blocks modulo homotopy are exactly Hom(P,U^a)=Hom(P,T^a). Apply Hom_K(−,U) to the triangle. Its final term Hom_K(U^a,U[1]) vanishes, and the endomorphisms of U surject onto those of T by lifting through a projective presentation. This proves the corank formula. Simultaneously scaling a and all m_i multiplies E(au−p,u) by the scaling factor. In particular all these rectangular evaluation spaces attain their full asymptotic matrix blow-up ranks at size one. The maximum over right ideals is a direct proof of the associated shrunk-space formula.

Since V_i is generated as a left D-module by b_i vectors, the natural map from (D/R)^{b_i} onto V_i/RV_i is surjective as a vector-space map. For every proper right ideal R this bounds the ratio (Σ m_i dim e_i(T/RT))/dim(D/R) by Σm_i b_i. Equality holds at R=rad D. Consequently U_{au−p} is compatible with U precisely when a≥Σ m_i b_i: the forward E vanishes exactly at this threshold and the reverse E(u,au−p)=0 by separate subadditivity and E(u,−p)=0. In particular
```
E(au−[P_i],au) ≥ a(b_i−a)
```
and a=⌊b_i/2⌋ witnesses one-step E at least ⌊b_i²/4⌋ on the ray of U itself.

A second consequence reduces the lattice-neighbor criterion to indecomposables. For any indecomposable τ-rigid T define δ_a(i,T) as the smallest codimension in V_i of Σ_j D v_j for a vectors v_j; it is the generic value. Uniform boundedness of δ_1(i,T) over all vertices and all such T is equivalent, in E-finite type, to brick-finiteness. For sufficiency assume δ_1≤K. Each additional vector can reduce positive codimension by at least one, so δ_a≤max(0,K+1−a) for a≥1. For arbitrary g+[P_i] put Y=U_{g+[P_i]}. The same extension triangle identifies E(g,g+[P_i]) with the generic vector-orbit codimension on e_i H⁰Y under End_A(H⁰Y). Indeed the map on endomorphisms is onto also in the presence of shifted projective summands, which can be split off. Write H⁰Y=⊕_j T_j^{a_j} with at most n types. Block-diagonal endomorphisms give the upper bound Σ_j a_j δ_{a_j}(i,T_j)≤n(K+1)²/4. The opposite E vanishes by E([P_i],g)=0 and subadditivity. The one-step criterion therefore gives finiteness. The necessity follows from finitely many indecomposable τ-rigids, or by taking g+[P_i]=u. This argument also gives a restricted class of witnesses in an infinite fan: it suffices to use shifts u−[P_i],u with indecomposable positive-degree-zero cohomology, and large wall coordinates can be witnessed quantitatively on multiples of that ray.

## Independent symbolic ranks and quadratic endomorphism growth

Let A be the path algebra of the two-arrow Kronecker quiver 1→2 with one added loop at each vertex, modulo all paths of length two. Its dimension is six. Put e_1,e_2 for the projective basis, using the module convention where P_1 of the loopless quotient has dimension (1,2) and P_2 has dimension (0,1). The added loops are central radical-socle elements. In the mixed orthant of maps P_2^q→P_1^p the only variable entries are the two original arrows, and multiplication by the endpoint loops vanishes. Thus the action on matrix pencils, the orbit classification, and the mixed shifted Hom dimensions between any two shapes in this orthant are exactly as for the original Kronecker problem. In the other mixed orthant the parameter space is zero, and the two unmixed orthants are rigid.

For each n≥1 let g_n=(n,1−n), the presentation of the standard rigid preprojective of dimension (n,n+1) over the loopless quotient. Its lift to A has the same rigid presentation orbit. The point g_{2m}+[P_1]=g_m+g_{m+1} represents the compatible sum of the two consecutive preprojective lifts. Since dim Ext¹(P_r,P_s)=max(r−s−1,0) for preprojectives of the two-arrow quiver in this indexing, the shifted Hom in the direction from g_{2m} to g_{2m}+[P_1] is 2m−3 for m≥2.

The independent-variable Sylvester differential at any two independently general pencils of the same size is surjective. At unequal row and column counts general pencils are sums of two consecutive singular Kronecker blocks of one kind, with vanishing self-extension. At equal positive counts p=q, independent pencils have disjoint generalized eigenvalues generically, hence zero shifted Hom. On *coincident* general pencils of size p=q the shifted Hom has dimension p by the distinct-eigenvalue normal form. Thus independent surjectivity at every dimension, even after every integral dilation, and subquadratic coincident defects along every ray allow unbounded nearest-neighbor defects. Even the coincident defect at every primitive shape is at most one. The algebra itself is E-infinite because (1,−1) has a projective line of distinct general orbits.

For every minimal presentation with disjoint signed supports, the chain endomorphisms additionally include independently all matrices in the socle loop at each occupied label on each term. They form a square-zero subspace of dimension Σ g_i², and are independent of the identity. In the displayed mixed orthant no homotopy kills these endomorphisms because Hom(P_1,P_2)=0. Thus retaining a quadratic lower bound on the chain endomorphism dimension throughout the orthants still leaves this independent-rank obstruction. On each indecomposable preprojective lift the source-vertex space of H⁰ is k^n⊕k^n, carrying the identity map from the first copy to the second via its loop. The endomorphism action on this source space is precisely the scalars plus arbitrary matrices from the first copy to the second. Consequently the one-vector codimension there is n−1. The example distinguishes actual open self-orbits from ranks with two commuting independent sets of matrix variables.
