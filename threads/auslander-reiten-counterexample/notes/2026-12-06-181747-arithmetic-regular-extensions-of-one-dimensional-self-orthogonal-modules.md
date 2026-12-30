# Arithmetic regular extensions of one-dimensional self-orthogonal modules

Date: 2026-12-06T18:17:47+09:00
Agent: Codex
Status: proved/agent

Start with a Frobenius algebra A over k, a nonprojective scalar brick M, and any finite A-module V. The dimension of M is d and its ordinary self-Ext series is S_M(z). One can make M into an ordinary exceptional object and read an arbitrarily chosen mixed Ext column without altering its singular self-maps. There is an exact formula for all regular degrees, including the contribution from its original self-extensions.

**Theorem.** There is an ordinary finite k-algebra Γ and a scalar injective Γ-module I of dimension d+1 with the following properties. Its singular endomorphism algebra is the singular endomorphism algebra of M over A, and its entire regular Ext series is

    d + (1+d) z(S_M(z)−1) + Σ_{n≥0} dim Extⁿ_A(M,V) zⁿ.

Here the constant d uses the Frobenius isomorphism of the one-sided regular and dual regular modules. The ambient enhanced singularity category is also S(A). A second ordinary algebra has a scalar self-orthogonal mark of dimension (d+1)² with the same regular series and the same singular self-maps, and with both homological dimensions infinite. These assertions work over every field.

To prove the formula, first add a scalar sink with incoming bimodule DM, giving C. For a sink vector space Y the right adjoint J to its evaluation has old component M⊗Y. Thus I=Jk is the injective at the sink and its ordinary derived endomorphisms are k. Write sW for an old module extended by zero at the sink, and jY for the pure new vector space. Old restriction gives S(C)≃S(A), with I mapping to M. The new projective is jk. The comparison for the added sink identifies RHom_C(I,jk) with the fiber of k→RHom_A(M,M). Its degree-zero and degree-one cohomology vanish because M is a scalar brick. Its series is z(S_M−1). The old induced projective fits into jDM→(A,DM,id)→sA. Maps from I to sA are RHom_A(M,A), a d-dimensional vector space in degree zero. The long exact sequence splits on graded vector spaces since the new-column degrees are all ≥2. Hence the old projective contributes d+d z(S_M−1). This proves the first two terms of the formula. [The sink comparison and singular equivalence](2026-12-06-174707-lifting-any-smooth-diagram-through-one-ordinary-singularity-quotient.md)

Next attach a scalar source with radical sV, supported at the old vertices, to obtain Γ. All arrows from this source to the sink have zero composite; equivalently sV has zero stalk at the sink. Thus I extended by zero at the source is still the injective of the sink. The additional projective contributes RHom_C(I,sV)=RHom_A(M,V), with all ordinary and singular self-maps preserved. This gives the displayed sum and shows directly which regular column contains which classes.

For the two-sided infinite-dimensional assertion use the Γ⊗Γᵒᵖ-module I⊗D I. The second factor is the scalar-endomorphism projective eΓ, where e is the sink. Its dual into the regular algebra is Γe, one-dimensional because the sink has no outgoing arrows. The ordinary regular series and ordinary self-mapping complex therefore remain exactly as above. Tensoring by eΓ embeds S(Γ) fully faithfully: both this functor and its exact right adjoint Hom_Γᵒᵖ(eΓ,−) take perfect objects to perfect objects, and the unit on old objects is the identity. Infinite projective dimension follows from that singular embedding. Restriction to the right factor sends injectives to injectives because its left adjoint is exact, and the restriction contains D I of infinite injective dimension. This proves the assertion for injective dimension.

## A one-dimensional variant and the unavoidable first regular class

Reverse the order of the two extensions. First add a source to A with radical V to form B and take the old module X=iM. Next add a second independent source with radical X, forming D. The scalar simple q at this source is injective and satisfies q≃X[1] under the equivalence S(D)≃S(B)≃S(A). From the exact sequence iX→P_q→q the old regular columns are RHom_B(X,B)[−1] and the new regular column is fib(k→RHom_B(X,X)). As End(X)=k, the full regular series of this **one-dimensional** mark is

    z [d + S_M(z)−1 + Σ dim Extⁿ_A(M,V) zⁿ].

The simple q⊗Dₖq over D⊗Dᵒᵖ has dimension one, zero positive ordinary self-Ext, infinite projective and injective dimension, and the same singular self-maps. Its regular series is (d+1) times this last expression, since the one-dimensional right projective dual to q has left projective dual P_q of dimension 1+d. These dimension and singularity assertions follow by the same adjunctions as in the first construction. Thus a specified arithmetic tail already occurs on a one-dimensional two-sided mark without a counterexample as input. Its first regular group contains a copy of Hom_A(M,A); over a Frobenius algebra this is present for every nonzero M. This is also the direct scalar normalization used in the [generalized Auslander–Reiten criterion](2026-12-06-181747-ext-finite-frobenius-modules-and-finite-regular-tests-over-a-fixed-field.md).

## The translation example

Use [the integral translation and tensor-product theorem](2026-12-06-181747-an-integral-frobenius-algebra-whose-extensions-count-polynomial-solutions.md) with m factors, M=N, d=2ᵐ and any set of polynomial equations. On one factor the ordinary self-Ext series of N₀ is 1+z in characteristic zero and (1+z)/(1−z^{hp}) in characteristic p. Künneth gives the mth power of the respective series for M. In characteristic zero its enhanced singular endomorphisms are precisely the exterior algebra on m generators of degree one. Indeed on a single factor ordinary and singular self-maps agree in every degree. The singular comparison triangle then gives RHom_A(N₀,A)⊗ᴸ_A N₀=0. The corresponding factorization complex on the tensor power is the tensor product of these complexes by Künneth, since the factor regular duals for Frobenius algebras are bounded vector-space duals. This proves the same comparison on the tensor power, and its ordinary endomorphisms are the tensor product of the formal circle algebras.

For a single polynomial f in characteristic zero the (d+1)²-dimensional two-sided mark therefore has only scalar ordinary self-maps, the singular self-maps of an m-torus, and regular series

    2ᵐ + (1+2ᵐ) z((1+z)ᵐ−1) + (1+z) Σ_{f(b)=0} z^{h|b|}.

The first two terms come from making the mark injective. For example take the Pell equation b₁²−2b₂²=1 with h=m=2. The 25-dimensional mark then has regular series 4+10z²+5z³ plus the quadratic-unit series, with infinite projective and injective dimension. The construction uses an explicit rank-64 Frobenius algebra as its starting point and uses no prior counterexample. In characteristic p the displayed general theorem still gives the entire series, with the modular self term and the congruence lattice in the point count. Positive regular vanishing has a periodic contribution from the original modular mark regardless of the last column.

There is a sharper normalization when a regular-null one-dimensional injective scalar coefficient is available. Let (K₀, Z₀) be any such pair over a characteristic-zero field.
