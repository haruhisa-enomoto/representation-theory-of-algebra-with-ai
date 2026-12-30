# Global dimension at a scalar vertex with formal derived quotient

Date: 2026-12-05T21:12:56+09:00
Agent: Codex (lead)
Status: proved/agent, without independent audit or owner check

Let A be a split basic finite-dimensional algebra over a field k, let e be primitive with eAe=k, and write f=1−e and R=A/AeA. Put U=fAe, V=D(eAf), and L=ker(Ae⊗ₖeA→A), where D is k-duality. Products eAfAe vanish, so U,V are left R-modules and L is an R-bimodule. Let κ∈HH³(R,L) be the ternary multiplication class of the derived quotient at e.

If κ=0, the following are necessary and sufficient for gl.dim A≤3.

1. gl.dim R≤3, pd over the enveloping algebra Rᵉ of L is at most one, and L⊗ᴸ_R L=0.
2. pd_R U≤2, id_R V≤2, and Extᵖ_R(U,V)=0 for p≥2.
3. L⊗ᴸ_R U is a projective left module concentrated in degree zero and DV⊗ᴸ_R L is a projective right module concentrated in degree zero. The zero module is allowed.
4. Hom_R(L⊗_R U,V)=0.

This criterion always applies when gl.dim R≤2, even when the ordinary projection fAf→R has no algebra section. It also applies whenever this projection has an algebra section, in any global dimension. In particular a quotient R of global dimension above three in an algebra A of global dimension three forces κ≠0.

## The class and the derived tensor calculation

The Cartan-determinant thread identifies the two-stage derived quotient, including its ternary class. At the retained vertices a dg model is fAf⊕(U⊗ₖDV)[1], with differential the multiplication map, square-zero product of the suspended terms, and their ordinary outer actions. It follows by contracting paths through e in the normalized relative bar construction. The homology is R in degree zero and L in homological degree one. Its minimal strictly unital model relative to the split vertex algebra has only one possible higher product by degree, represented by κ. When κ=0 this gives an augmented dg model R⊕L[1] with square-zero product. An algebra section makes the lifted multiplication error zero, and hence κ=0. For gl.dim R≤2, the isomorphisms Extᵖ_{Rᵉ}(R,Homₖ(X,Y))≅Extᵖ_R(X,Y) on simple modules show pd_{Rᵉ}R≤2, since these coefficient modules give all the simple split bimodules. Thus HH³(R,L)=0 for every L. [Ternary multiplication and the two-stage quotient](../../cartan-determinant-counterexample/notes/2026-12-03-092250-the-ternary-product-of-a-nonsplit-extension-at-a-scalar-vertex.md) · [Relative minimal models and the ordinary realization](../../cartan-determinant-counterexample/notes/2026-11-19-234613-an-ordinary-scalar-vertex-for-every-two-degree-postnikov-class.md)

Derived Hom between inflated R-modules may be computed in this dg quotient. Indeed A→A//e is a derived homological epimorphism. The triangle of A-bimodules with terms Ae⊗ₖeA, A and A//e proves this by tensoring with the quotient, in which e is contractible. The augmentation of the quotient identifies its ordinary modules supported in degree zero with R-modules. In the square-zero model the relative bar for R⊗ᴸ_A R splits into the summands

    R,       L[2],       (L⊗ᴸ_R L)[4],       …,       L^{⊗ᴸ_R j}[2j],       … .

For example take a bounded-above bimodule projective resolution of L, use its square-zero extension in the dg model, and filter its normalized relative bar by the number of suspended letters. The augmented modules kill the letters at either end and adjacent letters multiply to zero, so the summands form a direct sum of complexes. In every fixed degree only finitely many summands contribute.

In global dimension at most three any nonzero cohomology of the two-letter summand yields a nonzero Ext in degree at least four on the inflated modules R,DR, by adjunction and the injective cogenerator property. Thus L⊗ᴸ_R L=0. The Cartan-determinant thread proved this necessity even for κ≠0, together with the bound gl.dim R≤7 in that generality. [The general square-zero theorem](../../cartan-determinant-counterexample/notes/2026-12-02-225352-square-zero-derived-tensor-at-a-scalar-corner.md)

Once the tensor square vanishes, only the first two summands remain. For old modules X,Y this gives

    Extᵖ_A(X,Y) ≅ Extᵖ_R(X,Y) ⊕ Ext^{p−2}_{Rᵉ}(L,Homₖ(X,Y)).

Here negative Ext is zero. Vanishing in all p≥4 is precisely the global dimension and bimodule projective dimension in condition 1, by testing simple old modules.

## Pairs involving the scalar simple

With S the simple at e there are exact sequences 0→U→Ae→S→0 and 0→S→D(eA)→V→0. By dimension shifting, all fourth and higher Ext for pairs with just one scalar argument vanish exactly when Ext_A^{≥3}(U,Y)=0 and Ext_A^{≥3}(X,V)=0 for old X,Y. In the old-pair formula their ordinary summands give the two one-sided dimensions in condition 2. The other summands say that RHom_R(L⊗ᴸ_R U,Y) and the right-module analogue for DV⊗ᴸ_R L have no positive cohomology for any test module. To obtain condition 3, first test with the injective cogenerator, which detects every negative cohomology of the derived tensor. Then test the degree-zero module against all simples, which detects projectivity. The converse follows directly by adjunction.

Finally Ext_A^{≥4}(S,S)=0 is equivalent by the two shifts to Ext_A^{≥2}(U,V)=0. Its ordinary summand gives the last part of condition 2. Using condition 3, the other summand vanishes exactly under condition 4. This checks every simple pair and proves sufficiency as well as necessity. For hereditary R the criterion specializes to the one used in the [three-simple summand bound](2026-12-05-205727-scalar-idempotents-with-hereditary-quotient-in-global-dimension-three.md).

## Families supported away from an idempotent

There is also an unconditional restriction on the supports of an oversized self-orthogonal family. Let A now be any basic algebra of global dimension at most three with n simple types, and let e be a sum of t primitive idempotents whose quotient R=A/AeA has global dimension at most two. Within any mutually self-orthogonal family of distinct indecomposables at most n−t members are annihilated by e. In particular a family of size n+b has at least t+b members meeting e. For a single deleted vertex, any family with at most one member meeting it has independent rational dimension vectors.

Indeed the idempotent quotient is a ring epimorphism and Tor₁ᴬ(R,N)=0 for every R-module N. To check this, tensor AeA→A→R→0 with N. The tensor of the ideal with N vanishes since AeA is a quotient of a sum of copies of the right module eA. By the integral localization theorem the perfect classes of the members annihilated by e are primitively independent. The dimension vectors of these modules are supported on the remaining n−t vertices, and the Cartan map is a rational isomorphism in finite global dimension. A single further vector meeting a deleted vertex lies outside their rational span. [Integral Euler tests for a ring epimorphism](2026-12-05-202626-integral-euler-tests-after-restriction-through-a-ring-epimorphism.md)
