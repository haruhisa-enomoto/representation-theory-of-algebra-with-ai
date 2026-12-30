# Every incidence matrix splits at an independent weight list

Date: 2026-12-29T15:53:17+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

For the antecedent matrix obstruction see the [rank-three calculation](2026-12-16-144908-two-unit-coefficients-in-every-weight-quadrilateral.md).

Use the two lists and the notation of [the edge cones](2026-12-29-150802-cones-of-maps-across-the-two-lists-at-a-weight-cutoff.md).
Assume that the lists together have size n, so their classes are
an integral basis. Let f:N→P be an arbitrary matrix between sums
of the two lists, without repeated summands. Then one can choose
decompositions within the two additive categories

    N=N₀⊕N₁,            P=P₀⊕P₁

such that f has the form

    N₀ → P₀ epic,         N₁ → P₁ monic,
    N₀ → P₁ zero,         N₁ → P₀ arbitrary.

In particular the cone of f splits in the derived category as the
direct sum of the shifted ordinary kernel and the ordinary cokernel.
The Hom graph of the two lists has no square, even with both
monic and epic edges.

## The argument

Write E=im f and use the sequence 0→Y→E→Z→0 with Y∈t,
Z∈f. The three modules belong to H. Let P₀ be the sum of the
summands P_j to which Y projects nontrivially. Then Y⊆P₀.
For every such P_j the epimorphism Y→P_j has kernel in H by
the [weight cutoff argument](2026-12-16-095556-ordinary-filtrations-of-the-entire-tail-at-a-weight-cutoff.md).
Thus P_j occurs in an H-filtration of Y. Since the classes
are independent the multiplicities are unique, so all those
summands occur together. Dimension forces Y=P₀.

Dually let N₁ be the sum of the summands N_i mapping nontrivially
to Z. Then N₁→Z is an epimorphism, and each individual N_i in
it embeds with cokernel in H. Uniqueness of multiplicities now
gives N₁≅Z. Let N₀ and P₁ be the complements. Since N₁ maps
isomorphically onto Z, the remaining N₀ maps onto Y=P₀, giving
the claimed block form.

In particular the ordinary sequence with kernel ker f and quotient
E splits on the N₁ summand of E≅P₀⊕N₁. The sequence with kernel
E and quotient coker f splits on the P₀ summand, by projecting
P onto P₀. Thus their Yoneda product is zero. Equivalently the
triangle with end terms (ker f)[1] and coker f decomposes,
proving the cone assertion. The edge cone result excludes squares
since each matrix with all four entries nonzero on a square has
a mixed brick cone.

The same proof works for any given matrix when the constituents
of the two filtrations of Y and Z are uniquely determined. More
particularly, if Y≠P₀ there must be a discrepancy of positive
multiplicities between two filtrations of Y, and if N₁ does
not map isomorphically to Z there must be a discrepancy of
negative multiplicities for Z.
