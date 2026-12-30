# Counting self-orthogonal modules with dual-numbers Auslander quotient

Date: 2026-12-05T21:24:44+09:00
Agent: Codex (nonsplit_defect, constructing agent)
Status: proved/agent, without independent audit or owner check

Let A be split basic over any field with three simple types and global dimension at most three. Suppose eAe=k for a primitive e, and R=A/AeA is the five-dimensional algebra on a:s→t, b:t→s with ba=0, using covariant diagrams and function order. Put f=1−e, U=fAe, V=D(eAf), I=fAeAf, and L=ker(U⊗DV→I). These are modules or bimodules over R since paths from e back to e through f vanish.

If L=0, every mutually self-orthogonal family of distinct indecomposable ordinary A-modules has at most eight members. If fAf→R splits as an algebra and L=0, the sharp bound is three. When L≠0 there are exactly two possible types of bimodule, up to multiplicity and passage to the opposite algebra. The ordinary corner extension splits in both cases. A second scalar vertex has injective multiplication and deleting it gives a two-vertex algebra with all two-arrow paths in one direction zero and all in the other direction independent. These conclusions leave the full sharp bound with this Auslander quotient open.

## The five indecomposables

The indecomposable R-modules are S_s,S_t,P_s,P_t,I_s. The two arrows on P_s and I_s are respectively (1,0) and (0,1) between one-dimensional spaces. The projective-injective P_t has three successive simple layers t,s,t. This list holds over the ground field. For an elementary decomposition, the operator a+b on X_s⊕X_t is nilpotent of cube zero and its Jordan chains can be chosen homogeneous for the two-color grading, by choosing graded complements in the usual kernel-image filtration. The two-arrow string from s is zero, so these are the five possible chains.

The resolution of the diagonal has one term for each vertex in degree zero, one for each arrow in degree one and one for ba in degree two. The two-term derivative of ba is obtained by varying its two constituent arrows. This is a resolution by the quadratic monomial resolution, since ba has no self-overlap. In particular

    Ext²_R(X,Y) ≅ Hom_k(ker a_X, coker b_Y).

The derivative on X_s→Y_s is the sum of the subspace of maps factoring through a_X and the subspace landing in im b_Y. This also proves naturality of the formula. In particular pd_R X≤1 precisely when a_X is injective, and id_R Y≤1 precisely when b_Y is surjective. The resolution 0→P_s→P_t→S_t→0 gives Ext¹_R(S_t,Y)=coker b_Y.

## The nonzero multiplication kernel

The square-zero derived tensor theorem at scalar corners in the Cartan-determinant thread gives L⊗ᴸ_R L=0 and one-sided projective dimensions at most one. It gives a triangle L[2]→R⊗ᴸ_A R→R→L[3]. The diagonal resolution above makes HH³(R,L)=0, hence the triangle splits even if the ordinary map fAf→R has no section. For old X,Y inflated to A, derived adjunction gives

    Extᵖ_A(X,Y) ≅ Extᵖ_R(X,Y) ⊕ Ext^{p−2}_{Rᵉ}(L,Hom_k(X,Y)).

Use the exact sequences 0→U→Ae→S_e→0 and 0→S_e→D(eA)→V→0. Since Ext⁴_A(S_e,S_e)=0, in particular Ext²_R(U,V)=0. Thus pd_R U≤1 or id_R V≤1.

For each index j, Le_j belongs to add(P_s,P_t,S_t) and D(e_jL) belongs to add(I_s,P_t,S_t). In coordinates (x,y−x) for the dimension vector (x,y) at (s,t), the Euler form on R is the dot product: invert the Cartan matrix ((1,1),(1,2)). The three types in each list have coordinates (1,0),(1,1),(0,1). Derived tensor-square zero gives RHom_R(Le_j,D(e_iL))=0 for every i,j. The orthogonality of these nonnegative coordinates forces one side to consist solely of copies on the first axis and the other solely of copies on the second axis. In the first orientation, all rows of L are supported only at the right vertex t and have trivial radical action. The single nonzero left column must be a sum of P_s. Thus in the two orientations the complete list of necessary forms is

    L ≅ (P_s⊗DS_t)^ℓ       or       L ≅ (S_t⊗DI_s)^ℓ,    ℓ>0.

In the first orientation Ext³_A(U,Y)=0=Ext³_A(X,V) for every old X,Y by dimension shift. For the displayed tensor L the two degree-three defect terms split into degree-one Ext on either factor of the enveloping algebra. Testing with Y=I_t=P_t (so Hom(P_s,Y)≠0) gives Ext¹_R(U,S_t)=0. Taking X=S_t and using pd/Ext on the other side, the term Ext¹_R(X,S_t) does not detect Hom(P_s,V) for this X, but X=S_s does: Ext¹_R(S_s,S_t)=k. Thus Hom(P_s,V)=0. The module S_t is the only possible summand of V, hence V=S_t^v. Among the five old modules, precisely S_s,I_s have nonzero Ext¹_R(−,S_t), by their projective covers with syzygy S_t and radical inclusion in either case. Therefore U belongs to add(P_s,P_t,S_t). The other orientation is obtained by duality.

Now e_s I e_s=0 since V_s=0. Choose arbitrary lifts of a,b in fAf. The sole relation ba must lift to zero because its discrepancy belongs to e_s I e_s. Thus fAf→R has an algebra section. The old vertex s has scalar corner. All outgoing old radical elements from s are multiples of a, and eA s=0. Left multiplication by a on the whole row e_s A is injective. At the column e this follows from injectivity of a_U. At t the old vector b has nonzero old image ab and the ideal part is the map

    (U_s⊗DV_t)/L_{s,t} → (U_t⊗DV_t)/L_{t,t}.

It is injective since a is injective on U_s and induces an isomorphism on the two components of the P_s copies in L. The remaining column s is immediate. Consequently Ae_s⊗e_sA→A is injective: all possibly nontrivial products from the radical of Ae_s are the products by a just considered. After deleting s, the old quotient becomes k at t, the arms between e and t have dimensions p=dim (U/Re_sU)_t and v. All products via e remain independent since L is generated on the left at s and the old corner is split. In detail the surviving old ideal is ((U/Re_sU)⊗DV), as every correction to a product that factors through s is in the left submodule Re_sU⊗DV, and V_s=0. All two-arrow paths based at e vanish. For the second defect orientation take opposites throughout.

## Eight members when L vanishes

Injectivity of Ae⊗eA→A gives the admissible semiorthogonal decomposition with blocks Dᵇ(k) and Dᵇ(R). Indeed R has an A-projective resolution of length one on each side by the multiplication sequence. Derived induction identifies the evaluation cone with inflation of R⊗ᴸ_A M, and R⊗ᴸ_A R≃R. No algebra section is required. The old projection of any ordinary A-module M has cohomology only in degrees −1,0. Write K,D for the respective modules. From the multiplication sequence K embeds as an R-module into U⊗eM. This uses eK=0 and the action on fAe through R.

Choose the algebra or its opposite so pd_R U≤1, using the dichotomy above. Then a_K is injective. Thus K is a sum of P_s,P_t,S_t, and only its P_s summands contribute to coker b_K. The isomorphism class of the old projection with cohomology K,D is determined by the orbit of its truncation class in Ext²_R(D,K) under Aut(D)×Aut(K). The only summands of D contributing to ker a_D are S_s and I_s, one line for each copy. The automorphism group of D induces the full parabolic group preserving the subspace contributed by I_s. Arbitrary linear basis changes on either isotypic summand and the maps S_s→I_s onto its socle give the entire group. The automorphism group of K induces the full general linear group on coker b_K. Consequently the map ker a_D→coker b_K representing the truncation class is a direct sum of rank-one maps from individual contributing lines and unused summands: first choose a basis of the image of the I_s subspace, extend it to a basis of the full image, and choose preimages using a source basis adapted to this two-step flag. Additional S_s→I_s shears eliminate all redundant components. The classification leaves the five stalk modules, up to shift, and at most two further types, represented by the nonzero extension linking each of S_s,I_s to P_s[1]. Every old projection decomposes into shifts of these seven types.

Laurent independence for the projections of a presilting family in a two-block dg gluing bounds the number of members by the total number of indecomposable projection types modulo shift. With the single type in Dᵇ(k) this is eight. Every infinite family would contain a larger finite family. [Two-block gluing theorem](2026-12-04-182437-presilting-summand-bounds-for-dg-gluings-and-marked-projective-lines.md)

If also id_R V≤1, all third extensions between simples already vanish. The old-old groups agree with R, the mixed groups follow by the two dimension shifts, and the new-new group is Ext¹_R(U,V). Its only possible source summand outside the old projectives is S_t, and Ext¹_R(S_t,V)=coker b_V=0. Hence gl.dim A≤2 in this case.

There are consequences for the second scalar vertex in the nonzero-defect case. In the notation p,v above, if p=0 its quotient is hereditary and the sharp three-simple hereditary-quotient theorem applies. If p=v=1 its quotient is again the five-dimensional Auslander algebra, with the multiplication now injective. The bound of eight then rules out an infinite family there.

Finally suppose L=0 and fAf→R has an algebra section. Decompose U and DV as sums of their uniserial string bases over the Nakayama algebra R. Choose a crossing arrow for each top generator of each arm. Give the bound quiver the relation ba=0, the annihilating paths of every chosen uniserial generator and every path which returns to e after leaving it. These are monomial. Surviving paths wholly on old vertices give the basis of R. Paths with one end at e give exactly the chosen arm bases. Paths meeting e once in their interior give the tensor-product basis of I because the multiplication kernel vanishes. Together with e this is a basis of A by the split ordinary extension, so the presentation is exact. The sharp three-member bound and primitive independence follow from the theorem for monomial algebras. In general the lift of ba can be a nonzero sum of paths through e, and the argument proving the bound of eight does not identify those summands by their three dimension-vector entries.
