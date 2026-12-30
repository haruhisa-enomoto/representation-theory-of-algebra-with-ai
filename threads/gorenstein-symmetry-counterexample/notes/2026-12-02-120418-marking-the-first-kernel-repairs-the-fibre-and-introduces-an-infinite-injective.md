# Marking the first fibre of the universal second extension

Date: 2026-12-02T12:04:18+09:00
Agent: Codex, finite_gluing
Status: proved/agent with exact finite computations. Independent audit deferred.

Work over the rationals in the four-periodic Beilinson orbit of projective three-space. Take the line bundles O_D(a,b), a,b∈{−1,0}, on a smooth split quadric, k=k_p on a free orbit, and the universal fibre K of W⊗k→k[2], where W=Λ²V and V=T_p P³. Put X=fib(k⁹→K[2]), using a basis of Hom(k,K[2]). The ordinary marking includes the sixteen disk labels. The preferred primitive at a punctual label M tests the proper dimension of M[2]. Its canonical twist is trivial on the punctual neighbourhood. Write R for the set of n for which σⁿp∈D.

## The punctual calculations

Use the formal exterior DG algebra ΛV of the point. Contractions on a Koszul resolution give a multiplicative quasi-isomorphism. In an exterior basis w₁,w₂,w₃ of W, present K by W⊗k in shift 0 and k in shift 1 with differential given by the bivectors. Present X by W²⊗k, W⊗k, k in shifts 0,1,2, with each differential contracting the last tensor slot by the three bivectors. Here W² denotes W⊗W, and higher powers also mean tensor powers. This presents the stated fibre because the maps from k to K[2] are exactly its nine top-row bivectors. The same construction presents the fibre Y₀ of k²⁷→X[2] using four successive rows W³,W²,W,k. Consecutive differential products lie in Λ⁴V=0. Degree-zero chain endomorphisms respect the two successive Postnikov maps; hence their maps on semisimple cohomology are determined by a common scalar. A map zero on cohomology is nilpotent under repeated composition by the finite cohomological filtration. In particular X is indecomposable.

For source M and target N from {k,K,X}, the image of Hom(M,k)⊗Hom(k,N[2]) in Hom(M,N[2]) is all of that group. With rows k,K,X and columns k,K,X the dimensions are

    3   9   27
    8  27   81
   24  80  243

The eight-dimensional entry comes from nine top bivectors with one boundary. The exterior calculation is reproduced by the [standalone exterior and Cartan verifier](../../../results/gorenstein-symmetry-counterexample/first-quadric-fibre.md). For every source, Hom(M,k) consists precisely of its top linear functionals. When N=K or X take all the elementary top-to-top bivectors. The scripts form the graded commutator with the two differentials and append these coordinate vectors to its boundary matrix over the rationals. The increment in rank gives the stated image. The outgoing differential gives the full target dimension separately. In particular adding X really repairs the right K primitive: its old cover k⁹→K[2] is still a right approximation, with fibre the new mark X. No translated surface maps into K[2], by local projective dimension one and the shift range.

## Why X itself has an infinite preferred primitive

Suppose first R={0,−1}. The first cover of X[2] can be taken to be F=k²⁷⊕B′[4], where B′ is the largest ruling bundle on σD. The additional maps on that surface all factor through its evaluation to the bottom k[4] of X[2]. On the original D, Ext²(D-bundle,X)=0 by projective dimension one at the point. All other punctual generators factor through the k²⁷ as computed above. Other sheets cannot contribute. Let Y be the fibre. There is a triangle Y₀→Y→B′[4] where Y₀ is the four-row point fibre. It gives canonical isomorphisms on cohomology in degrees at least −2. In particular H⁻²Y=W⊗k and H⁻¹Y=W²⊗k. The Postnikov class between them identifies the coefficient space of H⁻¹Y with W⊗Ext²(k,k).

Every map from an available source to Y has image on H⁻¹ in one common subspace of dimension at most three in W². To see this, first restrict all maps from the bottom k[2] of X. In the triangle X[1]→Y→F the contribution of Hom(k[2],X[1]) induces zero into H⁻²Y. Indeed Hom(k,X[−1]) factors through K, by shifting the fibre triangle, and each k→K kills H⁰ under the projection to W⊗k, since W→Ext²(k,k) is an isomorphism. Meanwhile Hom(k[2],F)=Ext²(k,B′) is one-dimensional by the regular local divisor calculation. Hence the images of k[2] on H⁻²Y span a subspace U of dimension at most one. For a map X→Y, compatibility with the Postnikov class between degrees −2,−1 now forces its map W→W² in degree −1 to land in U⊗W: it is the tensor of the degree −2 coefficient with the identity of W. For K→Y the identical argument, with H⁻²K=0, gives zero. All other local sources have zero H⁻¹. The same proof when R={0} omits B′, with U=0.

Let f be a local defining equation of D at p. In any second full approximation P→Y the cokernel of H⁻¹P→H⁻¹Y therefore has dimension at least six. There is a map B→X[1]→Y from an original ruling bundle B representing a nonzero Ext¹(B,−) class into this cokernel. Indeed H⁻¹X[1]→H⁻¹Y is an isomorphism, and Hom(B,X[1]) surjects onto Ext¹(B,H⁰X) by the spectral sequence and the local projective dimension one of B against punctual sheaves. Add that component redundantly and take the next fibre Z. Its H⁰ contains the extension of B_p by the cokernel obtained by pulling back to the selected summand of H⁰P (the map B→Y factors through X[1], so its H⁰ is zero). This extension has nonzero f-action by the one-equation presentation R_p→R_p of B_p. Hence H⁰Z cannot be covered by any allowed sources, since f annihilates the H⁰ of every local source. The next fibre has nonzero positive cohomology, rising in every subsequent step because all local sources vanish above zero. Redundant copies contribute only proper objects. This proves the preferred injective at X has infinite projective dimension.

## The two graded comparisons

Use rows and columns (four ruling bundles, k,K,X) below the sixteen disk vertices. The constant proper block is

    1 2 2 4 1  3  9
    0 1 0 2 1  3  9
    0 0 1 2 1  3  9
    0 0 0 1 1  3  9
    0 0 0 0 1  2  6
    0 0 0 0 3  7 20
    0 0 0 0 9 21 61

The only change for −1∈R is the monomial z in each of the four X-to-bundle entries. The divisor-to-X Ext dimensions are (1,4,12,9) in degrees −2 to 1 (the punctual spectral sequence degenerates over a Cartier bundle); reverse them by threefold duality for opposite entries. All proper entries are computed by their ordinary truncated alternating sums, including the disk normalization on subsequent sheets. In both cases det C=(z−1)⁴. With C*=C(z⁻¹)ᵀ, R={0} yields 16 failures for C⁻¹C*, all on the X column, including 1/(z−1), and 112 failures for C*C⁻¹. With R={0,−1} both full 23×23 matrices are integral Laurent. Since no other incidence enters the partial cutoffs, both calculations hold throughout their corresponding free-return strata. The X primitive proof extends from the two generic incidences to the entire latter stratum by the previously established openness argument: this same bounded list of partial mixed cutoffs gives constant folded strict Hom ranks for the added X on the stratum. Finite projective dimension up to any fixed bound is open. The isolated-incidence stratum already fails both numerical comparisons.

## Mixed shifts

In the finite range 1≤|s|≤3 we also test replacing X by X[s] and adding N[s] to X for N=k,K,X. At R={0} all tested extensions fail both comparisons. At R={0,−1}, exactly the additions k[2], K[1], k[−3] to X survive. The two full 24×24 comparisons in all three cases are integral Laurent and det C=(z−1)⁴. Every failed case has an inadmissible rational denominator on both sides at a specialization z=2,3 or 5. For X or X[s] versus a divisor all mixed partial cutoffs in this claim are evaluated at the two stated incidence patterns.

For X+k[2], its old proper cover k³→k[2] stays onto on Hom from X by the 24-dimensional rank above. Thus k[2] has finite old proper dimension, with kernel K. Restriction along the old idempotent now preserves finite projective dimension, so the infinite preferred X persists. In X+k[−3], move the extra point off the original orbit as for the one-shift model. The new comparison k[−3]→X has cutoff 3, the top degree of Ext(k,X); the reverse cutoff −3 is below Ext(X,k). The strict Hom ranks remain constant locally, and at a generic disjoint point the isolated new primitive is infinite in both orientations. Openness passes this back to the given marking.

For X+K[1], the preferred primitive at X is infinite. Here is the explicit local calculation. Let e_(a,c),b be a matrix unit from W to W². If an exterior basis bivector w_c contains v then A=e_(a,c),b⊗v is a degree-one cocycle K→X with no other blocks: its target differential involves w_c∧v=0. Such matrices suffice, after composition through K[1], to give every basis class in W²⊗W=Hom(k,X[2]). For any output bivector w choose a basis v in its plane and in the plane of w_c, and write w=v∧t up to scale. Choose w_b containing t, so u=w_b⊗t:k→K[1] is closed. Composing A with u yields the desired bivector. Since all K,X maps to X[2] already factor through k, a first right approximation consists of 80 copies of K[1], from a full basis, and B′[4]. We can include all the selected elementary cocycles redundantly. Every K→X[1] induces zero on its possible scalar reverse entry k[1]→W²⊗k[1], because closure gives the product of that entry with the three independent source bivectors equal to zero. H⁻¹ of its fibre Y therefore fits in an extension of the top W-copies of the source by W²⊗k, represented on this layer by the degree-one matrices A from the cover. Multiplication by the defining equation f of D descends from H⁻¹Y to W² via the normal contractions A(f), and vanishes on H⁻¹ of any other proper source.

Choose a tangent basis vector v with f(v)≠0, and take w_c and w_b both containing v. In the source for A use u=w_b⊗v:k→K[1]. Its composite to X[2] vanishes, since v∧v=0; hence it lifts to k→Y. Adjoin this map to the second right approximation and consider H⁰ of its fibre. Pull back to this k-coordinate and push out by the descended multiplication-by-f map just described. The resulting extension class of k by W², computed by naturality of the fibre cohomology sequence, is A(f)u. Its evaluation on f is f(v)²e_(a,c), which is nonzero. Thus the H⁰ of this fibre has nonzero f-action. All source H⁰ at p is killed by f; no local source has positive cohomology. The positive-degree escape then proves infinity. The same two-incidence deformation transfers this preferred failure to the corresponding free-return stratum, since X and K[1] are punctual with distinct-sheet support and their mixed-divisor cutoffs are constant on that stratum. The separate opposite point calculation in [opposite.md](./2026-12-02-120418-the-opposite-injective-after-marking-the-first-kernel-and-longer-point-complexes.md) proves infinity in the reverse direction for each of these three markings as well.

## Reproduction

From this directory the standalone verifier and its stored certificate are reproduced by the following commands.

    uv run --with python-flint==0.9.0 python experiments/gorenstein-symmetry-counterexample/verify_first_quadric_fibre.py --output data/gorenstein-symmetry-counterexample/first-quadric-fibre.json
    uv run --with python-flint==0.9.0 python experiments/gorenstein-symmetry-counterexample/verify_first_quadric_fibre.py --verify data/gorenstein-symmetry-counterexample/first-quadric-fibre.json

It calculates all nine exterior cohomology tables and composition ranks, both return-graded comparisons on all 50 specified cases, and the entrywise pole supports of both isolated-incidence comparisons with X. Every positive Laurent comparison is checked by multiplying its integral interpolation through in the original Laurent coefficient matrices. Every rejected pair records exact rational witnesses for both products. Determinant interpolation verifies the five stated identities by a degree bound.

[The two local orientations](./2026-12-02-120418-the-opposite-injective-after-marking-the-first-kernel-and-longer-point-complexes.md) · [Exact computation record](../../../results/gorenstein-symmetry-counterexample/first-quadric-fibre.md).
