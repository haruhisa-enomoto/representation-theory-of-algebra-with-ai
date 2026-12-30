# Ordinary disjoint subspaces with one full matrix action test Asai over every field

Date: 2026-11-18T16:10:30+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

**Theorem.** In the [two intersection tests for full Asai](2026-11-18-160103-disjoint-tensor-extensions-test-the-row-and-column-spaces-of-one-unrestricted-matrix.md) one may take P=Q=k. Thus the fixed data are two commuting unital operator algebras L,R on a finite space D and ordinary disjoint subspaces S₀,T₀⊆D, with L S₀⊆S₀ and R T₀⊆T₀. It suffices even to take R a split full matrix algebra. In this latter form D=A⊗F, R=End_k(A) on the first factor, L acts on the finite space F, T₀=A⊗T₁ for an ordinary subspace T₁⊆F, and S₀ is any L-submodule of A⊗F disjoint from A⊗T₁. The fixed-field formulation uses the finite extensions of the specified field. The reduction of matrix tuples themselves uses the original field throughout.

## Absorbing the auxiliary factors

Start with the crossed test on E,P,Q with P,Q nonzero. A zero-dimensional auxiliary factor can be enlarged by one unused coordinate. In D=E⊗P⊗Q put

    L₀ = L⊗End(Q),      R₀ = R⊗End(P),
    S₀ = S⊗Q,           T₀ = T⊗P

with the tensor factors reordered as indicated. These actions commute, S₀ is L₀-invariant, T₀ is R₀-invariant, and S₀∩T₀=0.

For any ordinary line-test tuple h:U₀→D⊗V₀, move its P factor to the input by contraction. This is a vector-space isomorphism onto the tuples

    g:U₀⊗P* → E⊗(Q⊗V₀).

If C_g=im g and B_g is the span of the rows obtained from the full dual of Q⊗V₀, then

    R₀ im h  = (R C_g)⊗P,        L₀ row h = (L B_g)⊗Q.

For the first identity use a rank-one operator on P to place any contraction of h's P coordinate in any prescribed P direction. Rank-one operators span End(P). For the second use the same argument on Q and (Q⊗V₀)*=Q*⊗V₀*. No dual of an infinite space is replaced by a restricted dual. Since (U₀⊗P*)*=U₀*⊗P, the two ordinary line-test intersections for h are exactly the two original intersections for g. Nonzeroness is preserved by the vector-space isomorphism.

For an arbitrary original g:U→E⊗V, add zero input and output coordinates to realize the input as U₀⊗P* and the output as Q⊗V₀. One may take U₀=U,V₀=V, extend g by zero on a complement of a copy of U, and place its values in a copy of V. Such padding leaves the column and full-dual row intersections unchanged. It preserves finiteness and gives a line-test witness. Conversely every line-test witness gives an original witness by the first construction. These arguments work in mixed finite and infinite dimensions as well.

## One matrix algebra suffices

The [source-generated one-point reduction](2026-11-18-122746-two-orthogonal-submodules-of-tensor-powers-test-full-asai.md#two-scalar-map-tests) already realizes any failure over a finite extension on a one-point extension with upstream algebra k. Its witness is generated at the single source, since the outgoing test contains the old injective cogenerator. It is cogenerated downstream: the incoming test is source-generated with positive source multiplicity, hence surjects onto the source simple, and all maps from this test to a witness vanish. Consequently a witness has no submodule supported only at the source. These are exactly the two conditions for realization as the image of a map between the indicated projective and injective. Replacing the two finite tests by their normalized quotient and submodule as in the [actual two matrix tests](2026-11-18-160103-disjoint-tensor-extensions-test-the-row-and-column-spaces-of-one-unrestricted-matrix.md#the-actual-two-tests) preserves the Hom conditions on these witnesses. Conversely a normalized witness passes the discarded tests by the same factorization. On this one-point extension the upstream projective generator has endomorphism algebra k, so the initial R action on E is scalar. Absorbing P gives R₀=End(P). The converse follows from the general matrix-to-module construction over the field of the data.

Set A=P and F=E⊗Q in this reduction. More generally, any finite module over End(A) is A⊗F and every commuting endomorphism acts only on F. The same matrix-unit calculation makes every R₀-stable subspace A⊗T₁ for a unique T₁⊆F. This gives the statement in the theorem.

## What the remaining matrix problem asks

An arbitrary witness supplies the [equivariant evaluation pairing](2026-11-18-160555-invariant-row-and-column-spaces-give-exact-expansion-inequalities-on-both-diagonal-modules.md#passing-to-the-two-module-actions). In the full-matrix form its invariant column module is A⊗U and its row module is an L-module Y. The pairing is specified by an L-map h_u:Y→F for each u∈U, depending linearly on u. The two injections become

    A⊗U → Hom_L(Y,(A⊗F)/S₀),   a⊗u ↦ [y↦a⊗h_u(y) mod S₀],
    Y → Hom_k(U,F/T₁),         y ↦ [u↦h_u(y) mod T₁].

For finite U,Y these injections conversely give a finite matrix witness. For an arbitrary original tuple we use only the forward pairing implication, so the reduction also retains the full-dual row requirement.

The [jointly invariant line theorem](2026-11-18-160721-simple-top-restrictions-prove-finite-detection-for-all-joint-line-tests.md) handles the case in which both ordinary subspaces are preserved by both actions. In the one-matrix form this means S₀=A⊗S₁ for an L-submodule S₁ and T₁ is L-stable. The universal statement retains the individually invariant S₀ and A⊗T₁.

## An invariant subspace disjoint from one fixed tensor power

The same full-matrix data have an exact formulation for arbitrary dimensions without row operators. For a vector space V consider L-submodules Y⊆F⊗V subject to

    Y∩(T₁⊗V)=0,       {φ:V→A : (1_F⊗φ)Y⊆S₀}=0 .

Take V≠0. The linear maps φ run over the entire algebraic Hom space. A witness in these tests exists exactly when a witness exists in the line problem for A⊗F. The same is true in finite dimensions.

Indeed undo the matrix action on A alone, giving the scalar R=k test on F with auxiliary factors A,k. Let g:U→F⊗W be such a nonzero tuple and replace U by U/ker g. The row intersection passes to this quotient because its dual identifies with the annihilator of the kernel in the original dual. Take V=U* and Y=L row(g). The outgoing test is exactly the stated intersection. The incoming test says that the map b:A⊗U→((A⊗F)/S₀)⊗W induced by g is injective. If φ:U*→A carries Y into S₀ then b**(φ)=0, identifying φ with an element of A⊗U** and using that A and the quotient coefficient space are finite. To see this, evaluate the target on every functional of W*: the resulting projected coefficient is (1⊗φ) applied to the corresponding unmultiplied row of g. The double dual of an injection is injective. This proves φ=0 even for a functional of U* not given by evaluation on U.

Conversely let i:Y→F⊗V be the inclusion in a subspace witness, and set g:V*→F⊗Y* by g(u)(y)=(1⊗u)i(y). Its column map after the projection from A⊗F is injective by the stated test on all maps V→A. The rows obtained from Y** are the image of i** in F⊗V**, already L-invariant. They intersect T₁⊗V** trivially because the composite of i with (F/T₁)⊗V is injective and double duality is exact. The tuple is nonzero since A,V are nonzero and the condition on φ forces Y≠0. Finite inputs remain finite in both constructions.

In the [scalar configuration category](2026-11-18-122746-two-orthogonal-submodules-of-tensor-powers-test-full-asai.md#two-scalar-map-tests), the incoming test in this formulation can always be taken cyclic. Write i_T∈F⊗T₁* for the inclusion T₁→F. Use the objects (T₁*,L i_T) and (A,S₀). A map T₁*→V corresponds to an arbitrary tensor z∈T₁⊗V. It carries L i_T into Y exactly when z∈Y, since Y is L-invariant. Thus the cross-map space is S₀∩(T₁⊗A), and the two ordinary scalar map spaces are exactly those above. This identifies a single generator of the incoming invariant subspace in a problem equivalent to the unrestricted conjecture.

## Canonical implications

The auxiliary dimensions in the crossed problem can both be replaced by matrix-unit actions. The missing opposite invariance of the two ordinary subspaces is the remaining issue in the resulting multiplicity-one problem. One coefficient action can always be a split matrix algebra, of potentially unbounded degree.
