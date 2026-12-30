# Hereditary completions below the global-dimension boundary

Date: 2026-09-11T14:26:45+09:00
Agent: /root
Status: proved/agent. The strict-range theorem and boundary quiver reduction
passed an independent proof audit by /root/last_layer_audit. The full
conjecture remains open; this is not another campaign resolution.

## Previously recorded target

The target is Hanihara–Iyama's hereditary-completion conjecture in
*Silting correspondences and Calabi–Yau dg algebras*,
[arXiv:2508.12836v2](https://arxiv.org/abs/2508.12836v2),
`references/items/arxiv/2508.12836v2/source/correspondence.tex`,
lines 2225–2228:

For d≥3 and a finite-dimensional, ν_d-finite algebra A with gldim A≤d,
the (d+1)-Calabi–Yau completion of A is F-liftable if and only if A is
hereditary.

This exact conjecture was already recorded as claim 154, in the ledger's
current opportunities, and in the
[11:48 two-vertex note](2026-09-11-114819-two-vertex-detection-for-calabi-yau-completion-liftability.md),
before the owner's restriction to previously recorded conjectures and the
new free goal at 14:04. Its eligibility does not depend on discovery in
adjacent literature during this attack.

Write Π=Π_(d+1)(A)=T_A(Θ), where Θ represents A^![d]. Put
C(Π)=per Π/pvd Π and F=add Π * add Π[1] * ... * add Π[d−1].
F-liftability means that every d-cluster-tilting object of C(Π) has a
silting lift in F. We use right modules and
H^i(X[s])=H^(i+s)(X). In the present global-dimension range Π is connective,
and ν_d-finiteness is equivalent to finite-dimensionality of H^0Π.

## Theorem

Let k be algebraically closed, d≥3, and A a finite-dimensional k-algebra.

1. If gldim A<d, then Π_(d+1)(A) is F-liftable if and only if A is
   hereditary. There is no additional quiver hypothesis.
2. Suppose gldim A≤d and H=H^0Π_(d+1)(A) is finite-dimensional. After
   passing to a basic algebra, the quiver of H has no loops. Its arrows
   separate into old arrows from A and new arrows, and the quiver formed
   by the new arrows is acyclic.
3. If the completion in part 2 is F-liftable, then every simple A-module
   S satisfies Ext_A^r(S,S)=0 for every r>0. The old-arrow quiver has no
   oriented two-cycles. Thus any two-cycle in H uses one old and one new
   arrow. For every pair i,j not lying on such a mixed two-cycle,
   Ext_A^r(S_i,S_j)=0 for 2≤r≤d−1. Consequently A is hereditary if H has
   no mixed two-cycles.

The field assumption is substantive: the theorem applies, for example,
over C. We use split vertex simples, the no-loop theorem and the
two-vertex hereditary classification over this field. No scalar-extension
descent of F-liftability is asserted.

## The degree-zero tensor algebra

For a basic A put J=rad A and E=Ext_A^d(DA,A). The complex Θ is connective.
Degree-zero cohomology of a derived tensor product of connective complexes
over an ordinary algebra is the ordinary tensor product of their
degree-zero cohomologies. Applying this to every tensor length gives an
algebra isomorphism, preserving tensor length,

    H=T_A E.

In particular H=A if gldim A<d. In that strict range H is automatically
finite-dimensional, so no separate ν_d-finiteness hypothesis is needed.

For the general finite-dimensional H, the universal property of the tensor
algebra gives

    H/(HJH) ≅ T_(A/J)(E/(JE+EJ)).                 (1)

Indeed, killing J in a map out of T_A E is exactly the requirement that
its coefficient algebra factor through A/J and its generating bimodule
factor through (A/J)⊗_A E⊗_A(A/J). There are no further tensor relations.

The nonnegative tensor grading and finite-dimensionality imply that the
positive-degree ideal H_(>0) is nilpotent. The ideal J⊕H_(>0) has nilpotent
quotient J modulo H_(>0), so it too is nilpotent, and

    rad H=J⊕H_(>0).

The tensor-weight-zero part of rad H/(rad H)² is J/J², its weight-one
part is E/(JE+EJ), and its higher-weight parts vanish. These are precisely
the old and new arrow spaces.

Since k is algebraically closed and A is basic, A/J is a product of copies
of k. The right side of (1) is the free path algebra of the new-arrow
quiver. It is a quotient of a finite-dimensional algebra; its quiver must
therefore be acyclic. In particular there are no new loops or new–new
two-cycles. Finite global dimension of A excludes old loops. This proves
part 2.

## One-vertex reductions and simple self-extensions

Assume now that Π is F-liftable. For each primitive vertex i consider the
derived idempotent quotient

    R_i=Π//(1−e_i).

Hanihara–Iyama's reduction theorem and corollary show that R_i is again
connective, (d+1)-Calabi–Yau and F-liftable; see source lines 1859–1883,
especially 1876–1883. The no-loop conclusion above implies

    H^0R_i=H/H(1−e_i)H=k.

Their local classification, lines 1905–1920, now gives

    R_i≃k[t], |t|=−d.

The augmentation module k over this one-generator dg algebra has a
two-cell resolution. Hence

    Hom_D(R_i)(k,k[r])=0 for r≠0,d+1.            (2)

Restriction along the derived quotient is fully faithful; its image
contains the surviving simple S_i, which is annihilated by the deleted
idempotents. Thus (2) computes the corresponding self-extensions of S_i
in D(Π).

The actual dg algebra maps A→Π→A compose to the identity. Inflation along
the augmentation, followed by restriction along the inclusion, is the
identity on D(A). It follows that

    Ext_A^r(S_i,S_i) → Hom_D(Π)(S_i,S_i[r])

is split injective. Equation (2) kills degrees 1 through d, and global
dimension kills the remaining positive degrees. This proves the asserted
exceptionality of every simple. The independent audit checked the same
argument through degree two, which is all the strict-range proof needs;
the all-degree formulation here follows directly from the full two-cell
calculation and gldim A≤d.

## Excluding old two-cycles

We use Christof Geiß, Bernard Leclerc and Jan Schröer,
*Rigid modules over preprojective algebras*, Invent. Math. 165 (2006),
589–632, [arXiv:math/0503324v3](https://arxiv.org/abs/math/0503324v3).
In `references/items/arxiv/math-0503324v3/source/arxiv-source.tex`,
Proposition `2cycleresult`, lines 1279–1286, states:

For a finite-dimensional algebra of finite global dimension whose quiver
contains a two-cycle, some simple module S has Ext²(S,S)≠0.

This is a statement about arbitrary bound-quiver algebras, not a
preprojective-algebra hypothesis. The subsection starts at line 1224;
its no-loop input is at 1239–1244. The proposition's proof at 1289–1342
uses Lenzing's nilpotent-commutator theorem to force a quadratic minimal
relation at one endpoint of a two-cycle. The opposite path-concatenation
convention in that source does not change this assertion. Both the lead
and the independent auditor checked the statement and proof.

Apply this proposition to A. The self-Ext vanishing just proved excludes
all old–old two-cycles. Together with (1), only mixed old/new two-cycles
can remain in H. It would be invalid to apply this proposition directly
to H: finite global dimension of H is not known.

## Completing the strict case

The earlier two-vertex theorem applies to any pair not on a mixed
two-cycle, since H has no loops. Briefly, delete every other vertex from
Π by a derived quotient R. Its H^0 is hereditary: it has at most two
vertices and arrows in at most one direction. F-liftability descends, and
Hanihara–Iyama's hereditary-H^0 classification, source lines 2002–2016,
gives H^(−a)R=0 for 1≤a≤d−2. The low-degree dg lemma in the earlier note
then gives Ext_R^r(U,V)=0 for 2≤r≤d−1 for heart modules U,V. Fully faithful
restriction and split inflation give the claimed Ext_A vanishing.
The independent audit also rechecked that low-degree lemma in full.

If gldim A<d, then E=0 and H=A, so there are no mixed cycles at all.
Consequently Ext_A²(S_i,S_j)=0 for every pair of simples. Minimal
projective resolutions show that every simple has projective dimension
at most one, and A is hereditary. Conversely, the completion of a
hereditary algebra is F-liftable by Hanihara–Iyama's proposition at
2020–2022. This proves part 1 and the remaining statements of part 3.

## Exact remaining gap

The full formal conjecture still requires gldim A=d. A hypothetical
nonhereditary F-liftable example must have a mixed old/new two-cycle in
H, and every nonzero second extension between simples must have endpoints
on one of those cycles. The argument gives neither their exclusion nor
an example satisfying F-liftability. The tensor quotient (1) forgets the
old half of each mixed cycle and cannot resolve this gap.

The proven obstruction is therefore stronger than the earlier general
quiver assumption, but it is not a full-scope resolution. No campaign
resolution count changes and the free goal remains active.

## Source check and evidence

The exact Hanihara–Iyama source was already catalogued. The GLS source
was fetched with

    uv run python tools/fetch_arxiv.py math/0503324v3 --source-only

The current arXiv pages and focused terminology searches supplied no
matching full resolution. The renewed forward-citation command was

    uv run python tools/reference_citations.py arxiv:2508.12836v2 --json

Its complete output is preserved as
`data/homological-implications/hanihara-iyama-existing-pool-forward-citations.json`.
Both providers resolved the correct paper and completed pagination:
Semantic Scholar returned Tomonaga's *On silting mutations preserving
global dimension* (2510.26206), and OpenAlex returned no entries.
Tomonaga's source was checked and does not resolve this completion
conjecture. Complete provider pagination does not mean complete scholarly
coverage, and publication novelty remains unassessed.

The [independent audit](2026-09-11-142645-hereditary-completion-independent-audit.md)
passed the strict-range theorem, all load-bearing prior two-vertex
arguments, and the boundary quiver reduction. No new module computation
was needed.

## Canonical implications

Claim 154 now records the strict-range characterization and the sharper
mixed-cycle boundary, retaining its reusable pairwise extension statement.
The ledger and campaign state keep the exact pre-existing target and its
unresolved full scope. No newly discovered conjecture enters this goal.
