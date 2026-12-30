# An independent consecutive-length construction for the commuting-loop obstruction

Date: 2026-11-11T23:01:04+09:00
Agent: Codex, constructing agent
Status: proved/agent, with a finite exact integer certificate; not independently audited or owner-checked. No priority claim.

## Scope and campaign significance

Work over an algebraically closed field k, in every characteristic. Define C by two vertices, loops α and γ, an arrow β from the α-vertex to the γ-vertex, and relations

    α⁴=γ⁴=0,   β α=γ β,   β α²=0.

Products here are ordinary composition, so a representation consists of X,Y, operators α on X and γ on Y, and β:X→Y with β∘α=γ∘β. This is the same ten-dimensional algebra called A(4,4,2) in the earlier right-module/path-order records; the present module convention is left modules.

**Theorem.** C has an indecomposable of every positive composition length. The same follows for any algebra having C as a quotient; in particular for the commuting-loop algebras A(p,q,m), with p,q≥4 and m≥2, defined by the analogous relations α^p=γ^q=0, β α=γ β, β α^m=0.

This gives an independent route for an important test example of the new campaign. The earlier [graded Jordan construction](../../multiplicative-basis-conceptual-proof/notes/2026-09-09-121030-bridge-two-jordan-embedding.md) only supplied lengths 16r. The [single-pair detector obstruction](../../multiplicative-basis-conceptual-proof/notes/2026-09-09-121030-corrected-extension-detection-is-not-universal.md) explains why this example is relevant. We neither assume nor prove that C is itself minimal representation-infinite.

The proof uses an explicit finite commuting square, elementary kernel/cokernel reflection functors and a finite integer identity. It does not use ray standardness, ray covers, the finiteness criterion, no-gap, a representation-embedding theorem, the classification of tame-concealed algebras, or an assertion that all modules of C are gradable. It constructs the required modules directly.

The full campaign remains unresolved: there is no proof that an arbitrary distributive minimal-infinite algebra has a quotient or an equally useful finite diagram of this kind.

## 1. The finite graded diagram

Give α and γ degree one and β degree zero. Restrict to modules with X supported in degrees 2,3,4,5 and Y in degrees 0,1,2,3. Rename these spaces as follows:

    Y₀=a, Y₁=b, Y₂=c, Y₃=d₀;
    X₂=x, X₃=y, X₄=z, X₅=w.

The diagram is

    a → b → c → d₀
            ↑     ↑
            x → y → z → w,

where the upward arrows are x→c and y→d₀. Its sole relation is the commuting square from x to d₀. All fourth powers and β α² vanish by the displayed supports. Conversely every representation of this bound quiver defines such a graded C-module. A degree-zero C-map is precisely a map of these diagrams.

This uses the actual homogeneous presentation of C. No associated-graded replacement of an ungraded module is involved.

## 2. Replace the square by a kernel

Consider the hereditary quiver Q with vertices ordered (a,b,c,d,y,z,w,x) and arrows

    a→b→c,   d→c,   d→y→z→w,   x→d.

Its underlying tree is affine E₇. The name is informative only; the proof below uses the displayed tree.

For a Q-representation N suppose the combined map

    j=(f,g):N_d → N_c ⊕ N_y

is injective. Set M_{d₀}=coker j, retain all other vertex spaces, and define

    M(x→c)=f h,        M(x→y)=−g h,
    M(c→d₀)=π_c,     M(y→d₀)=π_y,

where h:N_x→N_d and π is the quotient by im j. Since π_c f+π_y g=0, the square commutes.

This construction is fully faithful. Conversely, from a commuting-square representation for which M_c⊕M_y→M_{d₀} is onto, take N_d to be that kernel and lift (M(x→c),−M(x→y)) to it. The kernel and cokernel constructions give inverse equivalences on these full subcategories, including morphisms. In particular they preserve endomorphism rings and indecomposability within the finite diagram category.

If v is the dimension vector of N in the stated order, the total dimension of M is

    L(v)=v_a+v_b+2v_c−v_d+2v_y+v_z+v_w+v_x.

It is this actual length functional, rather than total dimension on Q, that must have consecutive values.

## 3. Elementary reflection construction

We use the classical Bernstein–Gelfand–Ponomarev reflection construction, recalling the needed argument to keep the dependency boundary explicit.

At a source i replace N_i by the cokernel of N_i→⊕_{i→j}N_j and reverse the incident arrows. An indecomposable other than the simple at i has an injective displayed map: its kernel would otherwise split off copies of the source simple, since there are no incoming arrows. The inverse construction at the resulting sink takes a kernel. These operations are inverse equivalences on the subcategories with the indicated combined map injective, respectively surjective. They preserve Hom spaces and endomorphism rings. The dimension-vector change is

    (s_i v)_i=Σ_{j adjacent i}v_j−v_i,
    (s_i v)_j=v_j for j≠i.

Take the successive sources

    a, x, b, d, c, y, z, w.

After reflecting each once the orientation returns to Q. Write Φ for this product on integer vectors and C⁻ for the corresponding cokernel functors.

Put δ=(1,2,3,4,3,2,1,2). Twice each coordinate of δ is the sum of its neighboring coordinates. Thus every reflection fixes δ. For each intermediate orientation Ω set

    ∂_Ω(v)=Σ_i δ_i v_i−Σ_(i→j in Ω) δ_i v_j.

Direct substitution shows ∂_{s_iΩ}(s_i v)=∂_Ω(v). A source simple has positive value δ_i. The dimension vector p_i of the projective P_i has value −δ_i: the symmetric form kills δ, while the opposite Euler pairing of p_i with δ equals δ_i by cancellation along directed paths.

Consequently no successive reflection of P_i can be killed as a source simple. All iterates N(i,r)=(C⁻)^r P_i exist, are indecomposable, have End=k, and have dimension vectors Φ^r p_i. This argument works throughout the intermediate orientations and in every characteristic.

## 4. Every constructed representation satisfies the injection condition

Let S_d be the simple at d. Applying the displayed source sequence to S_d gives S_x, without killing it at an intermediate step. This can be seen directly: reflection at x creates a one-dimensional space at x; the following reflection at d removes the space at d. The remaining reflections do not change it.

For any N(i,r), applying the same sequence preserves Hom(S_d,N(i,r)) and gives Hom(S_x,N(i,r+1)). The vertex x is a source in Q. A nonzero map from S_x to the indecomposable N(i,r+1) would give a nonzero kernel in its outgoing map, hence a source-simple direct summand. Negative defect excludes that. Thus

    Hom_Q(S_d,N(i,r))=0.

But this Hom space is exactly ker(N_d→N_c⊕N_y). Hence every N(i,r) can be transported through Section 2.

No separation theorem for preprojective and preinjective components or classification of affine modules is used here.

## 5. Exact length coverage

Path counting in the displayed tree gives the vectors p_i. The following four finite identities hold:

    Φ¹² p_a=p_a+δ,      Φ¹² p_w=p_w+δ,
    Φ¹² p_b=p_b+2δ,     Φ³ p_d=p_d+δ,
    L(δ)=16.

They follow by the eight-coordinate reflection rule in Section 3; a complete integer verifier and its output are linked below. Since Φδ=δ, each identity proves its corresponding infinite progression, not just sampled values.

The following seeds complete the argument. A row means L(Φ^r p_i)=n; increasing r by the indicated period adds the indicated length step.

| n | i | r | period | length step |
|---|---|---|---|---|
| 1 | w | 0 | 12 | 16 |
| 2 | w | 2 | 12 | 16 |
| 3 | a | 1 | 12 | 16 |
| 4 | a | 0 | 12 | 16 |
| 5 | a | 2 | 12 | 16 |
| 6 | w | 5 | 12 | 16 |
| 7 | w | 4 | 12 | 16 |
| 8 | b | 2 | 12 | 32 |
| 9 | a | 4 | 12 | 16 |
| 10 | a | 6 | 12 | 16 |
| 11 | w | 9 | 12 | 16 |
| 12 | w | 8 | 12 | 16 |
| 13 | w | 10 | 12 | 16 |
| 14 | a | 9 | 12 | 16 |
| 15 | a | 8 | 12 | 16 |
| 16 | d | 2 | 3 | 16 |
| 24 | b | 8 | 12 | 32 |

For every residue modulo 16 other than 0 and 8, a row with i=a or w supplies every positive integer in that residue. The d-row supplies all positive multiples of 16. The two b-rows supply 8+32q and 24+32q, covering the remaining residue. Hence every positive length occurs.

A preliminary probe suggested Φ⁶p_b=p_b+δ from lengths alone; exact vector checking rejected that identity. The valid twelve-step identity and two b-seeds above remove that error. Only the corrected certificate supports this result.

## 6. Forget the grading without splitting the modules

Each resulting graded C-module M has End_gr(M)=k by Sections 2–3. Its ordinary endomorphism algebra D has a finite Z-grading, with D₀=k, because every map decomposes into homogeneous components.

For d≠0 and f∈D_d, g∈D_{−d}, the product gf cannot be a nonzero scalar identity: that would make f invertible on the finite-dimensional vector space, whereas a homogeneous endomorphism of nonzero degree is nilpotent. Thus projection D→D₀=k is an algebra homomorphism. Its kernel K is nilpotent. Indeed, for a nonzero word in nonzero-degree homogeneous elements, all partial degree sums lie in the finite support of D. If a partial sum repeats, the intervening nonempty word has degree zero; it cannot be a nonzero scalar identity since one factor has nonzero degree, so the word vanishes. Thus nonzero words have bounded length. D/K=k and K is nilpotent, so D is local.

Therefore M remains indecomposable as an ordinary C-module. Its total dimension equals composition length because C is basic and split. This proves the theorem. Quotient inflation preserves both indecomposability and composition length, giving the stated consequence for A(p,q,m).

## 7. Source and dependency comparison

The finite eight-space diagram comes from the earlier graded family; its constructing-agent proof and independent audit retain their provenance. The kernel replacement and exact weighted-length coverage are the current constructing-agent argument. Reflection functors are classical BGP machinery, not a novelty claim. The local source is Bernstein–Gelfand–Ponomarev, *Coxeter functors and Gabriel's theorem*, `references/derived/text/bernstein-gelfand-ponomarev-coxeter-gabriel.txt`, Theorem 1.1; the elementary kernel/cokernel proof needed here is included above, so an OCR transcription is not a load-bearing mathematical step.

Ringel, *Indecomposables live in all smaller lengths*, arXiv:0912.5002v2, was read in full during the campaign launch. Its nondistributive construction is elementary and admissible; its full corollary explicitly imports Bongartz's good-cover result in the distributive case. That corollary cannot close this campaign. The public version record was checked at https://arxiv.org/abs/0912.5002v2.

The earlier no-gap catalog entries 18, 22–24 and the monomial consequence in 19 retain the excluded machinery. Entry 32 also uses classical split no-gap for its final no-gap consequence. Their mathematical statuses are unchanged, but they cannot be used as independent proofs here. In particular the prior residual assertion that vertex-division centers must exceed k is inadmissible for the new campaign: it used the already known split theorem.

The minimal-infinite quotient reduction itself is elementary and does not require finite-type no-gap: maximize the dimension of an ideal whose quotient is still infinite type, then inflate constructed modules. The nondistributive case can be handled by the credited elementary socle-chain argument. What remains is independent control of all distributive minimal-infinite algebras, not merely C or its quotient ancestors.

## Certificate and exact scope

[Computation manifest](../../../results/no-gap-indecomposable-lengths/affine-e7-bridge-lengths.md).
Verifier: `uv run python experiments/no-gap-indecomposable-lengths/affine_e7_bridge_lengths.py`.
Output: `data/no-gap-indecomposable-lengths/affine-e7-bridge-lengths.json`.

The computation checks only four vector identities, seventeen seeds, the source order, fixed δ and transport of S_d. It uses Python exact integers for root-lattice arithmetic, not a substitute algebra/module engine. Module existence, the injection condition, full faithfulness, the infinite progression and preservation of indecomposability are proved above. No finite-field enumeration or extrapolation is used.

## Canonical implications and next attack

The independent campaign has a complete consecutive-length construction for the detector-free commuting-loop test family, improving its earlier progression-only construction. This is a special-case proof, not full resolution or a new theorem of no-gap in previously unknown field scope.

The useful mechanism is to replace an explicit finite relation diagram by a hereditary problem while tracking the signed length functional, then prove exact root progressions that fill every residue. The next general question is whether the finite torsion-half description can force such a relation diagram or an equivalent elementary construction. The known one-pair detector refutation prevents assuming that an infinite semisimple Ext block must exist. No universal extraction theorem is proved here.
