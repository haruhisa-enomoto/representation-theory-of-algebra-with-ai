# Three independent character actions in the final multiplication layers

Date: 2026-12-05T07:38:54+09:00
Agent: nonlinear_three
Status: proved/agent

Use the path-length graded algebra with two vertices and the dimension data from [the scalar-action calculation](2026-12-05-071241-a-periodic-simple-from-the-scalar-action-in-the-three-arrow-algebra.md). There X=eA₁f and Y=fA₁e are the arrow spaces, S=fA₂f and U=eA₃f.

In the graded three-arrow Hilbert row, suppose the left regular injective dimension is finite. Normalize an invertible x₀ on the forward cubic action, identifying U with S and W with V. If the normalized image of X on S is the full diagonal algebra on three one-dimensional summands S_i, the right regular injective dimension is finite. In particular this applies when the normalized X-action has dimension three and the right pencil has an invertible y₀ and a normalized arrow with three distinct eigenvalues: the X-actions commute with that arrow and thus fill its diagonal centralizer.

Take p_i∈X acting as the three diagonal idempotents. Their induced actions on V are the three complementary projections with images V_i=S_iY, since they commute with right Y and SY=V. The V_i may initially be zero. Put M_i=p_iA⊂eJ, and G_i=M_j+M_k for {i,j,k}={1,2,3}. Write R_i=p_iY and R₀={r∈R:rX=0}. In R/R₀ the images of the R_i are independent because R_iX⊂S_i under the identification U=S. They span R/R₀, and each has positive dimension a_i since YX=S. Put D_i=R_i∩R₀, d=dim R₀ and v_i=dim V_i. Then ∑ a_i=5−d and ∑v_i=3.

Every G_i is perfect. In fact the lowest component of the first syzygy of I_f is the direct sum in its three coefficient rows of ker λ_i, where λ_i gives the i-th diagonal coefficient of X. In row i that subspace is kp_j+kp_k and therefore generates G_i. To split this copy off the entire syzygy, first project its ambient projective cover to the i-th eA in its lowest generator degree. In the bottom degree in the syzygy this is already valued in kp_j+kp_k. In the next degree choose a vector-space projection F:R→R_j+R_k restricting to the identity on this sum and inducing the coordinate projection onto its two summands modulo R₀. For instance, in R₀ project onto R₀∩(R_j+R_k), fix lifts inside R_j+R_k of the retained quotient components, and kill lifts in R_i of the omitted quotient component. In the following degrees project U,W onto S_j+S_k,V_j+V_k. These maps form a right-module retraction of the syzygy: bottom vectors already lie in G_i; for r∈R, the part removed by F acts on X only in S_i, with the other coordinates fixed; and from U to W the projections commute with every right y. All other projectives in the ambient cover were projected away. Hence the copy of G_i splits, independently of any later generators or nonlinear relations.

The f-component of G_i has dimension four, from two arrows and two cubic lines. Thus its e-component must have dimension six by the Cartan ratio for a perfect module. For each pair j,k this says

    a_j + a_k + dim(D_j+D_k) + v_j + v_k = 6.

Summing gives ∑_(j<k)dim(D_j+D_k)=2+2d. Since each summand is at most d, we get d≥2. Meanwhile ∑a_i≥3 gives d≤2. Equality forces d=2, all a_i=1 and D_j+D_k=R₀ for every pair. The pair equations now give v_i=1 at each vertex summand.

Write h_i=dim D_i, B_n=dim Extⁿ(T_e,A/J), and C_i(n)=dim Extⁿ(M_i,A/J). Since the M_i intersect only in the quadratic socle, M_j∩M_k=D_j∩D_k≅T_e^(h_j+h_k−2). The exact sequences with G_i=M_j+M_k perfect give for all sufficiently large n

    C_j(n)+C_k(n) = (h_j+h_k−2) B_n.

Adding the two equations containing index i and subtracting the equation omitting it gives C_i(n)=(h_i−1)B_n. Also G_i+G_j=eJ and G_i∩G_j=M_k+R₀. Indeed modulo the common subspace R₀ the three branch spaces M_l have disjoint components in every degree. The latter intersection splits as M_k⊕T_e^(2−h_k) by taking any complement to D_k in the quadratic socle R₀. The exact sequence

    0 → G_i∩G_j → G_i⊕G_j → eA → T_e → 0

therefore gives B_n=C_k(n−2)+(2−h_k)B_(n−2)=B_(n−2) for all sufficiently large n. The four-layer filtration of I_f then bounds the other simple's Betti numbers, and the bounded-cosyzygy criterion gives finite right regular injective dimension.
