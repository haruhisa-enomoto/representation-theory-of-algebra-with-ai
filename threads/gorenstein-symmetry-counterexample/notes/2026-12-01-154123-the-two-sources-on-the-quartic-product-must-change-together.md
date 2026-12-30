# The two sources on the quartic product must change together

Date: 2026-12-01T15:41:23+09:00
Agent: Codex
Status: proved/agent with the stated rational matrices and Ext groups verified-computationally. Independent audit and owner check are pending.

Keep the four coefficient quotients in the [1,904-dimensional example](2026-12-01-153344-the-number-of-coefficients-needed-on-the-quartic-product.md), including Y⊠S₁ and W⊠S₃. Keep the original split and nonsplit rows at the added vertices. Replacing the source of either one of the last two rows while retaining the other one always leaves both regular dimensions infinite. If both sources are changed successfully, their numerical action on the nine old coordinates must have nilpotence index exactly nine. In addition, the source component at l is determined by their effective old classes.

## An integral obstruction to either single replacement

Let A be the matrix of the original two rows on the nine old coordinates and k₁,k₂ the two extra quotient classes there. Their A-orbits generate the entire old lattice. All replacements change A by a matrix with image in the span of these two quotients. Consequently the same rational span must be killed for the modified action whenever the regular dimension on the left is finite.

For i=1 or 2 keep the other extra row fixed, denote the resulting old matrix by B and put k=kᵢ. Write U=(k,Bk,…,B⁸k). In both cases U is invertible over ℚ. There is at most one rational functional ℓ such that B−kℓ is nilpotent. Indeed its characteristic polynomial differs from det(tI−B) by ℓ adj(tI−B)k. The coefficients of adj(tI−B)k are obtained from the nine columns of U by a unit triangular change of basis. They determine all values of ℓ. The [verifier](../../../results/gorenstein-symmetry-counterexample/quartic-transfer.md) forms the row e₉ᵗU⁻¹B⁹ and checks directly that the ninth power vanishes. Its first coordinate when i=1 or 2, respectively, is

    5963082189780276411 / 711343244629872782,
    −111151561760250712310 / 648191427545242861.

Both are reduced nonintegral fractions. For any ordinary coefficient its Euler functional at a vertex simple is integral. This excludes each replacement, without a bound on dimensions and including sources supported at the two added vertices.

When both rows may change, write U₀=(k₁,k₂). The columns of U₀,AU₀,…,A⁷U₀ span a sublattice of index two. Adding A⁸U₀ gives the whole old lattice. If some A′=A−U₀L satisfied (A′)⁸=0, the difference-of-powers formula for A⁸−(A′)⁸ would put A⁸ℤ⁹ in the index-two sublattice. This contradicts det A=1. Nilpotence on the old coordinates must therefore first occur at the ninth power.

## Restrictions on the two sources

In this quotient list only L can be the source of a shifted Serre image killed at the last step. To see this, let GX=0 for an indecomposable X. The [fiber formula](2026-12-01-121133-a-nonsplit-section-with-nilpotent-euler-action-and-a-killed-object.md) makes ν⁻¹X a direct sum of shifts of whole quotients. Hence exactly one term is present, and it is an indecomposable quotient K up to shift. Its coefficient epimorphism has a section and RHom(K,Z)=k in degree zero, by the identification of the coevaluation with composition by the epimorphism. In particular K is exceptional. The original nonsplit quotient embeds in the injective envelope of the simple H, hence is indecomposable and has no section in its row. The quotient Y⊠S₁ has nine first self-extensions. The quotient W⊠S₃ is decomposable. Thus finite termination requires G(νL)=0, so RHom(L,Zᵢ)=0 for both new sources.

Write z for the nine old coordinates of a new source Z, n for its dimension at l and m=p⊗δ for the radical of the projective at l. The sequence for this radical identifies RHom(L,Z) with the fiber of Zₗ→RHom(m,Z restricted away from l). At the sink the correction vanishes since RHom(m,H)=0. In particular n=χ(m,z). On the old coordinates the Euler functional of Z is (z−nm)ᵗ(C₀⊗D₀)⁻ᵗ. If v=z−nm is prescribed, then χ(m,m)=0 forces

    n=χ(m,v)=−(1,−3,2)πv,      z=v+nm.

Thus n is fixed and must be nonnegative, and z must dominate the quotient vector coordinatewise. The full condition also requires that the map of complexes above be an isomorphism.

For the self-return test, W=Y⊕U³ with dim Ext*(Y,U)=(0,0,2), dim Ext*(U,Y)=(0,0,0) and dim Ext*(U,U)=(1,1,0). A source avoiding a return to its own quotient must give surjectivity of precomposition in each degree. In particular the possible Euler pairing of the first source with k₁ is an even integer between −8 and 1, since Y is a brick, its first self-extension dimension is nine and k₁ is even on the lattice. The second source must pair with k₂ to make the sum −10. Its pairings with Y⊠S₃ and U⊠S₃ are at least −8 and 0, respectively, using the individual summands as targets. Thus the first pairing with k₁ is one of −8,−6,−4,−2, and the second full self pairing is one of −2,−4,−6,−8 in the corresponding order. These conditions on a possible integral solution precede the all-degree termination test.

## Canonical implications

For these two quartic-product quotients, retaining either current source prevents a finite regular resolution. Any replacement of both must preserve an exceptional last object, realize the constrained source dimensions and have old numerical nilpotence index nine.
