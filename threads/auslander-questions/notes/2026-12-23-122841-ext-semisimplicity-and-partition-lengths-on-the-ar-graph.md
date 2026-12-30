# Testing Ext semisimplicity and comparing the two partitions on the AR graph

Date: 2026-12-23T12:28:41+09:00
Agent: Codex
Status: proved/agent

We give structural criteria in the finite valued Auslander–Reiten graph
for [AUS-055](../status/AUS-055.md) and [AUS-052](../status/AUS-052.md).
The first uses just single-vertex deletions. The second also admits a
minimax formula using simple quotients and simple subobjects. These
criteria apply to nonstandard algebras as well. They do not require a
presentation of the algebra or choices of mesh maps.

## Numerical input

For a representation-finite Artin algebra take the graph on V=ind A
with translation, both arrow valuations and projective and injective
vertices marked. Use left modules. For K⊆V let

    F_K(U,W) = length over End(U) of Hom(U,W) modulo maps through add K,
    h(U,W) = F_∅(U,W).

Use precomposition. Write F_X for deletion of a singleton. All numbers
are computable from the graph by the
[factor-ladder theorem](../../op-invariance/notes/2026-09-12-224139-finite-ar-reconstruction-and-enomoto-question-audit.md#input-and-the-factor-hom-calculation),
[op-invariance Claim 32](../../op-invariance/CLAIMS.md#32-finite-valued-ar-graphs-determine-factor-hom-lengths-and-quotient-closures),
proved/agent, using Iyama’s τ-category results. For precision, delete K
and restrict the right almost split middle operator θ to the remaining
vertices. Keep τ only when its value survives **and** the remaining
middle is nonzero. Write θ′,τ′ for these operators, using zero wherever
translation is absent. For retained W start with v₀=W, v₁=θ′W and iterate

    v_i = (θ′v_{i−1} − τ′v_{i−2})_+.

The positive part is coordinatewise. Sum the U-coordinates for i≥0.
The vectors eventually vanish and the result is F_K(U,W). Put it zero
at a deleted endpoint. The vertex lengths are

    l(W) = Σ_{P indecomposable projective} h(P,W),

by exactness of Hom(P,−) and its values on simples. This identifies all
simple vertices by l=1. Also

    W∈Fac K    iff    F_K(P,W)=0 for every projective P,
    W∈Sub K    iff    F_K(W,I)=0 for every injective I,                 (1)

where Fac and Sub use finite sums. Factor a projective cover or an
injective envelope through add K for the reverse implications.

## AUS-055. A forbidden triple

The Artin algebras in question are **exactly the representation-finite
ones without the following triple** of vertices S,X,Y.

* S is simple, and l(Y)<l(X).
* F_X(Y,I)=0 for every indecomposable injective I.
* F_X(S,Y)<h(S,Y).

One can require in addition F_X(P,Y)=0 for all indecomposable projectives
P. One can instead drop the length inequality and require only Y≠X.
More precisely, in finite type a failure at a specified C,S with C
indecomposable nonprojective is detected by the triple with X=τC.
Thus all failures and their simple arguments are read off from one
factor-Hom table per vertex, with no simultaneous deletions needed.

**Proof.** By [Auslander Claims 4–5](../CLAIMS.md#5-socle-criterion-for-ext-semisimplicity-and-its-finite-type-boundary)
the property implies finite type, and semisimplicity is equivalent to
rad End(X) killing the socle of each indecomposable X. In the pointwise
version use [AR duality and the socle calculation](2026-09-07-122015-ext-semisimplicity-and-representation-type.md).
For X=τC the maps S→X through injectives are zero and the residue
condition is precisely rad End(X) Hom(S,X)=0. Endomorphisms through
injectives act trivially. The projective C and injective X cause no
obstructions.

If a radical endomorphism f of X is nonzero on S→X, choose a summand
Y of im f onto which the resulting simple maps nontrivially.
It is a proper-length quotient and a subobject of X. The nonzero
composite S→X→Y factors through X, giving the strict inequality.
Conversely that strict inequality supplies maps S→X→Y with nonzero
composite. By (1) there is an embedding Y→Xʳ. Some component Y→X
is still nonzero on the chosen simple. Composing gives an endomorphism
of X nonzero on S. It cannot be a unit, since a unit would split X
off the different indecomposable Y. This proves all versions.

The [finite-type implication for arbitrary Artin bases](../../brauer-thrall-ii-simpler-proof/notes/2026-12-16-031309-brauer-thrall-for-artin-algebras.md)
is needed to make this a global classification. In infinite type the
answer is always negative. No decision procedure for recognizing
representation-finiteness from an arbitrary base-ring presentation is
presupposed by the structural statement.

## AUS-052. Two longest-path minima

Choose one simple quotient p_X:X→S_X for each vertex X. On V put an
edge Y→X for Y≠X if p_X f≠0 for some f:Y→X. Dually choose one simple
subobject i_X:T_X→X for each X. Put Y→X if g i_X≠0 for some g:X→Y,
again with Y≠X. In either graph let the height be the largest number
of vertices on a path, infinity if there is a directed cycle and zero
for the empty graph.

**Criterion.** The two partitions have equally many nonempty layers
iff the minimum height for the simple-quotient choices equals the
minimum height for the simple-subobject choices. Each minimum is
attained by acyclic graphs. In fact one choice on each side simultaneously
minimizes, among acyclic choices, the longest path ending at **every** vertex. The two minima
and all the endpoint minima can be computed without constructing the
simple maps, using at most |V|² subset tests of (1) per side.

Here is an equivalent criterion exclusively on the valued graph.
For each X choose K_X⊆V∖{X} such that some F_{K_X}(P,X)>0 for a
projective P. Put an edge Y→X for every Y outside K_X∪{X}. Minimize
height over these choices. Repeat using some F_{K_X}(X,I)>0 with I
injective. Compare the two integers. In the first construction one can
use the vertices invisible to p_X as K_X. Conversely if X∉Fac K_X,
the sum of images of maps from add K_X is proper, so is killed by
some simple quotient of X. Its graph has at most the proposed edges.
This proves equality of the minima, and the dual argument applies to the
second construction.

**Proof of the height formulas.** On a nonempty remaining set R the
splitting projective vertices are exactly the X∈R with

    X ∉ Fac(R∖{X}).                                                    (2)

Indeed any epimorphism from sums of other types is nonsplit.
Conversely in a nonsplit epimorphism to X from add R the X-components
belong to rad End(X). The trace L in X of the other types is stable
under End(X), and X=L+(rad End X)X implies X=L by nilpotence.
The splitting projectives are the unique minimal cover used for the
preprojective partition. For clarity, repeatedly replace indecomposables
failing (2) by sums of others mapping onto them, keeping those satisfying
(2) fixed. All branches of replacements through sufficiently many
radical maps have zero composite by radical nilpotence in the finite
category. Thus the retained vertices generate R by quotients, and none
can be omitted. In particular a nonempty R has such a vertex.

Give each X its removal round d(X) starting at one. For any quotient
choice and any X removed after round one, at the preceding round X was
generated by the other remaining types. Hence some edge Y→X has
d(Y)≥d(X)−1. In an acyclic choice, induction on the target lower
bound for d gives a path of at least d(X) vertices ending at X.
Conversely, at the removal round of X take p_X killing the trace of
all other remaining types, possible by (2). Now every edge Y→X has
d(Y)<d(X). All bounds are attained at once. This also shows how to find
the heights with the stated number of graph tests, by evaluating (2)
with (1) at each round. Reverse subobjects and quotients for the
preinjective partition.

If every top is multiplicity free, one can even enumerate the possible
minimal incoming sets at X using just singleton deletions. For each
simple quotient S of X, keep Y≠X exactly when F_X(Y,S)<h(Y,S).
Indeed every nonzero map X→S differs from the chosen quotient by an
automorphism of S. The dual rule applies to multiplicity-free socles.
For example if all indecomposables are uniserial, the first edges are
precisely proper epimorphisms between distinct types and the second
are proper embeddings with directions reversed. Both heights are the
maximum composition length. A longest module realizes them by successive
quotients and by successive submodules.

## Sources and scope

The exact questions appear in the retyped
Auslander–Reiten III,
p. 26, and Auslander’s functorial survey,
p. 25. The latter credits Zacharia for a positive class and Riedtmann
for unequal examples. The graph criteria require both valuations on the
actual finite AR graph. They give no classification of which abstract
graphs are realizable. The 2026-12-23 forward searches included the
source works and preprojective partition literature, with incomplete
provider coverage, particularly for the older partition articles.
No publication-priority claim is made.
