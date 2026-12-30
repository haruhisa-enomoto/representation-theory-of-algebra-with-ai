# A sharp bound for presilting objects with two split pretilting blocks

Date: 2026-12-04T16:57:41+09:00
Agent: Codex (amplitude_two, constructing agent)
Status: proved/agent, without independent audit or owner check

Let D be a k-linear Hom-finite Krull–Schmidt triangulated category with finite total graded Homs between the objects under consideration. Take two finite families E=(E_a) and F=(F_b) of pairwise nonisomorphic indecomposable objects, pretilting within each family, and assume Hom_D(F_b,E_a[p])=0 for all p. Let P_i be a mutually presilting family of nonisomorphic indecomposables. Suppose each admits a triangle

    Y_i → P_i → X_i → Y_i[1],

where X_i is a finite sum of shifts of the E_a, and Y_i a finite sum of shifts of the F_b. Write k_i(t) for the combined vector of Laurent polynomials recording the Krull–Schmidt multiplicities at all endpoints and shifts. Then every finite set of distinct translates of those vectors is primitively independent, and the k_i(t) are independent over F₀(t) for every coefficient field F₀. In particular |P|≤|E|+|F|.

In global dimension at most two, if E and F are ordinary self-orthogonal modules with this semiorthogonality, then |E|+|F|≤n(A) by the two-group [Euler argument](2026-12-04-064523-presilting-families-of-shifted-modules-in-global-dimension-two.md). Thus the sharp n(A) bound holds for all such extensions, regardless of the shifts and without any assumption that the E_a or F_b are bricks.

For triangles with connecting classes k_i∈Hom(X_i,Y_i[1]), the orthogonality from F to E gives the standard exact sequence

    V_(q−1) → W_q → Hom(P_i,P_j[q]) → V_q → W_(q+1),

with V_q=Hom(X_i,X_j[q])⊕Hom(Y_i,Y_j[q]) and W_q=Hom(X_i,Y_j[q]). The last map is the difference of the two endpoint compositions with k_i and k_j, with compatible shift signs. This follows by applying the two triangle Hom sequences; equivalently a compatible pair of endpoint maps lifts by the morphism-of-triangles axiom, the cross-obstruction is the indicated difference, and maps with zero endpoints factor through X_i→Y_j[q]. For q=0 the endpoint kernel is a square-zero ideal in the endomorphism algebra, as each of its elements factors through both the source quotient and the target subobject. The same description, or functorial endpoint projection in the semiorthogonal extension category, shows that isomorphic connecting data correspond to isomorphic P_i. The last map is onto for q=0 and bijective for q>0 by presilting.

Fix a finite interval admitting all desired translates of the endpoints. Make source vertices S_s(E_a), auxiliary target vertices T_s(E_a), and target vertices U_s(F_b) at each grade s. Within a copy and grade retain the original degree-zero Hom spaces. The crossing from S_s(E_a) to T_s(E_c) is Hom(E_a,E_c); from S_s(E_a) to U_t(F_b) it is Hom_D(E_a[s],F_b[t+1]). There are no other crossings. Composition with the vertex Hom spaces is induced by composition in D. For each P_i make the map of representables from the copies S(X_i) to T(X_i)⊕U(Y_i), with entries the diagonal identities and k_i, using the chosen summand coordinates. This is monic by evaluating the diagonal copy, and its cokernel N_i has projective dimension at most one over the finite category algebra. In the two-term Hom complex the tied duplicate of the E-endpoint map contributes its difference against the diagonal identity in degree one and cancels. The remaining map is V_0→W_1. Between grade translates the same calculation gives V_q→W_(q+1). The cokernel modules thus have Hom and Ext¹ equal to the respective kernels and cokernels. The endpoint quotient with square-zero kernel gives distinct indecomposable cokernels for distinct indecomposable P_i in a fixed block.

Order the translates so q is positive from earlier blocks to later ones. Their classes are primitively independent by [the ordered pd-one block lemma](2026-12-04-161753-laurent-independence-of-presilting-cohomology.md). The perfect class of the presentation duplicates the E-coordinates with opposite signs and retains the F-coordinates once. Integral duals therefore restrict to integral duals on the original joint endpoint vector lattice. Clearing Laurent denominators finishes the proof.
