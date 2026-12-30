# Strong Sperner certificates for the finite gentle rank-four catalog

Date: 2026-09-11T12:26:51.545176+09:00
Agent: /root
Status: verified-computationally over F5

Every one of the 268 representation-finite gentle four-vertex presentations
in the existing complete catalog has a strongly Sperner wide-subcategory
lattice over F5. This is a finite boundary for Enomoto's general conjecture,
not a resolution of it or of the active free-choice goal.

A finite ranked poset is strongly Sperner if, for every k, the greatest size
of a union of k antichains equals the sum of its k largest rank sizes.
Enomoto states this conjecture for τ-tilting finite wide lattices on his
[public Questions page](https://haruhisa-enomoto.github.io/questions/#wide-subcategories),
checked September 11, 2026. It is separate from the now-refuted dual-realization
question. The finite test here does not address arbitrary rank, arbitrary
algebras, or symmetric Boolean decompositions.

## Input and reconstruction

The input is `data/brick-conjectures/gentle-rank-four-completion.json`.
The [owning manifest](../../../results/brick-conjectures/gentle-rank-four-completion.md)
and Claim 31 certify its complete indecomposable lists and Hom tables over F5,
with upward torsion covers labelled by bricks. Its 268 presentations are
complete up to vertex relabelling and opposite. Exact module duality preserves
the inclusion order on wide categories, so the opposite identification is
valid for this test.

For each torsion class T, intersect all its lower covers to obtain U, using
U=T=0 at the bottom. The wide subcategory is W=T∩U^⊥ and its simples are
the incoming brick labels at T. This gives all wide subcategories, with
rank equal to the number of simples. These reconstruction facts and their
Asai–Pfeifer source locators were checked in the preceding
[wide-duality proof](2026-09-11-111914-finite-wide-lattices-need-not-have-realizable-duals.md#reconstructing-the-wide-lattice-from-the-hom-table).
The maintained helper `lib/finite_wide_lattice.py` implements just these
finite-set operations. An A2 test checks that the torsion pentagon becomes
a rank-two wide lattice with three atoms.

## Certificate argument

Let P be one of these wide lattices and [k] a k-element chain. If F is a
union of k antichains of P, no chain of F has more than k elements. For x∈F,
let r(x) be the greatest length of a chain in F ending at x. The assignment
x↦(x,k−r(x)) embeds F as an antichain of P×[k], since x<y implies r(x)<r(y).
Therefore a chain cover of P×[k] by m chains bounds |F| by m.

Construct the bipartite graph having left and right copies of P×[k], with
an edge a_L→b_R precisely when a<b in the product order. A matching of
size |P|k−m gives a partition into m chains: matched edges give each vertex
at most one predecessor and successor, and strict order excludes cycles.
This argument requires only checking the matching, not trusting that a
matching algorithm found an optimum.

For k=1,2,3,4 the stored certificate supplies a matching with
m equal to the sum of the k largest rank sizes of P. The corresponding
rank levels themselves attain m as a union of k antichains. This proves
the required equality. For k≥5 all of P is such a union and the assertion
is immediate. The verifier checks every edge, endpoint uniqueness and
matching size directly. All 268 certificates pass.

The [manifest](../../../results/brick-conjectures/gentle-rank-four-sperner.md)
contains commands, software versions and local output paths. No new algebra
or module computations are used by this verification: the existing QPA
catalog remains its mathematical input. No claim of characteristic transfer
is made here.

## Canonical implications

Claim 34 records this finite boundary. Enomoto's full strongly Sperner
conjecture remains open. The goal stays active and its resolution count
remains 37.
