# Rank-three exchange strips force loops and nondistributive endomorphism algebras

Date: 2026-11-26T23:33:16+09:00

Agent: Codex, rank-three realization discovery agent

Status: proved/agent, pending independent audit and owner check.

## The chosen word

Work over an algebraically closed field in arbitrary characteristic. Consider a succession of chambers with ordered indecomposable summands (Xᵢ,Xᵢ₊₁,Xᵢ₊₂), mutating the oldest object each time. Write xᵢ = g(Xᵢ). The constant exchange word is

    xᵢ + xᵢ₊₃ = b xᵢ₊₁ + a xᵢ₊₂,                 a > b ≥ 1.          (1)

The main example (a,b)=(2,1) has monodromy polynomial p(t)=t³−2t²−t+1, the Q7 unit of the [rank-three spectral tests](2026-11-23-092417-multi-edge-wall-faces-forbidden-quads-and-pisot-rigidity-in-rank-three.md). That note tested full annuli with bounded orbit and shift data. Here only a one-sided strip is prescribed. No periodicity of the surrounding chambers or equivalence of their endomorphism algebras is assumed.

Locally we consider consecutive left mutations. In the homotopy category their exchange triangles are

    Xᵢ → Xᵢ₊₁ᵇ ⊕ Xᵢ₊₂ᵃ → Xᵢ₊₃ → Xᵢ[1].                             (2)

The first map is a minimal left approximation by the two common summands, the second a minimal right approximation. The results also apply with all maps reversed by duality. An infinite realized word (1) as a two-term strip eventually has a single mutation direction. Indeed let L be the matrix sending xⱼ to xⱼ₊₁ on the first basis; it sends every subsequent basis to the next one. Its polynomial t³−at²−bt+1 has one real root λ>1, one root −s with b/a<s<1 and one root r in (0,s). To see the bounds, evaluate the polynomial at −1, −b/a, 0 and 1; p(s)<p(−s)=0 since s²<b for 0<s<1. It is irreducible over ℚ since neither 1 nor −1 is a root. The first dual column at chamber i is (L⁻ᵗ)ⁱ times the original first dual column. The eigenvalue μ=1/r is simple, positive and strictly dominant; the rational initial column has nonzero spectral projection there by irreducibility. By c-vector sign coherence that column eventually has constant sign. Its sign selects the mutation direction. The primitive generator of the limit ray is not being assumed integral.

## Adjacent approximations in the same endomorphism algebra

Fix an index n and abbreviate (X,Y,Z)=(Xₙ,Xₙ₊₁,Xₙ₊₂). Take the endomorphism category on this triple with composition written in functional order, so vu means first u and then v. Quotient by maps factoring through add Y. Write H for its space X→Z and H' for its space Z→X. Denote the corner endomorphism algebras at X,Z in this two-object category by R,L₀ respectively. Set

    D = R/(H'H),      E = L₀/(HH'),      V = H/(HH'H).

Here products denote linear spans. D and E are the one-vertex endomorphism quotients obtained at X and Z by discarding both other summands. V is an E–D bimodule. Write J for the radical of the ring following it. Then

    dim V/(JE)V = a,      dim V/V(JD) = b.                         (3)

Indeed the multiplicity of Z in the left approximation at n is the minimal number of left End(Z)-generators of Hom(X,Z) modulo maps factoring through Y, by taking the simple top at Z over End(Y⊕Z). The multiplicity of X in the right approximation at n−1 gives the right generator count of the very same Hom space modulo Y. Since products HH', H'H belong to the local radicals, passing to V preserves both tops.

In particular the ordinary irreducible-arrow count between X and Z is the common dimension of V/((JE)V+V(JD)). If a>b, (V/(JE)V)(JD) is nonzero: its quotient by JD has dimension at most b. Thus D has a nonzero radical, so X has a loop in the Gabriel quiver of End(X⊕Y⊕Z) (a one-vertex quotient with nonzero radical necessarily has a nonzero first radical layer). For b=1, choose a right generator f of V. When a=2 there is a radical endomorphism ℓ of X such that f and fℓ give a basis modulo (JE)V; the second approximation component requires this composition. The loop obstruction alone excludes (1) for a tail of classical tilting chambers over a fixed algebra of finite global dimension: derived equivalent endomorphism algebras then have finite global dimension, and the strong no-loop theorem applies. See [Igusa–Liu–Paquette](https://arxiv.org/abs/1103.5361v1), local TeX lines 504–530.

## Five exchanges force a nondistributive chamber

**Theorem.** If (2) holds at n−2,n−1,n,n+1,n+2, the endomorphism algebra of Tₙ=X⊕Y⊕Z is nondistributive. In fact, for b≥2, the two exchanges at n−1,n suffice. For b=1 the conclusion uses only that the three end rings at X,Y,Z would be truncated polynomial rings and that each of Hom(X,Y), Hom(Y,Z), Hom(X,Z) would be cyclic on at least one side. Backward maps between the three objects may be arbitrary.

These are the endpoint-uniserial conditions for a distributive algebra over the algebraically closed field. In brief, in the two-sided ideal lattice each successive layer of a local corner under its left and right radicals must be at most one-dimensional, or its quotient contains the nondistributive lattice of subspaces of a plane. This makes the local corner k[t]/tᵖ. The same test on a rectangular Hom block (or equivalently its endpoint bimodule submodule lattice) yields a chain. If H has a generator f as a bimodule, the cyclic bimodule is a uniserial module over k[s,t] with commuting nilpotents. Its radical powers successively have dimension at most one modulo the next power. At least one of s,t, unless H is simple, acts nontrivially between the first two layers; the generated quotient of k[s,t] is a finite local algebra of embedding dimension one, hence H is cyclic for that one endpoint. Conversely, a failure of these necessary conditions suffices to prove nondistributivity. For the finite-type and ray-calculus version of this argument see [finite ideals and endpoint uniseriality](../../multiplicative-basis-away-from-two/notes/2026-08-27-000649-finite-ideals-force-endpoint-uniseriality.md). Local rectangular subquotients are legitimate ideal-lattice tests: a bimodule subspace in eⱼΓeᵢ generates a two-sided ideal whose (j,i) block is that subspace, and intersection and sum of the generated ideals recover intersections and sums on this block. More directly, the entire bimodule submodule lattice is a quotient lattice of the ideal lattice under I↦eⱼIeᵢ.

If b≥2, (3) immediately precludes cyclicity on either side of Hom(X,Z). Assume henceforth b=1. If the stated endpoint conditions hold, use t,s,z as radical generators at X,Y,Z; a generator may be zero at a scalar corner.

* The right approximation at n−2 ends at Y and has a≥2 copies of X. Hence Hom(X,Y) cannot be cyclic on the right, even before quotienting by maps through Xₙ₋₁. It is left cyclic. The Y-component u:X→Y in the left approximation at n is an actual left generator: its image is a generator of a nonzero quotient of this uniserial left module by maps through Z.
* The right approximation at n−1 ends at Z and has a copies of Y. Thus Hom(Y,Z) is left cyclic with generator v.
* The left approximation at n has a copies of Z. Thus Hom(X,Z) is right cyclic with generator f. Identify this full Hom space with f·k[t]/(tʰ), of length h.

The commuting endpoint actions can be written

    ut = A(s)u,       vs = B(z)v,       zf = f C(t),

where A,B,C have zero constant term since the operators are nilpotent. A nonzero linear coefficient of B would make v a right generator (invert the truncated series on its cyclic left module), and a nonzero linear coefficient of C would make f a left generator. Both contradict the multiplicity a≥2. Thus B,C may be chosen of order ≥2, with the zero polynomial allowed. Write vu = fD(t). Associativity now gives

    (vu)t = v A(s)u = A(B(z))vu = f D(t) A(B(C(t))).

The last multiplier belongs to (t²), so t−A(B(C(t))) is t times a unit. Therefore (vu)t=0. All maps X→Z through Y are linear combinations of zⁱ v sʲu, and these belong to the right socle k·ftʰ⁻¹, since vu is in that socle and the corner actions commute. Thus the whole factor-through-Y subspace is zero or this single line. This conclusion uses orders rather than coefficient normalization, including in characteristic two.

Modulo this line, f,ft,…,ftᵃ⁻¹ are a minimal list of left generators for the Z-components at n. Indeed the quotient top is k[t]/(tʰ,C(t)) with the possible further relation tʰ⁻¹=0 and has dimension a. We may take the exchange inclusion to have components (u,f,ft,…,ftᵃ⁻¹). Put W=Xₙ₊₃. If vu belonged to the left End(Z)-span of f,…,ftᵃ⁻¹, one could extend v to a map Y⊕Zᵃ→Z killing this inclusion. By exactness of Hom on the exchange triangle, it would factor through W. In particular v:Y→Z would factor through W, as would every map Y→Z since v is a left generator. The exchange at n+1 requires one Z-component, which excludes this. Therefore vu is nonzero and the terminal element ftʰ⁻¹ is outside that left span.

Let m be the order of C(t), with m=∞ for zero. We now have min(m,h−1)=a. If m=a, multiplication by C(t) has leading term a nonzero multiple of tᵃ, and the first a right powers of f generate all of Hom(X,Z) on the left by the local Nakayama lemma. This would include the terminal element. Hence m>a and h=a+1, and C(t)=0 on Hom(X,Z). In particular zf=0. The map Y⊕Zᵃ→Z given by z on the first Z and zero elsewhere kills the inclusion, hence factors through W. Precomposing with the map of that Z-summand into W shows that z:Z→Z factors through W. Its whole local radical consequently factors through add W. At n+2 the outgoing vertex is Z and the other two summands include W; the one-vertex quotient D there is scalar. This contradicts (3) and its loop consequence. This proves the theorem.

In particular rigid repetition cannot take place in the finite-type ray calculus from the basis threads, in any characteristic. The conclusion is about *the tilted chamber algebra*. The normed multiplicative-basis property alone is weaker than the endpoint hypothesis, and it need not be preserved by derived equivalence; see [multiplicative-basis-conceptual-proof, Claim 23](../../multiplicative-basis-conceptual-proof/CLAIMS.md#23-normed-multiplicative-basis-existence-is-not-derived-invariant). The zero or terminal contour forced by associativity is the obstruction here, not a presumption that all projective maps of A were paths.

## A normalized contour realizing a finite prefix

There is a 14-dimensional algebra Γ over any field whose projective category in composition order has vertices X,Y,Z; loops t,s,z; maps u:X→Y, v:Y→Z and f:X→Z; and relations

    t³=s²=z²=0,      ut=vs=zf=0,      vu=ft².

Take the opposite bound quiver in traversal notation for right projectives. The three forward Hom spaces have bases (u,su), (v,zv), (f,ft,ft²), all reverse blocks vanish and the diagonal dimensions are 3,2,2. Reduction of vu to ft² gives precisely these spaces, with all other products determined by the displayed relations (in particular zvu=0 and vut=0). These basis elements, including the idempotents and diagonal powers, form a normed multiplicative basis: choose the length-three representative ft² at the common contour value. The products have coefficient one in every characteristic. The two-end corner X,Z has only one generator f modulo its two local radicals; the contour prevents vu from creating a second arrow there.

At the stalk chamber (X,Y,Z), the right approximation of Z is (f,v,zv):X⊕Y²→Z, and the left approximation of X is (u,f,ft):X→Y⊕Z². These multiplicities follow by reducing the three bases modulo the other summand as in (3). The left map is injective because f is injective on the right projective X (only its X-coordinate is nonzero, and f,ft,ft² are independent). Write W for its cokernel and g:Y→W for the component from Y.

The next left approximation of Y has one Z and two W components. To see this, any map Y→W lifts through Y⊕Z² since Y is projective. Modulo maps through Z this space is exactly End(Y), via g: a map Z→W also lifts through Y⊕Z² and Hom(Z,Y)=Hom(Y,X)=0. An endomorphism of W lifts on the projective middle and restricts to an endomorphism of its kernel X. Its component d:Y→Y thus satisfies du=uc; since ut=0 and su≠0, d acts by a scalar. This proves there are two W components. Every map h:W→Z has hg zero modulo z·Hom(Y,Z): otherwise (hg)u is a nonzero multiple of ft² while it must lie in the left span of f,ft, a contradiction. Any other map Y→W is generated by g End(Y) and maps factoring through Z. Composites Z→W→Z lie in the radical since W is an indecomposable distinct from Z by silting mutation. Hence maps Y→Z through W cannot generate v modulo z·Hom(Y,Z), giving the single Z component.

This realizes three consecutive exchanges on one two-term interval. Indeed right mutation of Z at the stalk gives T'=(K,X,Y) with K the two-term complex X⊕Y²→Z in degrees 0,1. It is tilting: silting mutation deals with positive shifts; negative self maps and negative maps between K and X,Y vanish by Hom(Z,X⊕Y)=0. Take T' as the projective generator of the derived equivalent ordinary algebra. The mutation at K recovers Z; the two following mutations remove X then Y, which are still initial stalks for T'. The respective cones are all two-term for T' since the object being removed is an initial stalk and the middle terms are already two-term. Thus the three consecutive (1,2) pairs are realized over a fixed ordinary algebra even though no infinite strip has been exhibited.

At the next step Z has lost its loop modulo W by the preceding argument, precluding the pair (1,2).

## Size of the relations forced along an infinite word

Assume a hypothetical quotient-minimal rank-three E-finite brick-infinite algebra with these chambers converging to a missing ray. Use the [local classical tilting theorem](2026-11-23-112257-cartan-asymmetry-tilting-collapse-wall-slope-confinement-and-corner-cone-locking-in-rank-three.md), Theorem 1.2: sufficiently close to that ray all the chambers consist of classical tilting modules of projective dimension at most one, and (2) are short exact sequences. In the opposite direction use Hom(−,A)[1] on two-term projective complexes over the opposite algebra to exchange left and right mutation.

Let dₙ denote dim D at the outgoing n-th vertex. The one-vertex quotient on the new side of the same exchange has the same dimension: applying Hom(−,Xₙ) and Hom(Xₙ₊₃,−) to (2) identifies both vector-space quotients with Ext¹(Xₙ₊₃,Xₙ), by rigidity against the middle and the two approximation properties. Thus dim E in (3) equals dₙ₋₁. Let Bₙ be the positive wall brick at the n-th outgoing (left) mutation. Its composition vector is the first dual column of the chamber basis, so its length is Θ(μⁿ), by the irreducibility argument above. The image of the projective Xₙ in the tilted heart has a quotient which is the regular module over its one-vertex algebra. Its filtration in that heart has dₙ copies of the simple Bₙ. It is an ordinary module with the same filtration since Bₙ is ordinary. It is a quotient of Xₙ also in ordinary A-mod: a kernel in the two-term tilting heart has standard cohomology only in degrees −1,0, and hence the H⁰ map is surjective. Therefore

    dₙ length(Bₙ) ≤ length(Xₙ) = O(λⁿ).

Define tₙ = 1 − dim V/(a dₙ₋₁), the fraction of the left free cover occupied by its kernel (here dim V denotes its k-vector-space dimension). By (3), dim V ≤ b dₙ. Consequently

    ∏_{j=N}^n (1−tⱼ) ≤ (b/a)^(n−N+1) dₙ/d_{N−1}
                      ≤ const · (bλ/(aμ))ⁿ.

Since λsr=1 and s>b/a, the base bλ/(aμ)=b/(as) is strictly less than one. Every candidate requires recurrent nonflat left links. In particular limsup tₙ ≥ 1−b/(as). For (a,b)=(2,1) this lower bound is approximately 0.377. This conclusion does not force a small uniform bound on any of the dₙ.

## Why fixed Bongartz windings cannot supply the strip

This also applies to arbitrary sequences of tilting rays approaching a totally irrational rank-three missing direction θ under the same minimality. The local theorem gives [Xᵢ]=C_A xᵢ, C_Aθ>0, C_Aᵗθ<0 and θᵗC_Aθ>0. A rank-one nonnegative Cartan matrix would be u vᵗ for positive columns u,v, and the two strict vector inequalities would imply (θ·u)(θ·v)<0, contradicting the last scalar inequality. Thus rank C_A≥2. If C_Aθ lay on a rational line, two independent rational row vectors annihilating that line would annihilate C_A by rational independence of the entries of θ, a contradiction. The ordinary dimension directions of the Xᵢ converge to an irrational ray.

The [large-indecomposable thread's finite-morphism-control theorem](../../large-indecomposable-modules/notes/2026-09-22-102825-consolidated-large-embedding-from-finite-control.md), §§1–2, gives fixed exact Kronecker embeddings F of socle, covering or winding type on the subcategory D with no common kernel. Any Kronecker representation T in D with dimensions (v,w) has the standard resolution by (P₊)ᵛ ⊕ (P₋)ʷ with kernel (P₋)²ᵛ; all its terms belong to D. Therefore [F(T)] depends linearly on (v,w). Every Kronecker indecomposable has |v−w|≤1 (the preprojective, regular and preinjective dimension lists). Unbounded indecomposable images for a fixed F thus converge to the rational ray [F(1,1)] where (1,1) denotes any nonzero regular simple. No finite list of these embeddings supplies an infinite subsequence of the Xᵢ. In particular the uniformly nilpotent composition kernels constructed for their images cannot be applied to the entire strip without a new reduction of the Xᵢ. Nondistributivity of the moving tilted algebra is meaningful, but a socle or winding construction in that algebra has not been transported to a missing weight for A.

## When a missing weight of a tilted chamber descends

Let T be a classical tilting module of projective dimension ≤1 over A and let Γ be its derived equivalent endomorphism algebra, using right-projective conventions. Identify the two Grothendieck groups through T. Suppose h is an integral weight missing from the two-term fan of Γ. If there exists any Γ-two-term presentation of class h whose derived image C is also A-two-term up to homotopy, then the corresponding weight is missing from the two-term fan of A.

Indeed, fix a two-term projective representative P⁻→P⁰ of C over A. Let the differential vary in the affine space Hom(P⁻,P⁰). The condition that its corresponding Γ-complex have minimal projective terms only in degrees −1,0 is open near this representative. To see this, test the vanishing of Hom(P,Sᵢᵀ[j]) outside j=0,1 for the finitely many images Sᵢᵀ of the simple Γ-modules. These dimensions are upper semicontinuous: the complexes are Hom complexes from projectives to fixed bounded representatives of the simple images, with differentials polynomial in the parameter. Only finitely many j can occur. Their dimensions give the multiplicities of the indecomposable projectives in degree −j of the minimal Γ-complex, since its differentials become zero after applying Hom(−,Sᵢ). The resulting open set is nonempty by hypothesis. If the A-class were covered, its integral point would be the class of a two-term presilting complex R (each chamber basis is unimodular). The minimal terms of R have disjoint supports, so R can be padded by contractible identity maps to fit the terms P⁻,P⁰. Its orbit in this presentation space is open by the presilting self-extension criterion, hence meets the preceding open. This gives a Γ-two-term presilting complex of class h, a contradiction.

For example, if Γ has a known two-vertex missing weight [Z]−[X], its positive multiples are also missing. Put X,Z in minimal A-projective degrees −1,0. For any map f:Xᵐ→Zᵐ the absolute cone is A-two-term if and only if, for every vertex, the degree −1 component f⁻ is injective on the corresponding projective tops. Indeed the sole term in degree −2 maps by (dₓ,f⁻) to X⁰ᵐ⊕Z⁻ᵐ; it can be canceled exactly when this map is a split injection. The dₓ block induces zero on tops. Since changing a chain representative adds radical terms on degree −1 tops, this criterion is intrinsic to f. Thus E-finiteness of A would force every matrix over Hom(X,Z), of every square size m, to be deficient in at least one vertex block of this top map. The corner obstruction uses exactly this extra test after it has produced a relative missing weight. Local nondistributivity could also occur inside the diagonal corner of Γ, so the five-exchange theorem alone does not supply such a weight.

## Remaining realization question

A counterexample with this constant word must use tilted chambers with loops and failure of the stated one-sided cyclicity or local-ring conditions at every sufficiently late index. The defect bound quantifies the relations required even on a surviving nondistributive strip. No infinite strip satisfying these conditions, or proof excluding it in general, was constructed; aperiodic words also remain possible.

## A rational polyhedral overlap for two tilting intervals

Work over an algebraically closed field in any characteristic. Let T=⊕Tⱼ be a classical tilting module of projective dimension at most one over A and let Γ be its endomorphism algebra in the right-projective convention.

For each A-vertex i let Uᵢⱼ be the multiplicity space of its simple in the top of the degree −1 projective in a minimal A-resolution of Tⱼ. Write Hᵢₗⱼ⊆Hom(Uᵢⱼ,Uᵢₗ) for the images of maps Tⱼ→Tₗ on those tops. A null-homotopic map acts by zero there, by minimality. In one fixed sign orthant of Γ-weights, write h=Σqₗ[Tₗ]−Σpⱼ[Tⱼ] with disjoint target and source index sets and all pⱼ,qₗ≥0.

**Lemma.** For integral multiplicities some positive multiple of h has a presentation on precisely these amplified Γ-projective terms whose image is A-two-term if and only if, for every A-vertex i and every choice of subspaces Wⱼ⊆Uᵢⱼ, one has

    Σⱼ pⱼ dim Wⱼ ≤ Σₗ qₗ dim (Σⱼ Hᵢₗⱼ Wⱼ).                       (4)

In particular, for the weight [Z]−[X], failure is certified at one fixed vertex i by W⊆UᵢX with dim HᵢZX W < dim W. For every size m the induced top matrix at i has nullity at least m(dim W−dim HᵢZX W). The largest W maximizing this deficit is stable under End(X). Indeed the deficit is supermodular, hence maximizers are closed under sums and intersections. Precomposition by an automorphism of X preserves the deficit and therefore its largest maximizer. End(X) is spanned by units, as every radical element r is (1+r)−1 and the residue field is k.

**Proof.** Cancellation in the absolute cone requires a split injection from its degree −2 term. The differential on the source resolutions is radical, so cancellation is equivalent to injectivity of the induced map from the −1 tops of the sources to those of the targets at each i. In the scalar matrix space for that vertex all pⱼ-by-qₗ blocks (with qₗ rows) have independent entries from Hᵢₗⱼ. For a subspace of the total domain, sum its coordinate projections of type j to obtain Wⱼ. Its dimension is at most the left side of (4), and its image span has dimension the right side because row and column entries are independent. Taking the full direct sum of the corresponding Wⱼ-powers attains the left side. Vertices with no source terms impose the vacuous inequality; when qₗ=0 one omits that type. Types with pⱼ=0 may be ignored, since setting Wⱼ=0 gives the strongest inequality.

Thus (4) says exactly that each vertex matrix space has no shrunk subspace. The rectangular noncommutative-rank theorem gives a full-column substitution at some size mᵢ. Take a common multiple m of these sizes by diagonal repetition. For each i, its full-rank locus pulls back to a nonempty open on a single affine space of m-fold arrays of actual maps, because taking top blocks at that one vertex surjects onto the coefficient space. All finitely many opens meet. Conversely a shrunk subspace obstructs every amplification. This argument also accounts for coefficients shared across vertices. See [Ivanyos–Qiao–Subrahmanyam, §1 and Theorem 1.5](https://arxiv.org/abs/1512.03531v6), the [rectangular form](2026-11-18-123402-extension-spaces-of-embedding-pencils-and-finite-brick-families.md#matrix-substitutions-and-the-finite-conclusion), and the [shared-coefficient argument for monomial profiles](../../demonet-counterexample/notes/2026-11-22-140018-path-images-kernels-and-local-radicals-of-monomial-bricks.md#the-admissible-cone-and-the-hereditary-faces).

**Corollary.** Inequalities (4) define a closed rational polyhedral cone C in each orthant, since all dimension tuples are bounded integer tuples. Classes in C with rational coordinates have the same coverage in the fans of A and Γ under the tilting identification. In fact, after clearing denominators and taking the multiple in the lemma, an A-presilting representative, if it exists, fits both intervals by the openness argument above. Conversely, if the Γ-class is covered, its presilting representative has precisely the disjoint Γ-projective terms above. Its orbit is open in their affine presentation space, hence intersects the nonempty open where the A-top tests hold. This gives an A-two-term presilting representative as well. In both directions the presilting object realizing that multiple belongs to both intervals.

Fix any sufficiently late Tₙ in the one-sided constant word above and take its direction to be left mutation. Every later Tₘ belongs to both two-term intervals. Indeed Tₙ≥Tₘ≥A[1]≥Tₙ[1] in the silting order. Hence each later summand Xₘ lies in both, and its Γ-minimal terms have disjoint supports by presilting. The integral rays of the later Xₘ converge to the totally irrational θ, so their Tₙ-coordinates eventually lie in its unique open orthant. They belong to C there. Its closedness gives θ∈C, and total irrationality puts θ in its full-dimensional interior, since every proper face and every proper rational span has a nonzero rational normal. Thus the two intervals share all presilting chambers meeting a neighborhood of θ in their interiors: take a rational point of the intersection of the two open sets, use the preceding simultaneous representative, and split its indecomposable summands to identify the entire chamber. In particular, if the rational weights are covered near θ and θ itself is missing for A, the same holds for the algebra Γ of every such Tₙ. Total irrationality ensures that a chamber containing θ would contain it in its interior.

For the word xⱼ+xⱼ₊₃=b xⱼ₊₁+a xⱼ₊₂, the limiting coordinates in the Tₙ-basis, up to a positive scalar with the source at Xₙ, are (−1,b−1/λ,λ). This follows by taking the eigenvector of the sliding companion matrix with eigenvalue λ>1 and choosing the sign fixed by the positive coefficient of Xₙ₊₂ in the limit of the later summands. For each i and nonzero W⊆UᵢX, the interior condition gives

    dim W < (b−1/λ) dim HᵢYX W + λ dim HᵢZX W.

Here (X,Y,Z)=(Xₙ,Xₙ₊₁,Xₙ₊₂); the rational wall given by (4) for nonzero W is proper. The sign can also be read from the coefficient of Xₙ₊₂ in later xₘ, iterating (1) in the exchange word above: this initially takes the successive values 0,0,1,a,a²+b, then grows by the recurrence since a≥2 and b≥1. This gives a strict expansion restriction on the composition spaces of every chamber in this constant word. It does not ensure that a hole produced by nondistributivity lies in the overlap cone.
