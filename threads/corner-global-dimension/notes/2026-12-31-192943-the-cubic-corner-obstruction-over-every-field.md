# Corner dimension three for the three-variable cubic truncation over every field

Date: 2026-12-31T19:29:43+09:00
Agent: Codex (constructing agent)
Status: proved/agent, no independent audit or owner check

**Theorem.** For every field k, the commutative algebra R=k[x,y,z]/(x,y,z)³ has corner global dimension three. Its finite second-syzygy type on both sides is proved [here](2026-12-05-013556-second-syzygies-in-total-degree-cubic-truncations.md). Thus the converses in CGD-003 and CGD-023 fail over every field, already in dimension ten. This proof replaces the case split by a family of three-dimensional solution spaces.

The Loewy upper bound is three. Suppose R=eBe, gl.dim B≤2. We may first extend to a separable closure and hence assume k separably closed, in particular infinite. Indeed for each finite separable extension any module is a summand of extension after restriction by the separability idempotent. Extend a projective resolution after restriction. For a separable algebraic extension descend each finite presentation to a finite subextension. We use no assertion that global dimension survives a purely inseparable extension.

Keep the notation of [the six-dimensional algebra argument](2026-12-31-191444-a-six-dimensional-algebra-for-the-cubic-truncation.md). Thus V is the linear part of R, W=S²V, μ is multiplication V×V→W, and A=End(Z)⊆Endₖ(W) is the algebra of allowed endomorphisms of the categorical socle object in the [specified-dual criterion](2026-12-31-190321-corner-dimension-two-by-torsionless-modules-with-specified-duals.md). We first justify that argument over k, then give the new contradiction.

## Two rank tests under restriction of scalars

Put Ω equal to an algebraic closure. Let K⊂Ω be any finite extension of k, n=[K:k]. A system of the kind used in the six-dimensional algebra argument, with coefficients extended to K, can be read in k-coordinates as a larger available system. In fact the entries from A_K and A_K μ(V_K,−) expand into matrices of the corresponding entries over k. All auxiliary variables expand in the same fashion. For systems of bounded size and bounded n, only finitely many resulting kernel objects up to isomorphism can occur. We examine what is preserved by isomorphisms over k. In the following tests

    L=Ω⊗ₖK

is a local Artinian Ω-algebra with residue Ω via multiplication, since K/k is purely inseparable. In particular a column of elements of L defines an injective multiplication map from L precisely when at least one entry has nonzero residue. Otherwise the common kernel contains the socle.

**Plane test.** Suppose a one-variable system has solution a plane D⊂V_K after eliminating the auxiliaries. For the corresponding kernel over k, the ordinary multiplication on the quotient by the socle has kernel the restriction of Λ²_K D. Indeed (Res D)⊗ₖV identifies with Res(D⊗_K V), and the multiplication and auxiliary zeros have the stated form. Over Ω contract this kernel in its last V-factor by λ∈V_Ω*. In a K-basis x,y of D, the contraction is given over L by the column (λ(y),−λ(x)) in the basis x,y. It is noninjective precisely when λ annihilates the plane over Ω. This locus is an ordinary module invariant, so only finitely many such geometric planes can arise.

**Row-space test.** Use the isotypic top quotient of W_Ω for A_Ω, written Ωˢ⊗Ωᶻ with forms B_ij as in the earlier argument. For any plane D with basis x,y over K use the two-variable equation μ(x,t₁)+μ(y,t₂)=0. Its solution is K(y,−x). After expanding coordinates and extending scalars to Ω, this solution is a copy of L. Apply the top quotient to the products of the solution with V, viewing the rows as maps from the solution to Ωᶻ⊗V_Ω*. For each functional φ on the latter space, stack its evaluations on all rows. The injectivity of this stack is invariant under categorical isomorphism over k, since the product comparison matrices over A in both directions act only on the row indices in this quotient.

Combining the n coordinates for each original row, this stack on L is multiplication by the column with entries

    φ(B_i(y)),  −φ(B_i(x)),   1≤i≤s,

where B_i is the i-th row of bilinear forms, evaluated in L. Hence the noninjectivity locus is precisely the annihilator of Σ_i B_i(D_Ω). Here D_Ω denotes the plane obtained using K⊂Ω. This proves finiteness of the spaces L(D) of the earlier note for planes of bounded field degree.

Both tests give the required finiteness over Ω for algebraic families of fixed-size systems. For clarity, if a constructible family over Ω has infinitely many distinct outputs in a Grassmannian, it has infinitely many distinct outputs represented by parameters of uniformly bounded degree over k. Pass to an irreducible affine piece with one nonconstant output coordinate and take a curve on which it is nonconstant. One way to obtain the curve is to extend this coordinate to a transcendence basis and localize at a nonzero polynomial in those coordinates so that the coordinate ring is finite over the localized polynomial ring, then fix the other coordinates generally and take a component dominating the resulting line. All data descend to a single finite extension of k. Fibers over infinitely many k-values in the open line have points of bounded residue degree by finiteness. This proves the assertion. The tests use only linear equations and rank conditions, so the families involved are constructible. For instance the cut in fact (2) of the top calculation uses lifts of finitely many matrix units and a basis of rad(A_Ω) as auxiliary coefficients, fixed over a finite extension. The number of equations is bounded.

## Descent of the regular algebra

Apply the section “The top of W as A-module” in [the earlier proof](2026-12-31-191444-a-six-dimensional-algebra-for-the-cubic-truncation.md) over Ω, with the two finiteness statements now justified by these tests. The argument works in all characteristics. The forms are symmetric bilinear forms dual to the symmetric square, the determinant uses exterior powers without division, and a sum of two independent symmetric rank-one forms has rank two also in characteristic two. The conclusion is that the top of W_Ω consists of distinct one-dimensional types and the corresponding projected forms are squares. In particular for generic v₀ we have A_Ω μ(v₀,v₀)=W_Ω.

For completeness the plane argument in the final step there also applies over Ω. For any available entry sum f:V_Ω→W_Ω, the module generated by its image under C=End_{A_Ω}(W_Ω) has one-dimensional simple quotients if nonzero, since C acts diagonally on the multiplicity-free top with nilpotent kernel. The preimage under f of a maximal submodule therefore gives a plane. This test has bounded size uniformly in f. Use a fixed finite presentation of W_Ω as an A_Ω-module to express C-images of a generating list of at most six vectors of the maximal submodule, as in the earlier proof. All these planes form a constructible family by the matrix conditions for subspaces, invariance and ranks. The plane test gives only finitely many. Choose v₀ over k outside their union, with w=μ(v₀,v₀) generating W_Ω. This is possible because k is infinite. Thus every entry sum f killing v₀ is zero.

Already Aw=W by the rank test for the linear map a↦aw. Choose a_v over k with a_v w=μ(v,v₀). Applying the last conclusion to differences gives μ(v,t)=a_v μ(v₀,t). Also aw=0 implies a μ(v₀,t)=0 for all t. Then a a_v w=0 and hence a kills every μ(v,t), so a=0. Therefore a↦aw identifies A with W and p(v)=a_v embeds V with p(v₀)=1. The products p(v)p(t) span A and are symmetric in v,t. In particular A is commutative and multiplication S²p(V)→A is bijective.

## A twelve-parameter family forced by the multiplication

Write H=p(V)=⟨1,x,y⟩⊂A, so that 1,x,y,x²,xy,y² are a basis. For each z=(z₁,z₂)∈A² set

    F_z = { (u,v)∈H² : u z₁+v z₂ ∈ H }.

On a nonempty open neighborhood of z=(x,y) the space F_z has dimension three. Indeed the omitted three coordinates are independent there. At that point F_z has basis (1,0),(0,1),(y,−x). Choose a basis varying regularly near that point by solving the three linear equations. Let J_z:A²→A³ have those three rows. Its first two rows give an invertible matrix nearby, so J_z is split injective.

On a possibly smaller nonempty open set one has exactly

    J_z⁻¹(H³)=spanₖ{ (1,0), (0,1), (z₁,z₂) }.

The inclusion from right to left holds by definition. At (x,y) the conditions on (a,b) are a,b∈H and ya−xb∈H. Independence of the quadratic basis gives (a,b)=(α+γx,β+γy), proving equality there. The claimed equality follows by openness of independence and maximal rank.

Impose on three variables t∈V³ the requirement p(t)∈im J_z. This is a single A-linear equation on p(t), by the invertible first two rows. It is available since p(t)=μ(v₀,t). The solution T_z identifies with the displayed three-space. Evaluating the product comparison on v₀ shows that a categorical isomorphism carries the A-linear relations among the three basis vectors of T_z to those of the other solution by an element of GL₃(k). Explicitly, the map

    A⊗ₖ T_z → A³,    a⊗t ↦ a p(t)

is intertwined by the product comparison matrices, and the comparison for the inverse gives equality of the corresponding kernels. In the indicated basis the kernel is the free A-line generated by (−z₁,−z₂,1), since J_z is injective.

Only finitely many such lines could occur up to GL₃(k). Yet for any one line the set of z in its orbit is parametrized by at most nine scalar parameters. Apply a scalar three-by-three matrix to the chosen generator and divide by its last entry whenever that entry is a unit. Inverting a unit is rational in its coordinates by the regular representation. The image has closure of dimension at most nine, and finitely many such closures cannot contain the k-points of an open set of the twelve-space A² over an infinite field. This contradiction excludes the host and proves the theorem.
