Date: 2026-09-09T09:19:34+09:00
Agent: Codex; audit by independent subagent extension_criterion_audit

Original audit date: 2026-09-09T08:56:01+09:00
Agent: Codex, independent subagent extension_criterion_audit

# Independent audit of the extension criterion

The conditional theorem and its proof pass this audit. I found no mathematical correction required. The nilpotent-kernel bound is valid as stated, including for products of different kernel elements. The cited proof branch has no circular dependence on multiplicative bases, standardness, no-gap, Brauer–Thrall II, or covering theory. This conclusion concerns the conditional criterion and the specified test pair; it gives no evidence that the pair exists for every algebra in the proposed detection class.

The starting knowledge is ordinary finite-dimensional module theory, Yoneda extensions, and radicals of finite-dimensional algebras. I checked the candidate `extension-criterion-proof.md`, the necessary Bongartz source passages, and the explicit test pair in the cited note. Operational boot documents were read as required; canonical status summaries and inherited audit labels were not used as mathematical evidence. No previous audit was used.

## 1. Construction and functorial recovery

The hypotheses are sufficient. Indecomposable means nonzero indecomposable. Each of the indecomposable finite-dimensional endpoints has a finite-dimensional local endomorphism ring. Algebraic closure gives R/rad R = k and S/rad S = k, with the identifications induced by scalar endomorphisms.

An extension of V by U splits over k. Relative to such a splitting, its action has diagonal entries u and v and an off-diagonal k-linear derivation z. Changing the splitting changes z by an inner derivation. Thus representatives z_i exist with the claimed orientation after passing from right A-modules to left A^op-modules. The equation at 1 gives z_i(1)=0 in every characteristic, so the block action is unital as well as multiplicative.

For a Kronecker morphism (x,y), the diagonal block map commutes with the action precisely by y phi_i = phi_i' x. The functor respects composition and identities. It is faithful because U and V are nonzero. Exactness follows vertex by vertex from tensoring vector spaces over k, followed by their direct sum. The designated extension has the stated Yoneda class.

For every map h:F(W)→F(W'), the composite from U⊗Y to V⊗X' vanishes by Hom(U,V)=0. Therefore restriction and quotient maps exist and are canonical for these displayed extensions. Reducing their endpoint coefficients modulo the radicals gives maps y:Y→Y' and x:X→X'. Yoneda naturality places both sides of the compatibility equation in Ext^1(V⊗X,U⊗Y'). Reduction modulo E_rad then gives exactly the candidate's equation. Linear independence of the classes of the e_i implies all Kronecker identities.

This construction works on every Hom space, not only endomorphism rings. Restrictions, induced quotient maps, and the scalar residue maps respect identities and composition. It consequently sends an isomorphism and its inverse to inverse Kronecker morphisms. On endomorphism rings, rho_W is a unital algebra homomorphism and rho_W F = id; in particular it is surjective. No unproved fullness assertion is involved in this step.

## 2. Nilpotent kernel and indecomposability

Let I = ker rho_W, and take positive integers p,q with (rad R)^p = 0 and (rad S)^q = 0. An element of I has restriction in rad R⊗End(Y) and quotient map in rad S⊗End(X). A product of q arbitrary elements of I therefore induces zero on V⊗X, so its image lies in U⊗Y. A further product of p arbitrary elements of I kills this submodule. Hence

I^(p+q) = 0.

The order of composition is harmless: in a product h_(p+q)…h_1, use h_q…h_1 to put the image in the submodule and the remaining p factors to kill it. This proves nilpotence of the ideal, not merely nilpotence of each of its elements. It does not assume the individual off-diagonal blocks are A-linear.

If W is indecomposable, End(W) is local. A nilpotent ideal is contained in the Jacobson radical, and units lift across such an ideal. Since End(F(W))/I ≅ End(W), the ring End(F(W)) is local. Thus F(W) is indecomposable. The earlier recovery on arbitrary Hom spaces proves reflection of all isomorphism classes. These arguments establish the claimed representation embedding.

## 3. Fullness

Necessity follows by applying full faithfulness to the two different Kronecker simples: their endomorphism rings are k and both cross-Hom spaces vanish. Their images are V and U. Thus fullness forces both endpoints to be bricks and forces Hom(V,U)=0 in addition to the initial Hom(U,V)=0.

Conversely, for mutually Hom-orthogonal bricks, any h has scalar endpoint maps, and recovery gives a Kronecker morphism (x,y). The difference h−F(x,y) vanishes on the designated submodule and on the quotient. It factors A-linearly as

F(W) → V⊗X → U⊗Y' → F(W').

The middle map is zero by Hom(V,U)=0. This proves fullness without a condition on the remaining extension classes. The criterion applies for every permitted r, not only r≥2.

## 4. Field, length, and parameter scope

There is no characteristic restriction. Algebraic closure supplies scalar residue division rings and an infinite set of distinct parameters. The same proof of the embedding works over any field for which these particular endpoints have residue endomorphism fields equal to k, but no such enlargement is needed or asserted.

The composition-length formula follows directly from the exact sequence:

length F(X,Y;phi_i) = dim(X) length(V) + dim(Y) length(U).

It is valid for nonbasic A. The vector-space dimension instead equals dim(X) dim_k(V) + dim(Y) dim_k(U); it equals composition length when A is basic under the stated algebraic-closure assumption. The candidate distinguishes these facts correctly.

The composite is mod k[t] → rep K_2 → rep K_r → mod A. The first arrow sends (Z,T) to (Z,Z;id,T), and the second adds zero arrows. Both are exact and fully faithful. The identity-arrow equation forces the two components of a morphism to agree, leaving exactly the intertwiners of T. For J_n(lambda), the endomorphism algebra is the stated local truncated polynomial algebra. Different lambda have different minimal polynomials and therefore give nonisomorphic source modules; F reflects this distinction. The resulting action matrices are affine in lambda and the length is n(length U + length V).

The resulting lengths form an arithmetic progression. The candidate correctly makes no no-gap inference from them.

## 5. Exact source match and dependency boundary

The source is Klaus Bongartz, *Representation embeddings and the second Brauer-Thrall conjecture*, [arXiv:1611.02017v5](https://arxiv.org/abs/1611.02017v5). The public version record and source identity agree; v5 is the revision dated 27 May 2023. The local TeX is `references/items/arxiv/1611.02017v5/source/arxiv-source.tex`.

Relevant local locators are:

- Lines 54–67: field, handedness, and representation-embedding conventions.
- Lines 429–451: derivations, extension classes, and the block functor.
- Lines 456–519: Theorem 3 and the complete embedding/fullness argument.
- Lines 521–529: the explicit affine bimodule action; the proof closes at line 556.
- Lines 152–162: the elementary loop-to-Kronecker functor used for the affine conclusion.

The proof performs direct matrix reduction, then uses nilpotence and idempotents. It cites no deeper theorem on this branch. The loop-to-Kronecker construction is explicit. No later universal representation-embedding theorem is needed. The source's reference to “section 2.1” for the latter construction points to material actually located in §2.2; this source cross-reference slip does not affect the candidate's explicit construction.

For completeness, Bongartz's radical J of the R–S bimodule E agrees with the candidate's E_rad. Set Lambda = R⊗S^op and

N = (rad R)⊗S^op + R⊗rad(S^op).

The two summand ideals commute and N^(p+q−1)=0; moreover Lambda/N ≅ k. Thus N = rad Lambda. For the finite-dimensional Lambda-module E, its module radical is (rad Lambda)E = (rad R)E + E(rad S). Consequently the candidate uses precisely the source hypothesis, not a stronger or weaker substitute.

## 6. The specified nonscalar-endpoint test

I checked the quiver and radical-square-zero presentation at lines 13–17 of the cited note, and the test at lines 156–183. I did not use the note's minimality or brick-finiteness claims as prerequisites.

For U=S_b and the specified V, both cross-Hom spaces vanish because V_b=0. Write V_x with top first and radical second. Commuting with c→x and e→x, both inclusions into the radical coordinate, forces an endomorphism at x to preserve that coordinate. Commuting with x→f forces its top diagonal entry to equal the scalar at f. Since e→f is the identity, this scalar equals the radical diagonal entry and the scalars at e and c. Thus every endomorphism is a scalar identity plus a multiple of the map from the top coordinate of V_x to its radical coordinate. This latter map squares to zero. Hence End(V) is the dual-number algebra, including in characteristic two, and V is indecomposable of length five.

The projective cover P_c⊕P_e⊕P_x has length nine. Its kernel is S_b^2⊕S_x⊕S_f. Since Hom(P_c⊕P_e⊕P_x,S_b)=0, applying Hom(−,S_b) gives Ext^1(V,S_b)=k^2. The radical endomorphism of V is zero on its top. Every lift to the projective cover therefore has image in the radical of the cover and kills that radical because J(A)^2=0. The kernel of the cover is inside the radical, so the induced map on the kernel, and hence on Ext^1(V,S_b), is zero. The endpoint-radical action is therefore trivial. This verifies all inputs for the asserted length-6n families by direct reasoning.

## 7. Actionable disposition

No repair is necessary for mathematical validity. Two optional precision edits are to give the complete source span as lines 426–556 and to display the order mod k[t] → rep K_2 → rep K_r → mod A in the family paragraph. The statement that E_rad is the bimodule radical can be supported by the short Lambda argument above if an exact source-hypothesis match is useful in a durable record.

The conditional theorem is already attributed. Universal detection remains outside this audit and is not established by its positive verdict. This audit created only this scratch report; it changed no candidate or canonical file and produced no data/ output.

Durable proof: [2026-09-09-091934-extension-embeddings-with-nonscalar-endpoints.md](2026-09-09-091934-extension-embeddings-with-nonscalar-endpoints.md). The candidate received the optional terminology and citation refinements described above; the mathematical argument is unchanged.
