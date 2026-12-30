# Global dimension of field forms and growth of geometric syzygies

Date: 2026-12-03T01:44:57+09:00
Agent: /root
Status: proved/agent, without independent audit or owner check.

Fix an algebraically closed field Ω and a basic finite-dimensional Ω-algebra Γ. Suppose Γ is the geometric basic algebra of some finite-dimensional algebra of finite global dimension over a subfield over which Ω is an algebraic closure. For every other field form A in this sense, the following conditions are equivalent:

1. A has finite global dimension.
2. Its composition Cartan determinant has absolute value one.
3. After passage to a separable closure of its ground field and basicization, the extension to Ω of its radical is the commutator ideal of Γ.

All forms satisfying these conditions have the same global dimension. The simple modules of Γ itself have at most polynomial Betti growth. A geometric simple with a monogenic inseparable residue thickening is two-periodic in the singularity category; for a thickening of length two its period divides one.

## Testing an arbitrary form

By the [geometric commutator and filtration theorem](2026-12-03-014000-geometric-gradings-and-the-commutator-ideal.md), I=[Γ,Γ] is an ideal, and the quotient is a product of commutative local rings Bᵢ whose regular modules are perfect over Γ. Write bᵢ=dim Bᵢ. The same theorem with the trivial grading gives a unimodular integral matrix M=diag(bᵢ)⁻¹C(Γ). These are intrinsic to Γ up to relabeling.

Now take an arbitrary other form A, and denote its finite group of geometric label permutations by G. After extension to a separable closure K and basicization, its residue fields Eᵢ are finite purely inseparable over K. Extend its radical to Ω to obtain an ideal I' in Γ. The quotient is commutative, namely the product of Eᵢ⊗_K Ω, so I⊂I'. Write cᵢ=[Eᵢ:K]. Each local map Bᵢ→Eᵢ⊗Ω is a surjection, whence cᵢ≤bᵢ. The matrix after separable closure is diag(cᵢ)⁻¹C(Γ), because projective covers remain indecomposable under the remaining radicial extension and each old simple has geometric length cᵢ. This matrix, restricted to the invariant orbit space, is conjugate to the original ground Cartan matrix by the orbit basis scaled by the Schur indices. This calculation of scalar extension uses no dimension assumption on A.

The integral unimodular M and its integral inverse commute with G, so M induces an automorphism of the invariant lattice and has determinant ±1 there. Diagonal scaling acts by one factor per orbit. Thus

    |det C(A)| = ∏_{i modulo G} bᵢ/cᵢ.                                (1)

In positive characteristic every factor is an integral power of the characteristic, since both dimensions are purely inseparable degrees and bᵢ≥cᵢ. In characteristic zero every factor is one. Equation (1) proves that the unit condition is equivalent to equality in every local surjection and hence to I'=I. Under this equality the extensions to Ω of the simples over K are precisely the perfect Bᵢ. Faithfully flat scalar extension detects finite projective dimension for finite modules over finite-dimensional algebras, by base change of Ext along a finite-type projective resolution. Thus every simple over K, and then every ground simple, is perfect. In the latter step the separable scalar extensions of the ground simples are semisimple. Conversely finite global dimension gives unimodularity. This proves the equivalence.

For any finite-dimensional algebra, the projective dimension of its vector-space dual regular module is invariant under scalar extension, with the scalar-extended dual identified with the dual after extension. This projective dimension is the opposite-side self-injective dimension. For finite global dimension d, each of the two self-injective dimensions equals d: the nonzero last term of a minimal resolution of a simple of projective dimension d gives nonzero Ext in degree d into the regular module, since its top projective maps cannot all factor through the preceding radical differential. The reverse inequality is automatic. Thus d is recovered from either self-injective dimension of Γ, including when Γ is singular. In particular any geometric basic Γ coming from finite global dimension is Iwanaga–Gorenstein. If Γ is self-injective, d=0 and Γ is a product of the Bᵢ.

## The size of the geometric singularities

For a geometric simple Sᵢ, its projective dimension is finite exactly when bᵢ=1. In that case Sᵢ=Bᵢ. Otherwise every entry in row i of C(Γ) is divisible by bᵢ, so the simple basis vector in that row cannot be an integral combination of the projective columns. In particular no singular split basic algebra with unimodular Cartan matrix can be made finite-global-dimensional by choosing a different field form.

In positive characteristic, write rᵢ for the minimal number of field generators of the purely inseparable Eᵢ/K belonging to one finite-global-dimension form. Then the n-th total Betti number of Sᵢ over Γ is O((n+1)^(rᵢ−1)) for rᵢ≥1. Indeed Eᵢ has a presentation as an iterated extension adjoining generators whose purely inseparable minimal polynomials are monic in the new variable, with coefficients lifted from the previous field. After scalar extension this gives the local Artinian ring Bᵢ by a regular sequence of length rᵢ in rᵢ polynomial variables, since each successive polynomial is monic in its own variable. Translate the unique closed point to zero and localize. The residue field of this complete intersection has a free resolution with ranks bounded by the coefficients of (1+t)^rᵢ/(1−t²)^rᵢ. For example start with the Koszul complex in the variables and adjoin divided-power generators of homological degree two for the equations. The Koszul homology before adjoining these generators is exterior on the equation classes, by computing Tor against the Koszul resolution of the regular sequence over the polynomial ring. The filtered complex adjoining the divided powers kills these exterior generators and resolves the residue field. This construction only needs an upper bound, so possible nonminimal differentials cause no issue.

Inflate that resolution along Γ→Bᵢ. Each term is a sum of copies of Bᵢ of bounded projective dimension dᵢ over Γ. To bound Ext against the sum S of the geometric simples, use the first-quadrant hyper-Ext spectral sequence for this inflated resolution. In total degree n its first page involves only the terms in positions n−dᵢ through n, with fixed multiplicity factors dim Ext^j_Γ(Bᵢ,S). This proves the bound. A composition series and the long exact sequences of Ext give the maximum of these polynomial growth bounds for every finite Γ-module. In particular exponential growth of even one module excludes every finite-global-dimension form.

For a monogenic thickening Bᵢ=Ω[x]/(x^q), q>1, the periodic resolution over Bᵢ gives an exact sequence of Γ-modules

    0 → Sᵢ → Bᵢ → Bᵢ → Sᵢ → 0

by including the socle, multiplying by x, and projecting to the top. Since Bᵢ is perfect, the connecting map identifies Sᵢ with its shift by two in the singularity category; for q=2 the single short exact sequence gives shift one. These self-extensions are nontrivial there by the divisibility argument. No splitting of Bᵢ into Γ as an algebra is required.
