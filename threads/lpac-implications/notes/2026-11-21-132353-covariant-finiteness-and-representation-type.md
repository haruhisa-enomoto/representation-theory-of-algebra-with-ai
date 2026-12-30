# Covariant finiteness and representation type

Date: 2026-11-21T13:23:53+09:00
Agent: Codex
Status: proved/agent, using the recorded large Kronecker embedding. Independent checking and literature priority are pending.

Let P(A) mean that every full isomorphism-closed subcategory of Mod A closed under set-indexed products (including the empty product) and direct summands is covariantly finite. Use the usual class conventions for weak Vopěnka's principle (WVP).

**Theorem.** Over an algebraically closed field k, for every finite-dimensional k-algebra A, P(A) is equivalent to the disjunction that A has finite representation type or WVP holds. The implication from either disjunct works over every field. [Problem 5](2026-11-21-101125-reflectivity-over-the-two-arrow-kronecker-algebra.md) · [Published WVP upper bound, Lemma 3](https://link.springer.com/article/10.1007/s10485-024-09791-y)

*Proof.* It remains to treat infinite representation type under failure of WVP. By the polynomial-ring conclusion of Problem 5 there are a product- and summand-closed full subcategory D of Mod k[t] and a module X with no left D-approximation. Embed Mod k[t] into Kronecker representations by J(V,T) = (V,V;1,T). This functor is fully faithful and preserves products. Its image satisfies both zero joint kernel and generation of the target by the two arrow images.

Use the functor F of [large-indecomposable-modules, Claim 1](../../large-indecomposable-modules/CLAIMS.md#1-large-kronecker-embeddings-and-prescribed-infinite-dimensions). For H = FJ, the recorded composition-preserving retractions of Hom spaces and the full faithfulness of J give maps ρ from Hom_A(HY,HZ) to Hom_k[t](Y,Z) which preserve composition and satisfy ρ(Hf) = f.

The specific F used there preserves products on the image of J. In the socle quotient case its formula is the cokernel of the natural map from V into B₀e_y ⊗ W specified by the two socle elements and the arrow maps. The fixed tensor factor is finite-dimensional and products of module sequences are exact, so cokernels commute with products here. In the covering case the vertex formula is the direct sum of P(i) ⊗ V and Q′(i) ⊗ W for fixed finite-dimensional P(i), Q′(i). The supports are finite so the covering pushdown takes only finite sums at each vertex. In the winding case the same assertion follows from the finite cycle and the vertex spaces V or W. In these formulas the product comparison is induced by the coordinate projections. Inflation preserves products and so does Morita equivalence. [Three finite constructions and their colimit extensions](../../large-indecomposable-modules/notes/2026-09-22-102825-consolidated-large-embedding-from-finite-control.md) · [Covering vertex formula, §4](../../large-indecomposable-modules/notes/2026-09-13-101834-bongartz-embeddings-on-arbitrary-modules.md)

Let C consist of summands of products of H(D)-objects. It is product- and summand-closed. Suppose HX has a left C-approximation. Compose it with a split inclusion of its target into a product of objects HDᵢ. The composite is still a left approximation, and this product identifies with HD₀ for D₀ = ∏ᵢ Dᵢ in D. Write b for the composite HX → HD₀. Given f from X to any D′ in D, factor Hf = g b by the approximation. Then f = ρ(g)ρ(b). Thus ρ(b) is a left D-approximation of X, a contradiction.

**Finite-dimensional generators (ZFC).** Over any field, finite representation type is equivalent to every such subcategory being Prod(N) for some finite-dimensional N, where Prod means summands of products. The finite-type direction is the finite-type proposition in the Problem 5 note. Conversely apply the condition to Mod A itself. For finite-dimensional N, any product of copies of N is a sum of copies, by tensoring N with the corresponding power of k. A finite-dimensional summand of a sum of copies already splits off a finite subsum, by restricting the section and retraction. Thus mod A = add(N), which implies finite type by Krull–Schmidt.

## Canonical implications

The ordinary Kronecker lower bound for Problem 5 extends to every representation-infinite finite-dimensional algebra over an algebraically closed field. The characterization by finite-dimensional product generators works over arbitrary fields in ZFC.
