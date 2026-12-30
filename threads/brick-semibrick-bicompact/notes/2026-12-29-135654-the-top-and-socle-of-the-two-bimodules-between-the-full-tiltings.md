# The two Hom bimodules of the full tiltings at a stage

Date: 2026-12-29T13:56:54+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Use the notation of the [shifted simple bounds](2026-12-29-134258-morphisms-between-exact-simples-of-the-shifted-interval.md), the
[two tilting faces](2026-12-16-133602-the-two-tilting-faces-detected-by-induction-at-a-stage.md)
and [their approximations](2026-12-29-124702-exact-approximations-between-the-two-tilting-faces.md).
Write X=⊕X_i and Y=⊕Y_s for the lower and upper faces, respectively,
and

    L=X⊕(⊕W_s),    H=Y⊕(⊕Z_i),    Γ=End_B(L),    Λ=End_B(H).

These are the full classical tiltings and their endomorphism
algebras with multiplication by composition. Denote k-duality
by D. Take the active indices i,s with L_i≄U_i and R_s≄T_s.
Use the H₋-socle L_i of U_i and H₊-top R_s of T_s. The shifted
indices are those where L_i=Q_i[−1] or R_s=K_s[1], respectively.

## Top and socle

Consider the Γ-Λ bimodule M=Hom_B(H,L) and Λ-Γ bimodule
M'=Hom_B(L,H). The top and socle are taken on both sides,
by quotienting by the sum of the two radical products, or taking
the common annihilator of the two radicals.

* The top of M is supported on active X_i,Y_s and its (i,s)
  component is dual to Hom_D(L_i[1],R_s), using derived Hom.
* The socle of M' is supported on shifted Y_s,X_i and its
  (s,i) component is Hom_B(τQ_i,K_s).

Consequently on every shifted pair, for d=|Q_i|, e=|K_s|,
x=|U_i|, y=|T_s|, using ordinary B-dimension,

    dim top(M)_{is} ≤ min((d+x)/y,(e+y)/x),
    dim soc(M')_{si} ≥ c d e,

with a single positive constant c at all sufficiently late stages.
In particular the first bound is o(max(d,e)). Indeed one of
x≤y and y≤x holds, and x,y both tend to infinity.

For the first assertion, view L in H₊ and H as the projective
generator of that heart. The right top of M is the sum over
the simples B' of H₊ of the vector spaces D Hom(L,B'). Maps
to U_i or to common simples T_s vanish by L∈J. Every remaining
B'=R_s lies in 𝒟 and thus in H₋[1]. Hence the left top of this
right top reads off the dual of the socle of R_s in H₋[1], by
its projective generator L. There are no maps from T_t[1] into
R_s since both T_t and R_s lie in H₊, and no maps from U_j[1]
for the same reason. This leaves exactly the claimed components.
Apply the bounds on shifted simple objects for the first dimension
estimate.

For the second assertion use the ordinary H⁰ of the top in H₋[1]
and the ordinary H⁻¹ of the socle in H₊ of its injective
cogenerator τH[1]. Thus

    L/(rad Γ)L=⊕ Q_i,      ann_{τH}(rad Λ)=⊕ K_s,

with both sums restricted to shifted indices. The mechanism is
the [two-sided socle calculation](2026-12-16-171203-the-two-sided-socle-in-chambers-approaching-a-strict-cut.md).
In particular a map L→H annihilated on the right factors through
the Q_i, and translation identifies Hom(Q_i,H) with Hom(τQ_i,τH).
Here maps out of Q_i through projectives and into τH through
injectives vanish by Hom(Q_i,B)=0 and Hom(DB,τH)=0. Thus left
annihilation amounts to the indicated translated map landing
in the displayed sum of K_s.

The dimension lower bound follows by the same fixed elementary pair
argument as in the cited socle calculation. The lower sequence is J,
and the upper sequence is obtained from the opposite lower sequence
D G. Both are cofinal on their respective sides. For a fixed
elementary pair P,U at the original cut and nonzero h:τP→U there
are joint surjections from Q_i onto at least c₁d copies of P and
joint embeddings of at least c₂e copies of U into K_s, by the
uniform simultaneous estimates in that calculation and their dual.
For every pair of component maps a:Q_i→P and b:U→K_s the maps
b h (τa) are independent. Indeed the tensor map P⊗D U→F/B
corresponding to h, precomposed with a⊗D b, gives independent
bimodule maps by joint surjectivity. The connecting map remains
injective since Hom(Q_i,F)=0. The translates of the resulting
classes are the displayed maps by naturality.

## A bound before one of the two radical quotients

Choose a shifted i minimal among shifted indices for the order
j→k if N_kj>0. Then for any shifted s,

    x dim Ext¹_B(X_i,K_s) ≤ e+y.

Indeed [K_s:L_i] in H₋ equals (A D')_{is}. Each strict predecessor
j of i is ordinary, with L_j in degree zero. The stage coordinates
of L_j therefore give |U_j|≥Σ_k N_kj |U_k|. Induction upwards from
i using A=I+N+N²+⋯ gives |U_j|≥A_ij x for every j. Consequently

    x (A D')_{is} ≤ Σ_j |U_j| D'_{js} ≤ e+y.

Dually a minimal shifted s in the M-order on the positive indices
gives y dim Hom_B(Y_s,Q_i)≤d+x. In this sentence M denotes the
nilpotent matrix of the upper face.

## When a shifted index is a sink

For a shifted i which is a sink of the same N-order, End_B(X)
has a central subspace of dimension at least c d x, annihilated
on both sides by its radical. This assertion concerns the partial
tilting, without the omitted W_s.

Indeed the simple socle in H₋ gives an embedding U_i→τX_i there
by the injective hull property. It is an ordinary embedding by
cohomology. The spaces Hom(U_i,τX_j) have dimensions A_ji=δ_ji
at a sink. Therefore every radical map among the X-summands
annihilates this embedding on translating. At j=i use nilpotence
on the one-dimensional Hom. As before each map τQ_i→U_i gives
a map Q_i→X_i after composing the embedding and translating back.
Compose with the top quotient X_i→Q_i. The resulting endomorphisms
in the diagonal corner are killed on the right by the full lower
radical and on the left by the radical among the X-summands.
They are therefore central in End_B(X), with the asserted lower
bound from the same tensor argument using U_i in place of K_s.
No bound on the center of this partial endomorphism algebra has
been assumed.
