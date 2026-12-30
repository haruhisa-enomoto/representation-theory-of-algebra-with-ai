# Mixed differences across a wide torsion interval

Date: 2026-12-07T02:08:06+09:00

Agent: OpenAI Codex, specialization discovery agent.

Status: proved/agent, pending independent audit and owner check.

Work over an algebraically closed field. Assume A is split basic E-finite. Write U_g for the unique rigid presentation at g, M_g=H^0(U_g), N_g=H^{-1}(νU_g), and E(g,h)=dim Hom(M_h,N_g). Put P_i=Ae_i and I_i=D(e_iA). All modules are left modules. For g≤g′, coordinatewise, put w=g′−g. The general extension triangle

    P_w → U_g′ → U_g → P_w[1]

exists since E(P_w,U_g)=0; in presentation coordinates use a generic added row into P_w and remove contractible summands. Thus M_g′→M_g is surjective with kernel a quotient of P_w, and N_g′→N_g injective with cokernel a submodule of I_w. Choose a separate triangle for h≤h′ with shift z=h′−h. Set U′=M_h′, U=M_h, V=N_g, V′=N_g′, K=ker(U′→U) and Q=coker(V′→V). The mixed difference

    d = E(g,h′)+E(g′,h)−E(g,h)−E(g′,h′)

is the dimension of the vector space

    H = Hom(U′,V)/(Hom(U,V)+Hom(U′,V′))

because the two denominator subspaces intersect in Hom(U,V′). In particular d≥0. Restriction to K and projection to Q gives a map H→Hom(K,Q)→Hom(P_z,I_w) with injective second arrow. Its kernel has a canonical identification with the intersection in Ext¹(U,V′) of the images of Hom(K,V′) and Hom(U,Q), under the connecting maps for the two short exact sequences. Indeed a map with zero corner induces maps α:K→V′ and β:U→Q having equal pushed-out and pulled-back extension class. Conversely equality of extension classes exactly permits filling the diagram; the ambiguity is a map U→V′. The common class vanishes exactly when α extends to U′→V′ and β lifts to U→V, recovering the denominator.

## The formula

Let C, D be full chambers with associated torsion classes T_C⊆T_D. Suppose the interval is wide, in the sense that W=T_D∩F_C is wide in mod A. Under E-finiteness write λ:A→Γ for the finite-dimensional ordinary universal localization with restriction image W (Claim 14). In particular the assumptions hold for adjacent chambers oriented by inclusion, and for extremal Bongartz and co-Bongartz completions at any presilting face. Suppose g,g+e_i lie in the interior of C and h,h+e_j lie in the interior of D. Then H identifies with D(e_iΓe_j), and H→Hom(P_j,I_i) identifies with Dλ on that corner. In particular

    d = dim e_iΓe_j,
    dim ker(H→Hom(K,Q)) = dim e_iΓe_j−dim λ(e_iAe_j).

For arbitrary positive shifts staying in the same respective chambers, the two equalities hold on block sums of the indicated corners.

Indeed, for U∈{M_h,M_h′}, V∈{N_g,N_g′}, let P(U)=U/t_CU and J(V)=t_DV. These belong to W by quotient closure of T_D and submodule closure of F_C. Each map U→V corresponds functorially to a unique map P(U)→J(V). Moreover P(U) is projective in W since for X∈W we have Hom(P(U),X)=Hom(U,X) and U is Ext-projective in T_D. Dually J(V) is injective in W. Thus P(U′)→P(U) is a split epimorphism (the ordinary map is onto) and J(V′)→J(V) is a split monomorphism. On writing P for the first kernel and I for the second cokernel, H identifies naturally with Hom_W(P,I).

Apply Hom(-,X) to P_j→U_h′→U_h→P_j[1] for X∈W in degree zero. The vanishing Hom(U_h,X[1])=0 follows from X∈T_D, and Hom(P_j[1],X)=0. Thus Hom_W(P,X) identifies with Hom_A(P_j,X) via the natural map P_j→P coming from the triangle. This represents extension of scalars, so P=Γe_j with the canonical unit on P_j. For the other factor apply Hom(X,-) to the Nakayama image of P_i→U_g′→U_g→P_i[1], shifted by −1. Here Hom(X,νU[-1])=Hom(X,N_U), and the map Hom(X,I_i)→Hom(X,νU_g′) has zero target because the latter identifies by Serre duality with D Hom(U_g′,X)=0 as X∈F_C. Hence Hom_W(X,I)=Hom_A(X,I_i), via the triangle-induced I→I_i. Thus I=D(e_iΓ) with the coinduction counit. Under this representability the composite map Hom_W(P,I)→Hom(P_j,I_i) is the dual to λ:e_iAe_j→e_iΓe_j. Indeed it evaluates a linear functional on Γ at λ(a) for each a∈e_iAe_j. This proves both identities.

In the adjacent case W=Filt(B) for the wall brick B. Then Γ≃Mat_m(Λ), where Λ is a basic local algebra and m=dim_k B. Since the projective Γe_j decomposes as b_j copies of the unique indecomposable (Γe_j need not itself be primitive), the mixed difference is (dim_k Λ)b_i b_j with b=dim B. There are always integral choices g,h with both shifted points still in the requisite chamber, by scaling any integral interiors. Thus bounding adjacent mixed differences amounts exactly to bounding the sizes of the rank-one localizations. Uniform boundedness of wall-brick dimensions is equivalent to brick-finiteness here: the former bounds the finite set of possible nonnegative integral wall normals, hence the number of walls of a simplicial fan, and finitely many support chambers cover all rational points. Conversely brick-finiteness gives finitely many localizations of this form, since W=Filt(B).

For example take any Dynkin E8 algebra and a wall for its highest-root brick. For the vertex i at coefficient 6, Λ=k and the mixed deficit d_ii is 36 while dim Hom(P_i,I_i)=dim e_iAe_i=1. The connecting-class correction is 35. Thus a naive uniform bound of deficits by individual A-corners fails already for finite type.

## All four extension orientations

In any two-term homotopy category use E(X,Y)=dim Hom_K(X,Y[1]), and let G′,H′ be extension middle terms of (G,R) and (H,S) in specified order. Put d=E(G,H′)+E(G′,H)−E(G,H)−E(G′,H′). All bounds below apply before any rigidity assumption. For a generic-weight statement it suffices that the opposite E for each chosen one-sided extension vanishes; the generic middle term then has the rigid presentation of the sum in E-finite type.

* If R→G′→G and S→H′→H, then d≥−E(R,S). Indeed the two horizontal maps E(G,H′)→E(G,H) and E(G′,H′)→E(G′,H) are surjective, since second extensions between two-term complexes vanish. Their kernels are images of the associated E(G,S) and E(G′,S). The cokernel between these kernels is a quotient of coker[E(G,S)→E(G′,S)] and thus of E(R,S). The same inequality applies when both triangles are reversed, by the duality induced by Hom_A(−,A) with normalization to degrees −1,0 and interchange of the two arguments.
* If R→G′→G and H→H′→S, then d≤dim Hom_K(R,S)−E(R,S). Write a(Y)=rank[Hom(R,Y)→Hom(G,Y[1])] and b=rank[Hom(R,S)→Hom(R,H[1])] for connecting maps. The long exact sequences give d+E(R,S)=b+a(H′)−a(H). By naturality a(H′)≤a(H)+dim im[Hom(R,H′)→Hom(R,S)]=a(H)+dim Hom(R,S)−b.
* If G→G′→R and S→H′→H, then d≤0. Here a(Y)=rank[Hom(G,Y)→Hom(R,Y[1])] and b=rank[Hom(R,H)→Hom(R,S[1])]. Again d+E(R,S)=b+a(H′)−a(H). By naturality the map from the first connecting image for H′ to that for H has kernel inside ker[E(R,H′)→E(R,H)] of dimension E(R,S)−b.

Consequently the matrix of the local mixed difference of any fixed r,s at an adjacent pair as above, for positive or signed r,s, is constrained in the applicable extension orientations. The mixed difference equals (dim Λ)(r·b)(s·b), since E is bilinear on pairs of fixed chambers and its standard-coordinate mixed differences were computed above. In the parallel forward orientation, for example, suppose E(r,g)=E(s,h)=0 and r·b<0<s·b. Then (dim Λ)(−r·b)(s·b)≤E(r,s). Taking s=[A] gives (dim Λ)(−r·b)|B|≤dim N_r. The weaker length bound admits a module proof in case r is a chamber interior: T_−⊆T_r and B outside T_r force B∈F_r (a nonzero T_r-subobject would have quotient in T_−). Every nonzero map B→N_r is injective because every proper quotient is in T_−. The reverse opposite orientation with r=[A], E(h,s)=0, s·b>0 gives (dim Λ)|B|(s·b)≤dim Hom_K(A,U_s)=dim M_s.

For any i and 0<k<b_i we also obtain an actual single-unit-shift value E(x,x+e_i)=(dim Λ)k(b_i−k). Choose integral x_0 with x_0·b=−k (b primitive) and translate by a sufficiently large multiple of a single integral relative-interior wall point so that x=x_0+tv and x+e_i lie in the adjacent chamber interiors. This works by the facets' common hyperplane and the strict signs of all remaining chamber facets at v. The E pairing on that chamber product is exactly −(dim Λ)(g·b)(h·b): both factors are linear there, so its coefficients are minus the standard-coordinate mixed differences. A uniform bound for the single-unit E-values would bound b_i by the balanced k near b_i/2. Conversely a brick-finite A has a globally uniform single-unit bound: E(g,g+e_i) is separately bilinear on finitely many chamber pairs; for g and g+e_i whose straight segment meets any fixed collection of chambers, decompose the segment into at most that fixed finite number of pieces. A simpler direct proof is as follows. For fixed cones C,D, the polyhedron {g∈C:g+e_i∈D} has recession cone C∩D. On such a polyhedron E(g,g+e_i) is a quadratic polynomial with recession directions in the common face. Adding any weight v in C∩D leaves E(g,g+e_i) unchanged: the mixed expansions use E(v,g+e_i)=0 within D and E(g,v)=0 within C. Therefore this polynomial is bounded on the polyhedron, by Minkowski–Weyl. Finitely many pairs suffice. This equivalence holds with no restriction on chamber valencies in the infinite case.
