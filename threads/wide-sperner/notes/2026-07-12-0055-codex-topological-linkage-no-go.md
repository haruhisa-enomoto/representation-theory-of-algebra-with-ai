Date: 2026-07-12 00:55 JST
Agent: codex
Type: proof

# Shellability, CM topology, and mutation-style chamber connectivity do not force the linkage cut

This note attacks the symmetric-linkage min-cut through the order complexes of
rank windows and through the tau-exceptional/cluster-morphism topology.  The
outcome is a sharp no-go, not a resolution of the main conjecture.

There is an explicit rank-symmetric, rank-unimodal **distributive lattice**
whose order complex is EL-shellable (hence balanced, shellable, and
Cohen--Macaulay) and whose maximal-chain graph is connected in every interval,
but which fails a symmetric linkage.  A twofold expansion strengthens the
countermodel to have at least two middles in every rank-two interval while
retaining shellability and interval chamber connectivity.  The expansion is
not a lattice; this pinpoints the lattice identities used by the five-path
theorem of `2026-07-12-0048-codex-two-sided-lock-and-five-path.md` as genuine
extra structure, rather than a consequence of topology.

## 1. The exact topological translation

Let `P` be graded of height `n`, and fix `i<n/2`.  Let `Delta_i(P)` be the
order complex of the induced rank window

    P_i union P_(i+1) union ... union P_(n-i).

Its facets are exactly saturated paths from `P_i` to `P_(n-i)`.  It is
balanced by rank.  Therefore:

- an `i`-linkage is a family of `w_i` pairwise vertex-disjoint facets;
- a linkage vertex cut is a vertex transversal meeting every facet;
- the facet-path hypergraph has the Konig equality `nu=tau`, by ordinary
  vertex-capacitated Menger in the layered cover DAG.

If the Whitney vector is symmetric and unimodal, every rank color class in
the window is a transversal of size at least `w_i`, and the endpoint color
classes have size exactly `w_i`.  The desired linkage assertion is thus

    tau(Delta_i(P)) = w_i.                                  (1.1)

Shellability or Cohen--Macaulayness does not imply (1.1), even with all the
numerical hypotheses.

## 2. A 42-element EL-shellable lattice failing the cut

Let `Q` have minimal elements `a1,a2,a3,a4`, maximal elements
`b1,b2,b3,b4`, and relations

    a1 < b2,b3,b4;
    a2 < b1,b3,b4;
    a3 < b1,b2;
    a4 < b1,b2.

The relation matrix is symmetric, so `sigma(ai)=bi`, `sigma(bi)=ai` is an
order reversal.  Put `L=J(Q)`, the distributive lattice of order ideals,
ranked by cardinality.  The map

    I |-> Q minus sigma(I)

is a rank-reversing lattice anti-automorphism.

An ideal is a pair `(X,Y)` with `X subset {a1,...,a4}` and
`Y subset {bj : N(bj) subset X}`.  Summing
`t^|X|(1+t)^(#{eligible bj})` over the sixteen choices of `X` gives

    W_L(t)=1+4t+6t^2+6t^3+8t^4+6t^5+6t^6+4t^7+t^8.         (2.1)

Thus `L` is rank-symmetric and rank-unimodal.

It is EL-shellable by a self-contained standard labeling.  Fix a linear
extension of `Q` and label a cover `I <. I union {q}` by `q`.  In every
interval, maximal chains are the linear extensions of the induced difference
poset; adding its elements in the fixed linear-extension order is the unique
rising, lexicographically first chain.  Moreover, the maximal-chain graph in
every interval is connected, since linear extensions are connected by swaps
of adjacent incomparable elements.

Now take `i=2` and the five ideals

    C = {
      {a1,a2},
      {a1,a2,a3}, {a1,a2,a4},
      {a1,a3,a4}, {a2,a3,a4}
    }.                                                       (2.2)

This is a rank-2--rank-6 vertex cut.  Indeed, every rank-two ideal is a
two-subset of the `a`'s.  A path starting at `{a1,a2}` meets the first member
of `C`.  From any other two-subset no `b_j` is yet eligible, so the next step
must add a third `a`; all four three-subsets occur in `C`.  Hence every path
meets `C`, while

    |C|=5 < 6=|L_2|=|L_6|.                                 (2.3)

The failure is genuinely internal: every rank-two ideal is contained in
every rank-six ideal (the latter contain all four `a`'s), so the endpoint
comparability graph is complete bipartite.

There is also a direct strong-Sperner certificate.  The rank window 2--6 has
`6+6+8+6+6=32` vertices.  Removing `C` leaves no five-element chain, hence
is a union of four antichains by Mirsky, of total size `27`.  The four largest
ranks of `L` total only `8+6+6+6=26`.  Thus `L` fails 4-Sperner by one.

Consequently rank symmetry, unimodality, bounded lattice structure,
EL-shellability/CM, balanced rank coloring, and interval chamber connectivity
do not force the symmetric-linkage bound.

## 3. Adding mutation-style rank-two thickness still does not make topology sufficient

Form a graded poset `L^(2)` by retaining the unique bottom and top and
replacing every other `x in L` by two incomparable twins `(x,0),(x,1)`, with

    (x,e) < (y,f)  iff  x<y in L.

Its Whitney vector is

    (1,8,12,12,16,12,12,8,1).                              (3.1)

Every rank-two interval has twice as many middles as its projection in `L`,
and hence at least two.  Every interval chamber graph remains connected:
project chains to `L`, use adjacent swaps there, and change twin choices one
rank at a time.

The proper order complex of `L^(2)` is exactly the twofold simplicial
expansion of the proper order complex of `L`.  Expansion preserves
shellability (Moradi--Khosh-Ahang, *Expansion of a simplicial complex*,
arXiv:1601.00456, Theorem 2.12), so it is again balanced, shellable, and CM;
the same holds for its rank-selected windows.  This exact theorem was checked
in the arXiv text, although the source download was blocked by the current
execution quota, so no `proved/literature` status is proposed from it.

The ten twins of the five vertices in (2.2) cut every rank-2--rank-6 path,
but rank 2 has size twelve.  Equivalently the surviving window has
`64-10=54` vertices and height at most four, while the four largest ranks
total `16+12+12+12=52`.  Thus `L^(2)` fails 4-Sperner by two.  Endpoint
comparability remains complete.

This second model is not a lattice.  Its role is exact: the purely topological
package supplied by shellability/CM, balanced coloring, no one-middle
rank-two windows, and mutation-like chamber connectivity still cannot prove
the cut.  The graded-lattice triangle-collapse mechanism behind the five-path
theorem is genuinely additional.  The first unresolved six-path `K_(2,3)`
lock from the 0048 note is therefore the correct local frontier; topology
alone cannot exclude persistent locks of that size.

## 4. Literature and categorical audit

The available primary results do not supply a stronger global hypothesis.

- Barnard--Hanson, *Exceptional sequences in semidistributive lattices and
  the poset topology of wide subcategories*, arXiv:2209.11734v1, proves an
  EL-labeling when the sf-bricks admit a reverse-Hom order, in particular for
  representation-directed algebras (local source
  `references/items/arxiv/2209.11734/source/arxiv_v1.tex`, lines 942--1048).
  This is not a theorem for all representation-finite algebras, and section 2
  shows that EL-shellability alone could not finish even if it were.
- Buan--Hanson--Marsh mutation transitivity supplies connectivity of the
  saturated-chain mutation graph and at least two middles in rank-two
  intervals; these are exactly the inputs already converted into the
  two-, four-, and five-path uncrossing theorems.  They do not give the
  cardinal transversal inequality (1.1).
- The tau-cluster morphism category has the wrong capacity object for this
  Menger problem.  Its morphisms, not its objects, are indexed by support
  tau-rigid data.  A projective corank-one reduction already gives two
  parallel morphisms `P` and `P[1]` between the same pair of wide objects
  (`references/items/arxiv/2107.01141/source/BuanHanson_final.tex`, lines
  972--998).  Thus connectivity or homology of its nerve can gain cells
  without gaining a single wide vertex through which a disjoint path may
  pass.  A new faithful object-capacity comparison would be required before
  its topology could imply a linkage.

No checked source gives shellability, Cohen--Macaulayness, or a higher
connectivity theorem for `wide(A)` for every representation-finite `A` that
controls vertex deletion on the `w_i` scale.

## 5. Route verdict

For a topological proof, the sufficient statement would be that deleting
fewer than `w_i` vertices from every `Delta_i(wide(A))` leaves a full facet;
the stronger standard formulation is `w_i`-Cohen--Macaulayness.  The former
is exactly (1.1), hence exactly the linkage target and must not be recorded as
a reduction.  Ordinary shellability/CM controls homological dimension, not
this Whitney-scale deletion robustness.

The viable continuation is therefore not a broad topology route.  It is the
lattice/module-specific exclusion or unlocking of the first six-path
`K_(2,3)` configuration, using brick labels, joins/meets, or exact-sequence
data beyond chamber connectivity.

## Proposed ledger changes

- Add a dead-end guard: EL-shellability, Cohen--Macaulayness, balanced rank
  coloring, rank symmetry/unimodality, and interval chamber connectivity do
  not imply Peckness; the explicit distributive lattice `J(Q)` above is a
  42-element certificate with a five-vertex symmetric-linkage cut.
- Add the twofold expansion as the stronger topology-only no-go: even adding
  at least two middles in every rank-two interval leaves a shellable/CM,
  chamber-connected countermodel.  It is not a lattice and therefore does
  not supersede the five-path lattice theorem.
- Record the tau-cluster morphism nerve capacity mismatch: parallel
  morphisms do not provide distinct wide vertices, so nerve connectivity
  cannot be used as a Menger bound without a new object-capacity theorem.
- No change to the MAIN CONJECTURE status and no ledger edit in this session.
