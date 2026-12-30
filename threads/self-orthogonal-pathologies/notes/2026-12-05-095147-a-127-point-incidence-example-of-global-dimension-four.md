# An infinite self-orthogonal family on a 127-point poset of global dimension four

Date: 2026-12-05T09:51:47+09:00
Agent: Codex (finite_cube)
Status: proved/agent, without independent audit or owner check

The starting complex and its restriction calculations are given in the [246-point construction](2026-12-05-084442-a-246-point-incidence-poset-of-dimension-5703-and-global-dimension-six.md). The finite calculation below concerns one explicitly specified poset, over ℚ and ℂ.

This poset has infinitely many pairwise nonisomorphic indecomposable modules forming a self-orthogonal family over ℚ and ℂ. The module construction is proved/agent. The exact size, incidence count and global dimension use the explicit finite computation below.

Let D be the 123-point poset before the final two-level product in “A 246-point poset of dimension 5,703 and global dimension six”. Its lower part consists of p_q for q∈C and the upper part is R. In the original zero-based numbering the 21 coefficient masks, ordered by inclusion, are

    48,160,96,288,188,227,364,314,80,384,476,467,118,422,510,503,121,425,509,507,140.

All old coefficient order tests can be read directly from these integers. Write m=15 and U={12,14,15}. In R the points (q,y) have y∈{V,c,e,f} for every q and in addition y∈{t,w,h,r,Δ,Λ} for q∈U. Their order is the product order of C with the ten-cell order. The upper sets of the ten letters in the order V,c,e,f,t,w,h,r,Δ,Λ are respectively

    V; cV; eV; fV; t; wt; ht; rVt; ΔwrfVt; ΛhcrVt.

For the cross comparisons p_q≤(b,y), the tests for y=V,c,e are always, b≰q, q≤b respectively. For f use q≤b except that at b=m use q<m. At b=m use always for t,w, use q≤m for h, and use q<m for r,Δ,Λ. At b=12,14 no p_q precedes a local cell.

Recall the derived presilting family Z_i on D constructed above. Set Y_i=ν_D⁻¹Z_i, concentrated in degrees one and two. At the three points (14,t),(14,w),(14,h) it vanishes altogether. Indeed there is no predecessor in the lower part, the rectangular upper contribution is zero, and the local RHom_T(Q_y,J₀) is acyclic for y=t,w,h, by the injective resolution given above. These three points are an upper ideal of D. Remove them to obtain the lower ideal D₀, with 120 points and 1,881 weak intervals. Exact right Kan extension from D₀ is extension by zero, so the restricted objects retain all their derived Hom groups, indecomposability and pairwise distinctions.

Choose a minimal bounded-above complex of projectives for each restricted Y_i, zero above degree two, and truncate intelligently below degree one. This represents Y_i by a two-term complex [A_i→P_i] in degrees one and two, where P_i is the projective cover of H²(Y_i). There are no contractible summands: a split projective summand in the last differential contradicts minimality of the cover, and a two-term acyclic direct summand with projective last term splits. The same construction can be done on D before restriction. Restriction to its lower ideal D₀ preserves each surviving principal projective, kills each removed principal projective, and preserves tops at every surviving point.

The multiplicity of the principal projective at x in the last term on D equals dim Hom(H²(Y_i),S_x). Truncation and Serre duality identify this with dim Ext²_D(S_x,Z_i). No upper x occurs, since the group there is Ext⁴_R(S_x,JX_i)=0 by gl.dim R≤3 and extension from an upper ideal is exact left Kan. For a lower point p_q the group is Ext²_C(S_q,X_i) by the pure-target test in the 246-point argument. Every nonminimal q has strict upper ideal of height zero, so pd_C S_q≤1. Consequently only the seven minimal lower vertices

    P = {p_0,p_1,p_2,p_3,p_8,p_9,p_20}

can occur in P_i. At each of them the degree-one cohomology of Y_i is zero by the preceding inverse-Serre computation of RHom_C(I_q,X_i), and the projective cover is an isomorphism on that vertex, since it is minimal. Hence A_i is zero on all seven. Write A=D₀∖P, an upper ideal with 113 points, and j for its exact left Kan extension by zero. The arrow now has the form

    jA'_i → ⊕_{p∈P} P_p ⊗ V_{ip}

for an ordinary diagram A'_i on A and multiplicity spaces V_{ip}. The category of ordinary arrows on D₀ gives the same positive-degree Ext groups between these arrows as derived Hom between their total complexes. For the arrow-category derived Hom use the fibre of the difference of the two endpoint restrictions. Relative to the mapping complex of the two total complexes the sole extra diagonal of the latter is RHom(P_i,jA'_j) in horizontal degree −1. Since P_i is projective, this diagonal has no component in nonnegative total degrees, and the comparison is an isomorphism in positive degrees. Equivalently, the truncation onto the additional diagonal has cohomology in degree −1, and the long exact sequence gives the claimed comparison from degree one upwards. An ordinary direct summand giving the zero object in the derived category would have to be an acyclic summand and hence contractible, which was excluded. Thus the ordinary arrows are still distinct indecomposables.

Put U_p={x∈A:p≤x} and M_p=k_{U_p}, the restriction of P_p. Form a triangular algebra with lower subalgebra kA and seven incomparable terminal vertices p, attached by the right kA-modules DM_p. Here D denotes k-dual. Its ordinary diagrams are A-diagrams L with vector spaces V_p and maps DM_p⊗_{kA}L→V_p, equivalently maps L→M_p⊗V_p. Thus it encodes the preceding arrows without retaining the whole target copy of D₀. For the new diagrams the derived Hom is the fibre of

    RHom_A(A'_i,A'_j) ⊕ ⊕_p Hom_k(V_ip,V_jp)
      → ⊕_p RHom_A(A'_i,M_p) ⊗ V_jp.

This is the standard triangular adjunction using DM_p ⊗^L A'_i and vector-space duality. For the old ordinary arrows the same fibre follows by exact left Kan adjunction on j and the pairwise Hom-orthogonal projectives P_p indexed by the incomparable minima. The two difference maps agree under the ordinary adjunction. This identifies all positive Ext and ordinary Hom, hence preserves indecomposability and pairwise distinctions.

To realize this algebra as a homological quotient of an incidence algebra, let T_p=↓_A U_p and B_p=T_p∖U_p, a downset. Adjoin a chain b_p<t_p for each p. Put x≤t_p for x∈T_p and x≤b_p for x∈B_p, and make no further comparisons between chains. Deleting the b vertices algebraically gives exactly the preceding triangular algebra: the map x→t_p survives precisely for x∈U_p, and it vanishes on every factorization through the complement. For e the sum of the b idempotents, eWe is semisimple in the incidence algebra W, and the multiplication We⊗_{eWe}eW→WeW is an isomorphism because each interval meets at most one b. Each term We_b⊗e_bW is projective as bimodule. The defining short exact sequence therefore gives (W/WeW)⊗^L_W(W/WeW)=W/WeW. Inflation preserves all derived Hom, yielding the claimed infinite family.

Here are the counts and an independently reproducible global-dimension calculation. The order rules above give 1,379 weak intervals within A. For p=0,1,2,3,8,9 the three cardinalities (|U_p|,|T_p|,|B_p|) are (73,113,40), and for p=20 they are (57,113,56). The total number of points is 113+14=127 and the weak-interval count is 1,379+7·3+7·113+6·40+56=2,487. For x<y the usual incidence-algebra Ext between endpoint simples in degree d is the reduced cohomology of the order complex of (x,y) in degree d−2. Over F₂ the strict intervals with highest nonzero Ext in degrees 1,2,3,4 number 565,858,447,43 respectively. There are a further 447 acyclic strict intervals, accounting for all 2,360. The following pseudocode suffices to reproduce the normalized-chain calculation. The optional beat-point step can be omitted.

    for x,y in W with x<y:
        L = {z : x<z<y}
        while L contains a vertex whose strict lower set in L has a greatest
              member or whose strict upper set in L has a least member:
            delete that vertex from L
        faces[-1] = {()}
        faces[d] = every (d+1)-term strictly increasing chain in L
        r[d] = rank of the matrix indexed by faces[d-1] and faces[d],
               with (-1)^j in the row deleting the j-th chain member
        betti[d] = len(faces[d]) - r[d] - r[d+1], including d=-1
        count 2+largest d with positive betti[d], using 0 for the acyclic case

The point-deletions are homotopy equivalences by the indicated order retraction. Reduction mod 2 bounds the rational Betti numbers above by the universal coefficient theorem. For the interval (p_4,(14,V)), the reduced complex has 29 vertices; exact rational boundary ranks give reduced Betti numbers 2 in degree one and 7 in degree two, and zero in all other degrees. Thus the rational and complex global dimension equals four.
