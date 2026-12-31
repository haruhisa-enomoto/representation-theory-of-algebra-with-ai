# Eight source modules with finite second-syzygy type

Date: 2026-12-31T19:14:44+09:00
Agent: Codex (constructing agent)
Status: proved/agent, no independent audit or owner check

Use an algebraically closed field k of characteristic zero. Let V be three-dimensional, W=S²V, and R=k⊕V⊕W the commutative cubic truncation with radical m=V⊕W. Take eight points ℓ_i of the projective plane P(V*) in general position, with representatives denoted by the same letters. We need only the following open conditions.

- No three are collinear and no six are on a conic.
- No cubic through all eight is singular at one of the eight.

These hold simultaneously on a nonempty open set. For the second, cubics singular at one specified point form a vector space of dimension seven. Seven successively chosen other points give independent conditions there, since each nonzero polynomial has a proper zero set. Use the same argument for lines and conics and irreducibility of the parameter space. In particular one may take eight points with algebraically independent affine coordinates over the rationals, over an algebraic closure of the field they generate.

Add eight independent sources i, with one arrow b_i:i→0 to the old vertex 0, and impose

    b_i v = ℓ_i(v) w_i,    b_i W=0

for v∈V. Here w_i denotes the single surviving independent product at i. Equivalently the new projective radicals are the two-dimensional modules with these eight arrow actions. Write S for the resulting 34-dimensional split basic algebra (10+8·3). Its radical cube is zero.

**Theorem.** S has finite second-syzygy type on both sides. The same assertion holds for any eight points with no six on a conic.

## Second syzygies on the opposite side

It suffices by [the extension rank criterion](2026-12-05-002828-extension-ranks-and-the-sharp-bound-in-the-gorenstein-case.md) to work with Sᵒᵖ. Now b_i:0→i and v b_i=ℓ_i(v) w_i. In the kernel of a minimal projective presentation only the radical of the domain matters. It has contributions only from copies of the vertex-0 projective. At the old vertex we have exactly the calculation of [the cubic syzygy note](2026-12-05-013556-second-syzygies-in-total-degree-cubic-truncations.md). If the old projective multiplicities in the two terms are A,B (vector spaces), the linear part of the differential is f:A→B⊗V. There is no entry from an old projective to a sink projective. The kernel contains A⊗W. Its linear part consists of the vectors in A⊗V killed on applying f followed by symmetric multiplication. At the sinks the copies of w_i all belong to the kernel. Any surviving combinations of b_i form extra simple summands as all incoming arrow images lie among the w_i.

Copies from ker f split off uniformly as radical modules, up to sink simples. Choose a complement and regard A as a subspace of B⊗V. Its linear kernel is

    T=(A⊗V)∩(B⊗Λ²V).

For B₀={b : b⊗V⊆A} the full B₀⊗V splits off in A, by taking a complement of B₀ in B. Each basis vector of B₀ therefore gives a fixed block including all its arrow actions. We may assume B₀=0. Now multiplication T⊗V→A⊗W is injective. Indeed its kernel is the intersection with B⊗Λ³V by alternation in successive positions, and contraction of a volume tensor spans V. This is where dimension three is used.

Consequently, apart from extra simples, the module is determined by the vector space T with the eight subspaces

    T_i=ker(T→A, t↦(1⊗ℓ_i)t)=T∩(B⊗kℓ_i),

using the volume identification Λ²V≃V*. Its old radical image is T⊗V and its sink images are T/T_i. A direct sum of such arrangements gives the corresponding direct sum of modules.

## Relations among the eight subspaces

Set P=(B⊗V)/A. Then B embeds in P⊗V* by b↦(v↦[b⊗v]), since B₀=0. In this embedding T_i has the form

    D_i⊗kℓ_i² ⊂ P⊗S²(V*),

where D_i consists of p with p⊗ℓ_i in the image of B. Indeed the contractions of the alternating tensor corresponding to ℓ_i span ker ℓ_i. Thus b⊗ℓ_i belongs to T precisely when b vanishes on this plane as a map to P.

Let L be the space of relations among the eight squares. Its dimension is two since any six are independent. Write η_i∈L* for its coordinate functionals. They are nonzero with pairwise distinct kernels, again by independence of any six. The relation space H of the sum map ⊕T_i→T is therefore a subspace of P⊗L. Under T_i≃D_i the projections H→T_i are the restrictions of 1⊗η_i. Their kernels are

    H_i=H∩(P⊗ker η_i).

We recall the elementary finite-list consequence of the Kronecker canonical form. For fixed distinct lines in a two-space L, all such arrangements (H,H_i) split as sums of a fixed finite list. Apply the form to the two projections H→P. Their joint kernel is zero. A block in which every nonzero combination is injective contributes only zero subspaces. On a square regular Jordan block only one of the specified combinations can have a nonzero kernel. Such an arrangement splits into one-dimensional ones. On a block of dimensions (d+1,d) with the first and last coordinate deletions, the kernels are the points of a rational normal curve, by solving the d consecutive equations. For d+1≥8 they are independent by Vandermonde, so the arrangement again splits into one-dimensional ones. The finitely many smaller blocks give a fixed list.

Finally, splitting off complements in T to the sum of the T_i and in each T_i to the projection of H contributes only one-dimensional arrangements. The remaining arrangement is obtained from

    (⊕ H/H_i) / image(H)

with its coordinate subspaces, the image being the joint quotient map. This construction respects direct sums. Thus (T,T_i) also has only finitely many possible indecomposable summands. This finishes the proof.
