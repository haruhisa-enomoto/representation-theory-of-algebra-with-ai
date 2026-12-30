# A three-dimensional radical square retains the full question

Date: 2026-11-26T03:13:35+09:00
Agent: /root
Status: proved/agent. Independent and owner checks are pending.

**Theorem.** Over every field k, existence of an infinite functorially finite rigid subcategory over a finite-dimensional algebra is equivalent to its existence over a split local algebra B with J³=0 and dim_k J²=3. One can require that all its objects attain the largest possible rank, relative to their dimension, of a single central element q∈J². The construction also transports extension-closed functorially finite categories with both relative indecomposable counts unchanged.

Over ℂ, and more generally over fields of infinite transcendence degree, [finiteness for radical-square pencils](2026-11-26-031222-reading-the-socle-quotient-from-the-radical-square.md) gives the positive answer when dim J²≤2. Thus three is the first dimension of the radical square in which a split local radical-cube-zero counterexample could occur over these fields. Existence at dimension three remains open.

## Two generators and a linear matrix for the relations

Any finite-dimensional k-algebra Λ is Morita equivalent to a two-generated one. In M_l(Λ), take l large enough to put a basis of Λ in row one, columns 2,…,l, of a matrix v whose sole other nonzero entry is 1 at (l,1). Take u=∑_{i<l}e_{i,i+1}. Then u^{l−1}v=e₁₁ and vu^{l−1}=e_ll. These extract e_{l1} from v, and u^{l−i}e_{l1}u^{j−1}=eᵢⱼ. The entries of v now generate Λ in the corner, giving the assertion. Call this two-generated algebra Δ. Present it as k⟨s,t⟩/(r₁,…,r_b). Finitely many relations suffice: choose a word basis including the empty word and express each basis word multiplied by either generator back in this basis. The presented quotient is spanned by the basis words and surjects onto Δ.

We need three n×n matrices of affine linear polynomials in the two noncommuting variables. They can be chosen with the following properties. Set L=I−N for a strictly upper triangular N. A matrix G has only one possibly nonzero column, indexed by ⋆. The matrix D=C L⁻¹ has zero column at ⋆. The entries of D G generate exactly the given relations as a two-sided ideal. All products here are in the free algebra, in the written order.

Here is an explicit choice. For each nonzero word term of each rᵢ take a separate oriented chain of indices, one edge for each successive letter of the word. For the empty word take one index and no edges. Place the letters in N on these edges, numbering the indices in forward order. Reserve separate indices for the equations and for ⋆, with no incident N-edges. In row i of C, at the start of each chain for rᵢ, put the coefficient of its word. Put a 1 in column ⋆ of G at each such chain end. All unspecified entries are zero. Since L⁻¹=I+N+⋯+N^{n−1}, the equation rows of C L⁻¹G in column ⋆ give the polynomials rᵢ and every other entry is zero. Two additional unused single-edge chains labelled s and t ensure that L contains both letters. They have no entries in C or G. In particular D_{i⋆}=0 for all i.

## The split local algebra and its modules

Let B have degree-zero part k, degree-one basis x₁,…,x_n,y₁,…,y_n, and degree-two basis q,z_s,z_t. For an affine linear polynomial p=α+βs+γt put [p]=αq+βz_s+γz_t. Define

```
xᵢ yⱼ = [Lᵢⱼ],       xᵢ xⱼ = [Gᵢⱼ],
yᵢ yⱼ = [Cᵢⱼ],       yᵢ xⱼ = 0.
```

All positive-degree triple products vanish. This defines an associative local algebra. The diagonal of L and the two unused edges show that the entire degree-two space is J². In particular the radical layers have dimensions 1, 2n, 3. Every element of J² is central.

For a finite right Δ-module M use top M, n middle copies Mxᵢ, and bottom Mq. Let [p] send m to (mp)q for m on the top and kill the other layers. Let xᵢ on top be the named coordinate inclusion and define

```
m yᵢ = ∑ₖ(mDᵢₖ)xₖ,
(m xᵢ)yⱼ = (m Lᵢⱼ)q,       (m xᵢ)xⱼ = (m Gᵢⱼ)q.
```

The equality DL=C verifies yᵢyⱼ, and DG=0 on M verifies yᵢxⱼ. All other products follow directly from the definitions. This gives an exact functor E:mod Δ→mod B on right modules.

## The equality case and its first extensions

For every B-module Z there is an inequality (n+2)rank(q)≤dim Z. Choose a vector-space complement V to ker(q). The summands V,Vx₁,…,Vx_n,Vq are independent and each has dimension dim V. For the independence assertion, multiply a relation by q to extract the top coefficient. Multiply successively by y₁,…,y_n. At step j the terms indexed by i>j vanish, those with i<j have already disappeared, and the remaining coefficient is detected by xⱼyⱼ=q. This argument also gives injectivity of v↦vxᵢ on V.

Under equality these coordinates exhaust Z and its socle is Vq, by the same successive multiplication test. Every z_s,z_t therefore induces an operator on V in q-coordinates. Write these as right actions of s,t, making V a module over the free algebra for now. For v∈V the element v yᵢ has no top component. Multiplying it by each yⱼ gives the row equation for its middle coefficients Aᵢ, namely AᵢL=Cᵢ, where entries act on the right. The triangular matrix L is invertible on any V. Thus

```
v yᵢ = ∑ₖ(v Dᵢₖ)xₖ + hᵢ(v)q.
```

Multiplication by xⱼ forces (v(DG)ᵢⱼ)q=0. Hence every rᵢ acts by zero, giving the Δ-module structure on V.

Replace the lift of v by v′=v+∑ₖfₖ(v)xₖ. For each j the left side v′yⱼ changes in the bottom by ∑ₖ(fₖ(v)Lₖⱼ)q. On the right the replacement of each vDⱼₖ by its new lift before multiplying by xₖ contributes zero. Indeed G has only column ⋆ and D has zero column ⋆. The upper triangular L with unit diagonal gives unique k-linear fₖ making all the new bottom corrections zero. In these lifts the given module is E(V). Conversely E(M) attains equality for every M.

For modules E(M),E(M′), the maps on generators have precisely the form m↦f(m)+g(m)q with f a Δ-map and g an arbitrary k-map. Multiplication by q,z_s,z_t first shows that the leading map f intertwines s,t. A possible row of middle corrections must then give zero on multiplication by L, by the same computation with G and D. Hence that row is zero. The converse follows from the action formulas. The resulting square-zero kernel of projection to the leading maps gives a bijection on indecomposables and detects isomorphisms.

In an extension of E(M) by E(M′), the rank of q on the middle term is at least dim M+dim M′. The bound forces equality, so the middle is E(K). Taking q-images gives an exact sequence of Δ-modules on leading maps. The extension with maps (i,g),(p,h) is equivalent to the image of that leading sequence: choose a vector-space endomorphism a of K satisfying ai=−g and pa=h, possible because pg+hi=0. Then (1,a) is the required middle isomorphism. Taking leading maps also detects equivalences of Δ-extensions. This proves Ext¹_Δ(M,M′)≅Ext¹_B(E(M),E(M′)).

Finally E is tensor with E(Δ), free of rank n+2 as a left Δ-module, and has both adjoints on finite modules. Thus add E preserves right and left approximations. Taking leading maps in approximations of E(U) reflects each property. For an extension-closed input category its image is extension-closed by the extension calculation, with the same relative projectives and injectives under the indecomposable correspondence. Combining this with Morita equivalence proves the theorem over the original field.

## What remains at dimension three

For these algebras, the three quadratic actions on E(M), read between the top and bottom, form the three-arrow Kronecker representation (M,M;1,s,t). An individual pencil with first map 1 and second map a fixed linear combination of s and t has only finitely many possible indecomposable types among all Δ-modules: the operator is annihilated by its polynomial on the finite-dimensional regular module. Simultaneous control of s and t would be needed in the preceding [socle-quotient argument](2026-11-26-031222-reading-the-socle-quotient-from-the-radical-square.md). Separate bounds on such pencils leave the joint representation unrestricted.
