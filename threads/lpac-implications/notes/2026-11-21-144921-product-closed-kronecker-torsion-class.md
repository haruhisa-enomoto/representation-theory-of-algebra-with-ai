# A product-closed Kronecker torsion class and the simple projective

Date: 2026-11-21T14:49:21+09:00
Agent: Codex
Status: proved/agent. Independent verification, owner checking and literature priority are pending.

Let k be any field and A the path algebra of 1 ⇉ 2. Write a,b for the arrows, S=(0,k) for the simple projective at 2, R=k[t], and J(V)=(V,V;1,t) for an R-module V. Put M=J(R) and let j:S → M select the polynomial 1 at vertex 2. Let E be the full class of representations whose first arrow a is surjective. A torsion class in Mod A is closed under arbitrary sums, quotients and extensions.

For every infinite regular cardinal κ put Qκ=R^κ/R^(<κ), where the denominator consists of tuples supported on fewer than κ coordinates. Let T be the smallest product-closed torsion class in Mod A containing all J(Qκ). All classes are closed under isomorphisms. This definition uses the same formula over every set-theoretic universe. Explicitly, membership can be witnessed by a set-sized well-founded construction tree with generators at its leaves and the stated closure operations at its nodes. These witnesses define a class closed under each operation by Collection and Choice, and induction proves minimality.

**Theorem.** The following are equivalent over ZFC:

1. There is an uncountable measurable cardinal.
2. T = E.
3. T is covariantly finite in Mod A.
4. S admits a left T-approximation.

In ZFC, T and E contain exactly the same finite-dimensional representations. In the absence of an uncountable measurable cardinal, E and T are therefore two product-closed torsion classes agreeing in mod A, but S has a left approximation by E alone.

## The ambient torsion class

Surjectivity of a is preserved by quotients, extensions, sums and products, so T ⊆ E. Moreover E = Gen(M), the quotients of sums of copies of M. For X=(V,W;a,b) in E and any v₀ in V, choose vₙ₊₁ with avₙ₊₁=bvₙ. The assignments tⁿ ↦ vₙ at the source and tⁿ ↦ avₙ at the sink give a map M → X. Such maps cover V and, since a is onto, W. The same argument shows that j is a left E-approximation.

Every X in Mod A has a left E-approximation in ZFC. Starting with X, at each stage, for each sink vector w freely adjoin a source basis vector e_w and a new sink basis vector z_w, imposing a(e_w)=w and b(e_w)=z_w. Take the increasing union after countably many stages. The first arrow of the union is onto. Every map from X to an object of E extends one stage at a time by choosing a preimage of the image of w under its first arrow and sending z_w to the second arrow applied to this preimage. The inclusion of X into the union is the required approximation.

## A necessary condition on an approximation of S

In fact, let U be any torsion class between the generators J(Qκ) and E. If u:S → U₀ is a left U-approximation, then M belongs to U. Choose infinite regular κ greater than |U₀|, |A| and ℵ₀. Compose j with the diagonal M → J(Qκ) and factor it through u. The map U₀ → J(Qκ) so obtained can be evaluated in one coordinate to give a morphism h:U₀ → M satisfying hu=j. More explicitly, choose representative tuples for the images of all vectors at both vertices. The equations for linearity, the two arrows and the specified value at u(1) each fail on fewer than κ coordinates. There are fewer than κ equations, so some coordinate satisfies all of them.

The image of h belongs to E. A subrepresentation of (R,R;1,t) having surjective first arrow consists of the same subspace at both vertices, stable under t. The image contains 1, hence it is all of M. Quotient closure now gives M ∈ U, whence U = E by E = Gen(M). Applying this to T proves 4 ⇒ 2, and the previous section gives 2 ⇒ 3 ⇒ 4.

## The cardinal threshold

If κ is measurable, its measure is a countably complete uniform ultrafilter. By the [polynomial reduced-power splitting criterion](2026-11-21-105542-reduced-powers-and-extension-tests-over-the-kronecker-algebra.md), the diagonal R → Qκ splits. Concretely, the ultrapower of R is the polynomial ring over the ultrapower of k because polynomial degrees are bounded on a measure-one set. A k-linear retraction on its coefficients splits the diagonal and factors the retraction through Qκ. Thus M belongs to T, proving 1 ⇒ 2.

Now assume there is no uncountable measurable cardinal. Define D to consist of X in E with Hom_A(X,M)=0. It is closed under sums, quotients and extensions. Each J(Qκ) belongs to D by the same splitting criterion, including its equivalence with vanishing of maps into R when there is no countably complete uniform ultrafilter.

To prove that D is product-closed, take Xᵢ=(Vᵢ,Wᵢ;aᵢ,bᵢ) in D and a morphism from their product to M, with components f:∏Vᵢ → R and g:∏Wᵢ → R. Choose k-linear sections sᵢ of aᵢ. Give Vᵢ the R-module structure in which t acts by sᵢbᵢ. Then f=g(∏aᵢ) and f(∏sᵢbᵢ)=g(∏bᵢ)=tf, so f is R-linear. By the [finite-coordinate lemma for arbitrary polynomial modules](2026-11-21-110156-extension-and-unique-extension-tests-in-module-categories.md#a-product-calculation-and-the-torsion-class), f depends on finitely many factors. On each individual factor the original quiver morphism is zero, hence f=0. Surjectivity of ∏aᵢ gives g=0 as well. Thus T ⊆ D, whereas the identity of M shows M ∉ D. This proves 2 ⇒ 1.

## Finite-dimensional members

For a finite-dimensional X in E, take a linear section s of a and let t act on V by sb. Then (1,a):J(V) → X is an epimorphism. Choose a finite R-generating set of V, of size d. The surjection Rᵈ → V gives a surjection Qω(R)ᵈ → Qω(V), where Qω(V)=V^ω/V^(ω). Since V is finite-dimensional over k, this target is V ⊗ₖ (k^ω/k^(ω)) with t acting on the first factor. A k-linear functional taking the constant sequence 1 modulo finite support to 1 gives an R-linear surjection Qω(V) → V. Hence X is a quotient of J(Qω)ᵈ and belongs to T.

## Relation to previous work

The reduced-power method has an abelian-group precedent in [Casacuberta, Gutiérrez and Rosický, *Are all localizing subcategories of stable homotopy categories coreflective?*](https://www.ub.edu/topologia/casacuberta/articles/cgr.pdf), using products and retracts of reduced powers of the integers. The polynomial version and its splitting threshold occur in the earlier notes on Problems 7 and 8. The argument above enlarges the class under ambient Kronecker quotients and extensions, controls that enlargement using the surjective first arrow, and identifies its finite-dimensional part. [Ben Yassine and Trlifaj, Lemma 3](https://doi.org/10.1007/s10485-024-09791-y) concerns all product- and summand-closed classes under weak Vopěnka’s principle.

## Canonical implications

One simple projective and one fixed product-closed torsion class in Mod A give an approximation statement equivalent to existence of a measurable cardinal. Its finite-dimensional part is the same as that of Gen(M) in ZFC.
