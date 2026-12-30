# A general embedding into a long negative label determines the target

Date: 2026-12-22T21:56:16+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be a split finite-dimensional E-finite algebra over an
infinite field k. Work at **any** maximal interval I=[u,s] of tors A
avoiding functorially finite points. Put W=s∩u^⊥ and use the lists

    N = {0≠V∈s^⊥ : every proper quotient lies in s},
    D = {V∈N : Hom(V,W)=0}.

The Hom condition tests all members of W. By the
[simultaneous label theorem](2026-12-22-063236-relative-simples-at-both-ends-of-a-wide-coatom.md)
every proper quotient of a member of D lies in u, and D contains
arbitrarily long modules. Members of N are called negative labels.
They form a monobrick, meaning that every nonzero morphism between
them is monic. Use |−| for k-dimension and hom for Hom dimension.

## Theorem

Fix **any** sublist M⊆N. There are choices U∈M cofinal in M under
embedding with the following property. Fix any such U.

Let V∈D be sufficiently long and place it in **any** module Y
whose every finite submodule embeds in some member of N. In particular
Y can be V itself, any negative label containing V, or an infinite
directed union of negatives containing V.

For a general a∈Hom(U,V), the following holds in Y.

    If aU ⊊ Z ⊆ Y and Z has type in M, then V ⊆ Z.              (1)

In other words, when V∈M the least strictly larger M-submodule
over this copy of U exists and is V. This refers to actual submodules.
In particular a does not factor through any strictly intermediate
member of the monobrick inside V.

For every r≥1, once V is sufficiently long there is an r-dimensional
linear space of maps **every nonzero member of which** has (1).
More precisely the bad nonzero maps are contained in a closed cone
of codimension tending uniformly to infinity. The length thresholds
are independent of Y and the placement of V. The open set of maps
may depend on that placement.

For M=N this gives arbitrarily long choices of a **fixed source**
and the conclusion against all negative labels. For M=D both ends
can be used repeatedly in the same list. This holds even though
each fixed member of N embeds in every sufficiently long V with
multiplicity at least a positive constant times |V|.

## Two uniform facts about the labels

Use the weight θ of the simultaneous label theorem. Its values on
nonzero u are strictly positive and θ(Z)<0 tends to zero along N
as |Z| grows. All finite submodules of Y belong to s^⊥. Hence for
fixed X∈D and any placements of X and Z∈N in Y,

    Z∩X≠0,  X⊈Z      implies      0<θ(X/(Z∩X)) ≤ −θ(Z).        (2)

This bounds |Z| in terms of X alone, by finiteness of composition
vectors for quotients of X. The same bound works simultaneously
for X in a bounded size range by brick finiteness in that range.

Here is a second uniform fact. For each fixed U∈N, there is a
finite stage C of the operator algebra at I such that

    V = C · Σ_{a:U→V} aU                                      (3)

for all sufficiently long V∈D. We recall how the W-simples are
handled. Use the [finite stages](2026-12-22-090839-finite-algebras-acting-on-both-lists-at-a-maximal-interval.md)
over B=A/J_I and their [union F](2026-12-22-090950-the-operator-algebra-at-an-infinite-label-and-its-finite-quotient.md).
Every negative embeds in F. Indeed each late stage has a simple
left submodule restricting to a negative, since its regular module
lies in s^⊥, and those negatives grow in dimension. Apply the
fixed-label embedding theorem. Fix an embedding j:U→F and 0≠x∈jU.
Choose a stage containing jU. At a sufficiently late stage C
all the C-simples outside W are long members of the two lists
and so are faithful over the chosen earlier stage. In particular
x acts nontrivially on them. Each sufficiently long V admits
the C-action. If V∈D then V=CxV, since otherwise a simple quotient
of V/CxV is in W. For each v∈V the map z↦j(z)v on U is B-linear,
proving (3).

Below we can calculate with the C-actions on any finite list
of sufficiently long negatives inside Y simultaneously. Embed
their sum in a negative, then in an arbitrarily long one. All
the inclusions are C-linear since the defect factors through
(C/B)⊗_B(−)∈u and the target belongs to s^⊥. This also shows that
a C-action used on a particular label is unambiguous. No C-action
on Y is required.

## Choosing the source

By [joint evaluation](2026-12-22-175558-overlapping-copies-in-a-monobrick-and-arithmetic-progressions.md) the map

    Z⊗Hom(Z,Y) → Y                                           (4)

is monic for each Z∈N. It suffices to test any finite list of
independent maps after embedding the sum of their images into a
negative. In particular the composition map

    Hom(U,Z)⊗Hom(Z,Y) → Hom(U,Y)                             (5)

is injective. We also use that for each fixed X∈N there is c_X>0
such that hom(X,V)≥c_X |V| for every sufficiently long V∈N,
by the [two-list test](2026-12-22-090839-finite-algebras-acting-on-both-lists-at-a-maximal-interval.md#the-two-lists-detect-actions).

On M put U≼Z if there exists an embedding b:U→Z such that for
every X∈N there is an embedding i:X→X′ into some X′∈N with

    i Hom(U,X) ⊆ Hom(Z,X′) b.                                (6)

This is transitive by using two successive enlargements. There
are only finitely many Z above any fixed U. Take X∈D containing
two independent copies of U. By (6) these copies come from two
independent copies of Z in X′. The latter copies are disjoint by
(4), and each meets iX. Both cannot contain iX, so (2) bounds |Z|.
Choose any ≼-maximal U. This proves cofinality of the choices.

## Large linear subspaces of maps with a factorization

Put H=Hom(U,V), h=dim H and view H inside Hom(U,Y). For each
Z∈M with |Z|>|U| consider the nonzero maps in H factoring through
Z inside Y. By (4) a given nonzero map determines the copy of Z
uniquely if it exists. If one copy contains V there are no bad
maps from this type. Discard such Z. Only finitely many other
types can contribute, by (2) with X=V. For each remaining Z the
bad maps from that type are the nonzero decomposable tensors
of (5) belonging to H.

There are two kinds of linear spaces to consider, with respectively
one or the other factor fixed. We bound their codimensions in H.

* Fix a copy Z⊆Y. The space of maps into Z∩V has codimension m.
  If this space is nonzero then V∩Z≠0. By (3) and C-linearity,
  for |Z| sufficiently large,

      |V/(V∩Z)| ≤ m |C||U|.                                  (7)

  Indeed use a basis of a complement in H and take the C-spans
  of its images modulo V∩Z. If m stays bounded, (2) bounds |Z|
  since the positive quotient in (2) has bounded size. Bounded
  |Z| is itself impossible as h→∞ with m bounded. Hence m tends
  uniformly to infinity.

* Fix b:U→Z nonzero. Let L=H∩(Hom(Z,Y)b). For |Z| sufficiently
  large, a basis of L comes from independent maps c_i:Z→Y.
  Inside V the C-spans of the images of the basis maps are
  disjoint copies, in direct sum by (4), of D₀=C bU⊆Z.
  In particular |D₀|≤|C||U|, and by (3) there is an exact sequence

      0 → D₀^l → V → R → 0,     |R| ≤ |C||U|(h−l),

  where l=dim L. Since D₀∈s^⊥, Hom(V,D₀)=0 once |V|>|D₀|.
  Thus l≤dim Ext¹(R,D₀)≤|A||R||D₀| by a free presentation.
  Consequently h−l is at least a fixed positive fraction of h.

  There are only finitely many remaining Z. If hom(U,Z)≥2 choose
  b′ independent of b. By (5) the space Hom(Z,V)b′ has dimension
  hom(Z,V) and misses L, giving the required bound. Otherwise
  b is unique up to scalar. By maximality of U, (6) fails.
  Then for some X∈N there is a **single** a₀:U→X which fails to
  extend along b after every embedding of X in a negative.
  Indeed, if each single map on each X could be made to extend,
  pass successively to enlargements for a basis of Hom(U,X),
  preserving the previous solutions. This would give (6).
  Now Hom(X,V)a₀ misses L. Any nonzero overlap would witness
  such an extension after embedding a finite part of Y into
  a negative. This space has dimension hom(X,V). In both
  cases the lower bound on the codimension grows linearly in |V|.

## Passing from linear spaces to all factorizations

For completeness, in an h-dimensional space H the nonzero
decomposable tensors in the intersection with the image of (5)
have closure of dimension at most

    max{largest dimension from the two linear cases, (h+2)/2}.   (8)

Only finite tensor spaces are needed since the preimage of the
intersection in (5) is finite-dimensional. Work over an algebraic
closure and take the closure of the k-points of the cone. Each
irreducible component has dense k-points, by first removing the
other components. If one tensor factor is projectively fixed on
it, a k-point specifies that factor and the linear case applies.
Otherwise take two nonzero k-points with both pairs of factors
independent. The tangent spaces to the rank-one cone at these
two tensors intersect in dimension two. Indeed at b⊗c the space
is b⊗(−)+(−)⊗c by the two-rowed minors, and the intersection
is spanned by the two cross tensors. Each tangent space of the
component has dimension at least the dimension of the component
and lies also in H. Adding the two spaces proves (8).

The union for a fixed V⊆Y is finite, so its codimension tends
uniformly to infinity. Include the zero map among the exceptions.
A general r-plane misses this cone off zero when its codimension
is at least r, by projective dimension and the Grassmannian
incidence bound. Such planes exist over k since k is infinite.
This proves the theorem.

The prohibition in (1) concerns a factorization through **one**
member. An expression as a sum of maps through smaller objects
is a different condition. Also the conclusion concerns a chosen
copy of U. A different copy in the same V can have many
intermediate negative submodules.
