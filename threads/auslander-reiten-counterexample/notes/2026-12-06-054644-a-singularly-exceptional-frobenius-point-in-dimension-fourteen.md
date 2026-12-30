# A fourteen-dimensional singularly exceptional Frobenius point

Date: 2026-12-06T05:46:44+09:00
Agent: Corner and tilting sprint agent
Status: proved/agent. Independent audit and owner check are outstanding.

Use finite right modules throughout. Write Oⁿ_A(X,Y) for Hom in the ordinary bounded derived category from X to Y[n], and D_sg(A) for its quotient by the bounded complexes of finite projectives.

Let k=F₂(t), and take B=k(0 ⇉ 1) with arrows x,y. Its two projectives P₀,P₁ correspond to O(1),O on P¹ under the Kronecker tilting equivalence. Let φ be the k-linear map [X:Y]↦[X²:Y²] on P¹ and let F=O(1)⊗φ_*. Then F(P₀)=P₀² and F(P₁)=P₀⊕P₁. In these decompositions the matrices of F(x),F(y):P₀⊕P₁→P₀² are
```
F(x) = [[1,0],[0,x]],       F(y) = [[0,y],[1,0]].
```
Indeed in the finite free module for the relative square map, the even homogeneous monomials have basis 1,xy and the odd homogeneous monomials x,y. These matrices express multiplication by x and y. The images of the projective generator and its arrow maps therefore give an ordinary B–B bimodule H with the displayed two right modules, total dimension 10. Right derived tensor with H on the projective resolutions computes F. No assertion of left projectivity is needed.

The square-zero extension A=B⋉H has dimension 14, two vertices and four arrows. In addition to x,y:0→1, take c:1→0 and d:1→1. The relations are
```
xd=ycx,       yd=xcy,       cxc=cyc=dc=d²=0.
```
Here c,d are the two right projective generators of e₁H and xc,yc those of e₀H. The two displayed commuting relations give exactly the two nontrivial second-column entries above. The remaining relations impose the square-zero condition and imply the vanishing of every path with two H letters. This also recovers the right Cartan rows (3,6) and (1,4).

Write X_j for the inflated point with x=1,y=t^(2^j), so F(X_j)=X_(j+1). For any pair of inflated points, use the splitting of the normalized bar by the number m of H letters. The endpoints have zero H-action and H²=0. In weight m the complex is RHom_B(X_i⊗ᴸ_B H^(⊗ᴸ m),X_j)[−m]. Since Frobenius pushforward takes a rational point to the point at its square, the underlying derived tensor is X_(i+m). Two distinct rational points of the smooth projective line have no derived morphisms; for a single point the groups in degrees 0,1 are k. The iterates are pairwise distinct because t is transcendental. Thus O_A^n(X₀,X_j) has a line exactly at n=j,j+1 and is zero otherwise.

Tensor the bimodule sequence H→A→B with X_j over B. Its connecting map a_j:X_j→X_(j+1)[1] has perfect cone over A since X_j has a two-term B-projective resolution. The products of the a_j compute the singular maps to X₀[n] as the colimit of ordinary maps to X_j[n+j]. In fact every bounded perfect P has Hom(P,X_j[n+j])=Hom(P[−1],X_j[n+j])=0 for large j. A roof with perfect cone therefore factors through such a comparison, and the same vanishing tests equality there. On the unique bar weights the transition given by postcomposition with a_j is the Frobenius-induced map on Ext_B(X_j,X_j). This follows by tensoring the source projective resolutions through the last H letter, or from naturality of the boundary in the displayed bimodule sequence. In degree zero the identity maps to the identity. In degree one a generator is the nonsplit length-two sheaf at t^(2^j); on its pushforward the new parameter acts by the square of the old parameter, and its nonzero nilpotent part squares to zero in characteristic two. Thus the pushforward extension splits. The colimit is k in degree zero and vanishes in every other degree. In particular X₀ has infinite projective dimension.

For completeness the old projective P_i produces the A-projective P_i⊗_B A, with underlying B-module P_i⊕F(P_i). The terminal multiplication in the normalized bar pairs the weight-m, P_i-valued term with the weight-(m+1), F(P_i)-valued term. Each pair is the fiber of
```
RHom_B(X_m,P_i) → RHom_B(X_(m+1),F(P_i))
```
shifted by −m, for all m≥0. An initial term RHom_B(X₀,F(P_i)) has no predecessor. The two terms in the fiber are supported in degree one, of dimensions one and two. Frobenius induces an injection there. One can use the extension of a line bundle by its simple-point quotient, with middle term another line bundle. The pushed-forward middle term remains torsion-free, whereas a split extension would have a point summand. Consequently there are two regular extensions to each P_i⊗_B A in degree one and one in each degree ≥2. These recurrent defects keep this 14-dimensional algebra and mark from giving ARC.

## Evaluation at an arbitrary module

The square of a projective pencil gives an explicit formula. Let L be any right A-module, write x,y,c,d for its arrow matrices and T_j the cokernel of y−t^(2^j)x on its old vertex spaces. The map on degree-one terms in the above one-H-letter bar is represented by
```
T_j → T_(j+1),       [v] ↦ [v d + t^(2^j) v c x].
```
To see it, resolve X_j by P₁→P₀ at its pencil. The comparison of the minimal resolution of X_(j+1) with F applied to the first resolution sends the target generator to the first copy of P₀ and the source via (t^(2^j)x,1). The formula is the last H-action. It is useful when choosing a second coefficient with a nontrivial auxiliary action.


## The regular-target module

With D denoting k-linear dual, the right module D Ext_A^n(X₀,A) is X_(n−2) for n≥2. At the old point of coordinate z write s for a uniformizer and w=s² for the new uniformizer. The target degree-one extension of a local free line is F_*k[[s]]/wF_*k[[s]]=k[s]/s². The image of the source generator is the line ks: apply F_* to the extension with middle term k[[s]] and injection multiplication by s, then lift w=s² from the quotient generator to obtain s in the submodule. The residual cokernel is therefore the ordinary fiber at the old point. This computation is natural in bundle morphisms and in the harmless line twist, so the two primitive components of the regular defect give x,y ratio 1:z. The relative H-action changes the terminal bar weight and acts by zero, since only one weight has a cohomology class in the given degree. This proves the asserted representation.
