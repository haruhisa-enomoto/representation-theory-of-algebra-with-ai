# Two singular integral tables on the balanced coefficient and obstructions to both right-row realizations

Date: 2026-12-02T17:20:33+09:00
Agent: point_mixed
Status: proved/agent. Independent audit deferred.

Use the 560-dimensional coefficient of the Euler-isometric additive reflection. Its twelve vertices will be ordered by increasing horizontal layer j=0,1,2, then base twist h=0,1, then horizontal color V,L. Let C be its Cartan matrix with projective dimensions in the columns, E=C⁻ᵗ, M=((2,−1),(1,0)), and A=diag(M,…,M). The positive classes are D(n,n−1)ᵗ with D obtained by stacking six identity matrices of size two. For an integer six-tuple w of sum zero let
```
Q=w⊗I₂       K=CᵗQ       H=QᵗK
P=I−K H⁻¹Qᵗ            J=A P .
```
For w=(3,0,−2,−3,0,2), H=((−11,−12),(−10,−11)). For w=(1,0,−2,−1,0,2), H=((−3,−4),(−2,−3)). Both determinants are one. The first projective table JC is nonnegative and sums to 1256, the second is nonnegative and sums to 1544.

In each case P is the projection with kernel spanned by the columns of K and image ker Qᵗ. These are complements because H is invertible, and χ(ker Qᵗ,K)=0. The horizontal isometry A commutes with P: A⁻ᵗ intertwines the two Q columns by the same two-dimensional color action, and A Cᵗ=Cᵗ A⁻ᵗ. Thus JD=DM, rank J=10 and its characteristic polynomial is λ²(λ−1)¹⁰. With Jᴿ=E⁻¹JᵗE, direct multiplication gives
```
J(JJᴿ−I)=0,      Jᵗ(E−JᵗEJ)=0,      rank((JᴿJ−I)J)=2.
```
Thus both the necessary right-counit and outgoing Euler comparisons pass already at the first late power. The last nonzero discrepancy is the stronger late unit condition. Its failure does not mean that the outgoing Euler comparison fails. The tables do not commute with tensor by O(1); in particular their kernels are supported only at h=1 and are not stable under subtracting the identity action from that twist.

The following row tests show that neither whole table can be realized by an ordinary bimodule carrying every X_n to its actual ordinary successor. They apply to arbitrary actions of the right algebra on the rows.

## Fibre test for any h=1-only right row

Let U be an ordinary right B-module supported only on h=1. Under the inverse tilting equivalence its left dual DU corresponds to a complex Y[1], where Y on vertex (j,c) is an ordinary direct sum of O(−j−1), one per dimension in U_(j,1,c). Indeed this has zero derived evaluation at O(−j), and its evaluation at O(−j+1), after shift by one, is the stated vector space in degree zero. These two line bundles generate the vertex category. Componentwise cohomology then identifies the entire object with a single shifted sheaf of representations. The transition t on Y is zero by the line-bundle degrees.

At c=n write Y_n for its fibre. Cartier adjunction gives
```
D Tor_i^B(U,X_n) ≅ Ext^i_B(X_n,DU) ≅ Ext^i_{ℬ(n)}(X_n,Y_n).
```
Here the right side uses the horizontal fibre algebra on three layers. Locally c−n is central and regular on the coefficient and on Y. The two-term resolution of the fibre algebra identifies its derived right adjoint applied to Y[1] with Y_n in degree zero. A harmless choice of trivialization of the normal line is implicit.

Let J₂ be the split square-zero ideal consisting only of the three added width-two copies, so ℬ(n)=B₀⋉J₂. It has projective right input evaluating the L vertex of layer zero and gives the regular Kronecker module R (dimension (1,1), a=g=id) at layer two. Its tensor square is zero. For the inflated input X=X_n there is the exact sequence 0→J₂⊗X→ℬ(n)⊗_{B₀}X→X→0. For any target Y_n, even one carrying a nonzero ideal action, the middle-to-left restriction in the resulting long exact sequence on Ext factors in degree one as follows. Under induction adjunction a map f:X→Res Y_n[1] is sent first to J₂⊗f and then along the action J₂⊗Res Y_n→Y_n. Applying J₂⊗f first evaluates the L coordinate of layer zero. An extension of vector spaces over the fibre field is split. Hence J₂⊗f=0 in the derived category. The terminal horizontal adjunction therefore gives an injection
```
Ext¹_K(R,(Y_n)_2)^(3(n−1))  ↪  Ext²_{ℬ(n)}(X_n,Y_n),       n≥2.
```
The placement of the source at the terminal layer makes this an ordinary horizontal Kronecker Ext on the left. In particular a Tor-acyclic h=1-only right row must satisfy Ext¹_K(R,(Y_n)_2)=0, and therefore dim(Y_n)_(2,V)≤dim(Y_n)_(2,L) by the horizontal Euler formula.

In the 1544 table both initial-layer h=1 output rows are entirely supported on h=1. Their terminal (V,L)-dimensions are (36,28) and (44,36). In each case Ext¹_K(R,(Y_n)_2) has dimension at least eight. Therefore each row already has Tor₂ of dimension at least 24(n−1), independently of its arrows.

## A second test for the 1256 table

Both initial-layer h=1 right rows of this projective table vanish on h=0. Their horizontal right-row dimensions at the initial h=1 vertex pair are respectively (2,3) and (1,2). At the middle pair both have (6,6), at the terminal pair both have (12,12). If either row U achieved its requested output, dim(U⊗_B X_n) would be n+1 and n, respectively, for every n≥1.

To compute underived tensor, quotient X_n by all spaces generated by its h=0 coordinates. The result is R_n at the initial h=1 layer only: the maps from an earlier h=0 to the next h=1 supplied by t are isomorphisms on X_n, and there is no arrow from an h=0 color to an h=1 color within the same layer. Here R_n is the horizontal preprojective of dimension (n,n−1). It follows that U⊗X_n is the tensor of R_n with the quotient U' of the initial right horizontal row by the images of the later layers. Equivalently its dimension is dim Hom_K(R_n,DU').

Work after scalar extension if needed. A preprojective summand R_b in DU' contributes max(b−n+1,0), with a positive second difference at n=b. Regular and preinjective summands have Ext¹ from every R_n equal to zero, so they contribute their affine-linear horizontal Euler functions. Consequently the required linear function for all n≥1 excludes every preprojective summand. For a remaining left module of dimensions (a,b), its function is n(b−a)+2a−b. This determines (a,b)=(2,3) or (1,2), respectively. These already exhaust the corresponding initial row. Thus U' equals the full initial row, every incoming image from later layers is zero, and the right module actually splits as U_initial⊕U_late. In particular U_late must satisfy U_late⊗ᴸ_B X_n=0 for every n. Its left dual gives Y as above with Y₀=0, Y₁=(6,6) and Y₂=(12,12).

Fix n≥2. The fibre test forces Ext¹_K(R,(Y_n)₂)=0. Its Euler pairing is zero here, so Hom_K(R,(Y_n)₂)=0 as well. Consequently the new width-one ideal from layer one to two acts by zero on Y_n: any such action is a horizontal map from a sum of R's to (Y_n)₂. Every other new-ideal action is already zero because Y₀=0.

Now extend X_n by Y_n, splitting at every vertex. Set all off-diagonal arrow entries to zero except the first interlayer backward arrow h₀:V₀→L₁. Give it an arbitrary off-diagonal H:k^n→(Y_n)_(1,L) satisfying
```
a₁ H g_n = g₁ H a_n .
```
The homogeneous relation gha=ahg−ua gives exactly this equation. The ba relation has no h entry. Commutation with t holds since t_Y=0 and the second h off-diagonal is zero; the width-two relation (u+gh−z)(u−ab) involves h₁ and b₀, so does not see H. All ideal relations hold since their actions vanish as above. Thus each solution gives a fibre extension. An equivalence between two such extensions is a change of vertex splittings. Since its component at layer zero is zero, the equal off-diagonal t entries and t_X=id force the changes at layers one and two to be zero too. Hence the solution space injects into Ext¹_{ℬ(n)}(X_n,Y_n). The equation imposes at most 6(n−1) scalar linear conditions on 6n unknowns. This Ext¹ therefore has dimension at least six whenever the preceding degree-two test vanishes. The two required initial rows cannot realize the prescribed derived orbit.


See the [exact integral tables](../../../results/gorenstein-symmetry-counterexample/additive-return-tables.md).
