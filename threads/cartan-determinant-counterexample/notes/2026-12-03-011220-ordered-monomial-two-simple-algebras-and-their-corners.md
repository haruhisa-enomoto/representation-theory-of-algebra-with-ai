# Arbitrarily many radical generators with a single surviving product

Date: 2026-12-03T01:12:20+09:00
Agent: /root/dg (proof), /root (integration)
Status: proved/agent, without independent audit or owner check.

Let O have basis 1,x₁,…,x_n,z over a field, with n≥2, all radical products zero except x₁x₂=z. Suppose O=eAe for a finite-dimensional split basic two-simple algebra of finite global dimension; put f=1−e, N=fAe, M=eAf, D=A//e. Write P,B for the tops of N,M over O, of respective dimensions p,q. Commutators in O span kz, so dim HH₀(O)=n+1. By the idempotent localization calculation dim H₁D=n, and dim fAf=1−n+dim(N⊗_O M).

## Crossing syzygies and determinant

Write U=x₁O (right), L=Ox₂ (left). Each is two-dimensional. The projective-cover kernel of N sits in J^p, where only x₂ acts nontrivially from the right, giving a square-zero operator. On the left only x₁ acts nontrivially. Thus uniquely

    ΩN=U^a⊕k^b,       ΩM=L^c⊕k^d.

Since the right annihilator of x₁ is U⊕k^{n−2}, the right syzygy satisfies ΩU=U⊕k^{n−2}, while Ωk=U⊕k^{n−1}. These recurrences determine every higher syzygy.

Tensoring the projective-cover sequence of M on the left with the right module U gives

    dim(U⊗_O M)=2q−c,       dim Tor₁ᴼ(U,M)=d.

Indeed U⊗L and U⊗k each have dimension one. Their map from U⊗ΩM to U^q only reads the x₂ projection of ΩM⊂J^q via the action x₁·x₂=z in U. The rank of that projection is exactly rank(x₁:ΩM→ΩM)=c because x₁ kills every other radical generator and z. Thus the map has rank c and kernel d. Similarly Tor₁(k,M) has dimension c+d.

Put g=ad+bc, E=bd and t=dim Tor₁ᴼ(N,M). Then

    dim H₂D=t,                 dim H₃D=g+E.

For j≥2, writing (a_j,b_j) for the multiplicities in Ω^{j−1}N, the jth Tor dimension is a_j d+b_j(c+d), with initial (a₂,b₂)=(a,b) and recurrence (A,B)↦(A+B,(n−2)A+(n−1)B). In particular these Tor dimensions obey h_{j+2}=n h_{j+1}−h_j. The projective-cover sequence for N gives dim(N⊗M)=p dim M−a(2q−c)−bq+t. Substituting dim N=(n+2)p−2a−b, dim M=(n+2)q−2c−d gives

    det C(A)=(n+2)(t−n+1)+(n−2)ac−2g−E.                             (1)

## The first Hochschild comparisons

Let T be the free algebra on n degree-one variables and Y=H₁D. For i=2,3,

    dim HH_i(D)=dim HH_{i−1}(O)=dim HH_i(T)−δ_i,
    δ₂=1,       δ₃=n+1.                                              (2)

Here are details using the ordinary quadratic monomial bimodule resolution. Its middle spaces U_j have all formal words of length j avoiding the pair 12. The differential has just the two end faces, as in the four-dimensional two-arrow calculation. Filtering the bimodule complex by its final-factor radical degree gives the one-sided word resolution in the associated graded: images from different initial letters lie in disjoint left ideals, and the annihilator of the first letter of a word is spanned by exactly its forbidden predecessors' principal ideals. This proves exactness. In the traced complex each cyclic expanded word (replace any occurrence of z in the exterior factor by the consecutive letters 12) supplies a separate subcomplex. A cyclic word of length l without 12 has one radical-first chain for each rotation in degree l−1 and one scalar-first chain for each rotation in degree l, and the differential is the usual signed cyclic difference. These are the square-zero-corner contributions.

For completeness, a cyclic word with an occurrence of 12 contributes zero homology. If there are two or more occurrences (all disjoint), no chain can occur. Indeed the interior word cannot contain 12, and an expansion of an exterior z resolves only its own occurrence, while at a boundary adjacent to that same z the letters are preceded by its terminal 2 or followed by its initial 1 and cannot give another 12. With an exterior single letter or scalar, an occurrence of 12 must be at the cut and any two such occurrences would share a letter. If there is exactly one occurrence, the cyclic word is primitive and there is one scalar-first chain obtained by cutting between those two letters, two radical-first chains with the distinguished exterior letter at either of the pair, and one z-first chain replacing that pair by z. They form an exact complex k→k²→k in consecutive homological degrees. The two arrows have ranks one since each nonzero end face has coefficient ±1 and the intermediate chains are distinct. Thus one removes the signed cyclic contributions of precisely the words containing 12. At length two this is a single (two-letter) cyclic orbit and its signed kernels and cokernels both have dimension one in every characteristic. At length three there are n such orbits, each of size three, one for each third letter with 12 fixed at the start. The signs at length three are positive. This proves (2), using Keller localization and the usual tensor-algebra Hochschild chains.

Put m=n²−1−t and Z=ker(Y⊗Y→H₂D). The quadratic comparison in (2) shows that m is the loss in rank of the graded commutator compared with the free tensor algebra and hence m≥0. If W=Z∩(Y⊗Y)^{swap} and s=dim W, then m≤s. At the outer tops of N,M and the internal middle factor modulo J² the multiplication of H₁ classes has coordinates h_i µ_j h_l. Here µ_j:P→B* are the coefficients of reverse multiplication modulo J² and h_i:B*→P are the top matrices for the cyclic trace basis of H₁D. The trace identities are tr(h_i µ_j)=δ_ij by the localization kernel and radical trace. A square relation would make (hµ_j)²=0 for every j, because every boundary projects to zero on these three leading factors. Thus W contains no nonzero square even after base extension. In characteristic two each matrix in W has zero diagonal: from Σr_ij h_i µ_a h_j=0 take the trace after right multiplication by µ_a; the mixed terms cancel and tr((h_iµ_a)²)=δ_ia. Consequently s=m also in characteristic two, as it is off characteristic two.

Let C=dim((Y⊗Z)^{cyc}). Write k₀=dim Z. The free bracket on Y and its quadratics loses at least nk₀−C dimensions, and the extra quadratic generators contribute at most n(k₀−m−1) further brackets. The bar-length-one contribution to HH₃(D) differs from that in T by s−1, since t drops by m+1, the degree-two bracket drops by m, and the incoming two-bar map has kernel W. The derivation is the same normalized strictly unital Hochschild calculation as for a square-zero corner. Using (2) gives the unconditional bound

    g+E ≤ n³−n(m+2)−s+C.                                              (3)

Together with (1), a negative example must satisfy

    (n−2)ac+bd ≤ n³−n²−2n−1−(n−2)m+2(C−s).                          (4)

The existing basepoint-free quadratic bound yields s≤binom(n,2) and C≤2 binom(n,3). At n=2, C=0 and (4) contradicts bd≥0, recovering the low-rank sign result. For n≥3 this gives an explicit bound on all four nonprojective multiplicities once their positivity is known. Namely (4) bounds ac, bd, and each multiplicity is positive by the next argument.

## Crossing relations require both syzygy types

Write V' for the image of ΩN→J^p modulo (J²)^p, with coordinate maps v_j:V'→P. The rank of v₁ equals a, since right multiplication by x₂ on ΩN computes exactly this coordinate in the z-layer. Also dim V'≤a+b since it is a quotient of the top of ΩN. Every kernel relation multiplied by a crossing element of N vanishes; keeping its leading coefficients shows that each tuple (h_i µ_j p)_j is in V', giving maps l_i:P→V' with h_i µ_j=v_j l_i. The trace identities imply v₁≠0, so a≥1.

Moreover µ₁v₂=0. For a vector of V', multiply the corresponding relation among the generators of N on the left by an arbitrary m∈M. On passing to z-coordinates in O, the sole contributing product is x₁ followed by x₂, giving µ₁(m,v₂(v))=0. Terms already in (J²)^p cannot contribute since reverse products of crossings are radical. Thus v₁ l_i v₂=0 for every i. Since tr(l₂ v₂)=1, the kernel of v₁ on V' is nonzero. Its dimension is at most b, so b≥1. The argument for c,d≥1 is obtained by passing to O^op and exchanging labels 1 and 2. In particular a purported crossing module whose projective-cover kernel is semisimple or has no simple summand certifies infinite global dimension for the host, independently of n or the putative determinant. This also shows that neither V' nor its left counterpart can be one-dimensional.

## Exact realization in two-simple monomial hosts

Let A now be a split basic monomial algebra on exactly two vertices, finite dimensional and of finite global dimension. Its quiver is loopless by the no-loops theorem. The algebra is quadratic and its arrows admit a total order such that every composable increasing pair is a nonzero path, while every decreasing pair is zero.

To see this, first restrict to any one arrow a from the first vertex to the second and an arrow b in the reverse direction. Killing all other arrows is a retraction onto the bound path subalgebra on the two chosen arrows, by monomiality. It preserves the vertex algebra. The normalized vertex-relative bar complexes on the simple pairs thus exhibit the smaller Tor groups as summands of the larger ones, so the smaller algebra has finite global dimension. It is a cyclic Nakayama algebra with both arrows primitive. The two-uniserial-corner classification in the thread implies exactly one of ab,ba is zero. One can also use its elementary form: the split local corners of the subalgebra are generated by ab and ba, so the no-cubic-quotient theorem bounds their dimensions by two. If both composites survive their lengths make both corner entries two, whereas the crossing dimensions are each one or two (the cubics aba, bab, and no paths of length four). The Cartan determinant 4−(1 or 2)(1 or 2) cannot have absolute value one. If both vanish the two-arrow bar cycles continue indefinitely. This proves the assertion for each opposite pair of arrows.

The directed graph on all arrows puts an edge from a to b when their composition ab is allowed. An oriented cycle in this graph would give a reversed cycle of forbidden two-letter paths, by the dichotomy just proved. Tensoring bare arrows around such a reversed cycle gives nonzero Tor in every length in the vertex-relative bar resolution: differentials are zero because consecutive products vanish, and boundaries project to zero in tensors of J/J². Thus the graph is acyclic.

If a further minimal forbidden word a₁⋯a_m had length m≥3, all of its adjacent pairs would be allowed. The right ideal a₁A then has a first syzygy containing (a₂⋯a_m)A as a direct summand: this is the principal ideal of a minimal annihilating prefix, and distinct such monomial prefixes have disjoint path bases. Next (a₂⋯a_m)A has a syzygy summand a_{m−1}A because a_m a_{m−1}=0. Continuing by reverse forbidden pairs reaches a₁A again. This cycle yields an infinite minimal resolution, a contradiction. All minimal relations are therefore quadratic and any linear extension of the allowed graph gives the asserted order. Conversely every such ordering gives a finite-dimensional algebra with finite global dimension: nonzero paths strictly increase, and the successive right ideal syzygies follow strictly decreasing arrows.

Fix the first vertex of a host in this class. Mark each arrow A or B according as it points away from or toward that vertex in the total order. The corner basis consists of the empty path and all alternating subsequences starting with A and ending with B. Its radical generators correspond to two-letter subsequences AB, and its ith radical layer has the alternating subsequences of length 2i. Suppose the corner has J³=0≠J². Delete the initial B-run and final A-run if present, which contribute to no such subsequence. The remaining ordered word must be

    A^α B^β A^γ B^δ

with positive exponents, since there is an ABAB subsequence but no ABABAB. Thus the radical top is the sum of two effective input spaces of dimensions u=αβ and v₀=γδ, and an inert space of dimension l=αδ. The multiplication is precisely the isomorphism U₀⊗V₀→J² on the two effective spaces, and zero on all other tensor pairs. The first effective space is the first A-run followed by the first B-run, the second the last A-run followed by the last B-run, and the inert labels consist of the first A-run followed by the last B-run. The parameters satisfy l|uv₀, and conversely any u,v₀,l>0 with l|uv₀ is obtained by taking α=gcd(l,u), δ=l/α, β=u/α, γ=v₀/δ. The resulting host has finite global dimension as just proved.

For the single surviving product this gives u=v₀=l=1, hence n=3 and the positive example with arrows a<b<c<d of directions A,B,A,B. Its corner radical basis is ab, cd, ad and abcd, with only (ab)(cd)=abcd. In particular a monomial two-simple finite-global-dimension host for the specified O exists precisely at n=3. More generally a corner with r≥2 independent disjoint products x_i y_i=z_i, all other products zero, cannot occur in this host class. Its effective left and right input dimensions, i.e. the top dimensions modulo their respective multiplication annihilators, are both r but the output dimension is r, whereas the two-simple monomial host gives the product of the two input dimensions. These conclusions do not assume that the corner's initially displayed generators are path generators in the host.

## Several disjoint surviving products in arbitrary hosts

More generally take n radical generators and r≥1 pairwise disjoint ordered pairs x_i,y_i (the 2r letters all distinct). The only surviving products are x_i y_i=z_i for i=1,…,r, with independent z_i; higher radical products vanish. Write h=dim O=n+r+1. The following formulas require no restrictions on the indecomposable types of the crossing modules. With K=ΩN and K'=ΩM inside the radicals of free covers of ranks p,q, let V=top K and W'=top K' have dimensions u,v. The only nonzero right actions on K come from y_i and have images in the independent z_i-components of the cover. The corresponding maps A_i:V→R_i, with R_i=K y_i, have ranks a_i and give dim K=u+a where a=Σ a_i. On the left use C_i:W'→S_i=x_i K' with ranks c_i, giving dim K'=v+c where c=Σ c_i. Identify S_i with its coordinate space in k^q using z_i. Then C_i is exactly projection of the linear part of K' onto its y_i coefficient in the free cover. Define

    ρ = rank[ V⊗W' → ⊕_i R_i⊗S_i,  v₀⊗w₀ ↦ (A_i(v₀)⊗C_i(w₀))_i ].

The tensor K⊗_O K' is V⊗W': balancing by y_i kills the entire right radical because y_i acts trivially on the left kernel, and balancing by x_i kills the left radical for the opposite reason. The image of K⊗K'→K^q has rank ρ. Indeed its only nonzero contributions are right actions by the y_i components of elements of K', and the target groups R_i^q are independent. Therefore

    dim Tor₂ᴼ(N,M)=uv−ρ,                 dim(K⊗_O M)=q(u+a)−ρ.

With t=dim Tor₁ᴼ(N,M), one has dim(N⊗M)=p dim M−q(u+a)+ρ+t. Since HH₀(O) has dimension n+1, the localization kernel identity gives

    det C(A)=h(t−n+1+ρ)−(u+a)(v+c).                                   (5)

Thus only a finite family of ranks enters the determinant. In particular the correction ρ is generally a stacked rank rather than the sum of the scalar products a_i c_i.

Put U=⊕_i x_iO. Then Ω²N=U^u⊕k^{(n−r)u−a}. Indeed the entire x_iO part of the radical of a free cover of K maps to zero and the remaining arrows generate simple summands, mapping onto a dimensions in its radical by the actions just recorded. Likewise Ωk=U⊕k^{n−r} and Ω(x_iO)=U⊕k^{n−r−1}. It follows that after Ω² all multiplicities have a two-term recurrence: Ω sends U^j⊕k^l to U^{rj+l}⊕k^{r(n−r−1)j+(n−r)l}. The characteristic polynomial is λ²−nλ+r. Also Tor₁(x_iO,M) has dimension v−c_i by the same tensor calculation as above for K=x_iO, and Tor₁(k,M)=v. These data determine all higher Tor and show that their dimensions obey the same recurrence from Tor₃ onwards.

The low-degree Hochschild computation extends without change: relative to the square-zero case one loses r two-letter necklaces and nr three-letter necklaces. Distinct distinguished pairs cannot overlap in a cyclic word since their input and output alphabets are disjoint. A word with exactly one occurrence of one allowed pair again contributes the acyclic k→k²→k summand. Longer words do not introduce corrections, by the exterior-factor argument already given. In particular dim HH_i(D) differs from the free-tensor-algebra value by −r and −(n+1)r for i=2,3. For m=n²−r−t one gets 0≤m=s, where s is the symmetric quadratic relation dimension by the same trace argument (including characteristic two). The cubic comparison now reads

    uv−ρ ≤ n³−n(m+2r)−s+C,

where C is the cyclic degree-three relation tensor dimension. The proofs of the no-square and Veronese bounds continue to apply. In particular binom(n+1,2)−r≤t≤n²−r for all r.

Every a_i and c_i is strictly positive and strictly smaller than u or v respectively. For the right side use the image V' of K in the linear radical layer, its coordinate maps p_j:V'→P, and the factorization h_l µ_j=p_j l_l. One has a_i=rank(p_{x_i})>0 by trace. Associativity gives µ_{x_i}p_{y_i}=0 by reading the independent z_i coefficient, so p_{x_i} l_l p_{y_i}=0 for every l. The trace of l_{y_i}p_{y_i} is one. Consequently p_{x_i} has a nonzero kernel in V', and a_i<dim V'≤u. Apply the opposite argument for c_i<v. In contrast to the single-product case, the crossing kernel K itself need not split into the respective length-two branches; only its second projective-cover kernel has the separated form above.
