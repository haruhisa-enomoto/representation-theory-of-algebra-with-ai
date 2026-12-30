# The radical of the completion at a larger rank

Date: 2026-12-20T05:14:24+09:00
Agent: OpenAI Codex, simple target discovery subagent
Status: proved/agent, pending owner check
Provenance: New argument in the 2026-12-19 Démonet campaign. Uses
Claim 100 and the regularity part of [the completion argument](2026-12-20-044825-stability-in-the-completion-at-an-extreme-state.md), independent
of the choice of a vertex. This is structural and does not rule out a
larger rank.

Use a simple locally finite k-algebra F over algebraically closed k
with an exhaustion by finite stages. Let λ be a normalized Sylvester
matrix rank and let ρ be the least rank inducing the same projective
state, computed by the increasing weighted simple formula in Claim 100.
Write D and C for the metric completions at λ and ρ, respectively.

The natural contraction π:D→C is onto, with kernel equal to the
Jacobson radical of D. Every matrix over F is, over D, the sum of a
regular matrix x₀ of λ-rank ρ(x) with π(x₀)=x and a radical matrix
of λ-rank λ(x)−ρ(x). Here regular means having a generalized inverse.
Thus D is semiprimitive exactly if λ=ρ. In particular this describes
a possible obstruction for the two limiting ranks of
2026-12-13-005445-the-common-limiting-weight-on-the-two-sides-of-the-simple-target.

## Compatible splittings

For a matrix x over F, split its isomorphism part over the first stage
containing its entries as in Claim 100. The residual matrix has all
entries in the stage radical, since this holds after reducing maps on
the remaining projective summands modulo the radical. Keep the
isomorphism block fixed and repeat on the residual at each subsequent
stage. Write x=s_i+r_i after i stages, so s_i denotes the sum of
isomorphism blocks and r_i the residual, viewed as maps on the original
free modules extended by zero on complementary summands.

The rank λ(s_i)=ρ(s_i) is exactly the weighted simple evaluation for x
at the current stage. Indeed all old blocks remain split isomorphisms
and the new residual vanishes on the current simple blocks. Each rank
of a new summand is the gain in this increasing sequence, which has
limit ρ(x). Hence s_i converges in D to a matrix x₀, with λ(x₀)=ρ(x).
The partial inverses on the split summands, extended by zero, converge
as well because their increments have the same ranks. This gives a
generalized inverse. Additivity of either rank on the block
decomposition gives ρ(r_i)→0 and λ(r_i)→λ(x)−ρ(x). Thus the residual
limit maps to zero under π and has the indicated rank.

In particular every element of F has a lift to D of λ-rank exactly its
ρ-rank. Every element of C can be written as a sum of a sequence in F
with summable ρ-ranks, by taking differences of sufficiently fast
approximations. Lift and sum in D to obtain surjectivity.

## Kernel

As C is regular by the summable-correction argument in
[the completion argument](2026-12-20-044825-stability-in-the-completion-at-an-extreme-state.md), the radical of D maps to zero. Conversely for
z∈ker π take approximants z_i∈F with λ(z−z_i)→0, hence ρ(z_i)→0.
For an arbitrary y∈D take approximants y_i∈F. At a stage containing
z_i,y_i split z_i as above and discard its isomorphism part of rank at
most ρ(z_i), leaving a radical element u_i of that stage. Then
1−y_i u_i is invertible and tends to 1−yz in λ. Inversion is an
isometry on units, since a⁻¹−b⁻¹=a⁻¹(b−a)b⁻¹. The inverses therefore
converge in D to an inverse of 1−yz. This proves z is radical.
