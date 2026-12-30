# The directed defects of an open complement have no cycles

Date: 2026-12-29T13:30:30+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Work over an algebraically closed field, with a finite-dimensional basic algebra Γ acting on E and preserving D⊂E. Choose orthogonal primitive idempotents e_i, summing to 1, and any compatible linear splitting E=D⊕W, so E_i=D_i⊕W_i at each idempotent. Write the operators as [a_z,c_z;0,b_z]. Draw an arrow j→i if

    c:e_i Γ e_j→Hom_k(W_j,D_i)

is not onto, allowing i=j. Suppose the complement action has an open orbit after restriction to each subset of labels (one copy of each selected label). Then the directed graph is acyclic. In particular it is acyclic under the hypotheses of [marked duality](2026-12-29-121842-removing-semistable-quotients-of-a-generic-brick-and-open-orbits-at-a-mark.md). The same conclusion holds for any amplified algebra at the restricted basic labels, since on full rectangular blocks the images amplify by all coefficient matrices.

## Proof

Suppose there is a directed cycle of minimal length. Restrict by the sum of its idempotents to that cycle. The surviving defect graph consists of exactly the cycle, since any chord or opposite edge would give a shorter directed cycle. This includes the cases of a two-cycle and a loop.

Set C=Hom_k(W,D). Write Γ=S⊕J, where S is the span of the idempotents and J the radical. The action on C is affine. Its derivative at h∈C is

    z ↦ c_z+a_z h−h b_z.

Every c_z belongs to c(J) since c(S)=0. The image c(J) splits along the rectangular blocks C_{ij}=Hom(W_j,D_i). On each such block choose a basis and a complementary subspace N_{ij} to c(e_i J e_j) so that each diagonal radical operation h↦a_z h or h↦h b_z on this block is strictly lower triangular, and both c(e_i J e_j) and N_{ij} are spanned by disjoint parts of the chosen basis. This is possible: the two commuting radical actions jointly have nilpotent products of sufficiently large length, so choose a common strict-triangularizing complete flag. Adapt a basis to both that flag and the single subspace c(e_i J e_j) by successive intersections with the flag. Take the other basis vectors for N_{ij}. No invariance of c(J) under these actions is needed.

Write N=⊕N_{ij}. If there is an open orbit it meets N. Indeed the action map Γ^××N→C has surjective derivative at (1,0) since c(J)+N=C, hence is dominant. At any point of an open orbit the derivative of the orbit map is onto: the stabilizer in the units is the unit locus in a linear subalgebra, hence smooth, or use directly dimension of this kernel.

For each cycle edge j→i take the coordinate of the first basis vector belonging to N_{ij}. At any h∈N, projection of the derivative onto these coordinates vanishes on J. The translation c_z contributes zero. For the (i,j)-block of a_z h, the only nonzero h-block in column j is h_{ij}, by the cycle condition. Thus only the i-th diagonal radical of a_z contributes, and strict lower triangularity makes its first indicated coordinate zero. Similarly the only nonzero h-block in row i is h_{ij} and the same argument applies to h b_z.

An element Σ λ_i e_i∈S acts on the indicated coordinates by the multiples λ_i−λ_j. If the cycle has length n, the image has dimension at most n−1, whereas all n coordinates are required. This contradicts the existence of an open orbit in every characteristic.

## Consequences for fixed coefficient spaces

Order the labels topologically, so c:e_i Γ e_j→Hom(W_j,D_i) is onto whenever j≥i. The above slice N consists of strictly lower triangular matrices. At all multiplicities, the open orbit meets that strictly lower triangular block space. In particular, in the triangular model of [rectangular dual](2026-12-29-133030-a-triangular-algebra-for-the-marked-submodule-problem.md), every open matrix at the mark multiplicities is equivalent to one which is lower block triangular in this ordering, with diagonal the canonical t_i blocks.

For any configuration and the local closure operations C_i of [one step](2026-12-29-133030-saturation-at-a-single-complement.md), the simultaneous saturation under all C_i is obtained by applying C_1,C_2,…,C_n once in that order. Indeed each is idempotent. If a subspace U has already become fixed for each C_i with i<j, then C_i(C_j(U))=C_i(U)+C_j(U)=C_j(U) by the surjections just proved. Monotonicity gives leastness and the result holds on arbitrary vector spaces.

## Square evaluations

For a finite full triangular module (U,B,P,g), suppose dim U_i=dim B_i for every label, and g_i is invertible at every label. Then necessarily the module is zero. In particular a nonzero admissible configuration cannot have equality of all the local dimensions and be transverse to every one of the local complements simultaneously.

Indeed on any amplification the matrices g−P(h) at strictly lower triangular h are invertible with fixed nonzero determinant. The same determinant holds on the whole orbit of each such h. The two endpoint actions of a Γ-unit have equal determinant because U,B have the same composition multiplicities. The action map from the slice is dominant also in the amplification, by the identical derivative at zero. Hence the determinant is that same nonzero constant for every h.

But fullness says P(C)B spans U. Choose at each vertex a basis of B_i and use the corresponding multiplicities. The tuple ξ of the chosen basis vectors has g ξ=P(h)ξ for some h, since each of its output coordinates is a sum of values of the appropriate P(C_{ij}) on those basis vectors. This contradicts invertibility when B≠0. The determinant argument needs no chosen open orbit after amplification: dominance from the slice uses the tangent at zero. If B=0, fullness gives U=0 as well.

## Monic evaluations and a pair of filtrations

The rectangular analogue needed to show that every admissible configuration contains a bounded admissible subconfiguration would exclude all nonzero full modules with g monic. Indeed a vector in ker g at one label supplies exactly the bounded subconfiguration of [one step](2026-12-29-133030-saturation-at-a-single-complement.md). The square case above does not immediately imply this analogue. Here is a useful filtration valid also in rectangular sizes.

For the P-action define U^{≤j}=Σ_{k≤j}P(C_{-,k})B_k, the Γ-submodule of U generated using the first j labels on the input. If B is semisimple then

    U_i = (U^{≤i−1})_i         for every i.

This proves that monic g is impossible in this case: U_1 vanishes, forcing B_1=0 and successively every label vanishes. To prove the identity, use descending induction on i. For k≥i one has P(C_{ik})B_k = (e_i rad Γ e_k) g B_k, since the c-block is onto and the B-radical acts by zero. For k>i, apply the already established inclusion g B_k⊂Σ_{l<k}P(C_{kl})B_l and the bimodule property. Thus the contribution from k is contained in the contributions at smaller indices. Eliminating all k>i leaves U_i=(U^{≤i−1})_i+(e_i rad Γ e_i)g B_i. The first summand is a submodule over the local corner, so Nakayama gives the assertion.

Without semisimplicity but still with U=P(C)B, take the quotient U' by P(C)(rad Γ)B+g((rad Γ)B), a Γ-submodule by the relation. The induced data on B/rad Γ B and U' have spanning P-images. Thus in general

    U_i ⊂ (U^{≤i−1})_i + (P(C)(rad Γ)B)_i + g((rad Γ)B)_i.

Another estimate works at the last label without reducing B. Set L=U^{≤n−1} with n the last label, and define increasing subspaces of B_n by

    T₀=0,       T_{k+1}={v:g_n v∈L_n+P(C_{nn}) T_k}.

Their union is B_n. Indeed the relation g b_z=a_z g+P(c_z) makes the terminal space T a submodule over the n-th corner. The quotient B_n/T to U_n/(L_n+P(C_{nn})T) has induced monic g and spanning P-images. This is impossible unless the source vanishes: the local complement action by radical units is transitive at every amplification by the local-mark lemma (the translations are surjective at zero and the radical unit orbits are closed on the affine space). Thus g−P(h) stays injective at all amplifications and every h. The tuple of basis vectors in the preceding determinant proof contradicts this as soon as the source is nonzero. Joint injectivity of P is not required.

For i<n, induction on k shows

    P(C_{in}) T_k ⊂ L_i + g_i(e_iΓe_n)T_k.

Indeed a_z g_n T_k for z∈e_iΓe_n belongs to L_i+P(C_{in})T_{k−1} by the definition and the bimodule property. Use P(c_z)=g_i b_z−a_z g_n and surjectivity of c on this block to finish. Consequently U_i=L_i+g_i(e_i Γ e_n) B_n for each i<n. Passing to quotients by the last summands need not automatically preserve monicity of g, since those summands have not been shown to form a submodule or to contain the contributions of P on (e_i Γ e_n)B_n.

## Resolution of the monic question and uniform saturation at all labels

The full marked problem admits a direct induction on the acyclic graph. This removes the obstruction about injectivity left in the preceding filtration discussion for the configurations used here.

Suppose X⊂E⊗V is any Γ-submodule. Define F₀=0 and

    F_{h+1}={v∈V : D⊗v ⊂ X+W⊗F_h}.

These form an increasing sequence and the W can equivalently be E. Indeed D⊗F_h⊂X+W⊗F_h by monotonicity. Also the sequence in V/F_a with the projected configuration is F_{a+h}/F_a at step h, by this equivalent definition. The terminal space is the largest Y⊂V for which X∩(E⊗Y) projects onto D⊗Y. More precisely there is an integer N depending only on the fixed marked triple and the ordering such that every such Y is contained in F_N, and F_N itself has that property. Arbitrary dimension of V is allowed.

It suffices to prove F_N=V under the hypothesis that X projects onto D⊗V: apply this to the restricted configuration on Y, whose sequence is termwise contained in the original one. Conversely projection is onto on F_h at every step by the formula with W. We may use the local saturation lemma of [local marks](2026-12-29-121842-transverse-graphs-and-radical-actions-on-marked-coefficients.md) at every individual label, since the diagonal c-blocks are surjective.

Here is first the existence of a nonzero pure coefficient under full projection and V≠0. Induct on the number of labels and take n the last one. Write F for the pure coefficient subspace on the preceding labels and T_h for the saturation sequence at n alone. By induction F≠0 and by the local result T_h reaches V. Choose the first h with F∩T_h nonzero and a nonzero v there. If v is not pure at n then for some d∈D_n there is a nonzero y∈W_n⊗T_{h−1} such that d⊗v+y∈X_n. For i<n and z∈e_iΓe_n, subtract a_z d⊗v∈X_i by the definition of F, obtaining

    (c_z⊗1)y + (b_z⊗1)y ∈ X_i.

Let Y⊂T_{h−1} be the coefficient support of y. This is nonzero. The displayed relation projects onto all of D_i⊗Y as z varies, since every c:e_iΓe_n→Hom(W_n,D_i) is surjective. Therefore the preceding-label restriction to Y has full projection. Induction gives F∩Y≠0, contradicting minimality of h. Thus v is pure at every label.

For the uniform assertion, let C be a uniform bound for the preceding labels by induction and l a local bound at n. Retain F and T_h. Set A₀=0, A_m=C A_{m−1}+1. We claim

    F∩T_m ⊂ F_{A_m}                                                    (1)

for every fully projecting configuration. For v in the left side, the preceding argument supplies, for each d∈D_n, either d⊗v∈X_n or a vector y as above supported on Y⊂T_{m−1}, with the preceding labels projecting fully on Y. In the latter case Y⊂F_{C A_{m−1}}. To prove this, run the preceding-label sequence inside Y. Its first term consists of vectors in F∩T_{m−1}, hence lies in F_{A_{m−1}} by induction on m. If its j-th term lies in F_{j A_{m−1}}, pass to the full configuration modulo F_{j A_{m−1}}. Projection remains full and the image of Y lies in the new T_{m−1}, since projection takes each local saturation term into the corresponding new one. The image of the (j+1)-st preceding-label term on Y is now pure at those labels. Applying the inductive assertion on m in the quotient places it in the global term A_{m−1} there. This is precisely the required bound for j+1. Since the preceding-label sequence on Y reaches Y in at most C steps, the claim about Y follows.

Returning to v, all d⊗v lie in X_n+W_n⊗F_{C A_{m−1}} and v was pure at the other labels. This proves (1). As T_l=V, it follows that F⊂F_{A_l}. Consuming the C preceding-label steps on all of V by successive quotients as just done gives F_{C A_l}=V. This concludes the induction.

A quantitative consequence in finite dimension follows directly. Put d=dim D and w=dim W. At step h+1 the linear map v↦[x↦x⊗v mod X] to Hom(D,(E⊗V)/X) has kernel F₁ and on F_{h+1} lands in the maps to the image of W⊗F_h. Thus dim F_{h+1}≤dim F₁+d w dim F_h. Under full projection the pure coefficient space consequently has dimension at least a fixed positive fraction of dim V.

## Simultaneous generation and cogeneration in bounded coefficient rank

Let K⊂E⊗V be admissible as in [marked duality](2026-12-29-121842-removing-semistable-quotients-of-a-generic-brick-and-open-orbits-at-a-mark.md). Then the tag operations C_i from [one step](2026-12-29-133030-saturation-at-a-single-complement.md) satisfy

    C_n C_{n−1} ⋯ C_1(0)=V.

Indeed the quotient by the left side has no W_i-only relations at any label. Its annihilator, viewed as a configuration on E* with mark D^⊥, projects onto the amplified dual mark at all labels. The dual complement problem has the reverse acyclic graph and the same required surjectivities by transposition. If this quotient were nonzero, the preceding pure coefficient result would give a nonzero coefficient functional sending its K into D. This contradicts admissibility of the original K. The annihilator argument uses only that E is finite and works in arbitrary coefficient dimension. In the triangular model, the existence of a W_i-only relation is exactly failure of injectivity of g_i, proving the asserted no-monic conclusion for full objects.

In fact *every coefficient vector* of K lies in an admissible subconfiguration of bounded coefficient rank, and dually every coefficient functional factors through an admissible quotient of bounded coefficient rank. To see the first assertion put V_i=C_i(V_{i−1}), starting at V₀=0. The space V_i is spanned modulo V_{i−1} by the W_i-contractions of elements x∈K_i with D_i-part supported on V_{i−1}. A spanning set alone need not give an individual vector a bounded expression, but these contractions are sums of at most w_i=dim W_i vectors, each from the image of one fixed basis contraction on that entire linear relation space. Hence a prescribed vector at stage i is a sum of one vector in V_{i−1} and at most w_i such contractions. For each chosen relation include all its W_i coefficients, and at the preceding stage include all of its at most d_i=dim D_i coefficients of the D_i-part. Recursively cover those preceding vectors and the one residual vector. The resulting coefficient subspace Y contains the original vector, and K∩(E⊗Y) projects modulo D onto a subspace whose coefficients span Y: the newly included W_i coefficients are witnessed by the chosen relations, and previous ones by induction. The no-pure property is inherited. One possible bound is B₀=0, B_i=w_i²+(1+w_i d_i) B_{i−1}.

Apply the same result to the annihilator configuration for the quotient assertion. A finite-dimensional coefficient subspace of V* is the dual of the corresponding quotient of V. The annihilator restricted to it is precisely the annihilator of the projected K. The two admissibility tests transpose to one another.

## Uniform approximation in the category of configurations

Use the same hypotheses and let X=(V,K) be any finite configuration, without assuming admissibility. There is a morphism X→A with A admissible such that every map X→Y to an admissible configuration factors through it. Its coefficient dimension is bounded by a constant times dim V. The dual assertion holds for A'→X. These are actual left and right approximations, without a uniqueness assertion.

To see this, use a basis of V and for each of its vectors formally construct the preceding bounded witness for its image in an admissible target Y. More explicitly, if a formal vector v is prescribed at stage i, introduce one vector u from the preceding stage, and for each of the w_i fixed W_i basis contractions one relation in K_i with formal coefficient vectors at the d_i+w_i basis positions. The d_i first coefficient vectors are prescribed at stage i−1. Impose the linear equation that v is u plus the sum of the chosen contractions. Recurse to stage zero, where all prescribed vectors are zero. Let V' be the resulting formal vector space modulo these scalar linear equations, with the original basis vectors included as distinguished generators. Its dimension is at most a constant times dim V by bounded depth and branching. In E⊗V' use K' generated as Γ-submodule by the image of K and all the formal relations (interpreting each relation as a member of the indicated idempotent block). Every map X→Y as above extends to this larger configuration by choosing witnesses. The projected support of K' modulo D is all of V', by the recursive equations. At each step all the new W-coefficients occur in actual relations, and the D-coefficients are accounted for by the previous stages.

Finally quotient V' by the terminal pure saturation F_N of K', projecting K' as well. The projection still has full support, and the quotient has no pure D-coefficient by stabilization. Every map to an admissible target kills F_N by functoriality of the defining sequence. This proves the approximation. Ordinary annihilator duality proves the finite right approximation statement. In particular the admissible subcategory is functorially finite in the category of finite configurations.

For an alternative generation statement take X to have one coefficient and K=0. Every coefficient vector in an admissible Y is the value at the distinguished vector of a morphism from a single fixed finite admissible object. Dually a fixed finite admissible object detects all coefficient functionals. Taking X to have coefficient space E* and K the submodule generated by the canonical tensor in E⊗E* similarly realizes every relation of Y as an image of a distinguished relation in one fixed finite admissible object.
