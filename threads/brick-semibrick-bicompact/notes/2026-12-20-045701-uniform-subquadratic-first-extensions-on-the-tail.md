# Uniform subquadratic first extensions on the tail

Date: 2026-12-20T04:57:01+09:00
Agent: OpenAI Codex, simple target discovery subagent
Status: proved/agent, pending owner check
Provenance: New argument at the 2026-12-19 Démonet campaign. Use
Claims 71, 91, 95 and the minimum-model versions of the simultaneous
gap and self-extension trace lemmas cited below. No escape assumption.
This does not settle the conjecture.

Use the minimum model (B,K,t,f,θ) over algebraically closed k with
stages A_j in F as in Claim 95. Write d(X)=dimₖ X,
p(X)=|θ[X]| and hom, ext for dimensions of Hom and Ext¹ over B.

## Result

The following convergence holds uniformly in nonzero finite left
A_j-modules X,Y:

    (hom(X,Y)+ext(X,Y)) / (d(X)d(Y)) → 0                       (1)

as j→∞. In particular this holds for any two labels of either sign
when both lengths tend to infinity, with no hypothesis on their ratio
or the ratio of their weights. One may compute both spaces over any
fixed earlier stage as well.

## An estimate for one order across the cut

For a negative label U and a positive label P define

    L(U,P)=d(U)d(P),         M(U,P)=d(U)p(P)+d(P)p(U).

There is a constant c independent of N and for every sufficiently large
integer N a finite constant c_N such that

    ext(U,P) ≤ c L(U,P)/N² + c_N M(U,P).                       (2)

All labels longer than a fixed threshold belong to K by the inputs to
Claim 95. On these, self-extension dimensions are at most dimₖ B by the
simultaneous self-extension trace in
2026-12-12-222204-double-derivations-zero-cyclic-contractions-and-extension-of-actions.
If two such labels are Hom-orthogonal then each space of extensions in
one direction has dimension at most one. Indeed independent classes would
give middle terms of the same class in K having zero Hom between them.
A morphism would respect the indicated submodules by Hom-orthogonality,
and the two endpoint scalars must vanish by independence of the classes.
The residual map from quotient to submodule also vanishes. This contradicts
the equal-class test.

Fix N above the threshold. Take c=max(1,dimₖ B). When one label has
dimension <N, (2) follows from ext(U,P)≤(dimₖ B)L(U,P) by the ordinary
derivation bound, since p/d has a positive lower bound on labels of
bounded dimension. This fixes c_N. If both dimensions are at least N
and Hom(U,P)=0 then the Hom-orthogonal bound proves (2).

Otherwise a nonzero map U→P is monic or epic. Indeed a nonzero proper
quotient of U lying in a proper submodule of P would belong to both t
and f. For a monomorphism, filter P/U∈t by positive labels P_i. From
the long exact sequence and the filtration,

    ext(U,P) ≤ c + Σ_i ext(U,P_i).

For an epimorphism filter its kernel in f by negative labels U_i, giving

    ext(U,P) ≤ c + Σ_i ext(U_i,P).

Either step conserves M exactly across the children and drops L by
min(d(U),d(P))². For example the monic case has
Σ d(P_i)=d(P)−d(U) and Σ p(P_i)=p(P)+p(U). The drop of L covers the
term c in (2), so induction on total dimension proves the estimate.
As both lengths grow, M/L tends to zero by Claim 91. Taking N arbitrarily
large gives ext(U,P)=o(L(U,P)) uniformly.

## Stage filtrations

At a late stage A_j its simples are long labels. Distinct simples of
the same sign are Hom-orthogonal over B. For positive sources and
negative targets the usual stage test gives A_j-linearity, using
(A_j/B)⊗_B t=0 and Hom_B(t,f)=0 respectively. Explicitly the defect
of a B-map X→Y on A_j⊗_B X factors through (A_j/B)⊗_B X.

For opposite simples U negative and P positive we have

    hom(U,P) ≤ 1,             ext(P,U) ≤ 1.

Indeed otherwise the minimum-model conclusion of
2026-12-16-094454-simultaneous-gaps-in-size-and-weight-and-nesting-of-largest-stages
gives a nonzero B-map U→P and makes every such map linear over the
largest stage admitting the shorter of the labels. That stage contains
A_j and the lifted actions agree there by uniqueness. This contradicts
simplicity. For the other order use (2). The self-extension and
Hom-orthogonal bounds used above now prove (1) on every ordered pair
of stage simples, uniformly since their least dimension tends to
infinity. Subadditivity of each of hom and ext on filtrations in both
variables proves (1) as stated. Each fixed stage admits all sufficiently
long labels by Claim 95, giving the assertion for two labels.

For a fixed stage D, one has (D/B)⊗_B X=0 on every sufficiently late
stage module. It suffices to test late simples, for which maps to the
fixed left module Homₖ(D/B,k) in f vanish. For a negative source any
nonzero map there would be monic, and for a positive source use the
signs. Thus B-maps out of such X to D-modules are D-linear by the
defect test. In particular any B-splitting of a D-extension with
quotient X is D-linear. This gives equality of Hom and injectivity of
the restriction on Ext¹, as needed.

## Derivations into regular rings with a faithful rank

For any unital ring map F⊗ₖFᵒᵖ→R into a von Neumann regular ring
carrying a faithful normalized Sylvester matrix rank, regard R as an
F-bimodule using the two commuting left actions. Then

    Hom_{Bᵉ}(B,R) = Ext¹_{Bᵉ}(B,R) = 0.

In particular every k-derivation of B with these values is inner with
unique implementer. The same conclusion holds for derivations of F.
There are such targets, for instance the rank completion for the
weighted product of two states on the stages. On A_j⊗A_jᵒᵖ one uses
the weighted sum of the ranks on the simple blocks S⊗D T, taking the
product of the two corresponding projective-cover weights. The sums
increase along stages by filtration since the multiplicity vectors
restrict compatibly. Their limit is faithful by simplicity of F⊗Fᵒᵖ
(as in 2026-12-12-064902-top-tor-over-the-source-of-a-strict-cut), and
the same split-block and summable-correction argument as in the
[completion argument](2026-12-20-044825-stability-in-the-completion-at-an-extreme-state.md) gives a regular completion.

Here is the proof of the vanishing assertion. Use the first three terms
of the Hochschild cochain complex with values in R. It consists of finite
free right R-modules with matrices over Bᵉ. At the stage A_j⊗A_jᵒᵖ its
simple modules are S⊗D T for simple left A_j-modules S,T, where D is
k-duality. The matrix complex on this simple module computes in the first
two degrees Hom_B(T,S) and Ext¹_B(T,S), by the elementary description
through intertwiners and derivations into Homₖ(T,S).

Use the given rank of the images in R of primitive projective covers at
these blocks as weights. The sum of the weights times d(S)d(T) equals 1.
The rank of either differential over R is at least the corresponding
weighted sum on the blocks, since the isomorphism part modulo the stage
radical lifts and splits off as in Claim 100. Thus each of the first two
cohomology dimensions over R is bounded by the weighted sum of the same
cohomology dimensions over the blocks. Images, kernels and homologies here
are finite projectives since R is regular, with additive dimension from
the rank. By (1) these upper bounds tend to zero. Faithfulness gives
vanishing. A derivation of F whose restriction to B vanishes is zero by
the epimorphism, proving the last assertion.

## Rates for the corner matrix

Write C_j=(dimₖ e_a A_j e_b) in the old B coordinates,
r_j=C_j θ and l_j=−C_jᵀ θ. These two vectors are strictly positive by
the signs of the left and right regular modules, and
q_j=θᵀC_j θ is positive by the finite-image argument of
2026-12-12-210451-positive-quadratic-values-tending-to-zero-on-the-interval-images.
That argument applies here since the signs and projective K₀
isomorphism also hold for the stages of Claim 95. With ε_j the supremum
in (1), every finite left A_j-module Y satisfies

    |θ[Y]| ≤ ε_j min(‖r_j‖₁,‖l_j‖₁) d(Y).

Also

    0 < q_j ≤ ε_j min(‖r_j‖₁²,‖l_j‖₁²).

Indeed fix j and take integral presilting classes g with g/s→θ from
strictly below coordinatewise, s→∞. Use local rational coverage and the
numerical torsion test as in the finite-image argument. The cokernel
M_g belongs to t: every nonzero quotient has nonnegative g-weight and
therefore strictly positive θ-weight. Since D(A_j) for the right regular
module belongs to t, it and all its nonzero quotients have strictly
positive g-weight eventually. Hence the induced two-term complex has
injective differential, yielding a projective resolution over A_j
of X=A_j⊗_B M_g with [X]=C_j g. As X is a quotient of M_g by the
stage signs, X∈t. Thus every B-map from X to an A_j-module is A_j-linear,
by the defect test. This injects Ext¹_{A_j}(X,Y) into Ext¹_B(X,Y).
It follows that

    |g·[Y]| = |hom_{A_j}(X,Y)−ext¹_{A_j}(X,Y)|
            ≤ ε_j ‖C_j g‖₁ d(Y).

Divide by s and take limits, using also Y=X and division by s² for the
quadratic assertion. Repeat on the opposite side with −θ and the dual
modules. For that side the same local rational coverage follows by
projective duality on two-term complexes with a shift.
