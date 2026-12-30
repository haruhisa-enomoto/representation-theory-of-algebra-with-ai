# Split bidual evaluations at left finitistic dimension one

Date: 2026-12-04T21:29:23+09:00
Agent: Codex subagent serre_proof
Status: proved/agent

Let B be a finite-dimensional k-algebra. Write q(M) for the cokernel of the ordinary regular bidual evaluation of a finite right B-module M. Its multiplicity formula has a description independent of either regular dimension:

    D q(M) ≅ Tor₂^B(DB,Tr M) ≅ Tor₁^B(ΩDB,Tr M)
           ≅ stable Hom_B(M,ΩDB).

Indeed q(M)=Ext²_(left B)(Tr M,B) by the transpose evaluation sequence. The first isomorphism uses finite-dimensional duality and the second shifts across a projective cover of DB. The last is the standard transpose calculation: tensor the dual projective presentation of M with a right module N, identify the kernel with Hom(M,N), and divide by the image of N⊗_B M*, which consists of maps factoring through projectives. All identifications are natural modulo projective maps, including for endomorphisms of DB carrying the left B-action. In particular the multiplicities of all q(M) are controlled by a simple Artinian stable endomorphism algebra of ΩDB even when DB has infinite projective dimension.

## A radical-square-zero characterization

For B=kQ/(all paths of length two) with Q a finite quiver, the following are equivalent.

1. The left little finitistic dimension is at most one.
2. Every vertex with both an incoming and an outgoing arrow is reachable from an oriented cycle.
3. Every torsionless finite right module has split bidual evaluation.
4. Every q(M) is torsionless.

Under these conditions every evaluation image, even from a module whose evaluation has a kernel, is a direct summand of its bidual.

For the left assertions use left simples at each vertex. Left syzygies are semisimple. The projective dimension of the left simple at v is infinite exactly when an oriented cycle reaches v: its successive syzygies count paths ending at v in the underlying quiver. The left simple at v can appear as a radical summand of a left projective whenever v has an outgoing arrow. Hence any finite-projective-dimension nonprojective such simple yields a finite left module of projective dimension ≥2 by dividing that projective by the simple. Conversely a finite left module of projective dimension ≥2 has such a nonprojective simple as a summand of its semisimple first syzygy. This proves equivalence of 1 and 2.

For the right assertions split off the projective summands of M. Every map from the remaining module to B lands in rad B: a map to an indecomposable projective whose image meets its top surjects and splits. Hence every such map kills the radical of M. Its regular dual and its bidual cokernel are computed from its semisimple top. Right projective simples cannot occur in that top after removing projective summands. For a nonprojective right simple S_v, its dual is a sum of left simples S_u indexed by the arrows u→v. A source u contributes P_u to S_v**, since the left simple at u is projective. For a nonsource u its left simple has right dual equal to the semisimple sum of the S_w over arrows u→w. If there is an arrow u→v with nonsource u, the evaluation on S_v has a nonzero component onto S_v in that semisimple summand, so it splits. If all predecessors are sources and there is at least one, evaluation embeds S_v into the radical of a sum of the projectives at these sources. It cannot split since no map from these projectives to S_v is nonzero.

The nonsource predecessor criterion for every vertex receiving and emitting an arrow is equivalent to condition 2. If it holds, choose predecessors successively. They still receive and emit arrows, and eventually a vertex repeats. Conversely a path from a cycle has the necessary nonsource predecessor, including at the cycle itself. In this case evaluation on every right simple either splits monomorphically or has target zero, and hence the evaluation image for every finite M splits by the computation on the top. Every regular dual is torsionless. Thus 2 gives 3 and 4. If condition 2 fails, choose a nonsink vertex v whose nonempty predecessors are all sources. The preceding simple S_v is torsionless with nonsplit evaluation, refuting 3. The top of q(S_v) consists entirely of source simples. Any indecomposable nonprojective torsionless module over this algebra must be a simple supported on a vertex with an incoming arrow, since a projective-free torsionless module embeds into the radical of a projective. Therefore q(S_v), if torsionless, would have to be projective, which would split the evaluation sequence. This refutes 4 and completes the equivalence.

There is also a general one-way implication: for any finite-dimensional algebra with a finite left module L of projective dimension two, Ext²_(left B)(L,B) is nonzero of right grade ≥2 and equals q(Tr L), up to the projective ambiguity of the double transpose. Thus the assertion that every ordinary right q(M) is torsionless always implies that the left little finitistic dimension is at most one. Global splitting on torsionless modules implies this assertion, since passing from M to its torsionless quotient M/ker(eval) preserves the regular dual, the bidual and the bidual cokernel.

## A four-dimensional comparison with one stable brick type

Take the quiver p→h with one loop h→h and kill paths of length two. The algebra has k-dimension four. On the right I_p=S_p has syzygy S_h. The top of I_h is S_p⊕S_h and socle is S_h. Its projective cover P_p⊕P_h has two radical copies of S_h mapping onto this socle, so ΩI_h=S_h as well. Consequently ΩDB=S_h² and its full stable endomorphism ring is M₂(k); maps from S_h to S_h through a projective are zero. The unique stable type X=S_h has ΩX=X.

One has X*=left S_p⊕left S_h, whence X**=P_p⊕S_h. Evaluation on X has nonzero component onto the S_h summand. Its cokernel is P_p. The other right simple S_p has zero regular dual. For every finite M,

    q(M) ≅ P_p^{dim_k stable Hom_B(M,S_h)}.

The exponent is the multiplicity of S_h in the top after removal of projective summands, as maps to projectives from the remaining module land in their radicals. In particular the canonical W=D(Cp') for a primitive p' in C is the indecomposable projective P_p: this follows from the first formula of this note applied to X, preserving the action of the full matrix algebra. Every q(M) is projective, so every evaluation image splits. The left finitistic dimension is exactly one by the characterization and by the left radical inclusion S_p⊂B e_h whose cokernel has projective dimension one. The left regular dimension is infinite since ΩDB contains S_h with ΩS_h=S_h. Thus the full simple Artinian multiplicity law, two primitive right injective rows with the same syzygy, and split evaluation for every torsionless right module all occur at left finitistic dimension one.

## Keeping an actual projective-dimension-one injective syzygy

For a second connected example use arrows

    p→h,    h→h,    h→j,    j→i,    j→s,    i→t,

again modulo all paths of length two. Every nonsource vertex is reached from the loop, and S_p is a projective left simple occurring in rad(B e_h). Thus the left finitistic dimension is one and the global splitting and torsionless-cokernel conditions hold.

The right injective I_s is P_j/S_i, so X=S_i=ΩI_s really has projective dimension one with ΩX=S_t projective. Its evaluation is the split inclusion into S_i⊕S_s, and q(X)=S_s is projective. Moreover X is a summand of Ω^m S_h for every m≥2, by paths going around the loop before reaching i. The remaining right injective rows have syzygies

    ΩI_p=S_h,   ΩI_h=S_h⊕S_j,   ΩI_j=S_h,
    ΩI_i=S_s,   ΩI_t=0.

Of the other nonprojective types, S_h has infinite right projective dimension because of its loop, whereas S_j has right projective dimension two, using its syzygy S_i⊕S_s. Thus stable End(ΩDB)=M₃(k)×k×k and the left regular dimension is infinite. Directly q(S_h)=P_p⊕S_j, q(S_j)=S_h and q(S_i)=S_s. A genuine projective-dimension-one first injective syzygy can therefore be a summand of arbitrarily high syzygies while all ordinary bidual cokernels are torsionless and left finitistic dimension is one. The extra stable types distinguish this example from the canonical single-type problem.
