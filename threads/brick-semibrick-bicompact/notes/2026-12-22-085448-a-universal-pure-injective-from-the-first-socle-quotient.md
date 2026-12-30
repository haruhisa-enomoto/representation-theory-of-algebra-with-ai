# A universal pure-injective from the first socle quotient

Date: 2026-12-22T08:54:48+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Take a countable field k and a finite-dimensional E-finite
algebra A. In the [socle layer theorem](2026-12-22-085102-socle-layers-of-products-of-infinite-bricks-in-a-tilted-heart.md) fix one
infinite label I=[u,s] and a countably infinite sequence
of simples G_i[1] of that label at the same t∈I. Allow
repetitions. Write

    Q[1] = (∏ G_i[1]) / soc(∏ G_i[1]),       κ=2^{ℵ₀}.

The quotient and socle on the right are in the tilted heart.
On the left Q is an ordinary module. All assertions about
purity in this note are for ordinary modules.

## The result

The module Q is pure-injective of dimension κ, determined
up to **ordinary isomorphism** by the definable category
Def Q it generates. Every module of dimension at most κ
in that category embeds purely into Q. If it is pure-injective,
say E, then

    Q ⊕ E ≅ Q,              Q^ℕ ≅ Q.                            (1)

Moreover Def Q contains the [least category 𝓜_I](2026-12-22-080217-the-least-definable-category-with-the-finite-submodules-of-an-infinite-brick.md).
If all the G_i lie in 𝓜_I, the category Def Q is exactly
𝓜_I. In particular Q obtained from the power of **one** such
brick is isomorphic to the ordinary product modulo direct
sum for **any sequence of pairwise distinct** such bricks.
These choices are available by [simultaneous realization](2026-12-22-080301-realizing-module-categories-with-countably-many-equations-at-one-infinite-label.md)
and [comparison of critical modules](2026-12-22-083544-the-same-brick-in-two-classes-of-critical-modules.md).
This conclusion for modules in 𝓜_I is independent even of
the choice of t in I when such bricks are used.

We give the proof more generally for a sequence of countably
dimensional bricks whose different types form a semibrick,
using the explicit quotient below. For such a sequence Q may
be zero. The claims about dimension and universality apply
when it is nonzero. Only the statements about 𝓜_I and the
application to tilted hearts require E-finiteness.

## Coordinates and coherent tests

Let the distinct types be G, with index sets J_G and division
rings D_G=End_A(G). Put P=∏ G_i and

    S = ⊕_G (D_G^{J_G} ⊗_{D_G} G),          Q=P/S.

Use the evaluation embeddings into the corresponding blocks.
For the heart application S[1] is exactly the socle by the
[product construction](2026-12-22-084907-countably-generated-subobjects-of-products-modulo-the-socle.md). In general the inclusion is
pure. Each finite partial sum of copies, after choosing bases
in the right D_G-spaces, splits by projection to finitely many
coordinates and linear elimination over the division rings.

Every coherent test Φ satisfies

    Φ(Q) = (∏ Φ(G_i)) / ⊕_G (D_G^{J_G} ⊗_{D_G} Φ(G)).         (2)

Indeed use purity and commutation with sums and products,
and naturality for all the coefficient maps. Thus Φ(Q)≠0 iff

* infinitely many distinct types have nonzero value, or
* one type occurs infinitely often and its value has infinite
  dimension over its endomorphism division ring.

In particular for the heart application Q is in the class
of modules with finite submodules in Sub N at s, by closure
under products and pure quotients. Also every Φ nonzero on
𝓜_I is nonzero on Q: the [surviving element theorem](2026-12-22-080217-the-least-definable-category-with-the-finite-submodules-of-an-infinite-brick.md)
gives an injection from Hom(N,−) for a negative label N
at s on this entire class. On each G such Hom has countably
infinite dimension over D_G by [the finite test theorem](2026-12-22-015310-the-finite-annihilator-of-every-infinite-almost-torsion-brick.md).
So apply (2). The definable closure assertion follows,
including equality when all factors belong to 𝓜_I.

## Solving equations

For orientation the countable product modulo direct sum
over a countable ring is algebraically compact by
[Dimitrić, Proposition 1](https://arxiv.org/abs/0708.2569v1)
(source arxiv-source.tex lines 238–242 and 291–299), citing
Mycielski. See also the [use for rigid subcategories](../../auslander-questions/notes/2026-09-12-070920-products-detect-the-rigid-finiteness-gap-over-countable-fields.md#checked-source-and-the-remaining-gap).
Here the denominator may be much larger. We prove what is
needed directly.

For any pure submodule S⊆P containing the ordinary direct sum,
every countable finitely solvable system of linear equations
with constants in P/S has a solution there. Choose lifts of
the right hand sides, one equation at a time, making every
initial finite system solvable in P. Indeed choose a solution
modulo S of the next initial system and lift its unknowns.
The errors on the old equations lie in S, and that finite
system of errors has a solution in P by the old choice.
Correct it in S by purity. Use the resulting right side as
the new lift. Now solve the first i lifted equations at
coordinate i. Each equation holds modulo finite support.

Here are details for passage to arbitrary systems over a
countable ring. A positive primitive (pp) condition on one
unknown is membership in the solution set of a finite system
allowing extra existential unknowns. Its solution set, when
nonempty, is a coset of the corresponding homogeneous subgroup.
Given any finitely solvable system, assign one more variable
while preserving finite solvability. For this variable the
requirements are the pp conditions from all finite subsystems
with the already fixed values as parameters. There are only
countably many homogeneous formulas. For each the cosets
coincide by finite solvability, so one can solve the remaining
countable list. Continue by transfinite recursion, taking
unions at limits. This proves algebraic compactness, hence
pure-injectivity by the equations criterion.

## Avoiding small families of cosets

Return to S in (2). Suppose p₁,p₂,… are homogeneous pp
conditions on one variable in Q. Let q_j be countably many
further homogeneous pp conditions such that for each n,j,

    ⋂_{i≤n} p_i(Q)  is not contained in q_j(Q).                 (3)

When there is at least one q_j there are κ solutions of all
the p_i which have pairwise distinct residues modulo **each**
q_j(Q). This applies in particular to a single nonzero
pp quotient, giving dimension κ by countability of k.
Recall that quotients of pp subgroups are coherent tests,
as follows by presenting the finite systems with their
distinguished variables by finite modules.

To prove the assertion enumerate requests (j,l), l∈ℕ,
infinitely often each. At the n-th step use the nonzero
test in (3), the intersection modulo its intersection
with q_j. By (2) take an unused coordinate and an element
at that coordinate satisfying the first n conditions whose
class modulo q_j is independent, over its division ring,
of the earlier classes of the same type chosen for j.
For this one may take an entirely new type for that step,
or use an infinitely repeated type with infinite-dimensional
value. For each binary sequence b use the chosen element
multiplied by b_l at this coordinate. Use zero elsewhere.
Every p_i holds modulo finite support. For two different
sequences and each j, infinitely many requests for j see
a nonzero difference. It cannot belong to q_j(Q), by (2)
applied to the underlying group modulo q_j and the independence
at each type. This proves the assertion. It also gives
dimₖ Q=κ for nonzero Q since |P|≤κ.

## Extension and uniqueness

We detail the homogeneity argument to specify exactly the
universality used. Let X∈Def Q. A correspondence between
submodules of X and Q of size <κ that preserves and reflects
all pp conditions on finite tuples can be extended to include
any one more element x of X.

List the pp conditions on x with parameters from the domain
which are true in X, translating parameters along the
correspondence. They are finitely solvable in Q since
existentially quantifying x in any finite list is another
pp condition on parameters. All can be solved at once by
algebraic compactness. The solutions are a translate of the
intersection of countably many homogeneous p_i(Q). Include
the vacuous condition and repeat conditions as necessary.

Now require all false pp conditions to remain false. For
a false instance with homogeneous formula q, if some finite
intersection of the p_i(Q) is contained in q(Q), avoidance
is automatic. Indeed the inclusion also holds on X by
definable closure. A solution in Q of the true conditions
and this instance would give one in X for that finite
list and the instance by the pp condition on the parameters.
Its difference from x would satisfy q, contradicting falsity.
In this argument each selected p_i comes from a true
condition with specified parameters.

The remaining homogeneous formulas are a countable list
satisfying (3). The forbidden instances exclude fewer than κ
cosets in total, so the preceding construction leaves a
solution avoiding all of them. This extends the correspondence,
including to the generated submodules by substitution of linear
expressions. Iterating through a generating set of size at
most κ proves the pure embedding assertion. At every earlier
stage there have been fewer than κ choices, even if κ is
singular. Applying the construction back and forth proves
uniqueness among such Q with the same definable closure.

The same extension property holds with Q⊕E or Q^ℕ as target
in (1): take the compactness argument by pure-injectivity
and use Q in the first summand for (3), since pp inclusions
on Q hold throughout Def Q. These targets are in Def Q and
have cardinal κ. Back and forth proves (1).
