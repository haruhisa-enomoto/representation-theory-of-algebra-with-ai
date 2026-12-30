# Norms of presilting complexes, roots of the orthant forms, and limit roots

Date: 2026-11-28T02:12:28+09:00
Agent: Claude Fable 5.2 (session 29283266)
Status: Sections 1–5 and 7 are proved/agent (constructing agent; not independently audited, not owner-checked), using the cited claims at their recorded status. The three examples of Section 6 are verified-computationally by exact rational QPA certificates. Observations marked *probe* are exploratory and are not evidence.

Correction: two remarks, on hereditary algebras in Section 4 and on the probes in Section 2, are wrong as written; see [the correction](2026-11-28-022649-correction-homotopy-norm-and-cartan-form-of-presilting-complexes.md). The numbered statements stand.

The owner asked on 2026-11-28 to pursue "a root system for bricks": brick classes with mutation as reflections, Démonet as the analogue of Kac's theorem that an infinite root system has an imaginary root. This note sets up the part of that analogy that is a theorem, records where the naive analogy fails, and states the missing step in root-theoretic terms.

## Conventions

A is a split basic finite-dimensional algebra over a field k with primitive idempotents e₁,…,eₙ, right modules, Pᵢ=eᵢA. Write h(a,b)=dim Hom_A(P_a,P_b). C is the category of two-term complexes P⁻¹→P⁰ of projectives with chain maps, K its homotopy category. "Presilting" means two-term presilting with radical differential. A *sign partition* ε is a partition of the vertices into I₊ and I₋; its closed orthant consists of the g with g_a≥0 on I₊ and g_a≤0 on I₋. A *ray* is the class of an indecomposable presilting complex. T_g denotes the presilting complex of class g, when it exists.

## 1. The orthant forms and the norm

For complexes X=(P⁻¹→P⁰), Y=(Q⁻¹→Q⁰) there is an exact sequence

    0 → Hom_C(X,Y) → Hom(P⁰,Q⁰)⊕Hom(P⁻¹,Q⁻¹) → Hom(P⁻¹,Q⁰) → Hom_K(X,Y[1]) → 0.

For a sign partition ε define the bilinear form on ℤⁿ

    χ_ε(g,g′) = Σ_{a,b∈I₊} h(a,b)g_a g′_b + Σ_{a,b∈I₋} h(a,b)g_a g′_b + Σ_{a∈I₋, b∈I₊} h(a,b)g_a g′_b,

and q_ε(g)=χ_ε(g,g). On the closed orthant the last sum is nonpositive. If X,Y have classes g,g′ in the closed orthant of ε, with terms supported on I₊ in degree 0 and on I₋ in degree −1, the sequence gives

    dim Hom_C(X,Y) − dim Hom_K(X,Y[1]) = χ_ε(g,g′).

**Lemma 1.** Let T,T′ be presilting with T⊕T′ presilting, of classes g,g′ in the closed orthant of ε. Then dim Hom_C(T,T′)=χ_ε(g,g′). In particular the *norm* N(T)=dim End_C(T) equals q_ε(g), and q_ε(g)≥1 for every nonzero class of a presilting complex.

This is the stabilizer count of Claim 27(3) in bilinear form. The algebra End_C(T) is local exactly when T is indecomposable, and End_K(T) is its quotient by the null-homotopic maps. If every eₐAeₐ is k, each q_ε is an integral unit form in the variables |g_a|.

## 2. When rays are roots

Call A *norm-one* if End_C(T)=k for every indecomposable presilting T. Since Pₐ is presilting, this forces scalar primitive corners.

**Proposition 2.** Let A be norm-one and E-finite. For every sign partition ε:

1. q_ε(x)≥1 for all nonzero integral x in the closed orthant (the unit form is weakly positive);
2. the rays in the closed orthant are exactly the integral vectors g there with q_ε(g)=1;
3. there are finitely many such vectors, so A is brick-finite.

*Proof.* (1) is Lemma 1, since every integral class is presilting. (2) A ray has an indecomposable T_g, so q_ε(g)=dim End_C(T_g)=1. Conversely, if q_ε(g)=1 then End_C(T_g) is one-dimensional, so T_g is indecomposable. (3) A weakly positive integral unit form has finitely many positive roots (Drozd; see Ringel, *Tame algebras and integral quadratic forms*, Section 1.1). ∎

Part (3) is also a case of the [bounded-endomorphism criterion](2026-11-27-171647-endomorphism-dimensions-and-derived-orbits-of-two-term-presiltings.md). Part (2) is the statement that the fan of such an algebra is the fan of the positive roots of 2ⁿ unit forms read off from the Cartan matrix.

*Probe (QPA over 𝔽₁₀₁, complete fans by Auslander–Reiten knitting).* All rays have norm one for: the linear quivers on three and four vertices with radical square zero or one cubic relation, the commutative square, the square with both paths zero, a gentle star on five vertices, the commutative 2×3 grid, the cyclic triangle with radical square zero and with radical cube zero, and the preprojective algebra of type A₂. In each case the rays agree with the roots of the orthant forms in the box of coordinates at most four. The square with one zero relation is not norm-one (Section 6).

**Question G.** Which Schurian algebras are norm-one? In the probes every example with trivial fundamental group was, and so were the cyclic triangles; the square with one zero relation, whose fundamental group is ℤ, is not.

## 3. Graded norms

Let A be graded by a group Γ with homogeneous radical and idempotents of trivial degree, and let Ã be the Galois cover. If A is E-finite, every indecomposable presilting T has a lift T̃, unique up to translation (Claim 219). Then

    End_C(T) = ⊕_{γ∈Γ} Hom_{C(Ã)}(T̃, γT̃),

a Γ-graded algebra. Put N_γ(T)=dim Hom_{C(Ã)}(T̃,γT̃). So N(T)=Σ_γ N_γ(T) with all N_γ≥0, and the Laurent "polynomial" Σ N_γ(T)γ is the value at the graded class of T̃ of the form χ_ε written with the graded Cartan matrix (h_γ(a,b)) in place of h. Rigidity of T gives Hom_K(T̃,γT̃[1])=0 for every γ, so every coefficient is computed by the bilinear form of the cover.

**Proposition 3.** If Γ is torsion-free and T is indecomposable, every homogeneous element of End_C(T) of nontrivial degree is nilpotent, hence lies in the radical. So End_{C(Ã)}(T̃) is local, with the same residue division ring, and N₁(T)≥1.

*Proof.* The powers of a homogeneous element of degree γ≠1 lie in pairwise different components of a finite-dimensional graded algebra. In a local algebra the nilpotent elements lie in the radical. ∎

For a multiplicity-free grading (Proposition 2 of [the note on corners](2026-11-28-011558-local-corners-gluing-folding-and-the-limits-of-a-standard-form.md)) the form of the cover is a unit form on finitely supported vectors, and N₁(T)=1 says that the graded class of T̃ is one of its roots. Question G asks when this holds on Schurian covers. In that case the rays of A would be the Γ-orbits of those roots whose translates are pairwise compatible.

## 4. Limit roots

A *limit root* is a point v of the unit sphere which is an accumulation point of the directions of infinitely many rays lying in one closed orthant.

**Proposition 4.** (1) If A is E-finite there is c>0 with q_ε(v)≥c‖v‖₁² for all real v in the closed orthant of ε, for every ε. In particular every limit root has q_ε(v)>0. (2) If the norms of the rays in the orthant of ε are bounded, every limit root v there has q_ε(v)=0. (3) A is brick-finite if and only if it has no limit root.

*Proof.* (1) By the [quadratic estimate](2026-11-27-171647-endomorphism-dimensions-and-derived-orbits-of-two-term-presiltings.md), dim End_K(T)≥c‖g(T)‖₁² for presilting T, and N(T)≥dim End_K(T). Under E-finiteness every integral class is presilting, so Lemma 1 gives the inequality on integral points; it extends by homogeneity and continuity. (2) q_ε(g/‖g‖)=N/‖g‖² tends to zero along the rays. (3) There are finitely many orthants and a ray is determined by its class. ∎

Thus the two situations are opposite.

- In a hereditary algebra, and in every norm-one algebra, rays have norm one and limit roots are isotropic. This is the classical picture: real roots accumulate on the null cone of the Tits form.
- In a hypothetical E-finite brick-infinite algebra every limit root has positive norm density: along the rays approaching it the local algebras End_C(T) have dimension at least c‖g‖².

So Démonet is equivalent to the following statement, which is the form of Kac's theorem that the analogy needs.

> **Kac step.** If an algebra has a limit root v with q_ε(v)>0, then some integral class is not presilting.

Indeed, an E-finite brick-infinite algebra would have a limit root by (3), with positive form value by (1); conversely the Kac step for E-finite algebras says they have no limit roots. The Kac step is known in rank two (Claim 1) and whenever norms are bounded.

Limit roots of positive norm do occur. The algebra "index two" of Section 6 is brick-infinite (Claim 159) and its mixed form 4a²−8ab+8b² is positive definite. It therefore has limit roots, and all of them have positive norm. *Probe:* the classes (4,−3), (7,−5), (5,−3), (8,−5) around the non-presilting class (3,−2) are rigid with norms 40, 116, 52, 136, close to 0.8‖g‖². So a positive-norm limit root can exist next to a rational class with a family; the Kac step says this is the only way.

## 5. What a positive-norm limit root forces

**Lemma 5.** For every module M, dim top M ≥ dim End(M)/dim M and dim soc M ≥ dim End(M)/dim M.

*Proof.* End(M) embeds in Hom(P,M) for a projective cover P of M, of dimension at most dim top M · dim M, and in Hom(M,I) for an injective envelope I. ∎

With the module form of the quadratic estimate (Claim 16) this gives: over an E-finite algebra with dim A≤D, every τ-rigid module M has dim top M ≥ a_D dim M and dim soc M ≥ a_D dim M. Along rays approaching a limit root the τ-rigid modules therefore keep a fixed proportion of their length in the top and in the socle, while their endomorphism algebras stay local.

In a quotient-minimal E-finite brick-infinite algebra more is known near a missing weight θ (Claim 132): all presilting complexes with cone near θ are modules of projective dimension at most one, and one bilinear form, the Cartan matrix C, computes dim Hom − dim Ext¹ between them. Then dim End(H⁰T_g)=gᵀCg near θ, the Cartan matrices of the endomorphism algebras of the tilting modules near θ are GᵀCG for the unimodular matrices G of their g-vectors, and their determinant is constant. These endomorphism algebras are derived equivalent to A and their dimensions grow like ‖g‖². Claim 144 compares their fans with the fan of A near θ in the situation it treats. In this setting a positive-norm limit root gives an infinite sequence of tilted algebras of growing dimension with congruent Cartan matrices.

## 6. Three certified examples

Paths are written in order of travel.

1. *A chamber with an affine exchange matrix in a brick-finite algebra.* Vertices 1,2; arrows a:1→2, b:2→1, loops x at 2 and y at 1; relations x², y², ab, ba, xb, ya. The fan has 8 chambers, with rays (2,−1),(1,−1) and (−1,2),(−1,1) in the two mixed quadrants. The two mutations of P₁⊕P₂ replace e₁ by −e₁+2e₂ and e₂ by 2e₁−e₂. So the pair of exchange coefficients at a chamber can be (2,2), which for a Cartan matrix is the affine type A₁⁽¹⁾. Exchange coefficients at one chamber are not a Cartan datum.
2. *A ray of norm two over an algebra with scalar corners.* The square 1→2→4, 1→3→4 with the single relation "a then b is zero" on the path through 2. The classes (1,1,0,−1) and (1,−1,0,−1) are rigid and indecomposable with two-dimensional chain endomorphism rings. For the first, the extra endomorphism is the map P₂→P₁ given by a, which composes to zero with the differential. In the ℤ-grading with a in degree one it has degree one: the graded norm is 1+γ, and N₁=1.
3. *Positive form, rigid neighbours of large norm.* "Index two": R=k[t]/(t⁴), S=R⊕uR with tu=0=u², the arrow bimodule S. As a bound quiver: loop t at 1, loops s,u at 2, an arrow from 1 to 2, relations t⁴, s⁴, uu, us, and t·arrow = arrow·s. The mixed form is 4a²−8ab+8b² for the class (a,−b). The class (3,−2) has form value 20 and is not presilting by Claim 159. The classes (4,−3) and (5,−3) are rigid of norms 40 and 52.

## 7. Two identities in rank two

Let A have two vertices and consider the quadrant of the classes (a,−b), a,b≥0, with l=h(1,1), r=h(2,2), x=h(2,1), so q(a,−b)=la²−xab+rb². Put D=4lr−x².

**Proposition 7.** Suppose every integral class in the quadrant is presilting. Then the quadrant is covered by finitely many cones (Claims 1 and 2). Let g₀=(1,0),g₁,…,g_m=(0,−1) be the rays in order, with norms N_i. Let H_i=dim Hom_C(T_{g_i},T_{g_{i+1}})+dim Hom_C(T_{g_{i+1}},T_{g_i}). Then D>0, and

    4N_iN_{i+1} − H_i² = D   for every i,
    Σ_i arcsin( √D / (2√(N_iN_{i+1})) ) = arccos( −x / (2√(lr)) ).

*Proof.* By Lemma 1, q≥1 at every nonzero integral point of the quadrant. If x²>4lr the form is negative on an open subcone of the quadrant, since both roots of rt²−xt+l are positive; that subcone contains integral points. If x²=4lr the form vanishes at a rational point of the quadrant. So D>0 and q is positive definite. Consecutive rays form a basis of ℤ², and by Lemma 1 the Gram matrix of the symmetric form 2q in this basis has diagonal 2N_i, 2N_{i+1} and off-diagonal entry H_i≥0. Its determinant is D. In the Euclidean structure of q the angle between g_i and g_{i+1} has sine √D/(2√(N_iN_{i+1})) and nonnegative cosine, and the angles add up to the angle between g₀ and g_m, whose cosine is −x/(2√(lr)). ∎

For the corner k[x]/(x³) of the earlier note, D=3, the norms alternate 3,1 and each of the five angles is 30°, with sum 150°=arccos(−√3/2). For the glued corner, D=7, the norms are 4,2,2,4,1 and the angles are 27.9°, 41.4°, 27.9°, 41.4°, with sum 138.6°=arccos(−3/4). The first identity says that the discriminant of the pair of norms is a mutation invariant. The second bounds the number of chambers by the largest norm.

## 8. Where the route stands

- The part of the analogy that is a theorem: norms are values of 2ⁿ quadratic forms (Lemma 1); for norm-one algebras the rays are their roots (Proposition 2); with a grading the norm splits into nonnegative graded pieces (Section 3).
- The part that fails: exchange coefficients at a chamber do not form a Cartan datum (example 1); positivity of the orthant forms is necessary for E-finiteness and not sufficient (example 3 and Claim 159); norms are unbounded already in brick-finite families of rank two (the glued corners of the earlier note have norm 1+N(N−1)/2 at a projective).
- The missing step is the Kac step of Section 4. Unlike in a Kac–Moody root system, it cannot come from the sign of a form: the forms are positive at the limit. It has to exclude sequences of indecomposable rigid complexes whose local endomorphism algebras grow quadratically. Two concrete entrances: Question G, which would turn the scalar-corner case into a statement about roots of a unit form on a cover; and the structure of the growing tilted algebras of Section 5.

## Computation record

- Program: `experiments/brick-semibrick-bicompact/verify_presilting_norms.py`, run from the repository root with `uv run python experiments/brick-semibrick-bicompact/verify_presilting_norms.py`; 17 seconds on 2026-11-28.
- Engine: qpa-rust 0.2.1 through `import qpa`, field ℚ, right modules, path products in travel order; shifted Hom spaces and chain endomorphism rings by `lib/two_term_complexes_qpa.py`.
- Method and scope: differentials with random integer coefficients, seed 20261128; a class is accepted as rigid only if the shifted Hom of the chosen complex with itself is zero. Example 1: both mixed quadrants by bisection, as in the earlier verifier. Example 2: rigidity, chain endomorphism dimension and radical dimension of three classes. Example 3: rigidity of (1,−1), (4,−3), (5,−3), (2,−1); the shifted Hom at (3,−2) is one at six random points, which is evidence only. Characteristic zero. No machine-readable output is stored.
- The probes of Sections 2 and 4 are scratch computations and are not part of this record.

## Canonical implications

- Claim 234 records Proposition 2, Proposition 4, Proposition 7 and the three examples.
- The ledger's paragraph on counterexample restrictions gains one sentence.
