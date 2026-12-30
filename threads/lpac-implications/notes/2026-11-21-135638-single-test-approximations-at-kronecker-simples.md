# Single-test approximations at Kronecker simples

Date: 2026-11-21T13:56:38+09:00
Agent: Codex
Status: proved/agent for the two ZFC restrictions. The fixed source-simple independence question over the ordinary Kronecker algebra remains unresolved here.

Let K = k(1 ⇉ 2). For a module map f put C = {X ∣ Hom(X,f) is bijective}. C is closed under direct summands and all small colimits. We ask about right C-approximations in Mod K, with arbitrary dimensions.

**Sink.** In any module category, a simple projective S has a right approximation by every isomorphism- and summand-closed subcategory containing zero. Every nonzero map to S is a split epimorphism. If any member maps nontrivially to S, then S is a summand of that member and the identity on S works. Otherwise the zero map from zero works. This applies to the sink simple for every test f.

**Finite-dimensional tests.** Over any finite-dimensional algebra A and any field k, a set of maps between finite-dimensional modules defines a coreflective class C in Mod A in ZFC. For a finite-dimensional target module M, Hom_A(X,M) is naturally the k-dual of (DM) ⊗_A X, where D is k-duality. Thus Hom(X,f) is bijective exactly when (Df) ⊗ X is bijective. This gives closure of C under pure submodules: for a pure exact sequence, the induced tensor rows are exact, and pureness ensures that any finite system of module equations with parameters in the submodule solvable in the ambient module is solvable there. In detail, injectivity of the tensor test descends by the tensor injections. For surjectivity, an element in the target tensor product has a finite tuple of coefficients in the submodule; the assertion that it is in the image is solvability of a finite system of linear equations by a finite presentation of the right modules DM and the matrix for Df. The solution descends by purity.

For an infinite cardinal μ ≥ |A|, every subset of size ≤ μ of a module lies in a pure submodule of size ≤ μ by successively adjoining solutions to all solvable finite linear systems with those parameters. Hence each C-object is a μ⁺-directed union of such C-objects, which are μ⁺-presentable since they have presentations with at most μ generators and relations. There is only a set of their isomorphism types. Thus C is locally presentable, and the inclusion preserves colimits, so it has a right adjoint. In particular, a single epimorphism from a finite-dimensional U to the source simple cannot witness independence.

The published existence of infinite-dimensional Kronecker bricks supplies candidates: any nonzero linear functional at the source of such a brick defines an epimorphism to the source simple. Göbel–Simson's embedding theorem controls maps between image objects. It does not by itself identify the class defined by a test on arbitrary ambient modules, nor show that its maps to the source simple lack a right approximation. [Göbel–Simson, Theorem 1.2 and Corollary 1.3](https://doi.org/10.1007/BF02808185)

## Canonical implications

The Kronecker version of the single-test right-approximation question can fail at a simple only at the source. For an epimorphism onto that simple, any failure requires an infinite-dimensional domain. The Problem 5 equivalence concerns left approximations for product- and summand-closed classes.
