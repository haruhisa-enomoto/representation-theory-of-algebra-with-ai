# Equal finite perpendiculars with different finite tilting kernels

Date: 2026-12-04T13:34:53+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Over every field k there is a seven-simple algebra A of global dimension three and two finite self-orthogonal modules M and M′ for which the positive right perpendiculars in mod A coincide but the finite parts of the large cotorsion kernels differ. In fact M is a simple injective and M′ is obtained by adding one finite indecomposable module of projective dimension one. This gives a negative answer to the recovery clause of SOP-040.

## Two incompatible finite dimension equations

Let H be the path algebra of the acyclic quiver with an arrow u from w to s and three arrows a,b,c from s to t. Use covariant quiver diagrams and write Pᵥ for the projective representing evaluation at v. In right-module conventions one takes paths in traversal order, or the opposite algebra throughout. The maps Pₜ→Pₛ labeled a and Pₜ⊕Pₜ→Pₛ labeled b,c are monomorphisms, by the path bases. Write U for the sum of their two cokernels.

For an H-module L, finite or infinite, the simultaneous vanishings Hom_H(U,L)=Ext¹_H(U,L)=0 say exactly that both maps
```
a : Lₛ → Lₜ,                 (b,c) : Lₛ → Lₜ ⊕ Lₜ
```
are bijective. This follows by applying Hom to the two projective presentations. In a finite L these conditions force Lₛ=Lₜ=0. There is an infinite solution J with J_w=0, Jₛ=Jₜ a countably infinite-dimensional vector space, a the identity and (b,c) an isomorphism onto two copies. One may use the even and odd basis coordinates for b,c.

Put Q=S_w, with projective presentation 0→Pₛ→P_w→Q→0 given by u. For every H-module L one has Ext¹_H(Q,L)=coker(L_w→Lₛ). Thus Ext¹_H(Q,L)=0 on every finite simultaneous solution, whereas Ext¹_H(Q,J)=Jₛ≠0.

## The category of arrows

Let D be the finite-dimensional algebra of arrows of H-modules, equivalently the triangular diagram algebra for 0→1 over H. Write Z=(K→L) for a D-module. The induced diagrams (V→V) and (0→V) are the exact left adjoints of evaluation at the two vertices and take projectives to projectives. There is a short exact sequence
```
0 → (0→U) → (U→U) → R → 0,              R=(U→0).
```
The resulting derived Hom from R to Z is RHom_H(U,fib(K→L)). The fiber has ker(K→L) in degree zero and coker(K→L) in degree one. It splits into those shifted cohomology modules in the derived category since H is hereditary, also for arbitrary modules. Consequently
```
Ext_D^{>0}(R,Z)=0
  ⇔ Ext¹_H(U,ker Z)=0 and Hom_H(U,coker Z)=Ext¹_H(U,coker Z)=0.
```
Moreover Hom_D(R,Z)=Hom_H(U,ker Z).

Consider Y=(Pₛ→P_w) with the monomorphism just used. A projective presentation in the diagram category is
```
0 → (0→Pₛ) → (Pₛ→Pₛ) ⊕ (0→P_w) → Y → 0.
```
It gives Ext_D¹(Y,Z)=Ext_H¹(Q,coker Z) and Ext_Dᵖ(Y,Z)=0 for p>1. Indeed the first Ext is Hom_H(Pₛ,L) modulo maps through K→L and restrictions of maps P_w→L. Quotienting by the former gives Hom_H(Pₛ,coker Z) by projectivity of Pₛ, and every map P_w→coker Z lifts to L. This identifies the remaining cokernel by the presentation of Q. The module Y is indecomposable: its target P_w is indecomposable and its structural arrow is monic, so a summand with zero target is zero. Its own first Ext vanishes as Ext_H¹(Q,Q)=0. Since ker Y=0 and coker Y=Q is supported at w, both Hom_D(R,Y) and Ext_D^{>0}(R,Y) vanish.

## The single self-orthogonal test

Form the one-point extension A=D[R]. Its modules are triples (V,Z,φ:V⊗R→Z); the old subcategory consists of (0,Z). The simple S at the new source is injective, and its projective cover (k,R,1) has kernel (0,R). The inflated old projectives are A-projective. For arbitrary Z′=(V,Z,φ), Ext_A^{>0}(S,Z′)=0 is equivalent to the surjectivity of V→Hom_D(R,Z) and to Ext_D^{>0}(R,Z)=0. For any old module Y′ and p≥0 the groups Ext_Aᵖ((0,Y′),Z′) equal Ext_Dᵖ(Y′,Z).

Take M=S and M′=S⊕(0,Y). They are self-orthogonal by the preceding calculations and injectivity of S. If finite Z′ lies in M^⊥, the cokernel of its underlying arrow Z is a finite simultaneous solution. Thus Ext_A¹((0,Y),Z′)=Ext_H¹(Q,coker Z)=0, and all higher Ext from (0,Y) vanish. The two finite right perpendiculars coincide.

Take instead Z=(0→J) and Z′=(0,Z) with both source spaces zero. The displayed conditions hold for S because J is a simultaneous solution. But Ext_A¹((0,Y),Z′)=Jₛ≠0. Thus (0,Y) does not belong to the left perpendicular of M^⊥ in all modules. It belongs to both perpendiculars defining the finite kernel for M′, as it is a summand of the self-orthogonal M′. This proves that the small right perpendicular alone cannot determine the finite kernel. It also gives a finite Ext-projective of the common small perpendicular that is absent from the finite part of the large kernel for M.

Finally gl.dim D≤2 by the induced-diagram presentation and heredity of H. The old simples of A retain their projective resolutions, and pd_A S≤3 by its projective cover. In fact Ext_D²(R,(0→Pₜ))=Ext_H¹(U,Pₜ)≠0 from the two old projective presentations. Thus pd_A S=3 and gl.dim A=3. The six old vertices and the new source have split simple modules.
