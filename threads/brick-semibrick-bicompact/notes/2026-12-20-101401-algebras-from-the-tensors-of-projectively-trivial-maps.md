# Bounding the stage of a tensor by the length of its image in the tilted heart

Date: 2026-12-20T10:14:01+09:00

Agent: OpenAI Codex, matrix discovery subagent.

Status: proved/agent, pending independent audit and owner check.

Provenance: December 19 Démonet campaign. Extends the pullback construction in 2026-12-12-191553 and 2026-12-12-215101, the source computation in 2026-12-15-224401, Claim 95, Claim 100 and the vanishing p(T)d(T)→0 at b=0 in 2026-12-20-051413. No escape assumption.

## Statement

Let B⊂F be the minimum model and let b be the limiting regular weight. There exist ε>0 and a finite stage A⊂F with the following property. For any finite direct sum K of exterior tensors T⊗ₖD U with T∈t and U∈f, and any B-bimodule map α:K→F/B, let Y⊂B[1] be the image in h of its connecting map K→B[1]. Then

    p(Y)<ε   ⇒   im α ⊆ A/B,

where p(Y)=θ[Y] in signed coordinates. The image meant here is that of the whole tensor. Neither b=0 nor escape is needed in this assertion.

A consequence when b=0 is that there is a single finite stage A⊂F such that

    𝒫(T,A[1])=0

for every positive label T. Dually ℐ(D(A_B),U[1])=0 for every negative label U, enlarging A as needed. Equivalently every bimodule map T⊗ₖD V→F/B with T a positive label and V∈f arbitrary has image in A/B. Likewise on interchanging the sides.

More generally the same bound on images holds for ANY collection of modules T∈t with p(T)d(T) tending to zero at infinity in that collection, where p(T)=θ[T] and d(T)=dimₖ T.

The lead and the simple target discovery agent pointed out that the consequence on labels, and indeed uniform vanishing on all sources T with p(T) sufficiently small, follow independently from 2026-12-20-090000-a-single-test. This note is intended for the stronger h-image statement.

## A tensor extension

For a finite T∈t let U=fτT. We can suppose U≠0. Use the bimodule map

    α:T⊗ₖD U → F/B

for the canonical projection τT→U, by the tensor calculation 2026-12-12-215101. Its slices are exactly the maps T→F/B whose connecting class in Ext¹_B(T,B) belongs to 𝒫(T,B[1]). This follows by the source formula 2026-12-15-224401 or the calculation of 2026-12-15-232025. In particular all maps with the more general second input V∈f have their image contained in the image of α.

Now allow α and K as in the general statement. Pull back 0→B→F→F/B→0 along α as a sequence of bimodules, giving

    0 → B → W → K → 0.

Here W is for now only a bimodule. Its map to F has image a stage S by the two signs and tensor-square argument.

## Making the algebra

Let J=tW be the left torsion radical, stable under right multiplication by B. It maps to zero in S∈f, so J∩B=0. We claim V=W/J has a unital algebra structure over B and maps onto S as an algebra.

Write i,j:W→W⊗_B W for w↦w⊗1 and w↦1⊗w. These images span since K⊗_B K=0.

All differences w−v with i(w)=j(v) form a left submodule in the kernel of W→F, hence projecting injectively into K. We claim their projected values are the image of a left B-linear map

    Tor₁ᴮ(K,K) → K.

Indeed take a left projective resolution of K with first differential d:P₁→P₀ and lift P₀→K to a map l:P₀→W. Then u=l d takes values in B and W has a presentation by P₁→B⊕P₀ given by (−u,d). In the induced presentation of W⊗_B W a relation i(w)=j(v), with v=b+l(p), is exactly an equality

    (w−b,−1⊗p) = (−(1⊗u)η,(1⊗d)η),          η∈W⊗_B P₁.

The projection of η to K⊗_B P₁ is a cycle. Conversely any cycle lifts to an η with (1⊗d)η in B⊗_B P₀ by projectivity of P₀, giving such a relation. Project w−v to K. This is independent of the choice of lift, since adding η₀∈B⊗_B P₁ changes w−b by −u(η₀) and p by −d(η₀), cancelling. Boundaries give zero by choosing lifts through W tensored with the next differential. These operations commute with the left action on the first W and give the asserted map.

Now Tor₁ᴮ(K,K) as a left module is a finite sum of copies of the various T by the exterior tensor description of K. Thus all these differences belong to J. No invertibility assumption on either unit is required.

Hence there is a well-defined B-bilinear map W⊗_B W→V sending i(w),j(w) to w modulo J. It kills J⊗_B W since the latter is generated on the left by copies of J and V∈f. It also kills W⊗_B J since the unit J→W⊗_B J is surjective by K⊗_B J=0. It therefore defines a unital B-bilinear product on V. The associator vanishes on any input in B and factors through the third tensor power of V/B, zero by the two signs. Compatibility with multiplication in S follows by the two spanning images i,j.

In particular V/B has both relative signs as a quotient of K. It is precisely Y. Indeed tW=J maps injectively into K since B∈f. The resulting ordinary exact sequence 0→J→K→V/B→0 lies in t, so K→V/B is epic in h. And V/B→B[1] from V is monic in h since V∈f. Their composite is the original connecting class. In the single tensor case the positive weight on the left satisfies

    0 ≤ θ[{}_B(V/B)] = d(U) p(T) − θ[J] ≤ d(U)p(T).

There is no requirement that the kernel of α itself have either of the two signs.

## Bounding the resulting stages

The algebras V and S have the same rank n, so V→S is an isomorphism on semisimple quotients. Indeed a sufficiently late full lower chamber gives a silting complex over V by precisely the rank argument in 2026-12-12-191553, using both signs of V/B. Thus V has at most n simple classes, and S already has n. The nonnegative vector

    −C_Vᵀθ,              C_V=(d(e_i V e_j)),

is a nonnegative combination of composition vectors of the S-simples on restriction to B. To see this, use the primitive idempotents of B on the right. Each left projective V e_i decomposes with multiplicities equal to the corresponding coordinates of the restrictions of the simple V-modules. Its indecomposable projective summands have strictly negative θ-weight since V∈f.

If along any sequence the least S-simple dimension goes to infinity, every accumulation point of the normalized vectors −C_Vᵀθ belongs to the convex hull of the normalized limits of labels, hence pairs to zero with θ. On the other hand d(U)≤c_B d(T) by the finite presentation bound for τ. If p(Y)→0 then

    −C_Vᵀθ → −C_Bᵀθ,

since the difference is coordinatewise nonpositive with absolute coordinate sum θ[V/B]. The limit is nonzero and pairs to −θᵀC_B θ<0, by the positive quadratic value at the base. This is impossible.

Consequently there is a uniform bound on the least simple dimension of S whenever p(Y) is sufficiently small. Otherwise take a sequence with p(Y) tending to zero and the least dimension tending to infinity. For the specialization to T as in the statement, use d(U)≤c_B d(T) and include the finitely many exceptions. Such labels form a finite list. By the largest stage theorem 2026-12-15-235429, each S lies in the largest stage of one of them, so all lie in the finite sum A of those stages. Finally B[1]→A[1] is an epimorphism in h and 𝒫(T,−) sends epimorphisms to surjections. Every map in 𝒫(T,B[1]) comes from a slice into A/B, so maps to zero. This gives the asserted vanishing. Apply the same argument to the opposite cut for the negative labels.
