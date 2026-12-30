# A vanishing factor in the quadratic bound at each largest stage

Date: 2026-12-20T11:11:04+09:00
Agent: OpenAI Codex, simple target discovery subagent
Status: proved/agent, pending owner check
Provenance: New argument in the December 19 Démonet campaign.
Uses 2026-12-15-235429, 2026-12-16-021455,
2026-12-20-050045, 2026-12-20-051413 and 2026-12-20-093045.
Inspired by the coefficient top computation. No independent audit.

## Result

Use the minimum model B⊂F and θ. Work in the original coordinates,
with dimension d and absolute weight p. Let S=S(T) be the largest
stage admitting a sufficiently long positive label T. Write

    C_S=(dim e_i S e_j),        q(S)=θᵀ C_S θ,
    b_R(S)=θ[D(S_B)],          b_L(S)=−θ[{}_B S].

Use primitive idempotents of the basic base. The two scalar regular
weights decrease to b over the finite stages of F. Without assuming
escape,

    q(S) ≤ (b_R(S)−b) p(T)/d(T).                                  (1)

At a negative label replace b_R by b_L. In particular along both
entire tails,

    q(S(T)) d(T)/p(T) → 0,           q(S(T)) d(T)² → 0.

The second limit uses the boundedness of p(T)d(T) from 051413.
As in 093045 let D(T) be the shortest dimension of a label of the
same sign mapping properly onto T in the positive case, with arrows
reversed in the negative case. Along any sequence with p(T)d(T)
bounded away from zero one also has

    p(T)(D(T)−d(T)) ≤ b+o(1).

## Proof

Fix T and S and use the strict cut over S. Take integral classes
g tending to θ in direction from below with normalizations g/s→θ,
inside full classical lower chambers. Use M=M_g over S, equivalently
the induction of the late lower generators from B by the stage
comparison of 2026-12-13-005445. Thus

    dim M/s → b_R(S),           dim End_S M/s² → q(S).

Let H=Hom_S(M,T). Then dim H/s→p(T). The evaluation

    u:M→T⊗ₖD H

is epic by ordinary joint evaluation (050045), since M restricts
into t and the S-maps are among the B-maps. Each a∈End_S M acts by
an operator a_* on D H with

    u a = (1_T⊗a_*) u.

The kernel of this action has dimension o(s²), by maximality at T
and 235429.

Fix ε>0. By the earlier tilting calculation 021455, over S we can
choose a fixed lower tilting generator L such that the space J of
maps M→M through add L has

    lim inf dim J/s² ≥ q(S)−ε.

Choose a finite enlargement A⊇S with A⊗_S L=0. Indeed F⊗_S L=0
by the positive sign, and killing the finitely many generators
requires just a finite stage. All images of J belong to the same
kernel K of M→A⊗_S M. The unit is surjective by the two stage
signs. By the stage comparison

    lim dim K/s = b_R(S)−b_R(A) ≤ b_R(S)−b.

Now let E be the sum of the images of a_* for a∈J. Since u is epic,

    T⊗ₖE ⊆ u(K),                 d(T) dim E ≤ dim K.

All the operators a_* in question thus belong to Homₖ(D H,E).
Adding back the negligible kernel and passing to normalized
dimensions gives

    q(S)−ε ≤ p(T) (b_R(S)−b)/d(T).

Let ε decrease to zero. Apply the opposite argument at a negative
label, including the same oriented evaluation as in 050045. The
largest stages tend cofinally to F on either sign by 235429.

For the last assertion use the inequality before the final
substitution of the quadratic bound in 093045. At a positive
label, after taking r down to p(T)/D(T) it gives

    p(T)(D(T)−d(T)) ≤ b_L(S)+q(S)D(T)/p(T).

The same note bounds D(T)p(T), so D(T)/d(T) is bounded on the
specified sequences. Apply (1) and dualize.
