# A finite mapping torus detects all reductive representations

Date: 2026-12-06T15:37:38+09:00
Agent: Codex (coherent paths strand)
Status: proved/agent. The constructing agent supplied the argument. Independent and owner checks are outstanding.

Let G be a connected complex reductive group, B=TN a Borel subgroup, T its maximal torus, and N its unipotent radical with complex Lie algebra n. There is a finite CW complex X over S¹ and a homomorphism π₁X→B(ℂ) with Zariski-dense image in B such that, simultaneously for every finite algebraic G-representation V, pulling back invariant sections induces natural quasi-isomorphisms

    C*(S¹;ℂ) ⊗ V^G  →  C*(X;V).

Thus the marked dg category on X has morphisms C*(S¹)⊗Hom_G(U,V), with cup and composition. Derived scalar extension of these cochain modules along the point augmentation C*(S¹)→ℂ recovers exact G-invariants. The ordinary markings already exist over one finite ordinary incidence algebra because X has finite CW type. Their first Ext is the same as their degree-zero Hom; scalar extension on the mapping complexes is an additional operation. A finite group or a lattice in a noncompact semisimple group is unnecessary.

## The finite mapping torus

Choose a split Chevalley form of the given root datum over ℤ and standard positive root subgroups. In ordered root coordinates the subgroup Γ=N(ℤ) of the real unipotent group N(ℝ) is discrete and cocompact. In fact successive quotients of the root-height filtration are products of ℤ in products of ℝ, and the Chevalley root commutator relations preserve the integral coordinates. The quotient M=Γ\N(ℝ) is a compact nilmanifold. Choose r=rank(T) linearly independent dominant integral cocharacters λ_i and distinct rational primes p_i. Existence follows because the dominant chamber has nonempty interior in the real cocharacter space, including the central directions. For

    t=∏_i λ_i(p_i) ∈ T(ℚ),

the values of all distinct integral characters are distinct: χ(t)=1 requires every ⟨χ,λ_i⟩=0 by unique prime factorization. Thus ⟨t⟩ is dense in T. For every positive root α, α(t) is a positive integer since all pairings are nonnegative. Conjugation by t takes Γ into Γ, and its index is the product of the positive-root dilation factors. It consequently gives a smooth finite self-cover f:M→M. If N is trivial, M is a point and the construction below is just a circle.

Take X to be the mapping torus of f and let q:X→S¹ be its height map. This is the mapping cylinder with its endpoints identified, hence of finite CW type. It can be triangulated with M a subpolyhedron, for instance by triangulating the source of the covering as the pullback of a target triangulation, and bridging the two smooth triangulations in a collar of M×[0,1]. Its stable-letter relation identifies conjugation by one circle generator with Ad(t) on Γ (reverse the chosen generator if necessary). This gives a representation π₁X→B taking Γ to the integral root lattice and one chosen stable letter to t. Its closure contains N because the integral points in ordered root coordinates are Zariski dense, and contains T by the prime choice.

Write K(V)=C^*(n;V)=Λ^•n*⊗V with the Chevalley–Eilenberg differential. The comparison with forms carrying the flat unipotent coefficient system on M is a quasi-isomorphism. One constructs it by extending a cochain at the identity by translations with the N action on V. For V=ℂ this is Nomizu's theorem; the general case also follows by filtration by trivial N-subquotients and the long exact sequences. This description is natural for the covering f together with coefficient transport by t. Its return map on Lie cochains is the usual action of t or its inverse, according to circle orientation: the coefficient transport acts on V and the opposite action acts on each input from n. Either convention fixes precisely weight zero.

The mapping-torus cochain sequence is the homotopy equalizer of this return map and the identity. It follows by cutting the circle and using the cochain Mayer–Vietoris sequence, or from the homotopy coequalizer construction of X with local coefficients. It remains valid for a covering endomorphism that is not a homotopy equivalence. The finite-dimensional complex K(V) is the direct sum of its T-weight subcomplexes. On every nonzero weight the difference between t and 1 is a nonzero scalar, so its homotopy equalizer is contractible. The zero weight remains in two consecutive columns.

For a highest-weight irreducible V_μ and positive-root nilradical n, Kostant's theorem is

    H^b(n;V_μ) = ⨁_{w∈W, ℓ(w)=b} ℂ_{w(μ+ρ)−ρ}.

Here ρ is the half sum of the positive roots. The formula on the semisimple part is tensored with the given central character for a reductive group. The zero weight requires trivial central character and w(μ+ρ)=ρ on the semisimple part. The two weights are strictly dominant. Uniqueness of the dominant representative and regularity of ρ force μ=0 and w=1. Consequently K(V)^T has cohomology precisely V^G in degree zero, represented by the inclusion of invariant vectors. Complete reducibility handles arbitrary V. For the trivial group, the circle statement follows directly.

The natural map from pullback of circle cochains with constant invariant vectors to the local cochains on X therefore induces isomorphisms on the two surviving terms. Its construction preserves all cup products with coefficient pairings. Applying it to Hom(U,V) proves the enhanced marked-category assertion. The closure B suffices because restriction of two algebraic G-representations to B is fully faithful; this also follows here from the degree-zero calculation.

In particular the actual homotopy fiber of q need not compute the algebraic derived scalar extension. Its circle pullback is the bi-infinite telescope of f. In positive-dimensional N its scalar H¹ is nonzero: precomposition by f gives an invertible linear map on H¹(M;ℂ), hence the direct-limit calculation on H₁ leaves the positive rank of the nilpotent abelianization. On the other hand ℂ⊗^L_{C*(S¹)}C*(X;ℂ)≃ℂ. Moreover ℂ⊗^L_{C*(S¹)}ℂ is infinite-dimensional in cohomological degree zero, as seen from the reduced bar of the formal one-generator exterior algebra in degree one. Thus this base change of the **marked Hom modules** does not on its own produce a proper finite path category or a finite ordinary algebra whose markings have the reduced Homs.

## An elementary rank-one model and the regular columns

For SL₂, take M=S¹, t=diag(p,p⁻¹) and Γ the upper unipotents with integral entry. Then f is the degree-p² circle covering, and X is the finite presentation complex of BS(1,p²). On V=Sym^m(ℂ²), n is the single raising operator. Its kernel is the highest-weight line of weight m. Its cokernel tensored with n* is the lowest-weight line with total weight −m−2. Consequently the only zero weight in either cohomology group occurs at m=0 in degree zero. This directly proves the theorem for every SL₂-representation without Kostant's general formula. In particular the graded sum over symmetric powers has one surviving invariant in symmetric degree zero and two circle cohomological degrees.

There is a uniform regular-column calculation for the genuine finite incidence algebra before any scalar operation. Let d=dim_ℝ M=dim_ℂ n, and let e be the degree of the covering f. Away from the gluing seam, X is a (d+1)-manifold. At a point of the seam its neighborhood is the product of a d-ball with the open cone on e+1 points: one half-cylinder leaves that point and the e lifted half-cylinders enter it. Consequently the local cohomology H^*(X,X−{x};ℂ) is concentrated in degree d+1, with dimension one off the seam and e on it. This follows directly by excision and relative Künneth, also when e=1.

For a triangulation compatible with the seam, the costar group of any simplex is this local cohomology at an interior point. Indeed H^j(X,costar σ) is the reduced cohomology of link(σ) in degree j−dim σ−1, also the local cohomology formula. A finite-rank local system U on X, restricted to the face poset, therefore has

    RHom_inc(U, P_σ) ≃ U(σ)* ⊗ H^{d+1}(X,X−{x})[−d−1].

The restriction of a representable to the cofaces of σ is a constant diagram on its contractible supporting star. The relative simplicial cochain complex of its costar computes the displayed Hom. Equivalently this is the face-column formula in the 11:32 dualizing note with point fibers. The support in degree d+1 is exact for every nonzero U. For SL₂ the degree is two and the seam multiplicity is p². These are the columns of the actual finite incidence algebra. The computation provides no regular-column statement after taking the above derived tensor of Hom complexes.

## Exact invariants as one bounded local coefficient complex

The connected Prüfer-torus span of [the companion note](2026-12-06-153738-torus-invariants-on-a-connected-path-pullback.md) has RΓ(L_T;E)=E^T for every finite algebraic T-representation E. Apply it termwise to the bounded complex K(V). Exactness and the finite filtration by cochain degree give a natural chain of quasi-isomorphisms

    V^G → K(V)^T → RΓ(L_T;K(V)).

The first map is the inclusion proved above by Kostant. Thus a single connected homotopy pullback of finite CW spaces calculates exact G-invariants, for all finite representations, by bounded complexes of local coefficients of amplitude [0,dim n]. Multiplicativity of Lie-algebra cochains gives composable morphism complexes RΓ(L_T;K(Hom(U,V))) recovering the dg category Rep(G). In the derived category of local systems, each such complex is the mixed RHom from the constant system to K(Hom(U,V)). The assertion does not identify these groups with RHom(K(U),K(V)) over an ordinary algebra.

For possibly disconnected complex reductive G, choose a Borel pair (B,T) in G°. The subgroup D=N_G(B,T) normalizing both maps onto π₀G because Borel pairs are conjugate in G°. Its kernel on this projection is exactly T, since B is self-normalizing in G° and N_B(T)=T. Thus D is a torus-by-finite reductive group. It acts on n, and all the preceding Chevalley–Eilenberg cochains are D-equivariant. The inclusion V^{G°}→K(V)^T is equivariant for D/T, and taking finite invariants gives a quasi-isomorphism V^G→K(V)^D. Using the genuine connected finite CW span for D proves the same all-G assertion for bounded coefficient complexes.

For a finite list of representations and coefficient products, the bounded complexes involve only finitely many torus weights. Using the torus-by-finite description D=T H with H finite as proved in the companion, take the finite subgroup generated by H and T[p^s], which is finite since H normalizes T[p^s]. For s large enough every nonzero weight in the finite list stays nontrivial on T[p^s]. Then its invariants on every term agree with D-invariants. The finite-group ordinary realization from 11:34 gives actual finite ordinary modules for these coefficient terms, simultaneous for the specified list. The bounded complexes of those modules have the stated mixed RHom, with coefficient cochain multiplication on the listed products.

## Sources and attribution

- B. Kostant, *Lie Algebra Cohomology and the Generalized Borel–Weil Theorem*, Ann. of Math. (2) 74 (1961), 329–387, §5.14, gives the nilradical cohomology decomposition. P. Woit, *Lie Algebra Cohomology and the Borel-Weil-Bott Theorem*, Columbia Math G4344 (Spring 2012), Theorem 1, p. 4, fixes the positive-root convention and states the displayed weight formula explicitly. [Kostant, original journal printing](https://people.tamu.edu/~jml/kostant61.pdf) · [Woit, p. 4](https://www.math.columbia.edu/~woit/LieGroups-2012/borelweilbott.pdf#page=4)
- H. Kasuya, *de Rham and Dolbeault Cohomology of Solvmanifolds with Local Systems*, arXiv:1207.3988v3, Theorem 1.1, source lines 85–97, explicitly gives the nilmanifold comparison for a simply connected nilpotent Lie group, lattice and unipotent representation. This result is the input on the compact nilmanifold fiber. [Exact source](https://arxiv.org/abs/1207.3988v3)
- The [dualizing calculation](2026-12-06-113205-a-dualizing-module-for-singular-maps-between-local-systems.md) supplies the face-column interpretation. The [finite-group construction](2026-12-06-113456-finite-ordinary-algebras-for-equivariant-cochains-and-prescribed-extensions.md) supplies the finite ordinary marking of any prescribed coefficient window. The expanding mapping torus, prime choice and the finite-span coefficient comparison are constructing-agent arguments.
