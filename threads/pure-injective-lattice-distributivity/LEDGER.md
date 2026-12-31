# Thread: pure injective lattice distributivity

Status: dormant (owner status audit 2026-12-30; original conjecture resolved, legacy results updated 2026-12-31)
Active mode: none (dormant)
Last updated: 2026-12-31T19:15:59+09:00 by Codex
Claim catalog: [CLAIMS.md](CLAIMS.md)
Active state: none (dormant; historical handoff in [`ACTIVE.md`](ACTIVE.md))
Strand mandate: [CAMPAIGN.md](CAMPAIGN.md)

## Paper attribution — 1 October 2026

The checked v2 of the original purity paper still states purity implies lattice distributivity as a conjecture. Its classification assumes distributivity, so it is not a later proof attribution for our agent theorem.

Statement and version comparisons: [purity](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#purity). Proofs were not audited in this update.

## Owner direction

The owner authorized a full-resolution campaign to prove any conjecture by an
idea similar or analogous to arXiv:2608.03856v1, allowed free pivots, and asked
that substantial targets be separated into threads. This thread was the completing
strand of the now-resolved [`terminal-ideas-campaign`](../terminal-ideas-campaign/LEDGER.md).

On 2026-08-05, after the conjecture was proved and audited, the owner judged
one theorem too small for a paper and authorized a theory-development program
in this thread around the result: new conjectures, proofs, and computations
on purity of injective coresolutions for incidence algebras of lattices and
posets. The general-algebra question stays with
[`pure-coresolution-auslander-regularity`](../pure-coresolution-auslander-regularity/LEDGER.md).
See [CAMPAIGN.md](CAMPAIGN.md).

## Exact conjecture and status

Gottesman--Klász--Kleinau--Marczinzik conjectured that if the incidence algebra
`KL` of a finite lattice has a pure minimal injective coresolution, then `L` is
distributive (arXiv:2511.03385v2, TeX lines 473--477). The source reports
verification through ten-element lattices. Its current v2 was submitted on
2025-12-02, and an exact literature search on 2026-08-05 found no later proof
or refutation. Claim 2 now proves the conjecture over every field at its full
posed scope; its evidence status is `proved/agent`, pending owner checking. A
second-agent audit on 2026-08-05 verified all citations, re-derived the full
argument, and confirmed both concrete assertions computationally on five
lattices over `GF(2)` and `GF(3)`; no gap was found
([audit note](notes/2026-08-05-200409-claim2-audit.md)).

## Current theory map

Lattices are now completely understood degree by degree (claim 3): `I^0` is
always pure; `I^1` is pure iff `L` is distributive (this subsumes and
strengthens the original conjecture, whose proof is claim 2); the purity
depth is `0`, `1`, or `infinity`, with `infinity` exactly at ideal lattices
of upward-linear posets, making the
Gottesman--Klász--Kleinau--Marczinzik classification unconditional; the
two-sided pure lattices are the divisor lattices.

For posets the program has built a machinery layer (claims 4--6): purity
reduces to bounded posets via the degree-zero theorem; grades of interval
and relative antichain modules are computed by an exit-set criterion that
collapses, for bounded posets, to the lattice `meet C = a` condition;
`Ext^{>=1}` into `P(z)` vanishes for `z <= a`; `Ext^1(N, P(b))` is
`Hom(N, P(m)/P(b))` when `N` has no top support; and Auslander regularity
forces `I^1` purity. The converse fails: the bounded `K(2,3)` family has
`I^0, I^1` pure without Auslander regularity (claim 7), so `I^1`-purity is
a genuinely new invariant that coincides with Auslander regularity exactly
on lattices.

An exact GF(2) census of all 89 bounded posets with at most 7 elements
(with the unbounded case closed by claim 4) found: purity always implies
Auslander regularity; all 13 pure posets are distributive cover-monotone
lattices; every impure poset fails first at degree 1 or 2; every decided
degree-1 failure has an exit-set certificate; the two-sided pure posets
are the 9 divisor lattices. Data:
`data/pure-injective-lattice-distributivity/census-n7.json`, script
`experiments/pure-injective-lattice-distributivity/poset-purity-census.py`.
At the next boundary, claim 8 checks a sharper terminal-grade mechanism on
all 407 bounded posets with at most 8 elements. Among the 304 whose simples
are perfect, every one of the 2,308 indecomposable injectives contains a
principal interval submodule whose grade equals the injective's projective
dimension. Together with claims 1 and 4, this proves computationally over
GF(2) that purity implies Auslander regularity for all posets through eight
elements. It does not classify all pure eight-element posets.

Claim 9 extends the implication boundary to all posets through nine elements
over `GF(2)`. The injective-by-injective terminal-grade assertion first fails
for two injectives over two nine-element posets, but every one of the 1,361
simple-perfect non-Auslander-regular algebras through nine elements still has
a higher-grade principal interval in some injective. Thus the obstruction is
global across the injective family rather than local to every injective.

Claim 10 answers the paper's perfect-antichain question without the canonical
resolution's minimality assumption: for every antichain module, its grade and
projective dimension are the lowest and highest reduced-cohomology degrees of
explicit non-dominating simplicial complexes. Perfectness is exactly
concentration in one common degree. This is a full topological criterion; a
shorter lattice-theoretic enumeration remains a possible refinement.

Claim 11 refutes our internally proposed completeness of principal-interval
certificates for `I^1` impurity. This auxiliary conjecture is not stated in
the source paper. A nine-element bounded poset has an impure `I^1`, witnessed
by the thin two-source fork `3 -> 7 <- 4` inside an `I(7)` summand, but none of
its 62 eligible principal intervals satisfies the exit criterion. An explicit
minimal projective resolution proves that the witness has grade two over every
field; QPA checks it over `GF(2)` and `GF(3)`. The exact `GF(2)` boundary census
found no failure at eight vertices and exactly this failure at nine. A complete
degree-one certificate must therefore allow more than one minimal support
vertex.

Claim 12 supplies the complete internal replacement. A submodule of an occurring thin
injective `I(x)` is a thin up-set `W` in the principal ideal below `x`, and
`Hom(K[W],P(m)/P(b))` has one basis vector for each connected component of
`W intersect D_b` with no upward exit inside `D_b`. Combining this formula
with cosyzygy detection gives an exact field-independent combinatorial
characterization of `I^1` purity. Principal intervals are the unique-minimum
special cases; the claim 11 fork is the first multi-minimal obstruction.

Claim 1 remains a reusable general-algebra consequence of purity. It is not
needed for Claim 2.

## Poset questions resolved on 31 December 2026

The [sixteen-element counterexample](notes/2026-12-31-190011-a-pure-incidence-algebra-which-is-not-auslander-regular.md) refutes Conjecture A over every field. Its regular coresolution is pure, including on mixed submodules, but a degree-one summand has projective dimension two. Thus the positive implication and global interval test in the small censuses do not extend. The [punctured Boolean family](notes/2026-12-31-185343-punctured-boolean-lattices-realize-every-finite-purity-depth.md) refutes Conjecture B and realizes every positive finite depth. The lattice trichotomy stands.

The [classification by relative order complexes](notes/2026-12-31-190148-a-classification-of-pure-finite-posets-by-order-complexes.md) answers the paper's finite-poset problem over each given field. It gives a test for each term, and reduces Claim 12's test of all up-sets to one common-lower-bound check per label. These are constructing-agent results without independent audit or owner check.

## Current opportunities

- Simplify claim 10's cohomology-concentration criterion into structural
  lattice classes, or enumerate its field-dependent torsion phenomena.

## Durable claims

See [CLAIMS.md](CLAIMS.md).

## Resolution boundary

The lattice conjecture is proved. [Claim 14](notes/2026-12-31-190011-a-pure-incidence-algebra-which-is-not-auslander-regular.md) also refutes the general implication of arXiv:2511.03385v2, TeX lines 468–471, as a direct consequence of the bounded-poset result. Its [separate campaign](../pure-coresolution-auslander-regularity/LEDGER.md) stays parked.

## Durable caution

The proof establishes `grade J[a,x] >= 2`, which is exactly what is needed to
contradict purity of `I^1`; it does not claim that every such interval module
has grade exactly two. Auslander regularity still does not by itself make
indecomposable injectives perfect, so the earlier caution about assuming
`grade I = pd I` remains valid outside this resolved argument.
