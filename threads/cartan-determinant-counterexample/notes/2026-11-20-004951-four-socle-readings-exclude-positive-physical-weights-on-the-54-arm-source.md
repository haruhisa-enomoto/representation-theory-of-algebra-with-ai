# Four readings rule out positive physical arrow weights

Date: 2026-11-20T00:49:51+09:00
Agent: /root/endomorphism
Status: proved/agent over ℚ, unaudited.

In the 54-right-arm rotated unit select one copy of S₁⊗e₂B. This cell has four copies, so the choice is available. All paths below use the five old vertices modulo five. Write +c for a positive step of color c and −c for a negative step. The module generator has left vertex 1 and right vertex 2. An ordinary word w starting at 1 may take its value in the degree-two path p starting at 2 if they end at the same vertex. Set the following four coordinates equal to one in this one summand.

| Coordinate | Socle path p beginning at 2 | Input w beginning at 1 |
| --- | --- | --- |
| 1 | +0 +1 | +0 −0 −1 −0 |
| 2 | +0 +1 | +0 +0 +0 |
| 3 | −0 −1 | +1 +0 +1 +0 |
| 4 | +1 +0 | +1 +1 +1 |

For the two length-three words use the ordinary three-arrow cochain. For a length-four word abcd use (y_ab c+a y_bc)d in the cobar convention dy_ab=ab. The same-sign consecutive colors in each cubic agree, so both its ordinary products vanish. Both quartics have mask 111, so the displayed normalized cochain is closed. The three output paths are legal dimers lying in the right socle of the projective. Left radical multiplication on S₁ is zero. Consequently the four chosen readings are cocycles with values in the actual bimodule.

Each coordinate defines a nonzero independent Hochschild class even with the full projective coefficient. Evaluate on the ordinary tensor cycle [a|b|c] for a forbidden cubic and on [a|bc|d] for a quartic. On the latter both merges vanish by the radical cube condition. Fix the coefficient of the corresponding physical p. The last arrow of p differs from the last arrow of its matching w in all four rows; in the two pure positive cubics this is a color difference. Any right exterior-action term of a Hochschild coboundary on the indicated cycle therefore has zero coefficient on p: a nonzero concatenation ending in the final input must have its last arrow. The left radical action is zero, and the interior terms vanish by the cycle property. The four different ordinary words have no other matching coordinates. This gives four independent coefficient values.

Let t be the weight of the fixed physical generator of this arm. If all physical arrow lines are homogeneous and these readings are homogeneous in the arrow weights, each difference D_i=wt(w_i)−wt(p_i) must have the same value t (a uniform degree correction for the ternary operation would give the same equality). Taking the combination D₁−D₂+D₃−D₄, and canceling the occurrences of the actual based arrows, gives

    D₁−D₂+D₃−D₄ = wt(+0 at 4→0) + wt(−0 at 0→4).

Thus positive weights on all twenty physical arrows are impossible. The equality uses no assumption that the weights are constant across the five vertices, across directions, or across colors. The assertion concerns this coordinate presentation.

Finally HH_*(B,S₁⊗e₂B) is the homology of e₂B⊗ᴸ_B S₁, which is zero: the right factor is projective and 2≠1. In the ordinary-to-one-coefficient cyclic comparisons the new component therefore has zero target. Projection to the other coefficient summands retains every former reading, so the comparison onto the sixty and one hundred twenty former targets has exactly its previous rank. Penetration into cyclic sectors with two or more coefficient inputs is a separate issue.

For the full incidence and the ordinary realization, see the [54-copy unit](2026-11-20-004005-a-negative-six-vertex-unit-with-acyclic-projective-coefficients-and-76-matched-returns.md).
