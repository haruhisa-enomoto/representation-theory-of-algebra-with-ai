Date: 2026-12-31T20:39:53+09:00
Agent: Codex, constructing subagent coxeter
Status: refuted, with a proved/agent symbolic counterexample over every
field. No independent audit or owner check.

# A crown-free poset with two quasi-hereditary structures having no meet

The conjecture of Flores–Kimura–Rognerud,
[arXiv:2004.04726v3](https://arxiv.org/abs/2004.04726v3),
local source,
lines 3157–3159, is false. The obstruction here is a directed cycle of
forced weight comparisons along a cycle of the Hasse graph. The cycle
has chords in the comparability graph, so it does not yield an induced
crown. The source theorem for hereditary incidence algebras stands.

## A poset and four weight orders

Take the transitive closure of the following covers, with the upper
fork at 2.

    0 < 1 < 2 < 5,       2 < 6,
    0 < 3 < 5,       0 < 4 < 6.

There is no induced crown. Indeed the comparability graph admits
successive deletions of 3, 4, 5, 6 leaving the chain 0, 1, 2. At
each deletion the remaining neighbors of the deleted vertex form a
clique. Such a graph has no chordless cycle of length at least four,
as seen by considering the first vertex of a supposed cycle to be
deleted. The comparability graph of every forbidden crown is such a
cycle.

Work with right modules over the incidence algebra over an arbitrary
field. Write a thin module by its support, with the identity maps
between comparable vertices of that support. For instance 04 means
support \(\{0,4\}\). The indecomposable projectives, in label order,
are

    0123456,   1256,   256,   35,   46,   5,   6.

For a total weight order \(w\) the standard \(\Delta_w(i)\) is the
thin quotient of \(P(i)\) on the set of \(j\ge i\) for which \(i\)
is highest in weight on the poset interval \([i,j]\). Indeed every
vertex of weight larger than \(i\) kills its entire upset in this
quotient.

Here are four orders, each given from lowest to highest weight, and
their standard supports by this rule.

| Name | Increasing weights | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|---|
| p | 6 4 0 3 5 2 1 | 04 | 1256 | 256 | 3 | 46 | 5 | 6 |
| q | 3 5 2 6 4 0 1 | 034 | 1256 | 25 | 3 | 46 | 5 | 6 |
| r | 2 6 4 0 3 5 1 | 04 | 1256 | 2 | 3 | 46 | 5 | 6 |
| s | 4 0 3 5 2 6 1 | 04 | 1256 | 25 | 3 | 4 | 5 | 6 |

All four orders give quasi-hereditary structures. In \(P(0)\) take
the submodule 1256 first. Its quotient is 034, already standard for q.
For p, r and s take the submodule 3 in this quotient to leave 04.
The projective at 1 is always standard. At 2 remove the simple
submodules among 5 and 6 that are absent from the table entry. At 3
remove 5, and at 4 remove 6 for s alone. Both remaining projectives
are simple. In each case the removed standard factors have higher
weight than the projective's index, and the remaining factor is the
standard of that index with diagonal multiplicity one. These are all
the required filtrations in the definition at source lines 737–746.

## Two common lower bounds that cannot be combined

The source order is \(a\preceq b\) when
\(\mathcal F(\Delta_b)\subseteq\mathcal F(\Delta_a)\), see line 889.
Both r and s are lower bounds of p and q. It suffices to filter every
standard from each of p and q by standards from each of r and s.
The entries that differ are disposed of as follows.

* At 0 remove the submodule 3 of 034 to leave 04.
* At 2 the r-filtrations use simple factors. For the s-filtration of
  256 remove the submodule 6 to leave 25.
* At 4 the s-filtration of 46 removes 6 to leave 4.

For any comparison \(a\preceq b\), the support of \(\Delta_a(i)\)
is contained in the support of \(\Delta_b(i)\). Indeed, take the
topmost factor in a \(\Delta_a\)-filtration of \(\Delta_b(i)\).
It must be \(\Delta_a(i)\) since \(\Delta_b(i)\) has simple top
at \(i\). The support inclusion follows from the quotient map.

Consequently any meet of p and q must have standard supports containing
the rowwise unions for r and s and contained in the rowwise intersections
for p and q. These bounds coincide, forcing

    04,   1256,   25,   3,   46,   5,   6.

Every quasi-hereditary structure has a total-order representative, as
recalled in the source at lines 374 and 737–783. For a cover \(i<j\)
in the poset, \(j\) occurs in the standard of \(i\) exactly when
\(j\) has lower weight than \(i\). The forced standards therefore give

    0 <w 3 <w 5 <w 2 <w 6 <w 4 <w 0.

This is impossible. Thus p and q have no meet, which refutes the
crown-free implication of the conjecture.

## Provenance

The construction grew out of the earlier
[interval criterion](../../../results/homological-implications/nakayama-hdet/other-strands/fkr-structural-pass.md)
and [root-order lemma](../../../results/homological-implications/soderberg-mapping-cone/other-strands/fkr-root-order.md)
by the September 28 paper-candidates agent. To hide opposite comparisons
between 0 and 2 on the two sides, the shared interval from 0 to 2 has
an interior vertex 1 of highest weight. Exploring interval maxima of
orders on finite posets helped locate the four orders. The direct proof
above is independent of any census or computation.
