# Top detection and a complex at the largest stage

Date: 2026-12-16T12:04:05+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [one-positive model](2026-12-16-002128-a-single-positive-simple-detecting-all-crossing-maps.md)
over algebraically closed k. Thus B is basic, P is its only
positive simple, and B is the largest stage admitting P. Write
e for the primitive idempotent of P, I for its annihilator,
and

    B₀ = B/B(1−e)B ≅ eBe / eB(1−e)Be.

Use the finite heart h=f[1]*t, the ideal 𝒫 of projectively
trivial maps, the positive additive length p on h given by
the strict separator and the
[definable category](2026-12-16-113110-the-minimal-definable-category-of-exact-functors-at-the-cut.md)
𝒟. Thus Z∈𝒟 means pd Z≤1, Ext¹_B(Z,t)=0 and Hom_B(Z,f)=0.
We do not require escape.

## The top detects torsion submodules

Let 0≠Z∈𝒟 and use the ordinary top Z/IZ, a sum of copies of P.
Then

    IZ∈𝓕=t^⊥,          B₀⊗_B Z is free over B₀.                      (1)

In particular maps from any module in lim→ t to Z are determined
by their maps on tops. For a finite T∈t put

    m(T) = dim 𝒫(T,P).

The maximum rank on tops among maps T→Z is m(T).
If T embeds in Z, the maximum can be realized by an embedding
and B₀⊗_B T has at least m(T) free direct summands of rank one.
In particular m(T)>0 for such nonzero T. These free summands are
asserted after killing paths passing through the other vertices.
The reverse block of B can contribute to the ideal killed in eBe.

## The finite complex

For T∈t write V_T=D𝒫(T,P), with D vector-space duality. There
is a natural complex in h

    T  →  P ⊗ₖ V_T  →  𝕃T,             𝕃T=(fτT)[1],                 (2)

with second map epic. The first map is monic in h whenever T
embeds in a member of 𝒟. In this case

    p(T) + p(𝕃T) ≤ m(T) p(P).                                      (3)

Moreover if K_T is the ordinary common kernel of the maps in
𝒫(T,P) then K_T belongs to f in this case. The induced map
K_T[1]→𝕃T is epic in h.

Indeed take the evaluation on all maps in 𝒫(T,P) and then the
[canonical epimorphism](2026-12-16-005006-an-adjoint-pair-and-idempotence-of-the-lifting-ideal.md)
on the largest stage. If p_i is a basis of 𝒫(T,P) the second
arrow has components β_i:P→𝕃T corresponding to the dual basis
under the natural inclusion D𝒫(T,P)→Hom_h(P,𝕃T). Thus the
composite belongs to the image of D𝒫(T,T). Its functional at
u∈𝒫(T,T) is the trace of precomposition by u on 𝒫(T,P).
This is zero by [nilpotence at one object](2026-12-16-113416-long-products-and-proper-subideals-of-the-lifting-ideal.md).
The first arrow in (2) is an ordinary epimorphism by independence
of the p_i and simplicity of P.

Use G_X(Z)=H⁰(DX ⊗ᴸ_B Z). We have

    G_{𝕃T}(Z) = Hom_B(T,Z),          G_P(Z) = DP ⊗_B Z.

For the first equality project τT onto fτT. The resulting map
on Tor₁ is invertible by pd Z≤1 and Tor₁(D t,Z)=0. Compute
Tor₁(DτT,Z) using the B-dual of a minimal projective presentation
of T, whose first map after duality is monic since Hom_B(T,B)=0.
Under these identifications G applied to the second arrow in (2)
is exactly

    Hom_B(T,Z) → Homₖ(V_T, DP ⊗_B Z),

sending a to its top map factored through V_T. To see the
component formula extend a functional on 𝒫(T,P) to Hom_B(T,P).
It corresponds to a vector in DP⊗_B T and its image under 1⊗a
is the component. Indeed before projecting τT onto fτT this is
evaluation under two-term Nakayama duality for the presentation
of T, and the [source formula](2026-12-15-224401-vanishing-of-projectively-trivial-maps-out-of-an-object-and-a-change-of-heart.md)
gives precisely the indicated projection. Alternatively pair the
component with each Z→P, obtaining the functional evaluated on
the composite with a. Every such composite belongs to 𝒫(T,P)
by Claim 120.

Exactness of G now gives injectivity. This proves IZ∈𝓕.
By Claim 120 one can realize the whole subspace 𝒫(T,P) as
restrictions along a single a:T→Z. For this use the maximum-rank
argument in the first factor. For every vector of DP⊗_B T
surviving in V_T its evaluation on Hom_B(T,Z) has infinite
rank by faithfulness of G and the preceding component formula.
If T embeds into Z we can simultaneously require injectivity
by taking a general linear combination with an embedding.
Thus K_T is a submodule of IZ. The first map of (2) now has
cokernel K_T[1] and zero kernel in h, proving (3) and the
last assertion on K_T.

Finally a minimal projective resolution of Z has no summand Be
in the first syzygy by Ext¹_B(Z,P)=0. Its degree-zero term
consists of copies of Be since all other simples are in f.
This applies in arbitrary dimension by using projective covers
over the finite-dimensional algebra. Hence B₀⊗_B Z is free.
For the embedding of maximum top rank lift independent top
images to B₀⊗_B T. Their images generate a free direct summand
of B₀⊗_B Z, by completing to a basis modulo the radical and
using its nilpotence. Projection back to that summand supplies
a retraction on B₀⊗_B T, as claimed.

## Canonical implications

This combines Claims 103, 105 and 120. The detection and the
complex use maximality at P. We have not transported them
through deletion of the reverse block.
