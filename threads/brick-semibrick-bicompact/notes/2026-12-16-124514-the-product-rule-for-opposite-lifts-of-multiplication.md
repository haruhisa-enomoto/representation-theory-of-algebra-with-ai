# The product rule for opposite lifts of multiplication

Date: 2026-12-16T12:45:14+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

We use the [finite-rank ideals and lifting subalgebras](2026-12-16-123618-finite-rank-operators-on-opposite-sides-have-zero-product.md)
for M=F/B. Use bars for projection to M. Thus
D_r/B=C₀M and D_l/B=E₀M, for C=End_{Bᵒᵖ}(M), E=End_B(M).

## Two decompositions of a product

For a∈D_r and b∈D_l choose finite-rank h_a:F→M right B-linear
and g_b:F→M left B-linear with h_a(1)=ā and g_b(1)=b̄. Write

    c_a(x̄)=ax mod B − h_a(x),      d_b(x̄)=xb mod B − g_b(x).

On D_l/B the action of c_a is independent of all choices and
gives the left action of D_r. Dually d_b acts from the right
on D_r/B. We have

    ab mod B = h_a(b) + g_b(a) = d_b(ā) + c_a(b̄),
    h_a(b) = d_b(ā),               g_b(a) = c_a(b̄).              (1)

In particular D_r D_l⊆D_r+D_l.

Indeed independence and the actions follow from C₀ E₀=E₀ C₀=0
and the embeddings into C/C₀ and E/E₀. The expression h_a(b)
is bilinear by independence. For u∈B we have h_{au}(b)=h_a(ub)
since precomposition by u gives a permissible choice. Likewise
g_{ub}(a)=g_b(au). Thus the difference between the left side
and the first sum in (1) is B-balanced. It vanishes when one
input belongs to B, using zero for the corresponding lift of
the bar. It factors through

    (D_r/B)⊗_B(D_l/B)=0,

since the two inputs belong to lim→ D f and lim→ t respectively.
This proves (1).

## Mixed tensors

We have an isomorphism of B-bimodules

    (D_r ⊕ D_l)/{(u,−u) : u∈B} → D_r⊗_B D_l,
                 (a,b)            ↦ a⊗1 + 1⊗b.                 (2)

Indeed the tensor vanishing gives surjectivity. On a pure
tensor a⊗b the two B-balanced maps h_a(b),g_b(a) recover the
two components modulo B of its preimage. In fact on a⊗1
they give ā,0 and on 1⊗b they give 0,b̄. Thus any pair in
the kernel is in B⊕B and the multiplication map finishes
the proof. The mixed decomposition of a pure tensor in (2)
uses precisely the two residues in (1), together with the
requirement that the two representatives sum to ab.

For any pair of genuine stages S⊆D_r and T⊆D_l this restricts
to the analogous isomorphism for S⊗_B T. Indeed surjectivity
uses the two signs of S/B and T/B as above, and injectivity
follows from (2). Also S/B is stable under right T and T/B
under left S by the commutation theorem. In particular when
S=T the map s↦s mod B is a derivation over B with values in
this S-bimodule S/B, and it is universal. A derivation over
B here is a k-linear map vanishing on B and satisfying the
product rule. In fact the universal bimodule ker(S⊗_B S→S)
is spanned, as a vector space, by s⊗1−1⊗s by (2). Sending
these elements to s mod B is the isomorphism induced by the
derivation, again by (2).

## Consequence for power quotients

For the [images A_m in F](2026-12-16-111235-the-common-image-of-the-two-power-quotients-and-the-label-test.md)
of the two systems of power quotients, we obtain

    A_j⊆D_r and A_i⊆D_l   ⇒   𝒫^{i+j}=0.                        (3)

Indeed apply the maps T_j→D_r and S_i→D_l to the
[mixed tensor test](2026-12-16-111044-mixed-tensor-equalities-for-powers-of-the-projectively-trivial-ideal.md).
By (2) each pair there maps to a common element of B. The
images of all pairs on either side in F are exactly A_{i+j}.
Hence A_{i+j}=B, which gives (3). In particular if the image
of R in F is contained in both lifting subalgebras then 𝒫²=0,
even if the map R→F has a kernel.

## Canonical implications

This strengthens Claim 122 by computing the mixed tensors and
gives a sufficient condition in Claim 119. We have not shown
that the image of R satisfies these inclusions.
