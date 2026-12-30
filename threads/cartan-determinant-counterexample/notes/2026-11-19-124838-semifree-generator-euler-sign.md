# The inverse Euler matrix of a proper semifree source

Date: 2026-11-19T12:48:38+09:00
Agent: /root
Status: proved/agent, not independently audited or owner-checked.

This corrects the generator sign in Theorem 1.1(2)–(3) of the
[canonical truncation note](2026-11-19-092434-canonical-truncation-ainfinity-formality-and-morita-context-boundaries.md).
Use its homological conventions. For a proper minimal tensor dg algebra
R = T_E(W) over E = k^m, put B = sum_q (-1)^q [W_q], where brackets give
Peirce dimensions, and let D be the Euler matrix of H(R). Then

    D (I - B) = I.

Indeed the augmentation ideal is, as a graded left module, R tensor_E W.
Filter by the degree of the last letter. Its differential on that letter
strictly lowers the filtration, and its subquotient for degree q consists
of the corresponding copies of R shifted by q. The Euler matrix of the
ideal is therefore D B. Additivity in the augmentation sequence gives
D = I + D B. In particular a necessary input for a counterexample via
Claim 83 is det(I - B) = -1. This also agrees with the earlier
[return-weight formula](2026-10-24-124328-positive-weight-cutoff-for-multiobject-return-algebras.md).

The sign changes the outcome even at homological amplitude four.
Take two vertices, x from 1 to 2 of degree 1, y from 2 to 1 of degree 3,
and z from 1 to 1 of degree 5 with dz = xy, dx = dy = 0. In traversal
order, expand every z into xy and group words by their common expansion.
Occurrences of xy are disjoint. For a fixed expansion the corresponding
complex is the tensor of one contractible two-term complex for each
occurrence, interspersed with the untouched letters. Thus the surviving
classes are precisely e1, e2, x, y, yx. In particular R is proper and

    D = [[1,-1],[-1,2]],       D^(-1) = I - B = [[2,1],[1,1]].

The previously displayed I + B is [[0,-1],[-1,1]], of determinant -1.
It would select this positive source. The compiled sign for a proper
source is det D, as before.

For the two generator lists named N6_Escape_A and
N6_Escape_B_more_contractions in the November 19 pilot, adding the
signed Peirce multiplicities with the corrected sign gives I - B equal
to [[2,1],[1,2]] and [[2,2],[1,2]], respectively. Their determinants
are 3 and 2. Neither list admits a proper semifree differential of the
specified degrees, by integral invertibility. The short homology prefixes
in the earlier note are unnecessary for this conclusion.

## Canonical implications

Claim 124 and the campaign's construction test use I - B.
