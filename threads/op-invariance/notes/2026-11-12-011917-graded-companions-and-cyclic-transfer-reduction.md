# Graded companions reduce universal OP to integer-shift covers

Date: 2026-11-12T01:19:17+09:00
Agent: Codex /root (constructing agent)
Status: proved/agent; not independently audited or owner-checked

## Fresh campaign mandate

Owner direction, 2026-11-12, active goal:

> settle equidistribution conjecture for quotient-closed and submodule-closed subcats of rep-fin algebra over an algebraically closed field.

Owner direction, 2026-11-12, clarification during this campaign:

> You can use covering or any methods. This is separated fresh new campaign.

Interpretation (agent): this is a fresh full-resolution campaign on universal
graded OP over algebraically closed fields, in every characteristic. All
mathematical routes, including covering theory, are available in this campaign.
The earlier campaign's pauses remain historical directions, not restrictions
on this campaign. No manuscript editing or new durable thread is requested.

The target is R_Q(A;q)=R_S(A;q) for every finite-dimensional
representation-finite algebra A in this scope. Subcategories are full,
isomorphism-closed and additive; closure includes quotients or submodules of
finite direct sums. Size counts indecomposable isomorphism classes. Morita
reduction allows A to be basic; modules here are right modules.

Resolution requires a proof in this full scope or a certified counterexample.
Reductions and bounded checks are progress only. Independent audits remain
deferred under standing research conventions. Return conditions are resolution, a necessary
owner dependency, a precise obstruction, or diminishing expected value under
the campaign contract. The present note is a progress checkpoint, not a
resolution or a change to the goal.

## 1. The companion preserves both closure lattices

Write V=ind A, C=gr_rad(add V), and let A0 be the graded projective
companion realizing C as mod A0. We use precisely the following existing
inputs:

1. [multiplicative-basis-conceptual-proof:47](../../multiplicative-basis-conceptual-proof/CLAIMS.md#47-artin-graded-companions-and-finite-representation-directed-grading-intervals):
   A0 is representation-finite, with the same labelled full valued AR
   translation graph, including projective and injective boundaries. Its
   normalized indecomposables X0 are graded, and
   Hom_A0(X0,Y0)_d=C(X,Y)_d. In particular these Hom spaces vanish for d<0;
   their degree-zero parts are scalar identities at equal labels and zero
   otherwise.
2. [op-invariance:32](../CLAIMS.md#32-finite-valued-ar-graphs-determine-factor-hom-lengths-and-quotient-closures):
   that marked valued graph determines all Fac and Sub closures on its
   indecomposable labels.

Consequently the object correspondence X↦X0 gives, separately,

```text
L_Q(A) ≅ L_Q(A0),             L_S(A) ≅ L_S(A0),
R_Q(A;q)=R_Q(A0;q),           R_S(A;q)=R_S(A0;q).       (1)
```

Indeed the two closure operators agree on every labelled subset by input 2.
This proves the lattice assertions and preserves cardinality. No equivalence
mod A≃mod A0 or transport of individual short exact sequences is asserted.

Thus nonstandard characteristic-two forms are not a separate obstruction to
this counting problem. This deduction uses the graded-companion result and
AR reconstruction, not a claim that all algebras are standard. The inherited
companion proof is constructing-agent work at its recorded scope; this note
does not independently audit it.

## 2. A directed cover with an integer-shift action

Let G be the category of finite-dimensional Z-graded A0-modules, with
degree-zero maps. For a graded module M put M⟨s⟩_a=M_(a-s). Every
indecomposable of G is exactly one X0⟨s⟩, with X in V and s in Z.

For completeness, the elementary exhaustion argument is as follows. If Z
is graded indecomposable, decompose its underlying module into the known
X0 and write 1_Z=Σ_j f_j g_j using the splitting maps. Taking homogeneous
degree zero gives

```text
1_Z = Σ_(j,d) (f_j)_d (g_j)_(-d).
```

End_G(Z) is local by graded Fitting. One summand is therefore a unit,
exhibiting Z as a graded summand of a shift of an X0. Since that X0 is
indecomposable even ungraded, the summand is the entire shift. Conversely
each shift is indecomposable. Distinct labels remain distinct after forgetting
grading, and a nonzero finite-dimensional graded module is not isomorphic
to a nontrivial integer shift of itself.

The graded Hom formula is

```text
Hom_G(X0⟨s⟩,Y0⟨t⟩)=C(X,Y)_(s-t).                    (2)
```

A nonzero nonisomorphism between indecomposables thus forces s>t. Hence G
has no oriented cycle of nonzero nonisomorphisms. There is a uniform bound
h on the nonzero degrees of C, because the radical of add V is nilpotent.
Each object consequently has only finitely many incoming and outgoing Hom
neighbours. Translation s↦s+1 acts freely and has |V| orbits.

Equivalently G is the finite-support module category of the usual integer
grading cover of A0. Every finite interval of projective vertex heights
gives a representation-directed algebra, as established in the companion
input. The cover need not be connected or universal.

For a shift-invariant set U of indecomposables in G let F(U) be its set of
underlying A0-labels. Then

```text
L_Q(G)^Z ≅ L_Q(A0),             L_S(G)^Z ≅ L_S(A0),
|U/Z|=|F(U)|.                                          (3)
```

Here closure in G means quotients or subobjects in its abelian category,
including finite sums. To prove the nontrivial direction, decompose an
ungraded epimorphism into its finitely many homogeneous components. Put their
shifted sources in one direct sum. The resulting graded map is epic: the
sum of the component images contains the image of the original epimorphism.
Shift invariance puts its source in add U. For a monomorphism, put the
homogeneous components into a direct sum of shifted targets. The resulting
map is monic because the intersection of their kernels is contained in the
kernel of their sum. The converse directions follow by forgetting grading,
which is exact and preserves the indecomposable labels. This is the direct
graded version of [claim 15](../CLAIMS.md#15-push-down-transfer).

Combining (1) and (3) reduces universal OP to orbit-graded equidistribution
for this particular class of integer-shift directed covers. The earlier
examples with arbitrary free *universal* deck group remain valid, but they
do not force the use of a universal cover. Arbitrary free-group voltage
identities are therefore no longer a necessary intermediate target.

## 3. Every finite period is another representation-finite algebra

For m≥1 let A_m be the finite grading-cover algebra with heights Z/mZ.
Its finite modules are precisely Z/mZ-graded A0-modules with degree-zero
maps. The underlying vector-space dimension is m dim_k A0, and A_1=A0.
This construction works even when char k divides m: it uses a grading
category, not averaging a finite-group action.

Exactly the same homogeneous-splitting proof, now with degrees in Z/mZ,
shows that every indecomposable is X0⟨s⟩ with s in Z/mZ. These m|V|
objects are pairwise nonisomorphic. For the only extra point, an isomorphism
between two shifts of the same label would be an invertible ungraded
endomorphism homogeneous in a nonzero residue degree. Such an endomorphism
has no degree-zero scalar term in C(X,X); all its integer-degree components
have positive degree and lie in the nilpotent radical. It cannot be a unit.

Thus A_m is representation-finite over the same field and has m|V|
indecomposables. Applying the componentwise epi/mono argument above to maps
homogeneous modulo m identifies its two closure lattices with the
m-periodic closed subsets of ind G. A modulo-m homogeneous map decomposes
into integer-homogeneous maps; their sources or targets differ by multiples
of m, which are available by periodicity.

This also identifies the relevant grading: an m-periodic subset has size
the number of chosen labels in m successive heights, not its infinite
cardinality upstairs.

## 4. Finite transfer matrices with no lift multiplicities

Choose h≥1 so C(X,Y)_d=0 for d>h, for every pair X,Y. Encode a subset of
ind G by the sequence a_t⊆V of labels selected at shift t. The alphabet is
the finite set Σ=2^V.

Quotient closure is a constraint on each block (a_t,...,a_(t+h)). For
each X not in a_t take the sum of the images of all homogeneous maps

```text
Y0⟨t+d⟩ → X0⟨t⟩,       Y in a_(t+d), 0≤d≤h.         (4Q)
```

The block passes exactly when this sum is proper in X0⟨t⟩ for every such
X. These are precisely the full traces from the selected indecomposables:
(2) excludes every source outside the displayed range. A basis of each Hom
space suffices, so only finitely many maps are involved. Thus passing all
blocks is equivalent to quotient closure, including collective generation.

Submodule closure is likewise a block condition. For each X not in a_(t+h)
take the intersection of the kernels of all homogeneous maps

```text
X0⟨t+h⟩ → Y0⟨t+h-d⟩,   Y in a_(t+h-d), 0≤d≤h.      (4S)
```

It must be nonzero. These are exactly the full rejects; the empty
intersection is the entire nonzero module. Write χ_Q and χ_S for the
two block indicators.

Define matrices T_Q(q),T_S(q) over Z[q], indexed by Σ^h. The only possible
transition is

```text
(a_0,...,a_(h-1)) → (a_1,...,a_(h-1),b).
```

Its entry in T_ε(q) is q^{|a_0|}χ_ε(a_0,...,a_(h-1),b), for ε=Q,S;
all other entries are zero. Then for every m≥1,

```text
tr(T_Q(q)^m)=R_Q(A_m;q),
tr(T_S(q)^m)=R_S(A_m;q).                               (5)
```

To see this, a closed walk of length m in this block graph is exactly a
labelled m-periodic sequence (with its cut at height zero). Overlap of
successive blocks forces all entries, also when m<h. The product of the
weights is q^{Σ_(t=0)^(m-1)|a_t|}. The block predicates are exactly closure
by (4Q) and (4S); Section 3 identifies their models with subcategories of
A_m. No choice of an automaton lift remains, so no signed exterior-power
normalization is needed for this transfer construction.

In particular original OP for A is exactly tr T_Q=tr T_S. For a fixed
companion, equality at every finite period is equivalent to

```text
det(I-z T_Q(q)) = det(I-z T_S(q)).                      (6)
```

Indeed over Q(q)[[z]], log det(I-zT)=−Σ_(m≥1)tr(T^m)z^m/m.
The two matrices have the same dimension, so (6) also says that their
characteristic polynomials agree. Since every A_m is in the original
representation-finite class, universal OP is equivalent to (6) for every
graded companion in Section 1. This is an equivalent-strength finite
spectral formulation, not a proof of the identity.

## 5. Remaining gap and the next discriminator

The new reduction removes the characteristic-two standardness barrier and
the necessity of arbitrary free deck groups. It does **not** prove integer-
periodic sorting or the equality of the two transfer spectra.

The older finite-rank cyclic Coxeter character in claim 19 is not
automatically the transfer in (5). Integer translation can shift infinitely
many nonperiodic full τ-orbits; finite-rank Coxeter labels require an
additional reduction. The finite block matrices above avoid that assumption.

Likewise the representation-directed theorem on finite grading intervals
counts all closed subcategories there, with its actual boundary conditions.
It does not directly count periodic subsets or identify the spectra in (6).
The recorded failure of finite-window sorting restriction still applies.

The next concrete question is whether finite-interval directed OP supplies
enough boundary identities to compare these transfer spectra, or whether
one can construct a direct spectral correspondence using trace and reject.
Any use of a finite-window partition function must retain its boundary
conditions; equality of one scalar sequence is not by itself a spectral
identity. Generality is preserved throughout: no cyclic/Nakayama restriction
on the original algebra has been made.

## Canonical implications

- Record the fresh all-methods universal campaign and its unchanged full
  target; the conjecture remains open.
- Add the companion/integer-cover/finite-period transfer theorem as claim 34.
- Replace the old necessity of arbitrary free-deck transport by the
  integer-shift route for this campaign. Preserve the older results at their
  stated universal-cover and finite-rank Coxeter scopes.
- No computation, data output, manuscript edit, independent audit, or
  owner verification is claimed.
