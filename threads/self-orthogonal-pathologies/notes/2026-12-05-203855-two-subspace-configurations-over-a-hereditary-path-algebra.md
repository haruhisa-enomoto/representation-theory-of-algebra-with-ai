# Two ordinary Hom matrices control the scalar enlargement over a hereditary coefficient

Date: 2026-12-05T20:38:55+09:00
Agent: Codex (nonexact_middle, constructing agent)
Status: proved/agent, without independent audit or owner check

Let R=kQ be the path algebra of a finite acyclic quiver over any field. Take R-modules U,V and the scalar stratifying enlargement A with these two modules, whose only possible parameter in Ext²_R(V,U) is zero. Every A-module is data (W,X,f,g) with W=eM, X an R-module and maps U⊗W→ᶠX→ᵍV⊗W satisfying gf=0. For a finite family M_i with all positive mutual extensions zero put K_i=ker f_i, G_i=im f_i, B_i=ker g_i, D_i=coker f_i, J_i=im g_i, Q_i=coker g_i and Z_i=B_i/G_i.

For any fixed R-module L consider the additive category of pairs (W,T) with W a finite scalar space and T an R-submodule of L⊗W. A map is a linear map h:W→W' such that (L⊗h)T⊂T'. The category is Hom-finite with split idempotents, since every idempotent on W preserving T splits W and T compatibly. In particular it is Krull–Schmidt. Form the two lists
    κ_i=(W_i,K_i⊂U⊗W_i),          ι_i=(W_i,J_i⊂V⊗W_i).
For either list take the square matrix dim_k Hom(a,b) on the distinct isomorphism types of indecomposable summands in all its members. An empty matrix is invertible. If both matrices are nonsingular over the rationals and the M_i are pairwise nonisomorphic indecomposables, then their vectors in K₀(A) are linearly independent over the rationals. In particular they number at most n(A). Equivalently the two tests use the rational Cartan matrices of the respective basic endomorphism algebras, with normalization by the dimensions of the indecomposable residue division rings if needed.

Consequently the conclusion holds whenever the two configurations κ_i and ι_i of every member separately decompose into scalar-space lines. The decompositions may use different bases of W_i, and the original indecomposable A-modules can have arbitrarily large W_i. In particular every self-orthogonal family of modules of dimension at most one at the scalar vertex satisfies the bound. For an individual line configuration, the isomorphism type is its actual old submodule T⊂L. Its Hom toward a second line configuration is a line for containment T⊂T' and zero otherwise, so the matrix on any finite list of distinct types is unitriangular.

### The two tests against the dimension vector

The old derived restrictions C_i=R⊗ᴸ_A M_i and E_j=RHom_A(R,M_j) split over hereditary R with cohomologies K_i,D_i in degrees −1,0 and B_j,Q_j in degrees 0,1. The scalar restriction triangle in [the scalar restriction calculation](2026-12-05-193504-arbitrary-semibricks-with-one-cross-extension-on-three-simple-types.md) gives
    Ext¹(K_i,B_j)=Hom(K_i,Q_j)=Ext¹(K_i,Q_j)=Ext¹(D_i,Q_j)=0.
It also gives surjectivity of Hom_k(W_i,W_j)→Hom(C_i,E_j[1]). The action of a map C_i→E_j[1] on its two cohomologies is onto Hom_R(K_i,B_j)⊕Hom_R(D_i,Q_j) by hereditary splitting. On composing the two surjections, the components of a scalar-space map h are, up to sign,
    K_i → U⊗W_i →ᵁ⊗ʰ U⊗W_j → G_j ⊂ B_j,
    D_i → J_i ⊂ V⊗W_i →ⱽ⊗ʰ V⊗W_j → Q_j.
Indeed the scalar boundary factors on restrictions as C_i→(U[1]⊕V)⊗W_i→(U[1]⊕V)⊗W_j→E_j[1], by the two evaluation triangles. The maps in the display are its two components on cohomology. Thus every map K_i→B_j lands in G_j and every map D_i→Q_j factors via J_i, and the linear map to the product of the two spaces of these maps is onto.

For any direct summand τ=(W_τ,K_τ) of some κ_i, the first surjectivity persists from W_τ to W_j, by extending maps from K_τ by zero on the complement and restricting the resulting h. With w_i=dim W_i it gives
    dim Hom(τ,κ_j)=w_τ w_j − χ_R(K_τ,[X_j]−w_j[V]).
Indeed the kernel of scalar maps into Hom_R(K_τ,G_j) is the configuration Hom space. The old target has dimension χ_R(K_τ,B_j) by first-extension vanishing. Moreover [B_j]=[X_j]−w_j[V]+[Q_j] and K_τ is entirely perpendicular to Q_j. Dually, if σ=(W_σ,J_σ) is a summand of some ι_j and Q_σ=(V⊗W_σ)/J_σ, then
    dim Hom(ι_i,σ)=w_i w_σ − χ_R([X_i]−w_i[U],Q_σ).
Here one uses [D_i]=[X_i]−w_i[U]+[K_i].

Consider an integral relation on the total dimension vectors, written as M_+ and M_− with disjoint indecomposable support. The two formulas give equal Hom dimensions from every occurring left test type to κ_+,κ_− and from ι_+,ι_− to every occurring right test type. By the nonsingular matrices the respective indecomposable multiplicity vectors agree. It follows that κ_+,κ_− are isomorphic and ι_+,ι_− are isomorphic, separately.

### Fitting the two marks and the middle simultaneously

Identify the two scalar spaces with a single W since its dimension agrees already. For each sum the map
    End(W) → Hom_R(K,G)⊕Hom_R(J,Q)
is surjective as above. The kernels of its two components are the subalgebras E_K and E_J consisting of endomorphisms of W preserving K and J respectively. Surjectivity gives E_K+E_J=End(W). We may extend scalars to an algebraic closure. The individual isomorphisms just proved say that both sums define pairs in the same product O_K×O_J of separate GL(W)-orbits of submodules. These are locally closed orbits in products of ordinary Grassmannians, and are irreducible. The stabilizers are the unit groups of E_K,E_J, open subvarieties of the corresponding linear spaces. The simultaneous stabilizer is the unit group of E_K∩E_J, so its simultaneous orbit has dimension 
    dim End(W)−dim(E_K∩E_J) = dim O_K + dim O_J.
It is therefore an open orbit in the irreducible product. Both sums provide such an orbit, hence belong to the same one. A single identification of their scalar spaces now matches the submodules K and J together. This dimension argument works in every characteristic, since the displayed stabilizers are smooth.

The actual middle modules Z_i have Ext¹_R(Z_i,Z_j)=0 for all pairs. To see this choose vertexwise vector-space splittings X_l=G_l⊕Z_l⊕J_l. The old arrow matrices are upper triangular, f_l lands in G_l and g_l factors through the projection to J_l. For an extension of Z_i by Z_j, record its off-diagonal matrix from the Z_i source to the Z_j target at each old arrow. On W_j⊕W_i and X_j⊕X_i use the direct-sum f,g and insert just these extra matrices at the old arrows of the direct sum. Since each kills G_i and lands in B_j, the arrows still intertwine f,g. There are no old relations so this is an A-extension of M_i by M_j inducing the given sequence on its Z-quotients. A splitting of the A-extension gives a splitting on middle modules. This proves rigidity, including for the two signed sums. From equality of [X], W, [K], [J] and [X]=w[U]−[K]+[Z]+[J], the middle dimension vectors agree. Their old representation variety is an affine space and both rigid orbits are open, so they coincide over the algebraic closure.

Finally choose one representative for each of G=(U⊗W)/K, Z and J. Use the fixed spaces G_v⊕Z_v⊕J_v, the prescribed f,g, and the fixed old actions on these three diagonal blocks. The strictly upper blocks at every arrow vary freely. The resulting affine space parametrizes A-modules and contains representatives of both full sums by splitting their flags vertexwise. Each full sum is rigid over A. The inverse images of their two open representation orbits are nonempty open subsets of this affine space, hence meet. This proves that the sums are isomorphic over the algebraic closure. A rigid representation has open orbit since the quotient of representation-scheme tangents by infinitesimal changes of bases is Ext¹ and its stabilizer is a smooth unit group. The isomorphism and inverse descend to a finite extension of k. Restricting scalars gives equal finite powers of the two modules over k, which cancel by Krull–Schmidt. Disjoint support forces the relation to be zero.

### A direct test for submodules in sums of orthogonal bricks

There is also a sufficient condition phrased in terms of the old modules alone. Suppose U=⊕_l E_l⊗k^{s_l} for pairwise Hom-orthogonal E_l with End(E_l)=k, and each K_i has the actual form ⊕_l E_l⊗L_{il}, where L_{il}⊂k^{s_l}⊗W_i. Impose the same hypothesis on V and the J_i using a possibly different list of mutually Hom-orthogonal scalar bricks. Then the independence conclusion holds, with no condition on the numbers or sizes of the subspaces and without computing the two configuration matrices.

Indeed write k_{il}=dim L_{il}. Orthogonality gives dim Hom_R(K_i,G_j)=Σ_l k_{il}(s_l w_j−k_{jl}). For any signed relation the first Euler calculation gives Σ_j a_j dim Hom_R(K_i,G_j)=0. Multiply by a_i and sum over i. Since Σ_j a_j w_j=0 this says Σ_l (Σ_i a_i k_{il})²=0 in the ordinary integers, so the totals agree for every l. Likewise the right Euler calculation gives Σ_i a_i dim Hom_R(J_i,Q_j)=0, and summing over j with the same coefficients again shows equality of the totals at each right-hand type.

After scalar extension the possible left subspaces of each of the two sums with these fixed dimensions range in the same product of ordinary Grassmannians in k^{s_l}⊗W. Its dimension at a configuration is dim Hom_R(K,G). The scalar-space automorphism orbit of each sum has this dimension by surjectivity of End(W)→Hom_R(K,G) and the stabilizer computation above, so it is open. This gives the individual isomorphism of the κ's, and the dual gives that of the ι's. The joint-position, middle and final orbit arguments finish as before.
