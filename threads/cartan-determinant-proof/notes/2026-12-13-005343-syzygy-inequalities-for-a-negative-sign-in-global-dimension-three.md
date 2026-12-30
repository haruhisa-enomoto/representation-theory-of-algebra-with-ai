# Syzygy inequalities for a negative sign in global dimension three

Date: 2026-12-13T00:53:43+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Use the [quotient weights](2026-12-12-235306-maximum-weights-of-quotients-at-a-negative-cartan-sign.md)
over any field, with the same notation. Thus R has the composition
rows of the right projectives Eᵢ, Hᵢ=hᵤ(Eᵢ) and hᵤ(M) is the maximum
of u on quotients of M. In expressions such as N v we use N for
the composition row of a right module. The proof uses real weights
throughout, so it does not require rationality of a weight selected
by degree.

Assume gldim A≤3 and det R=−1. Take u and c from (1) of the linked
note, and write

    u=p−a,    pᵢ=max(uᵢ,0),    aᵢ=max(−uᵢ,0),    λ=1+1/c.

For every finite right module N embedding in a projective we have

    N p ≤ (N J) a.                                               (1)

In particular −u is nonnegative on every such module, and
H(−u)=−R u=c H(u). Also Hᵢ(u)≥aᵢ/c, so every nonzero entry of u is
on a label with Hᵢ(u)>0. A more precise inequality below simultaneously
controls the higher syzygies. Both p and a are nonzero. Every label
of p has right simple of projective dimension three, every label
of a of projective dimension at least two.

## Defects

Write h=hᵤ, k(M)=h(M)−M u=max{−L u : L⊂M}. Both h and k are
subadditive on short exact sequences, with the same defect, and
additive on direct sums. For B⊂M define

    δ(B,M) = k(B)+k(M/B)−k(M) ≥ 0.

If the embedding B→P factors through the embedding B→M, then

    δ(B,M) ≤ δ(B,P).                                              (2)

Indeed let f:M→P induce the embedding of B. Choose U⊂P maximizing
−U u and W⊃B in M with −(W/B)u=k(M/B). The map
U⊕W→P given by addition after applying f on W has image containing
f(B), and its kernel embeds in M. Thus

    k(P)+k(M/B)−B u ≤ k(M)+k(P/B)−B u,

as desired. No injectivity of f on the rest of M is needed.

Let Z₀(M)=M and use projective covers Pᵢ(M)→Zᵢ(M) with kernels
Zᵢ₊₁(M). Define

    tᵢ(M)=δ(Zᵢ(M),Pᵢ₋₁(M)),        i≥1.

These functions are additive on direct sums and vanish for i>pd M.
They are unchanged by taking arbitrary projective surjections at any
stage. Each such surjection is a projective cover plus a summand
mapping to zero, after a change of coordinates. The extra projective
summands give zero defects both at this step and at later ones.

For any exact sequence 0→L→M→Q→0 with pd M≤2 one has

    t₃(Q) ≤ t₂(L).                                                (3)

Use the horseshoe construction, giving a short exact sequence on the
second kernels Z₂(L),Z₂(M),Z₂(Q), with the middle projective. Thus
the left side is δ(Z₂(L),Z₂(M)). The embedding of Z₂(L) into P₁(L)
factors via Z₂(M), using the inclusion into the middle projective
term of the horseshoe and projection to P₁(L). Now apply (2).

## Proof of the inequality

Put x=R⁻¹H(u)=−u/c and y=x−u=λ(a−p). Since h agrees with evaluation
of x on all projectives, taking the alternating sum of the defining
defects gives

    h(M)−M x = t₁(M)−t₂(M)+t₃(M).

Moreover k(M)−t₁(M)=k(P₀(M))−k(Z₁(M))≥0 by submodule monotonicity
of k. Consequently

    M y = k(M)−t₁(M)+t₂(M)−t₃(M) ≥ t₂(M)−t₃(M).                 (4)

Define bᵢ to be the column with entries tᵢ(Sⱼ), with Sⱼ the right
simples. At our weight Hⱼ=uⱼ+h(Jⱼ). Thus b₁=a and (4) gives the
exact equality

    b₂−b₃=λ(a−p).

It follows by the disjoint supports that b₂≥λa and b₃≥λp.
If N embeds in a projective, both N and NJ have projective dimension
at most two, by dimension shifting with their respective cokernels.
Applying (3) and (4) gives

    (N/NJ)b₃ ≤ t₂(NJ) ≤ (NJ)y,
    (N/NJ)b₂ ≤ N y.                                              (5)

The second line follows from the first by b₂−b₃=y. Substituting
b₂≥λa gives (1). In fact (5) holds for all N of projective dimension
at most two, since NJ still embeds in N and has dimension bound two
by the short exact sequence with quotient of projective dimension
at most three.

For N=Eᵢ we get c Hᵢ(u)=−Eᵢ u≥aᵢ. If Hᵢ=0 then pᵢ=0 as well,
and (5) and b₂−b₃=y show that both higher columns vanish there.
Finally, on submodules of any projective −u is nonnegative by (1),
so the quotient maximizing −u can be taken to be the whole projective.

## A second choice of weight in any global dimension

There is also an alternative to (1) of the linked note that needs
no bound on finite global dimension. Use Fᵢ=uᵢ+hᵤ(Jᵢ) and set
qᵢ=max(−Fᵢ,0), x=R⁻¹H as functions of u. Under the negative-sign
hypothesis one can choose a nonzero weight and a number s>0 so that

    x = q−s p.                                                    (6)

Thus every strictly positive coordinate of x must occur where H
vanishes, and its negative coordinates are exactly the positive
entries of u. In particular H+s R p=R q with both p and q nonzero.

Indeed u↦x−q has degree det R. After multiplication by R we may
interpolate R q to q without a zero on the sphere, since R is
nonnegative with strictly positive diagonal, Hᵢ qᵢ=0 and the final
map is F, of degree one. On the other hand x−q+s p has degree
one for all sufficiently large s. To see this, H≤R p gives a bound
||x||∞≤K||p||∞ independent of u. If p≠0, choose an entry where p is
largest. There q vanishes and the displayed map has positive entry
for s>K, as does u. If p=0, the displayed map equals u. Thus the
straight-line homotopy to the identity works on the sphere. The two
degrees force (6), and vanishing of either p or q is impossible
there by nonnegativity of R and its positive diagonal.

## Canonical implications

The radical restriction (1) and the two higher inequalities (5) impose
extra constraints at global dimension three. The alternative weight
(6) puts the positive entries in projective coordinates outside the
support of the maximum quotient weights. Neither argument rules out
all negative signs.
