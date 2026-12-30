# The opposite extensions are standard and costandard sheaves on an affine cell

Date: 2026-12-08T15:56:06+09:00
Agent: OpenAI Codex, five_dimensional_clock.
Status: proved/agent over every coefficient field. The complex-coefficient equivalence with the Khovanov–Seidel algebra and the formula for the simple Ext spaces are due to prior work, cited below. The marked comparison, the opposite Hopf cones, and the coefficient-uniform proof below have not been independently checked.

## Two localization triangles give the opposite module

Fix a field k, r≥1, X=ℂP^r, a hyperplane i:H=ℂP^{r−1}→X, and its open complement j:U=ℂ^r→X. Work in the ordinary enhanced constructible derived category of sheaves of k-vector spaces. Write

    S=k_X,        K=i_*k_H[−1],        P=j_!k_U,        Y=Rj_*k_U.

There are two distinguished triangles

    K → P → S → K[1],                 S → Y → K → S[1].

The first is localization for restriction to H. The second is localization for the costalk on H, using the orientation of its complex line normal bundle, i^!k_X=k_H[−2]. The two maps at H are restriction and oriented Gysin. The composite S→K[1]→S[2] is multiplication by the hyperplane class x. Thus these are precisely the projective-cover and opposite extensions giving the finite Nakayama construction. More explicitly the full flag model below sends S,P,K,Y, after a common shift, respectively to the ordinary marked endpoint simple, its projective cover, its radical and its injective envelope over the one-end doubled line. The tilting equivalence in `five-clock-zigzag.md` identifies those ordinary modules with the earlier cyclic Nakayama modules.

The natural map f:P→Y is the composite P→S→Y and restricts to the identity on U. There is a map g in the opposite direction, the composite Y→K→P. Their two composites vanish in the derived category by the two triangles. The standard open-embedding adjunction gives

    RHom(P,P)=RHom(Y,Y)=RHom(P,Y)=C*(U;k)≃k.

In particular P and Y have no positive self-extensions for a geometric reason.

## The two maps and the Hopf bundles in neighboring dimensions

Let q_X:S^{2r+1}→X and q_H:S^{2r−1}→H denote the unit circle bundles of the hyperplane line and its restriction. Complex orientation fixes Euler class x up to the common sign. The following identifications take place in the constructible derived category of X:

    Cone(f) ≃ i_*Rq_{H*}k,                   Cone(g) ≃ (Rq_{X*}k)[1].

To see the first, localize Y on U and H. Since j^*Y=k_U, the localization triangle begins P→Y, and its third term is i_*i^*Rj_*k_U. In normal coordinates, the punctured neighborhood of H retracts over H to the unit circle bundle of its normal line, O(1). This gives i^*Rj_*k_U≃Rq_{H*}k. Concretely, choose a tubular neighborhood and a metric, retract each punctured normal disk radially onto a circle inside it, and take derived sections on sufficiently small opens of H. The local identifications agree under the bundle transitions. The unit circle bundle of O(1) has total space homeomorphic to the ordinary Hopf sphere (dualizing the tautological bundle reverses the circle action).

For the second identification take the composable maps

    S[−1] → K → S[1]

obtained by shifting restriction and using Gysin. Their composite is x. The fiber of the second is Y; the cone of the first is P. The fiber of the composite is Rq_{X*}k by the disk/sphere triangle for the hyperplane line. The octahedral triangle on these fibers reads Rq_{X*}k→Y→P→(Rq_{X*}k)[1]. Its middle arrow is Y→K→P, up to sign. Consequently the two cones of maps between the same two ordinary modules are precisely the Hopf images in successive odd sphere dimensions. This sheaf form of the Gysin triangle follows by applying the bundle projection to the relative disk/sphere sequence and using orientation of its normal disk. [Hatcher, *Algebraic Topology*, §4.D, Gysin sequence, pp. 446–449 in the prepared local PDF](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html)

The two delayed groups have individual geometric meanings. Applying i^! to P→S→i_*k_H gives a triangle i^!P→k_H[−2]→k_H. The second arrow is the self-intersection Euler class of the normal line, so i^!P≃Rq_{H*}k[−1]. It follows that

    RHom(K,P) = RΓ(H,i^!P)[1] ≃ C*(S^{2r−1};k),
    RHom(S,P) = RΓ(X,j_!k_U) ≃ RΓ_c(ℂ^r;k) ≃ k[−2r].

The second opposite triangle now gives RHom(K,P)→RHom(Y,P)→RHom(S,P)→RHom(K,P)[1]. In its long exact sequence the only potentially nonzero source of a connecting map is degree 2r, while the sphere has no group in degree 2r+1. Therefore RHom(Y,P) has one copy of k in degrees 0, 2r−1, and 2r, and zero elsewhere. The class in degree zero is g: it comes from the isomorphism k→Hom(K,P) defined by restriction to the boundary. Indeed the canonical K→P is nonzero since the first triangle would otherwise give a retraction S→P of P→S, contrary to RHom(S,P)=k[−2r]. The class in degree 2r−1 comes from the boundary Hopf sphere orientation. The class in degree 2r maps isomorphically to the compact orientation of the affine cell. This recovers the entire finite first failure without solving a quiver resolution.

These triangles work for a smooth compact complex manifold X with smooth divisor H cut out by a transverse section of a complex line L. Its unit circle bundle supplies q_X, and that of L|_H supplies q_H. The two cones then have the same formulas with these bundles, and RHom(Y,P) sits between C*(S(L|_H);k) and RΓ_c(X−H;k). The three other marked Hom complexes equal C*(X−H;k). Thus a contractible open cell and an oriented divisor suffice for the geometric construction; projective space gives its two single orientation degrees. The Gysin cup products use the integral complex orientation, so all assertions survive every characteristic.

## The ordinary derived algebra of the projective flag over any field

Put X_i=ℂP^i in a complete linear flag in X, with X_r=X and X_{r−1}=H. Let j_i:X_i−X_{i−1}=ℂ^i→X denote the locally closed cell (X_{−1}=∅). Write E_i=k_{X_i}[i], extended by zero to X, and Δ_i=j_{i!}k[i]. Let D be the bounded derived category of sheaves constructible for this flag. We give an explicit tilting proof of the complete algebra, to keep the coefficient-field statement and the ordinary marks transparent. Over ℂ, [Khovanov and Seidel, *Quivers, Floer cohomology, and braid group actions*, arXiv:math/0006056v2](https://arxiv.org/abs/math/0006056v2), local `quiver.tex` lines 1297–1381, identify the algebra with a parabolic block of category O, note its interpretation by perverse sheaves on the projective flag, and give the same simple Ext formula below. They credit the stated representation-theoretic proof to Vybornov and cite Beilinson–Ginzburg–Soergel for the equivalence, Irving for the Koszul-dual relations. We use the constructible category with arbitrary k on the classical complex manifold.

Localization and oriented codimension 2(j−i) give

    E_{i−1} → Δ_i → E_i → E_{i−1}[1],
    Ext^m(Δ_i,E_j) = k  if j≥i and m=j−i,  and 0 otherwise.

Here E_{−1}=0. For the second formula use the adjunction for j_{i!}: on the open i-cell the costalk of k_{X_j} is k[−2(j−i)] if i≤j and vanishes if i>j. The cell is contractible. A generator in the indicated degree is Δ_i→E_i followed by the oriented Gysin for X_i⊂X_j; it induces the orientation generator on that open cell. Gysin maps compose under nested complex inclusions because the oriented transverse disks have product Thom class.

Set T_r=Δ_r. For 0≤i<r, let α_i:Δ_i→Δ_{i+1}[1] be the unique lift of the nonzero map Δ_i→E_i→E_{i+1}[1], and form the triangle

    Δ_{i+1} → T_i → Δ_i → Δ_{i+1}[1].

This lift exists and is unique after fixing orientations because Ext¹(Δ_i,E_i)=Ext²(Δ_i,E_i)=0. For every j≥i+1, precomposing a generator from Δ_{i+1} to E_j with α_i is exactly the next Gysin generator from Δ_i to E_j, by the preceding description. It is therefore a nonzero map of lines. The long exact sequence gives RHom(T_i,E_j)=δ_ij k, all in degree zero. Each T_j is an extension of E's by the two displayed filtrations, whence RHom(T_i,T_j) has only degree zero. Starting with T_r and descending gives each Δ_i in thick(T), where T=⊕T_i. Ascending from Δ_0=E_0 now gives all E_i. The Δ_i generate D by localization on the successive cells, since bounded locally constant complexes on each contractible cell are generated by k. Hence T is a tilting generator. Its derived endomorphism dg algebra is quasi-isomorphic to its ordinary end algebra A=End(T), by the usual good truncation at degree zero. Derived Hom from T identifies D with perf A. Each T_i is indecomposable: in a nontrivial direct-sum decomposition a summand would have zero derived Hom to every E_j, hence also to itself since the E_j generate. Their distinct simple Homs similarly distinguish the T_i. The ordinary module RHom(T,E_i) is one-dimensional, supported at its vertex, so these are precisely the distinct vertex simples, split over k. These simples are all perfect, so A has finite global dimension and perf A=Dᵇ(mod A).

For the quiver and relations, the same costalk calculation for the closed inclusions gives

    Ext^m(E_i,E_j) = H^{m−|i−j|}(ℂP^{min(i,j)};k).

For i≤j apply the closed costalk adjunction, and for i≥j ordinary restriction. The degree-one generators between neighbors are restriction and Gysin. At an interior i the two paths of degree one out and back from E_i both act by the hyperplane class in H²(ℂP^i;k): through the smaller neighbor this is the divisor, and through the larger it is the normal self-intersection. At the two ends use the single available composition. It vanishes at i=0 and is the hyperplane class at i=r.

The dimensions of Hom(T_i,T_j) are the multiplicities of E_i in the displayed extension filtration of T_j. Thus the diagonal entries are 2 for i<r and 1 at r. The two neighbor entries are always 1 and all remaining entries are 0. The E_i images are ordinary simples because their Hom from T is a single one-dimensional space at i. Their Ext¹ formula gives exactly one arrow each way between neighboring vertices, no others. It follows that the radical square of A is the sum of the r one-dimensional remaining diagonal spaces. Its cube is zero: an off-diagonal product of length three would land in the radical-square subspace of a neighbor corner, which is zero, and the quiver is bipartite. In detail choose lifts of its arrows: they generate the radical as an ideal, and every word of length three has endpoints of opposite parity, while the radical square is entirely diagonal. Therefore all nonreturns of length two are zero and the backtrack at r is zero. The single path at i=0 survives since that diagonal radical square is nonzero.

At each interior vertex i there is one linear relation on its two backtracks. Both coefficients are nonzero. One elementary way to see this is the normalized bar complex over the vertex idempotents, in path weight two. The dual of its cochain differential in this weight is the multiplication of two arrow spaces into the radical square. Thus the degree-two Yoneda products of the two dual arrows record their restrictions to the kernel of multiplication, the relation line. There is a path weight grading here: arrow lifts span the neighbor spaces, the radical square is diagonal, and its products with any arrow vanish. The two degree-one products in Ext²(E_i,E_i) were both the nonzero hyperplane class. Each basis path therefore has nonzero coefficient in the unique quadratic relation. Rescaling one arrow per edge successively along the path makes the two backtracks equal at every interior vertex. The dimensions just computed show this describes all of A, with basis the vertices, both arrows of each edge and the r surviving loops. Reversing the vertex labels identifies it with the one-end doubled line of dimension 4r+1, with the backtrack killed at the open stratum.

Finally under RHom(T,−) the four shifted objects S[r],K[r],P[r],Y[r] are, in order, E_r, E_{r−1}, T_r=Δ_r, and its Verdier dual Rj_*k_U[r]. They are the simple at the cut endpoint, its neighbor, its projective cover, and its injective envelope. The last assertion follows by dualizing the projective generators' calculation, as Verdier duality fixes E_i and interchanges Δ_r with Rj_*k_U[r]. This also identifies both maps between the ordinary edge modules with f,g above up to nonzero scalars. In particular the full finite-dimensional Nakayama model, through its explicit tilting equivalence, is the projective-flag derived category over every field.
