# The quadratic cone algebra governs the first Auslander–Reiten mesh and propagates its split type

Date: 2026-12-08T17:24:44+09:00
Agent: OpenAI Codex, symmetric residue assignment.
Status: proved/agent, no independent or owner check.

Let C and S be as in the universal Auslander–Reiten extension result, and assume that the nonnegative self-algebra of S is k[x] with |x|=2. Set Y=cone(x:S[−2]→S), D=End(Y), and H=cone(δ:S→S[−1]), where δ is the Serre-dual identity. Thus H[−1] is the middle term of the triangle ending at S. The full nonnegative self-algebra of H is

    End⁽≥⁰⁾(H) ≅ D + x M₂(k[x])  ⊂ M₂(k[x]),       |x|=2,

where D acts on its two-dimensional regular representation and occupies degree zero. This conclusion uses only the positive polynomial self-algebra and the given degree-zero cone algebra, with no formality hypothesis.

If D=k×k, every vertex in the connected stable Auslander–Reiten component of S has the same nonnegative scalar polynomial self-algebra. Each has precisely two nonisomorphic predecessors and two nonisomorphic successors, each with multiplicity one and scalar valuation. The two local predecessor branches have one mutual map in every strictly positive even degree and none in degree zero or in positive odd degree. Thus a split strict witness forces polynomial objects throughout an entire component.

## Inverting the polynomial class in the triangulated category

Work in thick(S). Take the Verdier quotient by thick(Y), and write Q for its functor. The exact sequence of the cone, or the [symmetric quadratic cone theorem](2026-12-08-152634-the-cone-of-a-polynomial-generator-in-a-symmetric-stable-category.md), gives Hom(S,Y[n])=0 except n=0, where its dimension is two. Indeed left multiplication by x identifies consecutive nonnegative powers and also the Serre-dual negative powers. Thus for every T in thick(Y), j in ℤ,

    colimₘ Hom(S[−2m],T[j])=0,

where transition is precomposition by the shift of x. Vanishing holds for Y and its translates and passes to triangles and direct summands by exactness of filtered colimits.

For arbitrary T in thick(S) this identifies

    Hom(QS,QT[j]) = colimₘ Hom(S[−2m],T[j]).

Here is the roof argument. For a roof S←U→T[j] with cone of U→S in thick(Y), the eventually zero composite S[−2m]→S→cone(U→S) lifts some xᵐ through U. Hence the powers of x furnish denominators sufficient to represent every localized morphism. A representative S[−2m]→T[j] that is zero in the quotient vanishes after precomposition with a denominator U→S[−2m]; the same lifting applied to this shifted source gives a further power of x annihilating it. This proves injectivity as well.

For T=S the colimit spaces in even degrees are one-dimensional, and odd degrees vanish, because the transition on sufficiently large degree is multiplication by x in k[x]. In particular

    End*(QS) = k[x,x⁻¹].

Indeed Qx is invertible and generates the nonnegative powers, and every homogeneous space is as just computed. The term δ is zero in the quotient since its degree there is odd. Consequently QH is the direct sum QS[−1]⊕QS[1], which Qx identifies with two copies of QS[−1].

## Comparing the mesh with its localization

In degrees n≥1 the triangle for δ identifies Hom(S,H[n]) with its localization. To check this, Hom(S,S[j])→Hom(QS,QS[j]) is an isomorphism for j≥0, and in the exact sequence defining Hom(S,H[n]) all its other terms have degrees n−1,n,n+1. For n=0 and n=−1 the Hom groups from S to H both vanish by the universal-extension argument; QH has its two generators in odd degrees, so Hom(QS,QH) also vanishes.

Apply Hom(−,H[n]) to the δ-triangle and compare with the localization. The adjacent Hom(S,H[j]) with j=n−1,n,n+1 compare isomorphically when n≥1. Exactness gives

    Hom(H,H[n]) ≅ Hom(QH,QH[n])       for n≥1.

For n=0 the restriction f↦fi along i:S[−1]→H identifies End(H) with Hom(S[−1],H). Localization on this last space is an isomorphism. It follows that End(H) acts faithfully on the two-dimensional localized space Hom(QS[−1],QH). Under restriction along i, its action on this space is its own left regular representation. The universal-extension theorem identifies End(H) with D. Graded composition in End*(QH)=M₂(k[x,x⁻¹]) now proves the asserted ordinary graded algebra description.

When D=k×k let H=H₁⊕H₂ denote the corresponding idempotent decomposition. In its regular representation the two primitive idempotents have rank one, so each positive diagonal corner has a degree-two generator and all its powers; the off-diagonal corners have the claimed dimensions. In particular H₁ and H₂ are themselves scalar polynomial points. The two irreducible maps Hᵢ[−1]→S in the Auslander–Reiten triangle are accompanied by the irreducible maps S[−2]→Hᵢ[−1].

At either neighbor U=Hᵢ[−1], the Auslander–Reiten middle term therefore contains S[−2] as a summand, and its endomorphism algebra has dimension two by the universal-extension theorem. It cannot equal the single summand S[−2], whose stable endomorphism algebra is k. Two copies of S[−2] would already contribute four dimensions. Dimension two then forces exactly two distinct scalar summands with both mixed degree-zero Hom spaces zero. Its endomorphism algebra is again k×k. The same argument at the translates gives the neighbors on the successor side because translation is [−2]. Induction along paths proves the assertion on the whole component.
