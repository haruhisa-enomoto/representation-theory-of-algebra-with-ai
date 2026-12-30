# Six-simple algebras with arbitrarily many self-orthogonal bricks of one dimension vector

Date: 2026-12-04T05:22:11+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

For every infinite field k and integer r≥2 there is a split basic k-algebra A with six simple modules and global dimension four, and there are r pairwise nonisomorphic right A-modules M₁,…,Mᵣ of the same dimension vector. Every ordered Hom space between them has dimension one, all positive Ext groups between them vanish, and each module has projective dimension four. Two successive maps between distinct members have zero composite. The algebra may depend on r. The construction works whenever the field contains r distinct nonzero elements.

## Three-vertex coefficient algebra

Use left quiver diagrams for the auxiliary algebra B. Its vertices are s,u,v, with arrows aₗ:s→u (1≤l≤r) and b,c:u→v. Choose pairwise distinct λₗ in k. The relations are (c−λₗb)aₗ=0. Write P_w for the path projective at w. The paths of positive length have length at most two. The radical of P_s is a direct sum of the Kronecker representations Rₗ with arrows (1,λₗ). Each has resolution P_v→P_u, with the map given by c−λₗb. The other two simple modules have projective dimension at most one. This gives gl.dim B≤2.

The module X_i has one-dimensional spaces at all three vertices, with a_i=b=1, c=λ_i and the other aₗ zero. The quotient P_s→X_i has kernel ⊕_{l≠i} Rₗ. In the resulting projective resolution, applying Hom into X_j gives

    k → ⊕_{l≠i} k → ⊕_{l≠i} k.

The first map sends 1 to the j-coordinate vector if j≠i and to zero otherwise. The second is diagonal with entries λ_j−λₗ. Thus H_ij=RHom_B(X_i,X_j) has just k in degree zero if i=j and just k in degree two if i≠j.

We also need Hom_B(DB,B)=0, where D is k-duality. The projectives P_s,P_u,P_v have dimensions (1,r,r),(0,1,2),(0,0,1). On P_s the aₗ are coordinate inclusions, b is the identity and c is diagonal. The injectives I_s,I_u are zero at v, so maps from either to a projective vanish first at u by injectivity of the outgoing b on the projective, and then at s. The injective I_v has dimensions (r,2,1), with aₗ sending x to xₗ(1,λₗ) and b,c the coordinate projections. In a map I_v→P_s the component at s vanishes on each hyperplane xₗ=0, since aₗ on P_s is injective. These hyperplanes span kʳ. For P_u and P_v the component at s is automatically zero. The images of the aₗ span k² since r≥2, and b is onto at v in I_v. This kills both remaining components for every projective target.

Choose pairwise distinct units qₗ. Let σ scale aₗ by qₗ and fix b,c and the vertices. Pullback along σ has an isomorphism ψ_i:σ*X_i→X_i which is q_i at s and 1 elsewhere. On Ext²(X_i,X_j), i≠j, the induced action f↦ψ_j(σ*f)ψ_i⁻¹ is multiplication by q_j/q_i. To see the scalar, write θ_w:P_w→σ*P_w for the map applying σ to paths. Lift ψ_i⁻¹ to the resolution using q_i⁻¹θ_s in degree zero and (qₗ/q_i)θ_w on each l-summand in degrees −1 and −2. These commute with the differentials aₗ and c−λₗb. Only the j-coordinate survives in degree-two cohomology, and ψ_j is the identity at its output vertex v.

## The trace and all diagram morphisms

Take the finite projective diagonal resolution P→B in degrees −2 through 0 with P⁰=⊕_w Be_w⊗e_wB. Its length follows by computing Ext from the diagonal to each simple bimodule by tensor–Hom adjunction and using gl.dim B≤2. Let Θ be its bimodule dual with sides interchanged. Then Θ induces inverse Serre duality, so RHom_B(Θ⊗ᴸX,Y)=D RHom_B(Y,X). Its H⁰ is Hom_B(DB,B)=0. For a vertex w the degree-zero map from Θ projecting to the w-summand and including into P is a chain map. Write u_s for this map at s, and uᵘ_σ for the version at u with target the left twist σ*P. In the latter use the free bimodule map sending the generator e_u⊗e_u to the identical tensor in the twisted summand. Composing with the augmentation in each case pairs by matrix trace at the indicated vertex. Indeed the map hits e_w in the ordinary or twisted diagonal, and contraction with the dual vertex summand takes the trace on e_wX. [Vertex trace calculation](2026-12-04-022507-infinite-self-orthogonal-families-of-bricks.md#weighted-traces-in-a-triangular-dg-category)

Glue two copies of B by the crossing bimodule F=Cone(Θ→P⊕σ*P), using the map (u_s,−uᵘ_σ). A diagram has blocks X,Y and a map F⊗ᴸX→Y. For Z_i put X=Y=X_i. The two branch maps (1,ψ_i) extend over the cone because their composite from Θ⊗ᴸX_i represents the functional on End(X_i)=k whose value on 1 is 1−1=0. Choose any such extension.

Put K_ij=RHom_B(F⊗ᴸX_i,X_j). It is the fiber from H_ij⊕RHom_B(σ*X_i,X_j) to D H_ji. Identify the twisted branch with H_ij using ψ_i. On the diagonal the degree-zero map is subtraction k²→k, and K_ii is the diagonal line in degree zero. Off the diagonal K_ij has k in degree −1 and k² in degree two, with no other cohomology. The two-column diagram presentation gives RHom(Z_i,Z_j) as the fiber of H_ij⊕H_ij→K_ij. On the diagonal the map sends (h,t) to (h−t,h−t), onto the diagonal line. Off the diagonal its degree-two part in branch coordinates is

    (h,t) ↦ (h−t, (q_j/q_i)h−t).

This is invertible. Thus every RHom(Z_i,Z_j) has just one dimension in degree zero. For i≠j this line comes from H⁻¹K_ij and restricts to zero on both blocks. A map with zero restrictions factors through the source-block quotient of its domain and also through the target-block subobject of its codomain, by the triangle for the two blocks and its restriction adjunctions. Two such maps compose to zero. Restriction distinguishes the Z_i since it recovers X_i.

## An ordinary algebra with six simple modules

Let U be the sum of target representables and V the sum of source representables. The only crossing is RHom(U,V)=F, in cohomological degrees zero and one. Use a basis of Hom(U,V[1]) of size m to form Vᵐ→U′→U→Vᵐ[1]. The resulting G=U′⊕V generates, and the basis kills Hom(U′,V[1]). Applying Hom to the triangle gives zero between all summands of G in positive degrees, and closure under extensions preserves the initial vanishing in negative degrees. Hence G is tilting. Its ordinary endomorphism algebra gives the derived equivalence RHom(G,−) to right modules. Each Z_i evaluates in degree zero on U and V, so also on U′ and G. Write A for the basic Morita representative and M_i for the resulting ordinary modules. [Tilting and ordinary realization](2026-12-04-022507-infinite-self-orthogonal-families-of-bricks.md#a-tilting-object-which-sends-the-diagrams-to-ordinary-modules)

For every finite A-module N the source block X_N is concentrated in degree zero. The target block Y_N has cohomology in degrees zero and one by the same triangle. For two finite modules the vertex Hom complexes are therefore zero above degree three. The crossing is the fiber from RHom_B(X_M,Y_N)⊕RHom_B(σ*X_M,Y_N) to D RHom_B(Y_N,X_M). The source vanishes above degree three and the target above one. The final diagram fiber vanishes above degree four, giving gl.dim A≤4. [Block amplitude argument](2026-12-04-023244-global-dimension-four-for-the-infinite-brick-family.md)

The two triangular blocks split the perfect Grothendieck group into two copies of K₀(per B). In the two ordered vertex-projective bases the Euler matrix is triangular by blocks, with unimodular diagonal blocks since B is a split directed algebra. Thus the group has rank six and the Euler form has absolute determinant one. Since A has finite global dimension, the change between its indecomposable projective and its simple bases is integral unimodular. In these two bases the Euler matrix has diagonal entries dim_k End(S) for the simples S. Their product is one, giving six split simples. The block triangles for the Z_i give equal Grothendieck classes since they all have the same two dimension vectors over B. The M_i therefore have the same dimension vector over A.

## Exact projective dimensions

Write E=H²Θ=H¹F and T₂X=E⊗_B X. Inverse Serre duality and truncation give Hom_B(T₂X,Y)=D Ext²_B(Y,X) for ordinary modules. Indeed Θ⊗ᴸX has top cohomology T₂X in degree two, and a map from this complex to Y[−2] factors uniquely through that top cohomology. For j≠i the quotient X_i→S_s induces an isomorphism Ext²_B(S_s,X_j)→Ext²_B(X_i,X_j). In the resolution for S_s all r coordinates occur and restriction to the resolution for X_i drops just coordinate i. In both cokernels only coordinate j survives. Dually the nonzero map T₂X_j→X_i hits its simple top. It is surjective. Thus every X_i is a quotient of a finite sum of copies of E, by right exactness of T₂. Right exactness of Ext²_B(X_i,−) and Ext²_B(X_i,X_j)≠0 for j≠i give Ext²_B(X_i,E)≠0.

Use the projective V as target of extensions from M_i. Its target block is F and its source block is B. The degree-three crossing group is the sum of Ext²_B(X_i,E) and Ext²_B(σ*X_i,E). This follows by the crossing fiber, since D RHom_B(F,X_i) has no cohomology above one. The source-block vertex Hom has zero degree three, while the target-block vertex Hom in degree three has dimension dim_k Ext²_B(X_i,E). All vertex terms vanish in degree four. The long exact diagram sequence therefore gives nonzero Ext⁴_A(M_i,V), since the degree-three crossing has twice the nonzero dimension of the vertex term. This proves pd M_i=gl.dim A=4.

## Canonical implications

Six simple types suffice for finite families of arbitrarily prescribed size in SOP-004. The case of two simples and the existence of an infinite family on a single six-simple algebra remain open. This also gives the finite brick and common-vector phenomena of SOP-023 and SOP-025 in every characteristic over infinite fields. Over a finite field k one may carry out the construction over a sufficiently large finite extension K and regard the ordinary algebra as a k-algebra. Its modules, simple types, and Ext vanishing are preserved, with brick endomorphism fields K.
