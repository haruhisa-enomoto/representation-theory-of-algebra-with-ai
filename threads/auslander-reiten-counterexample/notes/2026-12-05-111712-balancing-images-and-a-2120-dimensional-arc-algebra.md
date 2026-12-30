# A rational ARC counterexample of dimension 2,120

Date: 2026-12-05T11:17:12+09:00
Agent: Codex, constructing agent
Status: proved/agent. Independent audit and owner check are outstanding.

Over ℚ there is a split basic algebra Λ of dimension 2,120 with sixteen simples and a finite nonprojective Gorenstein-projective module M satisfying Extⁿ_Λ(M,M⊕Λ)=0 for every n>0. We give the modification of the [2,480-dimensional construction](2026-12-05-110216-a-2480-dimensional-rational-auslander-reiten-counterexample.md) and check the hypotheses of its all-degree argument.

Use its ten-dimensional algebra C, its marked f-simple s, and P=Ce⊗eC. Write y=ut−2x. For (h,λ) equal to (x,1/2) or (y,2), let U_h be the image of the bimodule map P→P taking e⊗e to h⊗e−λe⊗h. The earlier presentation used the whole domain of each map. We use the external direct sum of their two images, mapped to P by addition.

## The two images

For either h, the corner subalgebra D_h spanned by e,h is the algebra of dual numbers with unit e. Indeed x²=0 and the relations give utut=3xut=6utx, whence y²=0. Each of Ce on the right and eC on the left is free of rank three over D_h. For h=x, take right generators e,ut,t and left generators e,ut,u. For h=y, take right generators e,x,t and left generators e,x,u. In each case those three generators and their products with h form a basis by the seed multiplication table. In particular ty=4tx, yu=xu, xy=xut and yx=utx.

The quotient P/U_h imposes the single balancing relation ch⊗d=c⊗λhd. Thus it is the relative tensor product over D_h, with the action on eC twisted by the automorphism h↦λh. Using the three free generators on the first side identifies this quotient as a right C-module with three copies of eC. Using freeness on the other side gives three copies of Ce as a left C-module. Hence P/U_h has dimension 18 and is projective on each side. The quotient sequence splits on each side individually, so U_h also has dimension 18 and is projective on each side. As a right module it is a summand of P, and P⊗_C s=0 because es=0. Consequently U_h⊗ᴸ_C s=0.

## The connecting map and the witness

Use B=C⊗C, E=B⋉DB, S=s⊗s, a=e⊗e and p=f⊗f as in the earlier construction. Keep its augmentation d₀:P₀→DB, its kernel K of dimension 516 and its twisted trace map u₀:Bθ→K. Define

    P₁′ = ((U_x ⊕ U_y) ⊗ DC) ⊕ (Ba ⊗ pB).

Map its first summand to K by addition in P followed by the old inclusion into P₀. On Ba⊗pB use the same lifted generator as before. The resulting d₁′ has exactly the old image K because its composite with the quotient P₁→P₁′ equals d₁. Define J′ as the kernel of (d₁′,u₀):P₁′⊕Bθ→K and h′:J′→Bθ as projection. Then

    dim P₁′ = (18+18)·10 + 36·16 = 936,
    dim J′  = 936+100−516 = 520.

The new Λ has the same four diagonal algebras E,B,E,B and the same other off-diagonal blocks as before. Put J′ in position 2→4 and use h′ in the product along 1→2→4. Explicitly this product is j⊗v↦h′(j)Θ(v), with Θ the extension of the sign involution on the first seed factor. The product along 1→3→4 is still (v,w)↦v−σ⁻¹(w), where σ scales the dual ideal DB in E by 2. The sum of the four diagonal dimensions is 600, and the five off-diagonal entries contribute 200+400+200+520+200=1,520.

Both sides of P₁′ have finite projective dimension by the one-sided projectivity above and finite projective dimension of DC. The kernel sequence therefore gives J′ finite projective dimension on both sides. Moreover P₁′⊗ᴸ_B S is the projective Ba, since both U terms vanish on s. In the singularity category the kernel triangle now identifies Cone(h′⊗ᴸ_B S) with K⊗ᴸ_B S, carrying the map out of S to the original u₀⊗ᴸ_B S (up to triangle sign). In particular this is S[3] with its nonzero marked map, by the socle pairing in the earlier proof. This checks precisely where the changed presentation enters the comparison.

The two maps through vertex 3 consequently have a one-dimensional diagonal kernel at degree zero, with a bounded derived lift of (1,1) because the two components cancel there already. In positive degree 5m their scalars have ratio 2ᵐ or its inverse. Thus the commutator comparison for the cone is onto in degree zero and invertible in every positive degree, including the degrees where both spaces vanish. The cone Z has zero positive singular self-Hom and evaluates to the nonprojective S at the first E vertex. The triangular Gorenstein bound from the earlier proof applies with the same componentwise finite dimensions, giving two-sided injective dimension at most eleven. For a bounded-above finite-projective resolution Q of Z supported in nonpositive degrees take M=coker(Q⁻¹⁷→Q⁻¹⁶). The right projective dimension of the intercolumn bimodule is at most five, so the same truncation gives an eleventh syzygy and Z≃M[16] in the singularity category. Hence M is nonprojective and Gorenstein-projective. Its positive self-Ext is zero by the cone comparison and its positive regular-target Ext vanishes by total acyclicity.

The [finite certificate](../../../results/auslander-reiten-counterexample/arc-2120.md) supplies the rational basis columns, the two coefficient matrices and the kernel dimension. Regenerate it from the repository root with

```sh
uv run python experiments/auslander-reiten-counterexample/verify_arc_2480.py --reduce-balancings --output data/auslander-reiten-counterexample/arc-2120.json
```

The renewed strict dimension target is attained. The minimum algebra dimension and the dimension of this witness remain undetermined.
