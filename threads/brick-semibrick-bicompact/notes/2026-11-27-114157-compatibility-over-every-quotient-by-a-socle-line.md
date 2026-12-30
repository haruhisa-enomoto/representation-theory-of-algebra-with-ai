# Compatibility over every quotient by a socle line

Date: 2026-11-27T11:41:57+09:00
Agent: Codex, socle discovery agent
Status: proved/agent, pending independent audit and owner check.

Let A be finite dimensional, split basic over an algebraically closed field, with projective-map convention: a block from the projective labelled i to the projective labelled j is indexed (i,j). Let S be a nonzero radical bimodule killed by the radical on both sides. Write S=⊕ S_b, where b runs over the distinct endpoint pairs (i_b,j_b) with nonzero component. Write r_b=dim S_b. The lines in a given S_b are two-sided ideals. Put B=A/S. The following test permits arbitrary radical depth in the algebras of chain endomorphisms.

## The higher rank bound

Take sign-compatible minimal two-term differentials T_a,T_c over A. Assume their reductions are compatible in the ordered direction over A/L for every line L in every S_b, meaning their degree-one Hom from the first to the second is zero there. It suffices to assume this ordered sentence; along a chamber use both directions. Quotient reduction onto B preserves the surjective degree-one boundary map, so compatibility holds there as well. Put U_{a,i} equal to the multiplicity space of vertex i in the source term of T_a and V_{c,j} equal to its multiplicity space in the target term of T_c, using T_c for the latter. For b set F_b=Hom_k(U_{a,i_b},V_{c,j_b}), d_b=dim F_b.

There is a canonical surjection

    ⊕_b (S_b⊗F_b) → E_ac=Hom_K(T_a,T_c[1]).

Indeed the first space is the kernel of the surjective term-Hom reduction to B. Compatibility over B says reduction of every degree-one map is a boundary; lift the two degree-zero coefficient maps and subtract the boundary. Its kernel D_ac is exactly the simultaneous defect space of term pairs: take (g,h) whose reductions commute with the differentials to B and map them to g d_a−d_c h. These defects are in the direct sum just displayed. Conversely every boundary in this space has that form. The absence of degree-two terms gives the claimed cokernel. Changing the chosen representatives changes these maps by the corresponding conjugations only.

For a line L⊂S_b one has the exact identity

    E_ac(A/L) = E_ac / im(L⊗F_b → E_ac).

It follows either by the same argument or simply because every boundary downstairs is the reduction of a boundary. Thus the map L⊗F_b→E_ac is surjective for EVERY such L, all b. After dualizing, every nonzero vector psi in E_ac^* is represented by a tuple of tensors psi_b:S_b→F_b^*. Each psi_b is injective: any nonzero vector in its kernel gives a line on which the functional vanishes, although that line surjects onto E_ac. This holds simultaneously for all b.

In particular e_ac=0 if some d_b<r_b, and otherwise

    e_ac ≤ min_b (d_b−r_b+1).

Indeed projection embeds E_ac^* into each Hom(S_b,F_b^*), and its projectivization is disjoint from the determinantal variety of maps of rank less than r_b. For r_b≥2 and d_b≥r_b that variety has codimension d_b−r_b+1, as follows by choosing an (r_b−1)-dimensional image then a surjection onto it. The projective dimension theorem bounds the dimension of the vector space by that codimension. For r_b=1 there is no projective rank-deficient locus; the bound e_ac≤d_b is immediate. These claims use all quotient lines in a parallel block. For higher-dimensional retained quotients one can likewise characterize the information retained: zero ordered Hom after projection by the kernel of every k-dimensional quotient of S_b, while deleting the other blocks, excludes tensors of row rank at most k in the corresponding situation of a single block. The line-deletion result already imposes full row rank.

The linear algebra bound is sharp. Given r≤d, identify S_b with polynomials of degree <r and F_b^* with polynomials of degree <d. Multiplication by any polynomial of degree ≤d−r gives a map between them. The resulting (d−r+1)-dimensional linear space consists of injections except at zero, in any field. This is a sharpness example for the linear estimate, without an assertion that every such space comes from algebra differentials.

## The simple bimodule test, using the full simultaneous stabilizer

Take a single basic sum T=⊕T_p of pairwise nonisomorphic indecomposable presilting differentials, whose reductions are pairwise compatible over every A/L. Set Γ=End_K(T), E=Hom_K(T,T[1]). The multiplicity row U_i=⊕_p U_{p,i} in degree minus one and V_j=⊕_p V_{p,j} in degree zero are left Γ-modules: take diagonal vertex residues of chain maps. A null-homotopy has zero residue because the differentials are minimal. The quotient from the previous proof for T in both positions is a Γ-bimodule map, since a radical socle coefficient is annihilated by all radical term entries. Thus its dual embeds

    E^* ⊂ ⊕_b Hom_k(S_b,Hom_k(V_{j_b},U_{i_b})).

Left Γ acts on U, and right Γ precomposes by its action on V. A nonzero E^* contains a simple Γ-bimodule. As Γ is split basic it is a line at an ordered pair p,q, killed by the radicals on both sides. Its generator psi has image on each b in

    Hom_k((top_Γ V_{j_b})_q,(soc_Γ U_{i_b})_p).

In this formula the subscript is the primitive idempotent component and every such component of a semisimple module has dimension its simple multiplicity. The radical conditions follow by postcomposing with the radical on U and precomposing with it on V. Since every psi_b is injective, necessarily

    r_b ≤ dim (soc_Γ U_{i_b})_p · dim (top_Γ V_{j_b})_q  for every b,

with the SAME pair p,q for all b. It is a distinct pair: diagonal degree-one Hom groups of these indecomposables vanish by presilting. The dimension of the p,q-component of the full bimodule socle of E^* is bounded by the minimum over b of max(0,dim(soc U)_p dim(top V)_q−r_b+1), by the same determinantal argument inside these smaller rectangles. Thus failure of this test for every distinct pair proves T presilting. A parallel plane, for example, needs a repeated constituent in one of the two indicated endpoint layers regardless of the original sizes of the multiplicity spaces. Several independent blocks impose all the conditions simultaneously. The test uses the full Γ-radical, including maps between different T_p's.

## A finite common subdivision

Let A now be E-finite and all quotients A/L brick-finite. The family theorem gives finitely many labelled complete fans possible for these finite-dimensional quotients (brick-conjectures/notes/2026-09-11-092932-brick-finiteness-in-families-and-uniform-bounds.md, Statement 2). Form the common refinement; it is a finite rational polyhedral fan. Include the sign orthants, if desired. On each full-dimensional cell C choose the finitely many primitive rays g_a, and let T_a be their A-presilting representatives, guaranteed by E-finiteness. These may be decomposable. For every A/L their reductions are presilting representatives of the same classes, and belong to a common closed chamber, hence are pairwise compatible. Their indecomposable A-summands also have pairwise compatible reductions, being summands of these reductions.

If the numerical rank test makes every e_ac vanish, or if the simple-bimodule test on the union of their indecomposable summands excludes every p,q, the sum of all these representatives is A-presilting. Its cone contains C. Consequently only finitely many indecomposable presilting rays meet C, because intersections of cones in the fan are faces. If this holds on the finite subdivision, A is brick-finite.

Alternatively, triangulate C rationally using its rays and apply the existing degree-one-quiver root bound to independent generators on each simplicial cone. It also applies to decomposable generator representatives by its proof: direct sums of quiver representations lift to direct sums of nonzero complexes; denominator clearing uses independence of the class vectors. If quiver arrow numbers bounded by the estimates give each connected underlying component Dynkin or extended Dynkin (including the two-arrow case), all such cones are finite under full integral coverage. The quoted result is brick-semibrick-bicompact/notes/2026-11-18-145129-degree-one-maps-between-lifts-and-quiver-roots.md. There is no presumption that a real remaining hole is rational or that the numerical conditions hold on an unrestricted algebra.

## Sharp actual projective-map examples

Fix integers 2≤r≤d. Put S=k[t]_{<r}, V=k[t]_{<d}. Choose distinct scalars c_1,…,c_{d+1}, put a_l=ev_{c_l} in V^*, and G_l=ker(ev_{c_l}:S→k). Use vertices i,j,h_l and arrows p_l:i→h_l, and arrows h_l→j indexed by a basis of G_l. Impose exactly the linear path relations identifying the length-two composites through h_l with their specified elements of G_l in S. More explicitly take the path-algebra quotient by the kernel of the sum map ⊕_l G_l→S on paths of length two. It is onto because two distinct evaluation hyperplanes span S. The radical two-sided socle is exactly S, since all individual nonzero elements in every second-arrow block have nonzero composition with p_l, and every first arrow has a nonzero continuation. Distinct blocks cannot give an additional simple bimodule.

Use projectives in the orientation realizing these arrow spaces. Set T=(P_i^d→⊕_l P_{h_l}) with rows p_l a_l, and Y=P_j as positive stalk. The evaluation rows form a projective frame: any d are a basis, so the unique linear dependence has all coefficients nonzero. A matrix for which every row a_l is an eigenvector must be scalar, because the first d give an eigenbasis and the last row has all nonzero coordinates. Therefore End_chain(T)=k. The endpoint group has dimension d²+d+1 and the differential space has dimension d(d+1); stabilizer dimension one implies the orbit is open. Thus T is indecomposable presilting, as is the stalk Y.

The boundary for Hom_K(T,Y[1]) is Σ G_l⊗a_l inside S⊗V^*. Its sum is direct: for a vector relation Σ g_l⊗a_l=0, the coefficients under each linear functional on S are proportional to the single dependence among the rows. Hence every g_l is this dependence's nonzero scalar coefficient times a common g. Then g lies in all G_l, so it is identically zero. Its orthogonal subspace consists precisely of the maps S→V given by multiplication by polynomials of degree ≤d−r. Such maps annihilate every boundary since their evaluation at c_l vanishes on G_l; their dimension d−r+1 equals the codimension of the boundary. Every nonzero multiplication map has rank r. Consequently the pair is compatible over every quotient by a socle line, whereas its ordered degree-one Hom upstairs has dimension d−r+1. The reverse degree-one Hom vanishes. The whole algebra is E-infinite, since its two scalar endpoint corners act on the r-dimensional space S without an open orbit. The examples show sharpness for actual projective differentials, including compatibility in all the specified line quotients.

### All proper quotients have finite representation type at r=d=2

Here there are three two-arrow arms, and the three lines G_l in S=k² are distinct. After killing L⊂S the three composites in the remaining line are either all nonzero or exactly one is zero. In the first case the two-sided socle is the remaining line, since all arms extend. The scalar endpoint projective–injective argument of the monolithic-endpoints note shows every indecomposable except one is killed by this line. The further quotient killing all composites has radical square zero; splitting the three middle spaces into the incoming images, complements in outgoing kernels, and outgoing complements shows every module is the merge of sums from two oppositely oriented three-arm D4 stars and simple middle summands. These stars have finite representation type.

In the one-zero case normalize the remaining two composites equal. Split the zero-composition midpoint into an incoming leaf l and an outgoing leaf z: choose a vector-space complement to the incoming image inside the outgoing kernel and a complement to the kernel; the first complement furnishes isolated simples. Every old representation is the merge of a representation of the commuting diamond i→h_1,h_2→j with leaves i→l and z→j, plus isolated simples. The merge respects direct sums and carries nonzero objects to nonzero objects, which suffices for descending representation-finiteness.

For this last bound write H_1,H_2,Z,I for the spaces at h_1,h_2,z,i. The joint arrow H_1⊕H_2⊕Z→J at the sink is onto after splitting off simple summands. Replace J by its kernel W, which maps jointly injectively to H_1,H_2,Z. Denote the first pair of arrows from I by a_1,a_2. The commutativity relation is equivalent to the triple (a_1,−a_2,0) factoring through W. Eliminate a_1,a_2 in favor of this map I→W. Kernels and cokernels reconstruct the removed vertex and its maps functorially, giving an equivalence onto the subcategory of the quiver l←i→W→h_1,h_2,z satisfying I→W→Z=0 and the indicated joint injectivity. The latter condition passes to summands. In the ambient zero-relation category split off the simple at the sink z until W→Z is onto, then put Z'=ker(W→Z). The arrow I→W factors through Z', and conversely the data reconstruct Z and this arrow using Z'↪W. This gives the subcategory with Z'→W injective in the hereditary quiver l←i→Z'→W→h_1,h_2, of Dynkin type D6. It is closed under direct summands. There are finitely many indecomposables before and after both replacements. Every nonzero ideal of the original algebra contains a line of the two-sided socle; finite representation type descends to further quotients. Thus all proper quotients of this five-vertex example have finite representation type.

## Faithful images and an integral separator

Write M_c=H⁰(T_c), N_a=H⁻¹(νT_a), where ν sends projective modules to their Nakayama injectives. There is a direct perfect pairing identifying E_ac^* with Hom_A(M_c,N_a). Indeed the dual of the degree-one term Hom(P_a^−,P_c^+) identifies with Hom(P_c^+,ν P_a^−), and being orthogonal to the two boundary summands is exactly vanishing on the image of d_c and having image in ker ν d_a. Equivalently this is the two-term instance of the Nakayama–Serre pairing. For every x in S_b, evaluation psi_b(x):V_{c,j_b}→U_{a,i_b} has rank equal to the rank of x on the image of the corresponding module morphism phi. To see this, insert the epic P_c^+→M_c and monic N_a→νP_a^−. The image of x on the source projective is spanned precisely by x applied to the generators of its j_b-copies, since its right radical products vanish. The resulting matrix into the socle of the i_b-copies of the destination injective has as its entries the respective coordinate functionals evaluated at x, by the usual identification Hom(P_j,ν P_i)=D Hom(P_i,P_j). These are exactly the trace-pairing entries defining psi_b(x). Here the left-module orientation of the actual element x is opposite the labelling of projective maps, as dictated by Hom(Ae_i,Ae_j)=e_iAe_j.

Take S to be the entire two-sided radical socle in a connected nonsemisimple algebra. Every nonzero ideal contains a line in one such block. If the ordered pair is compatible over every quotient by a socle line, every nonzero morphism M_c→N_a therefore has faithful image. If such a morphism exists, choose one with minimum positive image length Z. For any nonzero endomorphism of Z, insert it between the epic onto Z and the monic from Z. Minimum length shows the endomorphism is surjective, hence invertible; Z is a faithful brick.

If both T_a,T_c are presilting, the hyperplane orthogonal to the ordinary dimension vector of Z strictly separates g_a and g_c. For a two-term complex T and finite module X,
    g(T)·dim X = hom(H⁰T,X)−hom(X,H⁻¹ν T).
This follows from the same projective–injective pairing on the one-module two-term Hom complex. Presilting gives Hom(M_a,N_a)=Hom(M_c,N_c)=0. A nonzero submodule L of Z embeds in N_a, so Hom(M_a,L)=0 and Hom(L,N_a)≠0, giving g_a·dim L<0. A nonzero quotient W of Z is a quotient of M_c, so Hom(M_c,W)≠0 and Hom(W,N_c)=0, giving g_c·dim W>0. Taking L=W=Z gives the separation. No claim about stability of Z along a specified segment is required here.
