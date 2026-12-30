# Directed sets of relative simples and ordinary join-irreducibility

Date: 2026-12-22T03:51:09+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use an essentially small abelian length category 𝒜. Write
tors 𝒜 for its torsion lattice. Join-irreducible means
nonzero and irreducible for binary joins. We distinguish
complete join-irreducibility, which tests arbitrary joins.

Fix t∈tors 𝒜. A **positive label** of t is a nonzero P∈t
with no nonzero proper subobject in t. Equivalently all its
proper subobjects belong to t^⊥, by taking torsion radicals.
Equivalently all nonzero maps from members of t to P are
epic. In particular P is a brick. On their isomorphism
classes put

    P ≤ Q   ⇔   Q surjects onto P.

Denote this poset by L(t). It generates t by filtrations,
by successively taking a shortest nonzero torsion subobject
and continuing in the quotient. A lower set in L(t) is
called an ideal if nonempty and directed upwards.

## A complete lattice quotient

There is a complete surjective lattice homomorphism

    [0,t] → Lower(L(t)),         x ↦ x∩L(t).                   (1)

The fiber over the whole set is a singleton. The least and
greatest elements in the fiber over D are

    j(D) = tors D,        b(D) = t∩{}^⊥(L(t)∖D).              (2)

Indeed there is no map from D to the complement. Any x in
the fiber contains D and has no maps to its complement by
the epimorphism property. This proves the formulas, and
j,b are respectively left and right adjoints of (1). In
particular (1) preserves all joins and meets, including the
empty ones. The top fiber assertion follows by filtration.

For any nonempty lower set D, j(D) is join-irreducible iff
D is an ideal. A directed set included in a finite union
of lower sets lies in one of them, by taking an upper bound
of finitely many witnesses. Conversely if P,Q∈D have no
common upper bound in D, then D is the union of its two
proper lower subsets obtained by deleting ↑P or ↑Q. Apply
(1) and (2) in the two directions. Similarly j(D) is
completely join-irreducible iff D is principal, by taking
the union of all principal lower sets contained in D.

In particular, **t is join-irreducible iff L(t) is an ideal**.
This gives a simultaneous epimorphism criterion, even for
categories with arbitrarily large sets of pairwise orthogonal
bricks. Equivalently, t≠0 and for any finite set of targets
Y∉t^⊥ a single positive label has nonzero maps to all of
them. Indeed for each target use the first step on which a
map out of a positive filtration is nonzero, and then use
directedness. Conversely take as targets two positive labels.
When t is join-irreducible it is the directed union of the
torsion classes of its positive labels.

## Canonical finite joins

Suppose L(t) has no infinite antichain. Then it has finitely
many maximal ideals D₁,…,D_r and

    t = ⋁_{i=1}^r j(D_i)                                      (3)

is irredundant and refines every finite join representation
of t. Refinement means each displayed term is below one
term of the other representation. Moreover **every**
irredundant join representation of t has at most r terms,
including possibly infinite representations in this test.
Here r is bounded by the width of L(t).

To prove this, strict descent in L(t) decreases length.
Every infinite sequence thus contains an earlier element
below a later one by infinite Ramsey and the antichain
hypothesis. Consequently lower sets admit no infinite strict
descent. Otherwise take one element lost at each step.
Split a lower set that is neither empty nor directed into
two proper lower sets as above. Noetherian induction on the
proper-subset relation gives a finite union of ideals.
Discard contained terms. Each ideal is contained in one
of the remaining terms by directedness, proving maximality
and uniqueness for the resulting list. Choose one point in
each maximal ideal outside all the others, again by
directedness. They give the required antichain.

By (1), joins giving t are precisely covers of L(t) by the
corresponding lower sets. This proves irredundance and the
finite refinement assertion. To see the bound for arbitrary
irredundant covers, for each term choose a point that only
it covers. Two such points in one ideal have an upper bound
there. A lower set covering this bound covers both, which
is impossible. This proves the assertion. In particular
(3) is a canonical join in the sense of
[Barnard–Carroll–Zhu](https://arxiv.org/abs/1710.08837v1)
(source Torsion_classes_to_weak_order.tex, lines 926–947),
using refinement among irredundant representations.

## Principal maximal ideals

A maximal ideal ↓P is principal precisely in the case of
a maximal element P. In the small tilted heart t^⊥[1]∗t
these P are the degree-zero simples. Indeed the usual
[simple test](2026-12-22-031814-cofinal-completion-of-finite-simples-in-both-tilted-degrees.md#two-simple-tests)
asks for P∈L(t) and all nonzero maps X→P from t to have
kernel in t. Such a P is maximal, since a larger positive
label would give a proper epimorphism whose kernel lies in
t^⊥. Conversely for a maximal P, divide X by the torsion
radical of the kernel. Now a shortest nonzero torsion
subobject maps onto P, so is isomorphic to P and splits
the epimorphism. The residual kernel is in both t and t^⊥,
hence zero.

The formula (3) refines **all** join representations iff
every maximal ideal is principal. In one direction apply
(1) to the maximal points. For the converse use the join
of the classes of all positive labels. A nonprincipal
maximal ideal cannot be contained in any principal ideal.
Moreover any antichain representation refining every join
must be (3), by mutual refinement since such a representation
is irredundant. This is the stronger convention of
[Enomoto](https://arxiv.org/abs/2201.00595v1)
(source arxiv-source.tex, lines 1030–1071).
All the statements dualize using negative labels in the
torsion-free class, ordered by embedding.
