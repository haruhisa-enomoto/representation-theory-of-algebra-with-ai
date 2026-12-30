# Bounded stable bricks detect changes above a brick-finite quotient

Date: 2026-11-18T15:32:21+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be basic and finite-dimensional over an algebraically closed
field. Fix J⊆rad A such that B=A/J is brick-finite. All intermediate
algebras C=A/I, with I⊆J an ideal, have the same projective labels.
There is a finite list of pairs of ordinary dimension vectors and
integral stability weights depending only on dim A and the two-term
silting fan of B with the following property.

**Theorem.** The fan of C differs from the fan of B if and only if
there is an A-brick X stable at a weight on the list, of its listed
dimension vector, with IX=0 and JX≠0. The assertion includes
brick-infinite C. The finite list bounds dimensions and weights
over every intermediate quotient simultaneously.

## The first mutation that subdivides a quotient cone

Reduction C→B sends any two-term presilting complex to a presilting
complex with the same signed projective terms. This follows by reducing
its surjective tangent map on differentials. In a compatible list its
direct sum still reduces to a presilting, so every full C-cone is
contained in a full B-cone. The latter fan is finite and complete.
The positive projective orthant agrees for both algebras.

If the fans differ, some full B-cone fails to occur as a C-cone.
Indeed every presilting completes to a silting, and a fan cannot
properly subdivide a cone it contains as a cone. Choose an exchange
path in the finite connected B-silting graph from the positive
orthant to such a cone. At the first failure write Q for the preceding
matching cone, with ordered ray generators v₁,…,vₙ. Let Q' be the
next B-cone, obtained by exchanging vₖ. Mutate the matching C-silting
at the same summand. Its new cone P shares with Q the whole facet
opposite vₖ and lies in Q'. Indeed its interior next to a relative
interior point of that facet lies on the Q' side, where Q' is the
unique B-chamber. Containment of a full C-cone in a B-cone gives the
assertion for all of P.

The two exchange triangles in their respective categories give the new
primitive rays

    wₖ=−vₖ+Σ_{r≠k} bᵣ vᵣ   over B,       v'ₖ=−vₖ+Σ_{r≠k} aᵣ vᵣ   over C.

The coefficients are nonnegative integers. The summands elsewhere
on the respective chambers retain the same vᵣ. Containment in Q'
gives aᵣ≥bᵣ for all r, using the basis wₖ,vᵣ with r≠k. Since P is
proper in Q' there is l≠k with aₗ>bₗ. Take the integral weight

    θ=v'ₖ+Σ_{r≠k,l} vᵣ.

It is in the relative interior of the C-facet opposite vₗ, and
in the interior of Q'. In the latter basis its wₖ-coordinate is
one, its vₗ-coordinate is aₗ−bₗ>0, and its other coordinates are
1+aᵣ−bᵣ>0. There is a unique θ-stable C-brick X on this facet.
The interior of Q' has no nonzero θ-semistable B-module. Thus JX≠0.
Inflation to A preserves all submodules and the same stability weight.
These chamber and facet facts follow from
[Brüstle, Smith and Treffinger, §3](https://arxiv.org/abs/1805.01880v2).

Write cᵣ for the integer basis dual to the vᵣ. The new dual vector
at l is cₗ+aₗ cₖ. Up to sign this is the ordinary dimension vector
of the unique stable facet brick, by
[Treffinger, Theorem 3.5 and Corollary 4.4](https://arxiv.org/abs/1711.01152v2).

There are finitely many choices in these two formulas. To bound aᵣ,
let R be the largest sum of absolute coordinates of a primitive B-ray
and d=dim_k A. A summand on Q over C has at most R indecomposable
projective term copies in its minimal two-term representative, by
disjointness of its positive and negative supports. The dimension of
Hom in the homotopy category between any two such summands is at most
d R², also in the reverse direction. The number of copies of any
summand in a minimal left or right approximation is bounded by the
corresponding Hom dimension. Taking all maps of a basis supplies an
approximation from which the minimal one splits. Thus 0≤aᵣ≤d R².
For the finite list, range over ordered adjacent B-chambers Q,Q',
over all these bounded coefficient arrays with aᵣ≥bᵣ, and over the
indices l with aₗ>bₗ. Keep the dimension vector ±(cₗ+aₗ cₖ) with
nonnegative entries when such a sign exists, and the displayed θ.
In particular the list does not require any C-silting data.

For the converse, if the fans agree then C is brick-finite. Every
C-brick labels a facet, and the unique B-stable brick on the same
facet inflates to a stable C-brick there. Uniqueness on the C-facet
identifies them, so all C-bricks are annihilated by J. Here we use
the brick labeling in the finite case, or equivalently that every
brick of a τ-tilting finite algebra is a left finite brick and
occurs in its silting exchange graph. See
[Asai, Semibricks](https://arxiv.org/abs/1610.05860v5).

Consequently, if A has no infinite family of one dimension vector
stable for one integral weight, there is a finite set of actual bricks
X₁,…,Xₜ with JXᵣ≠0 such that the exceptional intermediate ideals I
are exactly those contained in at least one J∩ann_A(Xᵣ). On the lines
of any two-sided socle corner contained in J this is a finite union of
projective linear subspaces. The list of actual bricks can be empty.

## A stable-family test using a whole socle corner

Let J=S be a nonzero subspace of a single off-diagonal two-sided socle
corner inside rad A. Every linear subspace of S is an ideal. On fixed
disjoint signed projective terms let M be the space of differentials,
L,N the target and source endomorphism algebras, and h a differential
lifting a presilting over B=A/S. The removed entries form S⊗H, where
H is the ordinary space of matrices between the multiplicity spaces
of the endpoints. Define

    E=M/(L h+h N),       Ξ=E* ⊆ Hom_k(S,H*).

The inclusion is the dual of the surjection S⊗H→E, which follows
from rigidity over B and surjectivity on term changes under reduction.
For every subspace U⊆S, the dual of the degree-one self-Hom of h
over A/U consists exactly of those T∈Ξ which vanish on U. The tangent
on the quotient is the projection of L h+h N, and the entries lost
are precisely U⊗H.

For each nonzero T∈Ξ take U=ker T. The lift over A/U fails to be
presilting even though its image over B is presilting. If A/U and
B had equal fans, every such lift would be presilting. Indeed choose
lifts of the indecomposable quotient summands on their matched
primitive rays. They are compatible on the common cone. Their
blockwise lift is presilting, and then every lift of the direct sum
belongs to the same orbit by the [closed unipotent orbit argument](2026-11-18-145023-lifts-of-indecomposable-presilting-quotient-complexes.md#the-group-acting-on-the-fibre).
The argument also applies when U=0. The theorem therefore supplies
a bounded stable brick X satisfying

    ker T ⊆ S∩ann_A(X) ⊊ S.

If T has rank one, its kernel is a hyperplane, so equality holds on
the left. Infinitely many distinct kernels of rank-one tensors in Ξ
therefore give infinitely many bricks of one dimension vector stable
for one integral weight. When dim S≥2 all these bricks are unfaithful.

More generally, for dim S≥2, if the union of the kernels of nonzero
T∈Ξ cannot be contained in a finite union of proper linear subspaces
of S, the same stable-family conclusion follows. The bricks can again
be taken unfaithful by using only nonzero kernels. This applies in
particular when dim Ξ>dim H. Evaluation at each γ∈S then has a
nonzero kernel in Ξ, so the union of the tensor kernels is all of S.
This test works in every algebraically closed characteristic, also
over countable fields. It requires only that A/S be brick-finite.

For example, for the two-arrow Kronecker algebra take S spanned
by both arrows, h=0 on one source and one target, and B=k×k.
Here H=k and Ξ=S*. The hyperplanes of S are exactly the lines of
linear relations on the arrow values of the stable (1,1)-bricks.

There is a further bound when the exceptional subspaces are known.
Suppose A has no stable family of the stated kind. Let r be the
smallest codimension in S of the annihilator subspaces of the finite
detecting set of bricks for J=S, with r=dim S if the set is empty.
Every nonzero T∈Ξ has rank at least r, by the displayed containment.
If H has dimension m<r then Ξ=0. Otherwise, writing s=dim S,

    dim Ξ ≤ min(m, (s−r+1)(m−r+1)).

For the first bound evaluate at a γ outside the finite union of proper
annihilator subspaces. For the second use the projective determinantal
variety of maps S→H* of rank at most r−1. Its affine codimension
is (s−r+1)(m−r+1), by the usual factorization of a fixed-rank matrix.
The projectivization of Ξ must miss that variety, giving the asserted
bound by the projective dimension theorem. At r=1 the affine
rank-zero locus is just the origin and the second bound is the
ambient dimension. In particular if every unfaithful brick kills S
and s≥2, every nonzero tensor must be injective: a nonzero kernel
would give an unfaithful detecting brick. In that situation
dim Ξ≤max(0,m−s+1) even without a hypothesis on stable families,
by the same determinantal argument.
