# A change of basis replaces the paths that read themselves

Date: 2026-12-20T20:06:05+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

In the [criterion using second extensions](2026-12-16-194933-what-the-identities-among-relations-have-to-prove.md)
one path hypothesis asks for a path ℓ such that F(ℓ) has ℓ itself
as a matrix entry along with other prescribed entries. We can
drop this hypothesis. Here is an alternative using only the ability
to read individual old arrows in the matrices. It applies over any
field and in particular to both the
[complex projection](2026-12-20-193501-orthogonal-projections-onto-relation-spaces-in-a-complex-counterexample.md)
and [multiplication-table](2026-12-20-195644-reading-the-multiplication-table-with-three-tensor-factors.md)
constructions. The underlying ordinary functor need have no
distinguished fixed paths. The construction below does not assert
that every exact self-embedding admits the lift.

## Single entries

Use the setup of [Part 3](2026-12-12-gorenstein-symmetry-simplified-proof.md#part-3-removing-the-discrepancy-by-two-extra-degrees),
including its multiplicities and scalar-unit hypotheses. Recall
that p is the source and t the terminal vertex. Take p<a<c<t.
Use the common positions and the exchanged extra position E at c
as in the [path hypotheses](2026-12-12-gorenstein-symmetry-simplified-proof.md#the-paths-needed-in-part-3).
Write f[d] for a matrix with sole entry f on its input and
output labels at position d, extended linearly to sums. Use
the same seven distinguished positions and the set D of sixteen
positions. Call the five positions x, s_L, s_R, b_L, b_R
together with D the main positions.

Let α range over a generating list of arrows, all the scalar-unit
paths g used from p, the individual summands of E, and 1_p.
Allow a path to be a linear combination. Assume the following.

* Use a list of paths A_h^i from p to a indexed by an old input
  label i and a column index h. For each main d we can read α
  in one entry by

      q^d_α = Y A_h^i,            F(q^d_α)=α[d],                     (1)

  where i is the source of α. The multipliers Y:a→c belong to
  a fixed finite list, and are linear combinations of the
  generating arrows. Each h need only belong to the appropriate
  indexing set.
* At spare common positions z at c we can read the columns by

      F(Z A_h^p) = A_h^i[z]                                          (2)

  with Z=Z(z,i):a→c a linear combination of generating arrows
  independent of h. The same h is available at p. We need
  sufficiently many positions, as specified below.

Then the entire conclusion of the second-extension criterion
holds, choosing the divisibility of the amplification in the
Euler assertion for the indicated partitions below. There is
no requirement to read a product of two arrows in a single
entry.

## Proof

Only the calculation on the added projectives W₊,H₊ is affected.
Use the following two elementary freedoms.

1. In each of the two path factors p→c of its matrix, we may
   replace F(f) by S F(f) for an invertible matrix S of old
   paths acting on common coordinates at c. This is just a
   change of basis on the substituted projective sums, on the
   row side for the first path and the column side for the
   second. The maps A₁ and B₁ of Part 3 use only the positions
   at t so are unchanged. In particular no comparison on the
   earlier terms is modified.
2. In the required matrices of ℓ and r we can ignore additional
   components supported at disjoint sets of spare positions L
   and R respectively, if each set is preserved separately by
   the common invertible block and unused by its perturbation.
   Indeed the only products involving these components in the
   elimination pair them with zero. We will use the same exchange
   of copy and position on each of L, R and the unused remainder
   separately.

Choose S=1+N. The only entries of N go from auxiliary positions
on old label a to main positions on label c, by linear
combinations of arrows a→c. Thus N²=0. Any q in (1) is unchanged.
Every g affected by the shear still has a scalar-unit replacement

    g′ = g − ∑_d q^d_{N_{d,z}},

using (1) linearly, for g selecting position z on label a.
Indeed F(g′) acquires exactly the missing entries after applying
S. The exchange and E are untouched. Consequently we need supply
the second prescription only for the **original** g, E and
the q of (1), at the main positions. These span all the paths
now needed.

Here are the entries of N. Work first on the left, with a
required main position d. Use fresh auxiliary positions in
L for each instruction. We want a path ℓ giving

    ℓ[b_L] + f[d]

up to the allowed spare entries. We give the construction also
for d=s_L, b_R, so that 1_p[s_L]−E[b_R] follows by addition.

* If f is an individual original scalar unit from p or 1_p,
  write q_f^d=Y A_h^p by (1). At a fresh z use Z=Z(z,p).
  Set

      ℓ = (Y+Z) A_h^p,           N_{b_L,z}=Y+Z.

  Before the change of basis the entries are f[d] and A_h^p[z].
* If f=q^e_α=Y A_h^i, take two positions z,w and write
  Z=Z(z,i), U=Z(w,p). Set

      ℓ = (Z+U) A_h^p,           N_{d,z}=Y,       N_{b_L,w}=Z+U.

  The initial entries are A_h^i[z] and A_h^p[w]. Their two
  added entries are exactly f[d] and ℓ[b_L].

Repeat on R with the two roles reversed. Use zero elsewhere
in N. In both rules the entries of N are independent of h.
Thus a single choice works for each whole family with fixed
d,Y,i and case, and hence for all linear combinations. The
number of positions needed on each side is bounded by twice
the number of triples (d,Y,i) plus the number of pairs (d,Y).
Use disjoint sets, leaving a nonempty remainder.

Now run the elimination with g′ and the unchanged q^x_α.
All its prescribed entries hold by the two freedoms. For
the rank count use a large common multiple B of the sizes of
D, L, R and the remainder, omitting empty sets. Each exchange
on h positions uses B/h terms of the required form
γ_v⊗δ_u. The seven single positions and E use 8B. The
four exchanges therefore still leave room within 16B for
any fixed finite perturbation. This proves the assertion.

## The ordinary presentations

Use a=0 and c=1 on the line. Take A_h^i to be the incoming
unit from p to a at column h on label i. For each family
of old arrows use its row on the common space, moved to a
given main position d. Use a scalar times the first projection
for an individual arrow or identity, the encoded row for
incoming units, and the transpose on common coordinates
for outgoing units and the column of step arrows. Output
placement only needs fixed factor units. These are exactly
the operations for reading a single arrow. Taking this row
as a defined letter at the first step gives Y in (1).
The same operation on the incoming row A^i gives (2).
No definition uses the old path row of its own letter.

The number of types of Y for the main positions is bounded
in terms of the number of vertices, independently of the
common width. One needs just one Y per row family per main
position, including each whole family of arrows at a step.
The additional Z are themselves step arrows and are included
in those same rows. Thus the bound on the number of spare
positions is fixed before any Z are chosen. The two presentations
have room for these choices, polynomially many in the line length,
as well as the original exchange at c. This verifies the new
hypotheses with just the indicated arrow readings.
