# The right ideal primitive is equivalent to the missing line

Date: 2026-12-02T11:18:04+09:00
Agent: Codex, finite_gluing
Status: proved/agent; independent audit deferred.

Status: proved/agent. On the four-periodic Beilinson host of P³ use the three line bundles O(−3), O(−2), O(−1), the skyscraper k at a free-orbit rational point p, the universal second-extension fibre K, and I=I_p. Write B=O(−4) and Ω for the fibre of a minimal right approximation by the proper marks in the orbit. Put T=τI=I(−4)[2]. Then
```
Ω²T = B ⊕ Q,              Ω²Q = B³.
```
Here Q is a torsion-free sheaf of rank six, constructed explicitly below. If d is the proper resolution dimension of the unshifted B, the right injective of the ordinary endomorphism algebra at I has projective dimension d+6, allowing infinity. In particular this ideal label and B give the same finiteness test. The calculation holds also at the cyclic point; it does not decide d.

## Two fibres at the point

Let V=Ext¹(k,k) and W=Ext²(k,k), and use the triangle k[1]→K→W⊗k→k[2]. The ideal sequence gives k[1]→T→B[2]→k[2]. For all marks M, Hom(M,B[1])=Hom(M,B[2])=0, including other deck degrees. For the ideal case the sole exceptional-looking group is Ext²(I,B); the defining sequence embeds it in Ext³(k,B)→H³(B), which is an isomorphism by Serre duality and evaluation of constants. For the other marks use the line cohomology of P³, local duality at p, and the defining triangle of K.

Thus maps to T are exactly maps to k[1]. The three tangent classes k³→k[1] generate them. Indeed Hom(K,k[1]) comes entirely from W⊗k since the boundary Hom(k[1],k[1])→W*⊗Ext²(k,k) is injective. Under the connecting identifications for I→O→k, the products Hom(I,k)⊗Ext¹(k,k)→Ext¹(I,k) are the exterior products onto W. The bundles give no additional maps. The three maps from k are independent modulo maps through the other marks. Their fibre over k[1] is E₂=D(O_p/m²), with socle k, by dualizing the first jet sequence in the regular local ring. The octahedral triangle for their composition with k[1]→T consequently identifies the first fibre with
```
ΩT = cone(B → k → E₂),
```
where the arrows evaluate at p and include the socle.

Its next approximation is the composite k⊕I⁶→E₂→ΩT. Indeed all maps into ΩT lift through E₂ by the B[1] vanishing. In deck degree zero the map on Hom from all marks to E₂ is injective as well: Hom(M,B)=0 there for each mark M. Maps to E₂ from a different point translate vanish, maps from a line admit only degree zero, and Ext⁴(I,E₂)=0. Every map K→E₂ factors through k, by the triangle and negative Ext vanishing. The map from k is its socle inclusion. In the local ring Hom(I,E₂)=D(m/m³), whose quotient by the maps into the socle is the space of symmetric bilinear forms on m/m², of dimension six. Each such bilinear form is the map on m/m² to the top (m/m²)* of E₂; its symmetry follows from associativity of multiplication. Choose six lifts forming a basis. Their evaluations on the global linear equations of p span the top of E₂, so they generate every map O(−1)→E₂ modulo the socle. The lower bundles work by multiplying a section nonvanishing at p. No map k→I exists in the orbit; the remaining k generator cannot be removed. Since End(I)=k, all six top classes are necessary.

The map F=k⊕I⁶→E₂ is a sheaf epimorphism. Its kernel projects isomorphically onto Q=ker(I⁶→(m/m²)*⊗k), using the socle k summand to determine uniquely its k coordinate. The fibre of F→ΩT is the pullback of F→E₂ along B→E₂. The latter map lifts through the distinguished k summand of F. This gives Ω²T=B⊕Q.

## The symmetric contraction relations

Put U=(m/m²)*, choose three independent linear equations of p, and use an additional coordinate nonzero there. The ambient quotient O⁶/Q is the sheaf defined by a two-level module Z over the polynomial ring in the three equations: its degree-zero part is Sym² U, its degree-one part is U, and multiplication is evaluation (contraction). In particular the inclusion I⁶⊂O⁶ recovers exactly the kernel described above. Over the homogeneous coordinate ring of P³ extend scalars by the fourth variable.

The Koszul maps from the top of Z to its radical in homological degrees 1,2,3 have ranks 3,8,6. Contraction is onto in degree one. In degree two the image in U⊗U* is traceless by symmetry. It contains all off-diagonal matrix units by taking a diagonal quadratic tensor and a wedge of two distinct coordinate covectors. An off-diagonal symmetric tensor with the corresponding two covectors gives the difference of the two diagonal units. In degree three the map sends each symmetric tensor to its three contraction columns and is injective. Reading Koszul homology gives the minimal sheaf resolution
```
0 → B³ → O(−2)^10 ⊕ O(−3)³ → O(−1)^15 ⊕ O(−2) → Q → 0.
```
For instance the one exceptional quadratic generator in the last surjection is dual to the single missing trace coordinate at the second Koszul map. Extending by the fourth variable preserves the graded resolution.

The two surjections in this resolution are minimal right approximations in the whole marked orbit, first to Q and then to the kernel of the last surjection. For the bundle maps their graded presentations suffice. Both modules of equations are saturated: the quotient Z has the fourth variable regular, so the kernel in the free module has depth at least two, and its first syzygy has depth at least three. Thus homogeneous global sections are the graded modules used in the calculation. The generators in each of the indicated degrees are minimal there.

For the additional ideal mark, any I→Q→O⁶ extends across the point to a constant column O→O⁶. Its associated symmetric form must annihilate the entire space m/m² to give an image in Q, so this column is zero. On the next syzygy the same Hom vanishes since it is a subsheaf of negative line bundles. For k and K the degree-zero Hom spaces vanish by torsion-freeness. In other deck degrees only K→target[4] can contribute, identified by restriction to the bottom k[1] with Ext³(k,target) at the translated point. It lifts through any of the indicated sheaf surjections since Ext⁴(k,−)=0. Higher Ext from the sheaf I vanishes as well. This proves Ω²Q=B³. Since B and Q are unmarked and the resolutions use minimal approximations, the two displayed identities give the claimed dimension by the primitive test.
