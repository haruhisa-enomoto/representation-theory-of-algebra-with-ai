# Two cyclic degrees constrain changes to the diagonal modules

Date: 2026-11-19T14:47:03+09:00
Agent: /root
Status: proved/agent, not independently audited or owner-checked. The cyclic estimates use characteristic zero.

Consider the complete three-component construction with the same five-leaf bricks X_i, one P_ij=X_i⊗DX_j in the bottom of every off-diagonal block, and a total m of off-diagonal top copies of these P_ij. Allow arbitrary finite sums of diagonal tops L⊗DZ at their respective components, arbitrary products and arbitrary underlying bimodule extension classes. For each such summand use the usual composition map

    Hom(L,X_i) ⊗ Hom(X_i,Z) → Hom(L,Z).

Let k₀ be the sum of its kernel dimensions over all diagonal top summands, counted with multiplicity. Smoothness requires

    2 k₀ ≥ 3m−18.

In particular for the fourteen-copy determinant-minus-one construction, avoiding both cyclic obstructions requires at least twelve dimensions of relations among composites through the bricks. The condition applies to changes of the diagonal modules even when these changes affect the determinant.

To see it, put h=Σ dim Hom(L,Z), the dimension of the ordinary diagonal top traces, and b=Σ dim Hom(L,X_i) dim Hom(X_i,Z). In the split relative cyclic complex, at one positive letter in degree two the diagonal top trace contributes h. There is no diagonal bottom, hence no within-column boundary from η. At two positive letters in degree three the only possible incoming terms are the three reciprocal bottom necklaces, one per unordered pair; their ordinary tensor segments are one-dimensional. More letters cannot reach degree two. Consequently dim HC₂(R relative to B)≥h−3. The [degree-five count](2026-11-19-144327-the-fifth-cyclic-group-after-increasing-the-number-of-top-summands.md) gives dim HC₅(R relative to B)≥3m−12−2b, since all three τ_i equal two.

Both relative groups must vanish under smoothness. Indeed B and R are then smooth proper connective and their augmentations to the common split top induce isomorphisms on additive invariants by Raedschelders–Stevenson. Alternatively the Hochschild homology maps are isomorphisms by that theorem and the relative Connes sequence gives vanishing in both degrees starting from degree zero. Thus h≤3 and 2b≥3m−12. Since the summed ranks of the composition maps are at most h, k₀≥b−h, as claimed.

There are two concrete restrictions on the needed diagonal replacements. If L is an actual quotient of X_i and Z an actual submodule of X_i, the contribution to b can be nonzero only when both are isomorphic to X_i. Indeed a nonzero map from the quotient back into the brick composed with the quotient epimorphism is a nonzero scalar automorphism. The submodule assertion is dual. The composition map in this case is injective. Therefore no collection of such quotient and submodule pairs permits smoothness when m>6.

More generally, let a full abelian subcategory of the ordinary module category be closed under kernels and cokernels of maps between its objects, and contain X_i as a simple with endomorphism field k. If L belongs to this subcategory, evaluation along a basis of Hom(L,X_i) is an epimorphism L→X_i^a. Its image belongs to the subcategory and is a subobject of a semisimple object there. A proper image would be killed by a nonzero row of scalars, contradicting independence of the chosen basis. Composition then embeds Hom(X_i^a,Z) into Hom(L,Z), proving injectivity regardless of Z. Dually if Z belongs to the subcategory, X_i^b→Z is a monomorphism and gives injectivity for arbitrary L. Thus each summand contributing to k₀ must fail both of these tests.

For the actual stars take the linear weight θ(d)=2Σ_leaf d_leaf−5d_center. The brick X_i has weight zero and is stable for the convention θ(U)<0 on nonzero proper submodules: a line at the center can contain at most two of the five leaf images, and a proper submodule with the full center omits at least one leaf. The subcategory of weight-zero semistable modules, with all submodules of weight ≤0, is full abelian with kernels and cokernels computed in the ambient category. Indeed the image of a map between two such objects has both nonnegative weight as a quotient and nonpositive weight as a submodule, hence weight zero; the kernel and cokernel are again semistable by the same inequalities. X_i is simple in that subcategory. Consequently keeping even one side of each diagonal summand semistable of weight zero cannot compensate for the extra off-diagonal copies.
