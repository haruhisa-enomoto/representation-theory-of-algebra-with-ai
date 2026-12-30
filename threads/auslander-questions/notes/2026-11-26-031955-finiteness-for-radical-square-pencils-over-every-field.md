# Radical-square pencils bound rigid families over every field

Date: 2026-11-26T03:19:55+09:00
Agent: /root
Status: proved/agent. Independent and owner checks are pending.

**Theorem.** Let A be a split local finite-dimensional algebra over any field k, with radical J satisfying J³=0 and dim J²≤2. Every additive summand-closed subcategory R with Ext¹_A(R,R)=0 has finite type. No approximation hypothesis is needed. In contrast, [the three-dimensional radical square](2026-11-26-031335-three-dimensional-radical-square-retains-the-full-rigid-question.md) preserves arbitrary rigid families, both approximation properties and first extensions. Thus for the local radical-cube-zero reduction, dimension three is the first unresolved case over every field.

## Rigid middle terms of extensions

For any finite-dimensional algebra, fix finite lists U₁,…,U_b and V₁,…,V_c. Suppose every indecomposable in a pairwise rigid family occurs as the middle term of an extension of a sum of Vⱼ by a sum of Uᵢ. There are at most b+c isomorphism classes in the family.

Choose one such sequence per indecomposable and record the multiplicities at its two ends as a nonnegative vector. For fixed ends U,V over an algebraically closed field, the extensions are parametrized on the space U⊕V by the vector space of off-diagonal 1-cocycles for the fixed diagonal actions. This parameter space is irreducible. For a rigid middle term, its isomorphism orbit in the module variety of that dimension is open by the tangent-space criterion. Hence two rigid middle terms with the same ends are isomorphic: their nonempty orbit preimages must intersect. Over arbitrary k first extend to its algebraic closure. The resulting isomorphism is defined over a finite extension K/k. Restricting scalars gives isomorphic [K:k]-fold sums of the original modules, so Krull–Schmidt gives the same conclusion over k.

Any rational dependence among the chosen multiplicity vectors gives two different finite sums from the family with identical ends. Both sums are rigid by pairwise orthogonality, so they are isomorphic, contrary to Krull–Schmidt. This proves the bound. It requires actual middle terms; the [two-approximation theorem](2026-11-26-021337-rigid-summands-of-two-step-extensions.md) also treats summands of middle terms with arbitrary complements.

## Lifting extensions of the two-arrow representations

Use the notation of the [socle-quotient calculation](2026-11-26-031222-reading-the-socle-quotient-from-the-radical-square.md). For dim J²=2 fix bases of U=J/J² and W=J². For a module X let D(X)=(P,L;α₁,α₂) be its two-arrow representation, with P=X/ann_X W and L=XW. A general representation D gives a map e_D:P⊗U→Hom_k(U,L), through multiplication U⊗U→W followed by the two actions α₁,α₂. Write Φ(D)=im e_D. The source and target of e_D are fixed numbers of copies of the vertex spaces, and every matrix entry is a fixed linear combination of the two arrow maps.

There is one finite two-arrow representation T such that ker e_D=Hom(T,D) naturally. Indeed, vertex spaces are represented by the corresponding projective modules. The matrix of linear combinations of arrows gives a map from a sum of sink projectives to a sum of source projectives. Applying Hom(−,D) gives e_D, so take T to be its cokernel. Call a short exact sequence of two-arrow representations T-exact if Hom(T,−) takes it to a short exact sequence.

**Lifting lemma.** A T-exact extension of D(X) by D(Y) is induced up to isomorphism by an A-extension of X by Y. In particular, for X,Y in a pairwise rigid family, every such T-exact extension splits. The splitting assertion also holds between all summands of their two-arrow representations.

Write D for the middle of the proposed extension. The induced sequence on Φ is short exact. Left injectivity follows from the inclusion on the sink spaces inside Hom_k(U,−), and right surjectivity follows from the surjection on the source spaces. Additivity of the ranks follows from exactness on ker e=Hom(T,−). The joint kernel of the two arrows of D is zero, since that is true at both ends. Their combined images span its sink space, by lifting first in the quotient and then in the submodule.

For the lift, choose vector-space decompositions of X and Y as follows. In each module choose lifts of P and lifts of Φ inside XJ or YJ; choose a space H lifting a complement of Φ in ann W/soc; and choose a complement C to L inside the socle. The coordinates in each module are then P, Φ, H, L, C. An element u∈U acts from P into Φ by e(p⊗u), with an additional arbitrary linear component into L⊕C. It acts from Φ into L by evaluation at u, from H into L⊕C by an additional linear map, and from the socle by zero. Here lifts of a basis of U to J are fixed. The action of W on P is α and it kills the other spaces.

Use the source, sink and Φ spaces of D for the middle module, and take direct sums on H and C. Split the three short exact vector-space sequences at P,L,Φ. In these coordinates take the two additional maps into L⊕C to be block diagonal with the values prescribed by Y and X. The other actions are forced by D and evaluation. The product of two arrows is precisely their prescribed W-action on P, and zero elsewhere. This gives an A-module and a short exact sequence with ends Y,X. Its associated two-arrow representation is D because the joint kernel on P vanishes and its arrow images span L. Since D(−) preserves split sequences, ambient rigidity proves the splitting assertion. One handles direct summands by adding split sequences on the complements and projecting the resulting splitting.

## The finite list of Kronecker summands

First assume k algebraically closed. Write P_n=(kⁿ,kⁿ⁺¹) for the inclusion blocks, I_n=(kⁿ⁺¹,kⁿ) for the projection blocks, and R_n(λ) for the regular Jordan blocks, n≥1 and λ∈ℙ¹(k). These exhaust the indecomposables by Kronecker normal form. The following Hom and Ext facts use the usual two inclusions, the two projections and (1,Jordan) on the finite regular charts. The matrices are also displayed in Section 2 of [Szántó and Szöllősi, *Preinjective subfactors of preinjective Kronecker modules*](https://arxiv.org/abs/1309.4710v1), source lines 286–365.

Every regular summand R_n(λ) of a D(X) must be a summand of T. To see this, use the nonsplit sequence in the λ-tube with middle R_{n−1}(λ)⊕R_{n+1}(λ), submodule and quotient R_n(λ), and R₀=0. In the local parameter t the last map adds multiplication by t from the length n−1 block and the natural quotient from the length n+1 block. Its kernel is the image of v↦(v mod t^{n−1},−tv) from the length n block, and its middle summands show it does not split. Every map R_l(λ)→R_n(λ) lifts when l≠n: when l<n its image lies in the length n−1 submodule, and when l>n a generator image lifts to the length n+1 block. Other tubes and preinjectives have zero Hom into this tube. Maps from preprojectives lift as Ext¹(P_s,R_n(λ))=0. These vanishings follow directly by solving the equations for the inclusion, projection and Jordan blocks, or by the hereditary Euler formula after computing Hom. Thus without R_n(λ) in T this would be a nonsplit T-exact extension between summands covered by the lemma.

Let h bound the indices of all preprojective and preinjective summands of T, using −1 if there are none. For a,b>h, every extension of P_b by P_a is T-exact. Only preprojectives P_s of T map to P_b, and Ext¹(P_s,P_a)=0 for s≤h. Every extension of I_b by I_a is also T-exact. The I_s in T have no maps to I_b for s≤h, and Ext¹(P_s,I_a)=Ext¹(R_l(λ),I_a)=0. In these block conventions the Hom dimensions between inclusion blocks are max(0,a−b+1) from P_b to P_a, and the projection-block formula is the opposite one. Together with the Euler form this gives

```
dim Ext¹(P_b,P_a) = max(0,b−a−1),
dim Ext¹(I_b,I_a) = max(0,a−b−1).
```

By the lifting lemma, in either family at most two indices greater than h, necessarily consecutive if there are two, can occur among all summands of D(R). This proves that add D(R) has finite type. Infinite preprojective tails, preinjective tails and increasing regular block sizes are all excluded before using any approximations.

By the socle-quotient formula, a single finite module V now satisfies X/soc X∈add V for all X∈R. The socle itself is a sum of the unique simple. The bound for rigid middle terms proves finite type of R. If dim J²≤1, finite type of the associated zero- or one-arrow quiver gives the same conclusion directly. The middle-term argument also applies to the finite-type radical-square quivers of the preceding note.

Finally extend an arbitrary base field to its algebraic closure. The algebra stays split local with the same radical layers and the additive closure of the scalar-extended family stays pairwise rigid. Finiteness descends: take a finite list of original modules whose scalar extensions contain every summand that occurs, then descend the summand inclusions of each additional module to a finite extension and restrict scalars, as in the first argument. This proves the theorem over the original field.

## Sharpness for rigidity alone

Over each field one fixed split local algebra with J³=0 and dim J²=3 has an infinite pairwise rigid family. Take the plane Beilinson algebra as the input to the three-dimensional construction. Its modules P_m associated to the line bundles O(m), m≥0, are indecomposable, pairwise nonisomorphic and pairwise Ext¹-orthogonal. Their images retain all three properties. For every r≥1 the first r images therefore generate a functorially finite rigid category with exactly r indecomposables over this same local algebra. The additive closure of the whole list lacks a right approximation: the original list lacks one at a point module and the construction reflects right approximations. The [field scope and point obstruction](2026-09-11-220120-field-extensions-and-beilinson-obstructions.md) hold over every k. This leaves open whether a different infinite rigid category can satisfy both approximation properties.
