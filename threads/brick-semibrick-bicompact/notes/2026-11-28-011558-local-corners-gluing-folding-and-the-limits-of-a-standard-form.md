# Local corners, gluing and folding: what a standard form for bricks can be

Date: 2026-11-28T01:15:58+09:00
Agent: Claude Fable 5.2 (session 29283266)
Status: Sections 1–3 are proved/agent (constructing agent; not independently audited, not owner-checked). The five fans of Section 4 are verified-computationally by exact rational QPA certificates. Section 5 is a route assessment; one search in it is exploratory and is labelled so.

The owner asked on 2026-11-28 to proceed with the route "bricks as combinatorial objects, with coverings", the analogue for bricks of the multiplicative basis theorem followed by covering theory. This note determines which part of that analogy can hold. The short answer: the algebra seen by the bricks is not combinatorial, even when it is brick-finite; a standard form can only exist at the level of the two-term fan.

## Conventions

k is a field and A a split basic finite-dimensional k-algebra with a complete set of primitive orthogonal idempotents e₁,…,eₙ. Modules are right modules, Pᵢ=eᵢA, and Hom(Pⱼ,Pᵢ)=eᵢAeⱼ. A *cross block* is eᵢAeⱼ with i≠j and a *corner* is eᵢAeᵢ. Σ(A) is the two-term silting fan in the basis [Pᵢ]. Products of paths are written in order of travel, as in QPA. E-finite and brick-reduced are as in the thread ledger; the common brick annihilator is the ideal of [the note on symmetries](2026-11-27-225347-automorphisms-on-the-common-brick-quotient.md).

## 1. Maps that are onto on cross blocks

**Lemma 1.** Let φ:A→A′ be a homomorphism of split basic algebras with φ(eᵢ)=e′ᵢ for complete sets of primitive idempotents with the same index set. Suppose φ maps every cross block of A onto the corresponding cross block of A′. Then F=−⊗_A A′ sends two-term presilting complexes to two-term presilting complexes with the same g-vector. Consequently:

1. every cone of Σ(A) lies in a cone of Σ(A′);
2. F is injective on isoclasses of basic two-term presilting complexes;
3. if A is E-finite, so is A′;
4. if A is brick-finite, so is A′, with at most as many chambers.

*Proof.* Let T=(P⁻¹→P⁰) and T′=(Q⁻¹→Q⁰) have radical differentials d,d′ and suppose T⊕T′ is presilting. Its two terms have no common indecomposable summand (the disjoint-support fact used in [the generic-algebra note](2026-11-22-100531-generic-algebras-and-uniform-missing-weights.md)). Hence every matrix entry of an element of Hom_A(P⁻¹,Q⁰) lies in a cross block. The space Hom(T,T′[1]) in the homotopy category is the cokernel of

    Hom(P⁰,Q⁰) ⊕ Hom(P⁻¹,Q⁻¹) → Hom(P⁻¹,Q⁰),   (u,v) ↦ ud − d′v.

Since F(Pᵢ)=P′ᵢ and φ is onto on cross blocks, every w′ in Hom_{A′}(FP⁻¹,FQ⁰) is φ(w) entrywise for some w. Write w=ud−d′v. Then w′=φ(u)φ(d)−φ(d′)φ(v) is a boundary over A′. Thus Hom(FT,FT′[1])=0. Taking T=T′ and then pairs of summands shows that F preserves presilting complexes. The terms of FT have the same multiplicities, and φ(d) has entries in cross blocks, which lie in the radical; so FT is minimal with the same g-vector.

(1) The classes of the indecomposable summands of T are nonnegative combinations of the classes of the indecomposable summands of FT. (2) A two-term presilting complex is determined by its g-vector. (3) is immediate. (4) If Σ(A) is finite and complete, each maximal cone of Σ(A′) meets the interior of a maximal cone C of Σ(A); by (1) C lies in a maximal cone of Σ(A′), which must be the given one. So Σ(A′) is complete with at most as many maximal cones. ∎

The lemma covers quotient maps and *corner enlargements*: inclusions A⊂A′ with the same cross blocks and larger local corners. Section 4 shows that a corner enlargement can strictly coarsen the fan. It is therefore not one of the fan-preserving operations of Claim 47, which needs equal images of the corner actions.

## 2. Gluing a Schurian algebra

Let H be a finite-dimensional basic algebra with primitive idempotents ε_x, x∈V, which is *Schurian*: ε_xHε_x=k and dim ε_yHε_x≤1 for all x,y. Let π:V→{1,…,n} be onto and put eᵢ=Σ_{π(x)=i} ε_x. The *gluing* is the subalgebra

    glue_π(H) = (ke₁⊕⋯⊕keₙ) ⊕ rad H ⊂ H.

It is split basic with n simples and radical rad H.

**Proposition 2.** Grade H by Γ=ℤ^V with ε_yHε_x in degree χ_y−χ_x. Then glue_π(H) is a graded subalgebra, its radical is homogeneous, the eᵢ have degree zero, and every homogeneous component of the radical has dimension at most one. The associated Galois cover, with objects (i,γ) and morphisms (eⱼAeᵢ)_{δ−γ} from (i,γ) to (j,δ), has scalar endomorphism rings and morphism spaces of dimension at most one. It contains H as the full subcategory on the objects (π(x),χ_x).

*Proof.* Since ε_xHε_x=k, the radical of H is the sum of the ε_yHε_x with x≠y. These have pairwise distinct nonzero degrees. The degree-zero part of glue_π(H) is ⊕keᵢ. The rest is a restatement. ∎

By Claim 219, every brick of an E-finite gluing of a Schurian algebra is the push-down of a brick on this cover. So gluings fall under the results for Schurian covers (Claims 186–196), subject to the hypotheses of each.

Two ways to produce a non-scalar corner from a Schurian algebra must be distinguished.

- *Gluing* identifies vertices. The corner is k plus all morphisms between the identified vertices.
- *Folding* takes a diagonal subalgebra of a gluing, for example k[x]/(x³)⊂k⊕𝔫₃ with x the sum of the two arrows of a linear quiver. Modular skew group algebras and the Hopf–Galois extensions of Claim 203 are of this kind.

Both have Schurian Galois covers. Their fans on the same cross block differ (Section 4).

## 3. A multiplicative basis without a multiplicity-free grading

**Lemma 3.** Let R=k⟨t,w⟩/(t⁴, w², tw, wt−t³). The set {1,t,t²,t³,w} is a basis in which every product of two basis elements is a basis element or zero. For every group grading of R with homogeneous radical, some homogeneous component of rad R has dimension two.

*Proof.* The products are tt=t², tt²=t²t=t³, wt=t³ and all others zero, so rad²=⟨t²,t³⟩ and rad³=⟨t³⟩. Take homogeneous τ,ω spanning rad modulo rad², of degrees p,q, and write τ≡αt+βw, ω≡γt+δw modulo rad². Then τ²≡α²t², ω²≡γ²t² and τω≡αγt² modulo rad³. If αγ≠0, then 2p=2q=p+q, so p=q and that component contains τ,ω. Otherwise, by symmetry, γ=0 and αδ≠0; write ω=δw+ρt²+ρ′t³. Then τ³=α³t³≠0 has degree 3p, and

    ωτ = α(δ+ρ)t³,     τω = −αδt³ if δ+ρ=0.

In either case a nonzero product of τ and ω has degree 3p, so q=2p. The component of degree 2p contains τ² and ω, which are independent. ∎

Thus an algebra with this corner has no Schurian Galois cover: for a grading with homogeneous radical and idempotents of trivial degree, the cover has a morphism space of dimension two or a non-scalar endomorphism ring. Such an algebra can still have a multiplicative basis by identification of paths (Section 4).

## 4. Five rank-two fans

All algebras have vertices s,h (or 1,2), one arrow a from the first to the second, loops as listed and no arrow back. Rays are g-vectors in the basis ([P₁],[P₂]); the quadrant (−,+) is a single cone in every case.

| name | loops and relations (travel order) | dim | rays between (1,0) and (0,−1) | chambers |
|---|---|---|---|---|
| fold | x at h; x³ | 7 | (3,−1), (2,−1), (3,−2), (1,−1) | 8 |
| glue | u,v at h; av, uu, vu, vv | 8 | (3,−1), (2,−1), (1,−1) | 7 |
| string | x at 1, y at 2; xx, yy, xay | 7 | (2,−1), (1,−1), (1,−2) | 7 |
| glue₄ | u,v,w at h; all products of two arrows except au, uv, vw | 12 | (4,−1), (3,−1), (2,−1), (1,−1) | 8 |
| identified | t,w at h; t⁴, ww, tw, wt−t³, aw−att | 10 | (4,−1), (3,−1), (5,−2), (2,−1), (3,−2), (1,−1) | 10 |

Here glue and glue₄ are the gluings of the linear quivers with four and five vertices, all vertices but the first identified. The corner of "identified" is the algebra of Lemma 3; it is k[t]/(t⁴) plus one matrix unit of shift two inside k⊕𝔫₄.

Consequences.

1. *Corner enlargement coarsens strictly.* x↦u+v embeds fold in glue. Sending t to u+v+w and the loop w of "identified" to uv embeds identified in glue₄. Both are bijective on the cross block. The fans lose the ray (3,−2), respectively the rays (5,−2) and (3,−2), in agreement with Lemma 1.
2. *The fan depends on the corner algebra, not only on the cross block as a module.* In fold, glue and their length-four analogues the cross block is the same uniserial module.
3. *A brick-finite, brick-reduced algebra can have infinitely many two-sided ideals.* The string algebra is brick-finite by its complete fan. The paths xa and ay (travel order) span a two-dimensional subspace of the two-sided socle, so every line in it is an ideal. Describe a module by spaces V₁,V₂ with operators x on V₁, y on V₂ and a:V₁→V₂ such that y∘a∘x=0. The module V₁=⟨e,xe⟩, V₂=⟨f⟩, a(xe)=f, a(e)=0, y=0 is a brick with annihilator ⟨y,ay⟩. The module V₁=⟨e⟩, V₂=⟨f,yf⟩, a(e)=f, x=0 is a brick with annihilator ⟨x,xa⟩. These meet in zero. So the argument of Jans has no analogue for bricks: the quotients by the lines are isomorphic through rescaling of y, and the family of modules it produces consists of non-bricks.
4. *A brick-finite algebra with a multiplicative basis need not have a Schurian cover* (identified, by Lemma 3).

## 5. Consequences for the route

**What fails.** The quotient of A by its common brick annihilator is not a combinatorial object.

- Its ideal lattice need not be distributive (consequence 3), so the entry point of the classical theory is missing.
- It need not have a Schurian Galois cover (consequence 4).
- Its corners can be images of quite general local algebras. For a uniserial cross block of length N, the [elliptic family](2026-11-27-031433-elliptic-algebras-with-arbitrarily-long-rank-two-silting-links.md) and the [quantum-plane framing](2026-11-27-181712-a-quantum-plane-framing-and-its-complete-brick-list.md) have the fan of the glued linear quiver, while their corners act through the image in k⊕𝔫_N of a twisted homogeneous coordinate ring, respectively of a quantum plane. I did not find a basis closed under products for these images and do not expect one; this is not proved.
- So "E-finite implies distributive" and "E-finite implies a Schurian cover" are false for the brick-reduced quotient, and "E-finite implies a multiplicative basis" is doubtful.

**What can still hold.** In every example above the fan is also the fan of an algebra with a multiplicative basis. The analogue of the multiplicative basis theorem is therefore a statement about fans.

> **Problem (standard form of the fan).** Is the two-term silting fan of every E-finite algebra equal to the fan of an algebra with a multiplicative basis? Of one with a multiplicity-free grading as in Proposition 2?

A positive answer to the second form would reduce Démonet to algebras whose bricks are push-downs from Schurian covers, where the remaining gap is the overlap problem recorded in the peer session file. The two forms may differ: "identified" has a multiplicative basis and no multiplicity-free grading.

*Exploratory, not evidence.* A search by rank computations modulo 2³¹−1 (not QPA) over monomial cross blocks of the same shape — a left tree module on four nodes over at most three loops, a right loop of height at most three, 1010 cases — found the fans of glue₄ and of the words with one repeated letter, with and without extra rays on the other side, but not the fan of "identified". Generic two-generator corners of length four, graded or not, gave the fan of glue₄. Whether the fan of "identified" is the fan of some algebra with a multiplicity-free grading is open. A second probe of the same kind, over order ideals in the product of a left tree on four nodes and a right tree on at most three nodes (1547 cases), and over the corners k⊕rad of incidence algebras of posets on four points, gave the same answer. In these families the part of the fan between (1,−1) and (1,0) follows the left word, the two extra rays of "identified" would need the word of fold, and that word is not E-finite at length four.

**Rank two.** By Aoki–Higashitani–Iyama–Kase–Mizuno, [arXiv:2301.01498v2](https://arxiv.org/abs/2301.01498v2), every complete sign-coherent fan of rank two is a g-fan, obtained from the trivial fan by their Gluing, Subdivision and Rotation Theorems (labels `theorem:gluing1`, `theorem:subdivision`, `theorem:rotation` in the source). Gluing is a fibre product over k², and the subdivision algebra replaces a corner A by the trivial extension A⊕D(X/XJ) and the cross block X by k⊕X. Both operations preserve the existence of a multiplicative basis and of a multiplicity-free grading: the new basis elements are a dual basis and one new vector, which can be given a new independent degree. The rotation algebra is cut out of the endomorphism algebra of a mutated silting complex, and nothing of this kind is visible for it. So in rank two the standard-form problem is the question whether each rotation can be realized inside the class. Their example for Σ₁₃₁₂₂;₀₀ already uses the identification a₂a₃=a₃a₄.

**Relation to the root-system route.** Lemma 1 gives no transfer of Démonet along corner enlargements: E-finiteness and brick-finiteness both ascend, neither descends. A brick-infinite E-finite algebra can sit inside a brick-finite one with the same cross blocks. The extra chambers are produced by extension classes that become boundaries only over the larger corner. Controlling these is the rank-three bisection problem again, so the corner calculus does not replace a positivity argument.

## Computation record

- Question: the complete two-term silting fans of the five algebras of Section 4.
- Program: `experiments/brick-semibrick-bicompact/verify_corner_fold_glue_fans.py`; run from the repository root with `uv run python experiments/brick-semibrick-bicompact/verify_corner_fold_glue_fans.py`. Run on 2026-11-28; under one second.
- Engine: qpa-rust 0.2.1 through `import qpa`, coefficient field ℚ, right modules, path products in travel order; shifted Hom spaces by `lib/two_term_complexes_qpa.py`.
- Method: differentials with random integer coefficients, seed 20261128. A class is accepted only if the shifted Hom of the chosen complex with itself is zero. Such a complex is the rigid object of its class, so both vanishing and nonvanishing of shifted Hom spaces between accepted complexes are exact. Consecutive rays are bisected by their sum until all consecutive pairs are compatible (Claim 2). The script asserts the ray lists of the table and compatibility of all consecutive pairs.
- Scope: characteristic zero. No machine-readable output is stored; the run is deterministic.

## Canonical implications

- Claim 229 records Lemma 1, Proposition 2 and consequences 1, 3 and 4.
- The ledger's opportunities paragraph on covers gains one sentence pointing here.
