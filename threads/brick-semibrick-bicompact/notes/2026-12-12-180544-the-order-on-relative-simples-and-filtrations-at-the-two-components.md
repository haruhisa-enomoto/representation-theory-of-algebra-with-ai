# The order on relative simples and filtrations at the two components

Date: 2026-12-12T18:05:44+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Let A be E-finite of rank three over an algebraically closed field.
Let (t,f) be a torsion pair in finite modules with t not functorially
finite. Use the strict separator θ, composition length ℓ and a third
weight x such that θ,x,ℓ form a real basis. Use the
[two components of the mixed graph](2026-12-12-175112-two-components-of-the-orthogonality-graph-at-a-rank-three-cut.md)
on nonsimple relative simples, with edge signs given by x. Here an
f-relative simple B is a nonzero object in f with every proper
quotient in t, and a t-relative simple D satisfies the dual conditions.
A mixed edge means Hom(B,D)=0. All the conclusions have dual versions.

## Two real coordinates

Write x_M=x[M]/ℓ(M), r_B=−θ[B]/ℓ(B)>0 and q_D=θ[D]/ℓ(D)>0.
Give each f-relative simple B two real coordinates indexed by s=1,−1,

    λ_s(B) = max_D s(x_B−x_D)/(r_B+q_D),                           (1)

where D ranges over the t-relative simples. Ordinary simples are
included when appropriate.

For distinct f-relative simples B,L, at least one nonsimple, we have

    Hom(B,L)≠0    iff    λ_s(B)≤λ_s(L) for both s.               (2)

Such a map is monic. The two inequalities cannot both be equalities.
In particular an orthogonal pair has strict inequalities in opposite
directions. Moreover, for any nonsimple B there is at least one sign s
such that

    λ_s(L)<λ_s(B)   for every f-relative simple L orthogonal to B.   (3)

To prove these assertions use C⁺, the weights nonnegative throughout t.
In coordinates w=λθ+s x+vℓ this is the epigraph of

    u_s(λ) = max_{z∈P(t)} −(λθ+s x)[z],

using the compact set of limits of length-normalized vectors. This
function is nonincreasing and continuous. At every λ a t-relative
simple attains it by the boundary argument in the two-component
theorem. The increasing line v=r_B λ−s x_B intersects the graph
exactly once, giving the maximum (1). Write w_s(B) for this boundary
weight. Then B is semistable there, since every proper quotient is
in t. For any f-relative simple L,

    w_s(B)[L] ≥ 0    iff    λ_s(B)≤λ_s(L),                       (4)

with equality on the left exactly in case of equality on the right.
These two weights w_s(B) are independent. Otherwise they are negatives
and both annihilate t. A nonzero semistable category in rank three
has only finitely many bricks, whereas t contains infinitely many.

A map B→L as in (2) is monic with cokernel in t, so (4) gives
necessity. If both equalities held, the two module classes would be
proportional, impossible since r_B>r_L. For sufficiency consider an
orthogonal pair B,L. It is a maximal semibrick and its common stable
weight w has semistable simples precisely B,L, by the rank-three
facts in the two-component theorem. In fact w is strictly positive
on t. For each t-relative simple D there is a nonzero map to D from
one of B,L, since a three-element semibrick containing a nonsimple
is impossible. Its image has nonnegative w-value and its cokernel
is a shorter t-object. Inducting with t-relative filtrations gives
nonnegativity on t. Any nonzero t-object of weight zero would now be
semistable with a quotient B or L, against Hom(t,f)=0.

The cone C⁺ cut by the plane of weights vanishing on B is generated
by w_+(B),w_−(B). Indeed in the two slices with x-coefficient s it
is exactly the portion λ≥λ_s(B) of the stated line. The ray
θ+r_B ℓ is interior in the plane. The common stable w above is
also interior there by the first-tie argument for C⁺. Consequently
the two generators have strictly opposite evaluations on L, since
[B],[L] are independent. This proves (2) and the assertion on
orthogonal pairs. Finally if (3) failed there would be two objects
orthogonal to B, with their coordinate pairs respectively strictly
northwest and strictly southeast of that of B. They would also be
orthogonal to one another by the necessity in (2), again impossible
in size three.

## Records and filtrations

For each nonsimple B and either sign s the following are equivalent.

1. B is stable at w_s(B).
2. B has a t-relative neighbor of sign s, allowing an ordinary neighbor.
3. λ_s(B) is strictly greater than the value at every strictly shorter
   f-relative simple.

In particular the f-vertices of a given component form one chain of
embeddings. On this chain length and λ_s both strictly increase. There
is no ambiguity from ties in length in the test in part 3.

Indeed, stability gives a mixed edge by using a stable t-relative
simple D at the boundary. Conversely the first-tie argument from
θ+r_B ℓ along any mixed edge of sign s gives stability at w_s(B).
The filtration proof of the Hom test there gives

    Hom(B,L)≠0    iff    λ_s(L)≥λ_s(B)                            (5)

for all f-relative simples L. This proves 3. Two stable f-relative
labels at equal coordinate would have the same weight together with
a stable t-relative simple, which is impossible. Thus the chain
assertion follows from (5).

For the reverse implication and the filtration assertion below, put
w=w_s(B). Choose a stable t-relative simple D at w. Take a simple
subobject S of B in the semistable category. It is in f, so is
different from D. Thus S and D are all the simple objects there.
If S is f-relative simple, its coordinate equals λ_s(B). If S is
not f-relative simple, let L be a shortest nonzero f-quotient of S.
It is f-relative simple, strictly shorter than B, with w[L]>0 by
stability of S. Moreover it is orthogonal to B. A nonzero L→B would
embed a positive-weight object in a semistable one, and B→L would
have to be monic. Thus λ_s(L)>λ_s(B). These alternatives show that
3 forces S=B and hence 1.

**Filtration assertion.** For either sign satisfying (3), S must be
f-relative simple. Hence B lies in Filt(S,D) for a mixed edge with
this sign. If B is not S, it contains S properly and has D as a
quotient, by taking a simple quotient in the semistable category.
In this case

    [B]=m[S]+n[D]   with   m,n≥1,     λ_s(B)=λ_s(S).

In particular each coordinate at which no strictly shorter
f-relative simple has a strictly larger value is shared with a
record holder of that sign. If B has no shorter orthogonal
f-relative simple it admits such a description for *both* signs.

These filtrations use only nonsimple mixed vertices for all
sufficiently long B. Indeed for each fixed f-relative simple X
every sufficiently long B receives a nonzero map from X. Otherwise
an unbounded sequence avoiding X would have a subsequence forming
a chain of proper embeddings by Ramsey and the absence of infinite
semibricks. The [cofinality theorem](2026-11-18-184318-cofinal-relative-simples-and-an-arc-of-stability-walls-at-a-missing-ray.md)
makes this chain generate f as a torsion-free class, a contradiction
since the objects receiving no maps from X form a torsion-free class.
Taking X successively on the two canonical chains shows that both
λ_s(B) tend to positive infinity. Indeed on each chain the upper
rays of that sign converge projectively to θ, and their x-coefficients
after unit normalization tend to zero with that sign. Thus w_s(B)
also converges projectively to θ, since u_s(λ)/λ tends to zero as
λ tends to infinity. No bounded-length object has weight zero there
eventually, by rational independence of the coordinates of θ and
finiteness of bounded composition vectors.

The dual statement uses coordinates max_B s(x_B−x_D)/(r_B+q_D) for D,
by changing θ,x to −θ,−x. The direction of the maps reverses, so the
t-vertices in one component form one chain of surjections from longer
to shorter objects. The statements constrain the order and the
rank-two categories containing the relative simples. They do not
bound the number of records.
