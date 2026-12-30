# All embedding patterns of a monobrick and their Gabriel–Roiter measures

Date: 2026-12-22T18:23:07+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional over any field. Fix any monobrick
C in finite modules, ordered by embedding. Thus every nonzero
map between its members is monic. Put t={}^⊥C in finite
modules and ℱ=t^⊥ in all modules. For X∈ℱ put

    D(X) = {B∈C : Hom(B,X)≠0}.

These are exactly the members embedding into X, by the
[negative label property](2026-12-22-175303-bounded-jumps-in-monobricks-and-uniform-gaps-at-infinity.md). Give such patterns
the topology of pointwise membership, using discrete {0,1}.
We include the empty pattern.

## Patterns and their limit points

The compact space of patterns is precisely Down(C), all
lower sets. Indeed D(⊕_{B∈D} B)=D and the lower set
conditions are closed. The following are equivalent.

1. A is E-finite.
2. For every monobrick C this space is countable.
3. For every monobrick C this space is scattered.

Here scattered means every nonempty subspace has an isolated
point. In the E-finite case there is the following precise
formula. Use the finitely many maximal intervals I=[u_I,s_I]
through t containing no functorially finite torsion class.
Set

    C_I=C∩s_I^⊥,        𝒜={I : C_I is infinite}.

For D∈Down(C) the Cantor–Bendixson rank is

    r(D)=#{I∈𝒜 : C_I⊆D}.                                     (1)

An isolated point has rank zero. The greatest rank is
|𝒜|, at most the number n of ordinary simple types. All
patterns are unions of at most n principal lower sets or
sets C_I. Here the bound is on the **total** number of
sets, and the representation by maximal directed lower
sets in D is unique.

Indeed C is contained in the negatives at t. By the
[directed ideal description](2026-12-22-035200-ordinary-join-irreducibles-and-canonical-semibricks-including-infinite-labels.md)
all but finitely many of these negatives lie in the
lists for the indicated I. On the negative list at
s_I every fixed member maps to all sufficiently long
ones. One can use [Claim 245](2026-12-22-080217-the-least-definable-category-with-the-finite-submodules-of-an-infinite-brick.md)
with the test Hom(B,−) and the identity on the fixed
negative B. Each C_I consists of such negatives. A
member B of C embedding in one of C_I is itself in C_I.
Thus every infinite C_I is directed and every infinite
subset of it is cofinal. Distinct infinite C_I have finite
intersection. Indeed an infinite intersection would be
cofinal also in both **full** lists, which are incomparable
as directed ideals in the negatives at t.

It follows that a lower set contains an entire C_I as
soon as its intersection there is infinite. Removing
all these C_I leaves only finitely many points. A directed
set contained in a union of finitely many lower sets
belongs to one of them, by taking common upper bounds.
This proves the description and uniqueness, including
for each restricted list C. The number of pieces in
an irredundant union is at most n. Choose one element
from each outside the others. These are incomparable,
thus a semibrick. Use [Claim 9](2026-11-22-071911-unified-proof-of-the-brick-finiteness-equivalence.md).
In particular there are at most n infinite pieces on the
full list. Countability follows by bounded-size finiteness.

The complement of any lower set is generated upwards
by finitely many elements, since minimal excluded
elements form an antichain and sizes decrease on proper
descent. Near D we may thus require the pattern to be
contained in D and include all its finite maximal
elements. Under those conditions any proper smaller
pattern has strictly smaller r. Conversely when r>0,
replace one of its infinite pieces by principal lower
sets along a strictly increasing cofinal sequence there.
The resulting patterns tend to D and have rank count
one less. This proves (1) by induction on the derived
sets. Finally E-infinitude gives an infinite semibrick
by Claim 9. Its pattern space is the full two-point
cube on that set, uncountable and without isolated
points, proving both converses.

## Modules for the infinite pieces

For each I∈𝒜 take an increasing cofinal chain from C_I
and form its union X_I along embeddings. By the [classification of directed unions](2026-12-22-182841-all-directed-unions-of-a-monobrick-and-the-submodules-between-two-endpoints.md)
X_I is an infinite brick, even for arbitrary choices of
the embeddings. We have D(X_I)=C_I by finite presentation
and cofinality.
For the simultaneous infinite almost torsion brick G_I
of Claim 196 use its finite left Hom annihilator s_I and
the monicity of every nonzero map from C into ℱ.
Every nonzero object of the least definable category
𝓜_I of Claim 245 gives this same pattern, since it
lies in the common core and recovers the same endpoints.
One can take a critical indecomposable pure-injective
containing X_I with the same finite submodules up to
finite sums, by the [marked extension argument](2026-12-22-182129-chains-of-gabriel-roiter-prefixes-and-a-critical-pure-injective.md)
at any nonzero element. Indeed every member of
L(sub X_I) is in ℱ. These observations suffice to
realize every pattern by a sum of at most n bricks,
or of at most n indecomposable pure-injectives.

## Two measures

Define μ_C(X) using finite chains of members of C
embedding successively into X, with the ordinary
[Gabriel–Roiter ordering](2026-12-22-182129-chains-of-gabriel-roiter-prefixes-and-a-critical-pure-injective.md) on sets of lengths.
In other words take the supremum of all length lists
on chains in D(X). This is a continuous function of
the pattern, viewing subsets of the positive integers
in the product topology. The first h digits are computed
by maximizing on the finite list of lengths ≤h and
their embedding order. Every maximizing digit sequence
is attained by a single chain, by finite branching on
these finite lists, allowing the empty chain. A nonempty
value is attained on one of the at most n generators in
the pattern description, since a finite chain belongs
to the piece containing its last element.

The infinite digit sequences among all the μ_C(X) are
precisely the maxima on the C_I for I∈𝒜, thus **finitely
many**. These maxima are infinite since any finite chain
there can be strictly extended. Each infinite sequence
has upper Banach density zero by [Claim 358](2026-12-22-175303-bounded-jumps-in-monobricks-and-uniform-gaps-at-infinity.md).
Conversely in E-infinite type some μ_C(X) has bounded
gaps. Take the chain with isomorphic successive cokernels
from [Claim 362](2026-12-22-180610-an-affine-order-inside-each-generic-atom-and-orthogonal-quotient-pairs.md), C just its members and X
their direct sum. The maximum is the arithmetic
progression itself.

For the **ordinary** measure μ the set {μ(B): B∈C}
also has at most |𝒜| accumulation points. They are
exactly the values μ(X_I) for I∈𝒜, allowing coincidences.
Indeed on each C_I every fixed member embeds in every
sufficiently long one. Thus the measures there converge
to their supremum, also the value on the union X_I, with
a strictly increasing cofinal sequence. For each such
union the critical pure-injective just constructed
realizes its ordinary measure too. This statement makes
no sparsity assertion on the ordinary digits, which may
use indecomposables outside C.
