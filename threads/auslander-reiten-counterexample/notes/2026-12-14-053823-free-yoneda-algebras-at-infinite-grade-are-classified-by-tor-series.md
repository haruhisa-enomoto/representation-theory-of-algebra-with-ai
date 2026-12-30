# Free Yoneda algebras, splitting the augmentation ideal and the possible letters at infinite grade

Date: 2026-12-14T05:38:23+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check. No computation.

Fix any field k. Algebras without differential are finite-dimensional and modules are finite right modules unless specified. For a one-dimensional simple S write E=Ext*Γ(S,S) with multiplication by composition. Let bⱼ, j≥1, be finite nonnegative integers. A free algebra means the associative tensor algebra on homogeneous letters of the indicated degrees.

**Theorem.** The following three statements are equivalent.

1. E is free on bⱼ letters of degree j for some Γ,S.
2. The same is possible with RHomΓ(S,Γ)=0.
3. The series Σₙ≥₀ bₙ₊₂ zⁿ is the Tor series of a right and a left module over a finite-dimensional algebra, including the ordinary tensor dimension at n=0.

There is no restriction on b₁. The occurrence statements hold also for the enhanced Yoneda algebra, since a free cohomology algebra has a dg model on the same letters with zero differential by choosing cocycle representatives. In particular arbitrarily many purely quadratic letters occur over every field, supplying the strict input left conditional in [the two residues argument](2026-12-08-162014-two-residues-classify-the-self-orthogonal-perfect-modules-at-a-free-yoneda-point.md) and [the symmetric classification](2026-12-08-162014-self-orthogonal-objects-at-a-symmetric-free-yoneda-point-are-classified-by-the-letter-degrees.md). This does not remove the Euler obstruction for the earlier particular wedge construction.

There is a stronger criterion on a **given** Γ,S. It also computes the algebra of the simple obtained by projectivizing any successful path witness in [the overlap calculation](2026-12-14-052001-the-overlap-forces-formality-and-zero-extra-products-on-every-successful-path-construction.md), even when the degree-zero ring before projectivization has a radical. The proof uses right modules over a dg algebra only for an elementary resolution argument. Compare [the two Koszul dualities for a brick](2026-12-08-093821-a-simple-of-infinite-grade-and-its-koszul-dual-singular-endomorphisms.md).

## The complex and a test by last letters

Let e be an idempotent such that J=Γ/ΓeΓ is local with residue S=k. For existence take the sum of the primitive idempotents in a decomposition of 1 whose right projectives do not have top S. Indeed the simples killed by e then consist of S alone, and the semisimple quotient of J acts faithfully on the one-dimensional S. Write T=eΓe. Use the nonpositive dg algebra Q with degree-zero part Γ, obtained by adjoining h of degree −1 with dh=e and eh=h=he. Its negative terms are

    Q^{−r−1} = Γe ⊗ T^{⊗r} ⊗ eΓ,                 r≥0.

Products concatenate words and the differential deletes the successive h's with alternating signs. This realizes the cone of Γe⊗ᴸ_T eΓ→Γ by the two-sided bar resolution. For e=0 take Q=Γ. In all cases Q is a bounded-above complex of projective right Γ-modules. Its H⁰ is J and Qe is acyclic by the contraction using h on the right. Thus its cohomology consists of J-modules. Put K=ker(Q→S) and V=H*K. Then H⁰K=rad J and the negative cohomology agrees with that of Q.

**Criterion.** The following are equivalent.

* E is free on bⱼ letters of degree j.
* In the derived category of right Γ-modules one has K ≃ ⊕_{j≥1} S[j−1]^{bⱼ}.
* Q is quasi-isomorphic as a dg algebra to k⊕V with zero differential and V²=0, and dim V^{1−j}=bⱼ for all j.

For the first two assertions apply Hom(−,S[i]) in the derived category to

    K → Q → S → K[1].

The middle projective complex maps to S by just the scalar augmentation, since eΓ has no maps to S. Thus for i≥0 composition with the connecting morphism gives isomorphisms Hom(K,S[i]) ≅ E^{i+1}, compatible with postcomposition up to the common choice of suspension signs. For i<0 the left side vanishes. Choose morphisms on K corresponding to the letters. They assemble into a single map to the indicated direct sum. Use a bounded-above projective resolution of K and observe that in every target degree there is only one j. Taking Hom into S[i] turns this map into the sum of the maps given by right multiplication by those letters. Only j≤i+1 contribute, as may also be seen by taking the direct sum of the shifted projective resolutions. Unique decomposition at the rightmost letter gives an isomorphism. The cone has cohomology consisting of extensions of modules with composition factors S. A nonzero highest cohomology module would give a nonzero map to a shift of S by taking its simple quotient after truncation, a contradiction. Conversely given the splitting, apply this argument to its projections. The resulting unique rightmost-letter expressions prove freeness by induction on degree.

## When does the ideal split?

For any nonpositive augmented dg algebra D write L for the augmentation ideal. Use a right dg module resolution p:P→L whose underlying graded module is free on generators of degrees ≤0. Filter it by adjoining generators in successively lower degrees, their differentials involving only earlier generators. Consider the condition

    H*P → H*(P/PL) is injective.                                      (1)

Here PL denotes the submodule generated by products. We justify the invariance needed below. To construct P, take degree-zero generators for H⁰L with values in cycles. At stage −i<0, kill a basis of the kernel on H^{1−i} by adding generators with the corresponding cycles as differentials and a chosen primitive in the target as value. Then supply the missing cohomology in degree −i by closed generators. Lower stages preserve the isomorphisms already achieved. For degreewise finite D the choices can be made finite in each degree. Maps from such a P to an acyclic module are null-homotopic by extending a homotopy one generator at a time, since the required remainder is a cycle. The same holds in every degree. Thus Hom from P preserves quasi-isomorphisms by taking cones. Any two such resolutions are homotopy equivalent over D by comparison, and quotienting by L preserves these homotopies.

Given an augmentation-preserving quasi-isomorphism D→D', write L' for the new ideal. The map P→P⊗_D D' is a quasi-isomorphism by the filtration, first on each free layer and then by taking the union. The induced map P⊗_D D'→L' is a quasi-isomorphism by composition since L→L' is. The quotients by the ideals in the two resolutions are identical. This proves invariance of (1). For a zigzag of unital quasi-isomorphisms with local H⁰ of residue k and nonpositive cohomology, first replace each algebra by its nonpositive truncation with cycles in degree zero. The augmentations are then canonical and compatible.

For D=Q and L=K the resolution P is a bounded-above complex of projective right Γ-modules, since this is true of Q. As Q⊗_Γ k=k for the left residue k, one has

    P/PK = P⊗_Q k = P⊗_Γ k.

Consequently the map in (1) computes the map on cohomology from K to K⊗ᴸ_Γ k induced by Γ→k. If K is split as in the criterion, it is injective. On a summand S it gives the identity in degree zero with target S⊗_Γ k=k in that degree. Conversely if (1) holds then H*P injects into a graded space on which Γ acts by the residue. Choose a left inverse on graded spaces and precompose with a chain projection of P/PK onto its cohomology. This is automatically Γ-linear because the target and P/PK both have scalar action. Thus P→P/PK→H*P is a quasi-isomorphism over Γ giving the splitting.

## Why this tests all higher products at once

If D=k⊕L has zero differential and L²=0, then p:P→L kills PL, so (1) holds. Invariance gives the implication from formality with square-zero ideal to the splitting.

Conversely assume (1). Take a homogeneous basis of H*L and one symbol [w] for each nonempty word in the basis, of degree d(w)=sum of the letter degrees minus the word length plus one. Use the free unital dg algebra with

    d[w] = Σ_{w=uv} (−1)^{d(u)} [u][v],

where both parts are nonempty. Splitting into three pieces twice gives opposite signs. This algebra maps by quasi-isomorphism to k⊕H*L with square-zero ideal, by sending longer symbols to zero. For a fixed underlying word of length at least two the summands are indexed by subsets of the gaps where the product is separated. The part of the differential adding the first gap pairs the subsets without it bijectively with those with it, with coefficients ±1. This is the cone of an isomorphism up to a shift, as in [the word argument](2026-12-14-052001-the-overlap-forces-formality-and-zero-extra-products-on-every-successful-path-construction.md).

To map the same free algebra to D, choose y_w ∈ P^{d(w)}, put f_w=p(y_w) and ask for

    d y_w = Σ_{w=uv} (−1)^{d(u)} y_u f_v.                            (2)

For letters choose representatives of their classes via p. For longer words the right side is closed by the same three-piece cancellation, since applying p to shorter equations gives the differential rule for the f's. It lies in PL, hence is a boundary by (1). This proves (2) inductively, choosing once per word. Sending [w] to f_w gives a quasi-isomorphism since it induces the required isomorphism on letters. This proves the criterion. In particular for a general nonpositive augmented D, (1) is itself equivalent to formality with square-zero augmentation ideal in cohomology.

## Necessity of the Tor condition

The splitting gives b₁=dim rad J and bₙ₊₂=dim H^{−1−n}Q. For n≥1 the latter dimensions are dim Torₙ^T(Γe,eΓ). At n=0 take the kernel of Γe⊗_T eΓ→Γ. The first-coefficient lemma in [the Tor construction](2026-12-14-045343-tor-series-are-exactly-the-negative-singular-dimensions-on-one-dimensional-arc-witnesses.md) lowers the ordinary tensor dimension to the dimension of that kernel while preserving every positive coefficient. For e=0 take a zero module over k.

## Sufficiency by a two by two matrix

Let bₙ₊₂=dim Torₙ^R(V,U). Put W=k^{b₁}, A=k⊕W with W²=0. Take

    Γ = [ A   V ]                 e = projection onto R,
        [ U   R ]                 f = 1−e,

with both products VU and UV zero. Let A act on V and U through k. This is associative by the bimodule identities, with any triple involving two off-diagonal entries zero. Here J=A and the cohomology of Q is that of fQf, since eQ and Qe contract. The f corner in degree zero is A, and its negative part is the two-sided bar for V⊗ᴸ_R U shifted by one, with zero final multiplication VU. All products between elements in W or that negative part vanish, using UV=0 at the junction of two words. Choose cycle representatives. They and the unit of Γ give a unital quasi-isomorphism from the square-zero algebra in the criterion to Q. This proves 3⇒1.

Tensor any Γ,S in 1 with the algebra and one-dimensional simple Δ,N from claim 1, using opposites if needed. The tensor simple has the same dimension, the same Yoneda algebra and zero entire regular dual. Indeed an external tensor of the projective resolutions is a resolution. Applying Hom to the module targets gives the tensor of the two complexes of maps, with just finitely many summands in every degree, and the functor −⊗N multiplies each class externally by the identity. This proves 1⇒2, even without freeness for the transfer. The implication 2⇒1 is immediate. Also the occurrence conditions are unchanged if a simple of endomorphism field k is allowed instead of a one-dimensional simple. Pass to a basic algebra by retaining one indecomposable projective per simple. Under this equivalence S becomes one-dimensional by evaluation on the projective covers. Infinite grade is orthogonality to all projectives, hence is preserved.

## The return to paths

Let M over A' be AR-orthogonal with singular dg algebra quasi-isomorphic to k⊕V with zero differential and V²=0. Take U=A'⊕M, Γ=End_{A'}(U) and e the projection to A'. The corner quotient J is the stable endomorphism ring of M, isomorphic to k⊕V⁰. The right residue S has infinite grade. Indeed Hom(U,−) applied to an injective resolution of U is an injective resolution of Γ by AR-orthogonality and the exact left adjoint Y↦Ye, which kills S. The dg algebra Q above is exactly the contracting-word algebra of U since Γe=U and eΓ=Hom(U,A'). By the word calculation in [the disk proof](2026-12-14-023319-disks-realize-the-full-comparison-with-the-degree-zero-ring.md) it represents the singular dg endomorphisms of U, equivalently of M. In the resolution model one can take the direct sum with the one-term complex A', whose rows and columns have finite support. The criterion gives bⱼ=dim V^{1−j}.

For the path construction on s ordinary circles satisfying the comparison tests in characteristic zero, [the overlap proof](2026-12-14-052001-the-overlap-forces-formality-and-zero-extra-products-on-every-successful-path-construction.md) and [the dimension formula](2026-12-14-045510-the-exact-series-of-singular-dimensions-after-joining-circles-and-taking-paths.md) give the exact series of letters

    Σ_{j≥1} bⱼ zʲ = z B(z)/(1−z^{2s−2})

with B any Tor series. Here degree one is included even when the stable endomorphism ring is larger than k. All the series occur. Take s=2 and B=1 for a letter in every odd positive degree. Counting words gives 1/(1−z/(1−z²)), with Fibonacci coefficients in the positive degrees.
