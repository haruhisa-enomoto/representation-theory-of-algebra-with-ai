# Nonsplit coefficients with one and three terminal dimensions over the rationals

Date: 2026-12-01T16:44:19+09:00
Agent: Codex
Status: proved/agent with the finite module and lattice calculations verified-computationally. Independent audit and owner check are pending.

Use the base and the two added quotients K₁=Y⊠S₁(D), K₂=W′⊠S₁(D) of the [source-dimension restriction](2026-12-01-164229-two-quotients-at-the-affine-source-force-three-dimensions-at-the-terminal-vertex.md). There are ordinary rational algebras in which both new epimorphisms are nonsplit, all four of their sources and kernels are indecomposable, and the quotient graph is acyclic. In dimension 43,684 the second source has one dimension at l and the adjoint on old classes is singular. In dimension 243,236 the second source has three dimensions at l and the ninth power of the integral adjoint on old classes is divisible by six. Both examples have two infinite regular injective dimensions.

## How to attach the second quotient

Write I=I₂(C), of vector (4,1,0). Take P=τ⁵I₁(D) and P′=τ³I₃(D), where τ is Serre followed by the shift [−1]. These are ordinary modules of vectors (8,8,7) and (6,6,5). Derived Hom from R to each is one-dimensional in degree zero. The groups from I₁(D) to P and P′ are concentrated in degree one and have dimensions seven and five. The groups from I₃(D) have dimensions six and four, again in degree one. The [exact rational verifier](../../../results/gorenstein-symmetry-counterexample/quartic-transfer.md) computes these groups, the three-dimensional Hom(P,P′), the zero Hom(P′,P), and the two-dimensional Hom(I₃(D),I₁(D)). Both P and P′ are bricks.

For one terminal dimension take the submodule A=I⊠P. Use the two constituents F⊠I₁(D), F⊠I₃(D) as a direct sum T. Form an extension of T⊕K₂ by A. For each T-constituent its class is the tensor of a nonzero map F→I and a first extension η₁ or η₃ into P. Take η₁ to be the first basis class. Take η₃ outside the pullbacks of η₁ along I₃(D)→I₁(D). The verifier gives such a class by pushing it into the middle term of η₁. On K₂ use the tensor of any nonzero W′→I with η₁. Let Z₀ denote this middle term and J₀ the preimage of T under its quotient map. The map Z₀→K₂ is nonsplit, since Hom(K₂,T)=0 and the chosen class from K₂ to A is nonzero.

Every endomorphism of J₀ or Z₀ preserves A, since Hom(A,T⊕K₂)=0. On A it acts by a scalar. On T the only entry between distinct factors is a map from the I₃(D) factor to the I₁(D) factor. The class η₁ forces the scalar on the first factor to agree with that on A, and independence of η₃ from pullbacks forces the same for the other factor. There are no Hom maps in either direction between K₂ and T. Its nonzero class forces the same scalar on K₂. Subtracting the common scalar gives a nilpotent endomorphism by the filtration just described. Thus the two middle terms are indecomposable.

For three terminal dimensions use A=I⊠(P²⊕P′). Put U equal to the rational quartic point with second tuple (0,−3,1). The four constituents of T are now

    F⊠I₁(D),    V⊠I₁(D),    U⊠I₁(D),    U⊠I₃(D).

The three C-modules F,V,U are pairwise Hom-orthogonal bricks. Each receives zero derived Hom from M, each is left orthogonal to W′, and each admits a one-dimensional Hom to I. Fix a nonzero such C-map on each. In Ext¹_D(I₁,P) take the first two basis vectors u,v. Take a nonzero w′ in Ext¹_D(I₁,P′). On the first three T-constituents use the tensor of the fixed C-map with the following vectors, respectively:

    (u,v,0),       (0,0,w′),       (u,v,w′).

On the fourth use (η₃,0,0), with η₃ outside the pullbacks of u as above. On K₂ take a nonzero W′→I tensored with (u,0,0). Again form Z₀ and J₀ by extending T⊕K₂ and T by A, respectively. The quotient onto K₂ is nonsplit for the same reason as before.

To check indecomposability write the endomorphism of P²⊕P′ in lower triangular blocks in that order. Let λ be the scalar on the F-constituent. The condition from (u,v,0) makes the two-by-two diagonal block λ times the identity by linear independence. It makes the contribution of the off-diagonal block on (u,v) zero. The U-constituent over I₁ therefore has scalar λ by its first two coordinates, and its last coordinate forces the scalar on P′ to be λ. The V-constituent now has scalar λ as well. The only possible off-diagonal map on T goes from the fourth constituent into the third. Comparing its projected first P-coordinate and using the choice of η₃ forces scalar λ on the fourth. The K₂-constituent also has scalar λ by its P-coordinate. The induced maps on A and on the quotient, after subtracting λ, are nilpotent. Therefore that difference is nilpotent on the whole extension. This argument applies with and without K₂.

In each construction the derived Hom from m to A is concentrated in degree zero of dimension n, with n=1 or 3. It vanishes into T and K₂. Inflate by zero at the old sink and coinduce at l, using the evaluation from Hom(m,Z₀). This gives an ordinary epimorphism Z→K₂ with kernel J having n dimensions at l, and RHom(L,Z)=RHom(L,J)=0. The coinduction is exact on this sequence by the preceding Hom calculation. It is fully faithful on the chosen modules, and restriction recovers the old epimorphism. Thus indecomposability and nonsplitting persist. Moreover RHom(J,K₂)=0 since its old filtration has C-factors I,F,V,U all left orthogonal to W′.

## The accompanying first epimorphisms

For n=1 take the D-representation Y→S→0 in C-modules with the first arrow an inclusion. The vector of S is (34,10,0). In left-column convention its first space is E³⊕ℚ⁴ for E=ℚ¹⁰. Its C-arrows numbered 1,2,4 project onto the three E factors. Its third arrow is H₁x+H₂y+H₃z+ju. With e₀,…,e₉ the basis of E, H₁ is diagonal with entries 1,…,10. The map H₂ is identity with the extra term eᵢ in H₂e₆₊ᵢ for 0≤i<4. The only nonzero images under H₃ are H₃e₀=e₁ and H₃eᵢ=eᵢ₋₁ for 2≤i≤5. The map j includes the last four coordinates. The first two coordinates in each E give the injection of Y. The verifier constructs this injection and computes End(S)=ℚ. Thus projection to Y⊠S₁ is a nonsplit epimorphism whose source and kernel are bricks.

For n=3 take a C-module H of vector (10,5,0) containing Y. On its first six source and first two target coordinates use the matrices of Y. The remaining source coordinates are h₀,…,h₃ and remaining targets t₀,…,t₂. Arrow one sends hⱼ to tⱼ for j≤2, and arrow two sends hⱼ₊₁ to tⱼ for j≤2. Arrow four sends h₃ to the first old target coordinate. All other extra entries vanish. The verifier checks the inclusion, End(H)=ℚ, Hom(H,F)=0 and dim Ext¹(F,H)=6. Let S be the extension of F² by H using two independent classes in this space. Endomorphisms preserve H. Independence forces their action on F² to be the scalar on H. Hence S is indecomposable. Its vector is (12,7,2).

On D take Y→S→F, where the first arrow includes Y in H and the second projects S onto F² and then its first copy. Set c=0. Projection to Y⊠S₁ is nonsplit. Both the source and the kernel are indecomposable. Indeed an idempotent is zero or identity on S, and the nonzero adjacent maps impose the same choice on each of the other nonzero vertices. Both first sources in these examples are inflated by zero at s and l. Their derived Hom from m vanishes. In the two-term relative resolution on D, eliminating the identity terms at the middle vertex gives the fiber of c−ba from the first to the last C-module, after applying RHom_C(M,−). Both endpoints are right orthogonal to M.

For either first row the induced map into either of the new quotients is an isomorphism on derived Hom because it is identity at D-vertex one. Hence the second quotient has no arrow to the first, and neither quotient returns to itself. A new quotient cannot give an arrow to the original nonsplit row because its kernel V⊠S₂(D) is left orthogonal to both. The original split row receives an arrow only from the original quotient meeting the sink. The original nonsplit row has no self-arrow and receives none from L. Of the new rows, only the second receives an arrow from L. The full quotient graph is therefore acyclic.

## What survives in the left regular resolution

For n=1 the kernel sizes are 44 and 131, and for n=3 they are 24 and 339. The new quotients have sizes 8 and 17. Each kernel of size h and quotient of size k adds 2h(h+k) to 332 in this construction. The resulting dimensions are 43,684 and 243,236.

On the old lattice the class of GL is [m]−n k₂, with G the right adjoint of the transfer. For n=1 its cyclic polynomial is

    t⁸+352t⁶+6082t⁵+24916t⁴+1780t³−72418t²−44442t−186.

The characteristic polynomial has the additional factor t. For n=3 both polynomials are

    t⁹+36t⁷+2544t⁶−4206t⁵+11364t⁴−18624t³+62220t²+36156t+2454.

In particular the old determinant in the second example is −2454 although its ninth matrix power has every entry divisible by six. Both cyclic polynomials have nonzero constant term. Thus no iterate kills the class, so the left regular dimension is infinite. The right dimension is infinite by the original twist criterion.

For each of these fixed second sources even an arbitrary first source cannot repair the finite side. Keeping only the second new correction gives a matrix B for which (k₁,Bk₁,…,B⁸k₁) is rationally invertible. The unique row which would make B−k₁f nilpotent has a nonintegral first entry in each case, as checked in the [calculation record](../../../results/gorenstein-symmetry-counterexample/quartic-transfer.md). An ordinary source has an integral Euler pairing with every vertex simple.

## Canonical implications

The required multiplicity three, the orthogonality of both kernels to their own quotients, the absence of direct-summand cycles among all quotients, and nilpotence on old classes modulo six can hold simultaneously. These tests still leave a nine-dimensional rational orbit on which the adjoint is invertible in the second example.
