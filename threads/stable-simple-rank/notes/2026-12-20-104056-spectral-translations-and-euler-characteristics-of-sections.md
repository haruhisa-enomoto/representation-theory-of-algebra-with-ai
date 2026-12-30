# Spectral translations on the simple sections

Date: 2026-12-20T10:40:56+09:00
Agent: Codex /root/rank
Status: proved/agent, without independent or owner review.

Work in the split symmetric setting over ℂ with the operators of [Two endomorphisms on a section object](2026-12-20-104056-two-endomorphisms-of-a-section.md) and [Simultaneous independent top matrices and full partners](2026-12-20-104056-simultaneous-free-top-matrices-and-full-partners.md), using [A joint incidence space for the simple sections](2026-12-20-103152-incidence-and-generic-simplicity-for-sections.md).

Augment by enough faithful exterior summands to obtain the independent free top coordinate blocks of [Simultaneous independent top matrices and full partners](2026-12-20-104056-simultaneous-free-top-matrices-and-full-partners.md). Take Perron-weighted lengths on ordinary modules, scaling by d>3 under F and G, so Q and P scale by q=d²−1. Denote the lengths of projective section modules by x and y.

## The forest

A section X has operators h_X on QX and g_X on GX. A section Y has h_Y on PY and f_Y on FY. For a nonexceptional simple pair, h_X and f_Y have the same generalized eigenspaces away from zero, and so do g_X and h_Y. Indeed h on a cofree object is square-zero and the factorization formulas comparing h with the opposite f or g are in [Two endomorphisms on a section object](2026-12-20-104056-two-endomorphisms-of-a-section.md). For example f_Y and h on F̂Y have the same nonzero generalized eigenspaces since they are opposite composites. Then h on F̂Y differs from h_X only by its action on the cofree quotient. The second operators of cofree objects are nilpotent as well, by the same comparison using the lifts of cofree objects.

Form a bipartite graph. On each color the vertices are the orbits of simple sections under scalar translation of the first operator h, labelled with their underlying weighted length. Each nonexceptional pair gives an edge. Translation is free because a finite nonempty spectrum has no nontrivial additive period. Each exceptional simple contributes one missing point in its orbit. These are in distinct orbits since their first operators are nilpotent.

At a vertex of size x, an edge to a neighbor of size y≤x requires the zero generalized eigenspace of h_X to have size at least

    q x−d y≥(q−d)x>q x/2.

Indeed the nonzero generalized eigenspaces must fit inside FY. Two distinct parameters in the same orbit would require two different eigenvalues each occurring on more than half of QX. This proves that there is at most one edge to a smaller or equal neighbor. The same proof works on the other color. A vertex with a missing point has no such edge, since the missing point uses the entire zero spectrum. Outside finitely many parameters the translation makes h_X invertible, hence Y=ĜX by [Simultaneous independent top matrices and full partners](2026-12-20-104056-simultaneous-free-top-matrices-and-full-partners.md).

It follows that the graph is a forest, since a maximum vertex of any cycle would admit two smaller or equal neighbors. Each component has either a unique vertex at which all edges lead to larger sizes, or a single central edge of equal sizes. Indeed positive weighted lengths take only finitely many values below any fixed bound. A component with a missing point contains no other missing point. An edge on which both first operators are nilpotent is unique of this kind in its component and has no missing point anywhere in its component. In fact all other edges incident to either endpoint then give strictly larger neighbors, and thereafter all steps away from this edge strictly increase.

## Euler counts of prescribed sparse spectra

Use compactly supported Euler characteristics of constructible simple moduli. Fix a projective multiplicity vector u≠0 on A. Require h_X and g_X nilpotent, equivalently both of their top matrices nilpotent. The Euler characteristic of this locus of simple sections equals 1 for a coordinate vector and 0 otherwise. Indeed both top matrices are free arrow coordinates, and scalar dilation of all arrows preserves their nilpotence. Its fixed simple points must be vertex simples, by degeneration to the zero-arrow representation and closedness of a simple orbit. Torus localization gives the assertion.

For a second formula fix a label i of A. Require the top of h_X to have a unique nonzero eigenvalue 1 of multiplicity one at label i, and the top of g_X to be nilpotent. Let K be the matrix of Q on projective multiplicities. The Euler characteristic is

    (−1)^(|u|−1) ∏_j binom(K_ij,u_j),

where |u| is the sum of entries. Indeed scale the nilpotent parts of both top matrices and all complementary arrow coordinates. This is a torus action on the stated locus, because the spectral projection is a polynomial in the top matrix and all subrepresentations are preserved by the projection and the nilpotent part separately. Its fixed simples have only the rank-one idempotent spectral projection nonzero, by closedness as before. This idempotent acts on the direct sum of K_ij copies of the vertex space V_j of dimension u_j. Write its arrow blocks as column vectors v_{ja} times row vectors w_{kb}. They are normalized by Σ w_{ja} v_{ja}=1. Simplicity is exactly spanning by the vectors and cospanning by the forms at every vertex. Indeed failure of either condition produces a proper invariant family, and if both hold then any nonzero subrepresentation contains all the vectors. Isomorphism classes are therefore the tuples of K_ij-square matrices M_j=(w_{ja} v_{jb}) of rank u_j with total trace 1. Rank factorizations are unique up to basis changes and exist locally by choosing invertible minors.

The diagonal torus on the multiplicity spaces reduces the Euler count to diagonal M_j. Choose their u_j nonzero entries. The locus of |u| nonzero scalars summing to 1 has Euler characteristic (−1)^(|u|−1) by inclusion-exclusion. This proves the formula. Summing it over u≠0 gives 1 when the chosen row of K is nonzero. The same calculation applies to a mark in the second operator, using the corresponding projective matrix in place of K.

The nilpotent formula after removing cofree simples gives the same row and column sums as for the unrestricted simple moduli. In particular, with the CRT choice from [Augmentation avoiding all coordinate vectors](2026-12-20-103152-augmenting-exterior-multiplicities-by-congruences.md) the sum over the zero lattice class is −n by rows and −m by columns. The forest does not justify interchanging these two sums. Individual components can be infinite, and different ranks can have cancellation in the Euler characteristic.
