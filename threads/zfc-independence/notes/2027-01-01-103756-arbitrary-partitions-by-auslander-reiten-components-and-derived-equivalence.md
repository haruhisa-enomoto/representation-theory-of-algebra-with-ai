# Arbitrary partitions by Auslander–Reiten components and derived equivalence

Date: 2027-01-01T10:37:56+09:00
Agent: Codex /root
Status: proved/agent, using the cited constructions at proved/agent status.
No independent audit or owner check.

## 1. Fixed algebras, finite modules and arbitrary partitions

Fix a prime field, for instance 𝔽₂. There is **one** connected
split basic finite-dimensional symmetric algebra Λ over it with
the following property. For any consistent computably axiomatized
extension T of ZFC one can give a computable list of absolutely
indecomposable nonprojective finite Λ-modules Z₀,Z₁,… for which
**every partition** of the standard natural numbers is consistent
with T as their partition by Auslander–Reiten component.

Here and below this means the diagram consisting of every positive
and every negative assertion on standard indices is jointly consistent.
One can use the same list for any uniformly effectively axiomatized
family of individually consistent theories, including incompatible
ones. Only the choice of a column in a fixed array depends on the
list of theories. All algebraic assertions in a diagram can hold
simultaneously over **every** extension of the chosen prime field.

For the same pair of indices the following relations agree provably.

1. Same Auslander–Reiten component, stable or full.
2. Same τ-orbit, or same two-sided syzygy orbit.
3. A k-linear triangle autoequivalence of the stable category sends
   Zᵢ to Zⱼ. Requiring a derived origin gives the same answer.
4. Zᵢ belongs to thick(Zⱼ) in the stable category.
5. The Betti numbers of Zᵢ are O(those of Zⱼ).
6. Some stable map Zᵢ→Ωⁿ Zⱼ is nonzero for some integer n.

The modules have a uniform polynomial growth degree in both directions,
are nonperiodic and have zero self-Ext above a common cutoff. In the
actual standard calculation all distinct designated indices belong
to different components. Every decision procedure constant on
components gives identical results on this whole list, even if
required to work only on a fixed larger computable family in the
construction. One may single out Z₀. The answers for membership in
**its** component can be prescribed arbitrarily.

## 2. Derived equivalence and Serre orbits

Simultaneously, the very same equivalence relation is realized by
each of these lists of algebras. Each list consists of connected
split basic algebras of bounded Loewy length with fixed simple count.

* For symmetric Σᵢ, derived equivalence, equivalently connectivity
  by tilting steps of width at most one.
* For Aᵢ with a common directed quotient by a heredity ideal at
  one vertex, derived equivalence. These algebras are quasi-hereditary,
  of bounded global dimension, with isometric integral Euler forms.
* For Bᵢ, derived equivalence, equivalently connectivity by
  irreducible tilting mutations of algebras. In positive cases
  there is a unique basic tilting complex on the first side with
  that end algebra, up to common shift and isomorphism. For two
  different designated standard indices **each standard bound**
  on its width is provably impossible, even though existence of
  an equivalence is consistent.

On each list all computable derived invariants with decidable
equality agree, in the sense of §4. In positive characteristic
one may in particular take the entire Hochschild cohomology rings
and their graded actions on the duals of Hochschild homology.

There is also a fixed connected algebra H of acyclic quiver with
objects Pᵢ in Dᵇ(mod H), cohomology in degrees 0,1 only and class
zero, and an integer h>1. The same equivalence relation is given
by each of the following.

* Pᵢ and Pⱼ lie on the same orbit of S[−h] for the Serre functor S.
* Some k-linear triangle autoequivalence sends Pᵢ to Pⱼ.
* Pᵢ lies in the smallest thick subcategory containing Pⱼ and
  stable under S and its inverse, or even in the thick closure
  of its full autoequivalence orbit.

Instead of demanding agreement across the lists, one can give a
different partition for each by taking disjoint rows of addresses.

## 3. The enumerable relation

Use the [proof-search lemma](2027-01-01-100525-finitely-generated-modules-and-simultaneous-independence-over-zfc.md) §2 with the
[simultaneous version](2027-01-01-102118-independence-with-all-ordinary-halting-questions-settled-correctly.md) §1. For each program enumerating
a list of extra axiom schemes use a column e and a corresponding
partial program Pₑ. Equivalently encode a uniform family of theories
by one e, dovetailing the proof search over its members. When all
the indicated theories are consistent, Pₑ never halts on a standard
input. But the equality of Pₑ with **any** prescribed program as a
partial function is consistent with each of them.

Enumerate a graph with distinguished vertices (e,i), i≥0, and
additional vertices described below. Connect two distinguished
vertices within a column when Pₑ at the two indices halts with
the same output. This condition already gives an equivalence
relation after adding the diagonal. No new paths between them
arise from the next step. For each pair of different distinguished
vertices u,v (ordered by code) and each partial program d add
a separate vertex w=w(u,v,d). Run d(w), using the code of the
vertex as input. On result 0 attach w to u, on result 1 attach
it to v. Do nothing otherwise. Such a vertex has at most one
neighbor in every model.

Take the reflexive equivalence closure E, computably enumerable
by finite paths, on a standard numbering of all the vertices.
Use as the designated sequence the distinguished vertices of
column e. In ordinary arithmetic distinct members are unrelated.
Every desired partition of finitely many of them is obtained by
prescribing a finite table of equal outputs exactly within its
blocks. The graph description proves in ZFC that even nonstandard
paths give no unintended identifications. Compactness realizes
the entire prescribed partition on the standard indices. For a
computably given labeling one may instead assert equality with
the entire labeling program, with internal consequences as given
by the computation of that program.

## 4. Computable invariants

This combines the preceding choice of Pₑ with the inseparability
argument of [the ordinary realization](../../representation-at-infinity/notes/2027-01-01-093435-inequivalent-algebras-agreeing-on-every-computable-derived-invariant.md), §§1–3.
On the full array, including the additional vertices, no total
computable test constant on E-classes can distinguish two of
the distinguished vertices. Otherwise compare its output with
its value at u, returning 1 on equality and 0 otherwise. If
this is program d, its value on w(u,v,d) contradicts constancy
in either case.

For an invariant of modules or of algebras compose with the
computable realization on that full array. An algorithm defined
only on the designated sublist is not enough. For arbitrary
extensions use prime-field input tables and invariance after
extension. Over a finite prime field through each fixed degree
one can compute the isomorphism class of the truncated graded
two-object category of the diagonal bimodule and its k-dual,
by finite resolutions and brute force change of bases. It is
derived invariant by the two-sided equivalence argument of §3
there. The finitely branching tree of compatible truncated
isomorphisms has an infinite branch. This proves the assertion
about rings and actions, also after extending scalars. It is
unnecessary to assume decidability of isomorphism of infinite
graded rings.

## 5. Algebraic transfer

The following are the precise inputs from representation-at-infinity.
Use [the fixed certificate preparation](2027-01-01-103708-standard-finite-certificates-for-the-counter-bimodules.md) for the two
versions of the counter operations. In applying these results
to the enumeration of §3, use that code and the proof of the
finite-path description in ZFC, **without** assuming the external
nonhalting assertion in the derivation of any equivalence.

* Use [the universal symmetric construction](../../representation-at-infinity/notes/2027-01-01-095601-the-universal-equivalence-relation-for-symmetric-algebras-and-betti-growth.md),
  §§1–4. Its growth-separated reversible permutation takes
  prescribed checkpoints xᵢ from the equivalence closure of
  an arbitrary enumeration. All its designated orbits are
  infinite. On different orbits its configuration sizes have
  unbounded ratios in both directions at positive times.
  The construction over Λ uses the
  [complete resolutions](../../representation-at-infinity/notes/2027-01-01-092504-every-reversible-counter-runs-on-gorenstein-projectives.md) and
  [symmetric induction and component calculation](../../representation-at-infinity/notes/2027-01-01-095117-undecidable-periodicity-and-auslander-reiten-components-over-a-fixed-symmetric-algebra.md),
  including §3 there for full as well as stable components.
  These give §1(1)–(5) together with orthogonality in all shifts
  on different orbits. This proves (6) too, since the identity
  in the stable category is nonzero. The uniform loop choice
  in §4 of the symmetric construction gives Σᵢ.
* Apply the [ordinary realization](../../representation-at-infinity/notes/2027-01-01-093435-inequivalent-algebras-agreeing-on-every-computable-derived-invariant.md), §1, to the
  same E, with its [distance formula](../../representation-at-infinity/notes/2027-01-01-093253-all-tilting-distances-and-derived-automorphisms-along-a-syzygy-orbit.md). This gives
  Bᵢ and uniqueness because two shifts identifying the modules
  on that realization would imply periodicity. For any fixed
  standard bound b, the syzygy identifications for |j|≤b all
  fail in the standard calculation for distinct designated
  indices. The corresponding finite checkpoint calculations
  can be verified. More explicitly the stable-map formula
  (6) in [the resolution construction](../../representation-at-infinity/notes/2027-01-01-092504-every-reversible-counter-runs-on-gorenstein-projectives.md) uses
  the finite support of the graded maps for each such shift.
  Alternatively compute the finitely many syzygies and
  cosyzygies over the prime field and test isomorphism over
  its algebraic closure by the determinant polynomial on the
  Hom space. Failure there implies failure over every extension.
  The distance formula now rules out width ≤b. This is a
  separate proof for each standard b, with no universal
  quantifier over b inferred.
* Use [the quasi-hereditary realization](../../representation-at-infinity/notes/2027-01-01-103204-derived-equivalence-is-undecidable-even-for-quasi-hereditary-algebras-with-one-fixed-directed-quotient.md) §§1–2
  with the same growth-separated permutation. The inputs to
  its gluing are exactly the [two-degree Serre construction](../../representation-at-infinity/notes/2027-01-01-102556-reversible-computations-by-serre-orbits-in-two-cohomological-degrees.md),
  §§2–6, and fixed bounded projective complexes and ordinary
  finite linear algebra. This gives Aᵢ. Use Pᵢ=P_{xᵢ} of that
  two-degree construction itself for the last assertion of §2.
  Indeed S P_x=P_{Tx}[h] up to isomorphism for the elementary
  transition permutation T here. Total cohomology dimension
  is bounded above and below by positive multiples of the
  sixth power of the configuration size. Thus the ratios of
  total cohomology dimensions of SⁿPᵢ and SⁿPⱼ are unbounded
  on different orbits in each order. A fixed triangle
  autoequivalence commutes with S and multiplies total
  cohomology dimensions by at most a fixed factor, by
  truncations and filtrations by the finitely many simples.
  The upper bound by a constant times the growth of Pⱼ
  persists under finite sums, shifts, cones and summands.
  This excludes membership in the larger thick subcategory
  on different orbits. On one orbit a power of S[−h] suffices.

All the equivalences used here concern k-linear functors. The
existence of the finite data is algorithmic with the indicated
preparation. Their dimensions have not been minimized. On fixed
finite tables over 𝔽₂ these independence assertions use models
with nonstandard integers. They do not produce forcing extensions
which change an orbit of two fixed finite modules.
