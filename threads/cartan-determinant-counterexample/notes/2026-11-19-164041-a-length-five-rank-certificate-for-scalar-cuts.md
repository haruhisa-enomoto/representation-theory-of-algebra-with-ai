# An old scalar word comparison with no kernel from length five onward

Date: 2026-11-19T16:40:41+09:00
Agent: /root/endomorphism (old scalar coefficients and certificate), /root (extension to the full graph)
Status: verified-computationally for the listed ranks, proved/agent for their consequences. No independent audit or owner check.

Take the five vertices in Z/5 and denote each arrow by its nonzero increment 1,2,3,4. Thus 24 denotes the composable two-arrow path starting at a specified vertex with successive increments 2 and 4, not the integer twenty-four. At every vertex translate the following six integral scalar rows (one per off-diagonal destination and two to the original vertex):

    displacement 0:     14 ;  23   (two separate rows),
    displacement 1:     9·24 + 33 + 42,
    displacement 2:     11 + 34 + 10·43,
    displacement 3:     12 + 9·21 + 44,
    displacement 4:     9·13 + 22 + 31.

These are the two-backtrack coefficients for a regular-tournament choice at the diagonal. All scalar product entries on the off-diagonal P tops are nonzero. Additional available outputs cannot enlarge the kernel of this scalar comparison.

For length n and a fixed start, index the ordinary tensor coordinates by increment strings w of length n. For each cut position and fixed exterior strings a,b, the dual comparison rows are precisely the six translated coefficient lists in the indicated two adjacent positions: insert the displayed two-letter rows between a and b. The endpoint sectors are the sums of the increments modulo five. The annihilator of all scalar comparisons is dual to the quotient of the tensor coordinates by the span of all these rows, independently in each endpoint sector. Equivalently this is the length-n component of the homogeneous quadratic path quotient. Rotation/trace identifications are not involved in this ordinary path calculation.

Over F₂ the number of columns, the exact rank of the comparison rows and the quotient dimensions are as follows. All five tuples are in displacement order 0,1,2,3,4.

    n    columns                  rank                     quotient
    2    (4,3,3,3,3)              (2,1,1,1,1)               (2,2,2,2,2)
    3    (12,13,13,13,13)         (8,10,10,10,10)           (4,3,3,3,3)
    4    (52,51,51,51,51)         (51,49,50,49,50)          (1,2,1,2,1)
    5    (204,205,205,205,205)    (204,205,205,205,205)     (0,0,0,0,0)

The [fixed-rank verifier](../../../experiments/cartan-determinant-counterexample/verify_old_scalar_word_ranks.py) enumerates the exterior strings and uses binary row elimination, with one integer bit per ordinary tensor coordinate. The length-five rank is therefore also full over Q, since it supplies an odd maximal minor in each endpoint sector. The tensor rows span every word of length five at every start; adjoining exterior letters proves the same in every larger length. Direct rational row reduction on the length-four arrays gives quotient dimensions (1,1,1,1,1), so the positive-length ideal has nilpotence index exactly five.

This choice also supplies the previous scalar triangle-to-P pivot over Q. Match the translations of the unoriented triangle {0,1,2} to the corresponding translations of {0,1}, and those of {0,1,3} to translations of {1,3}. These are the two translation orbits of triangles, and the selected edges run through both orbits of unordered edges without repetition. Use both orientations. The matched two-step words are respectively 24,13 and 43,21; their coefficients are 9,9 and 10,9. Each of the twenty P rows has just two other ordinary triangle entries, both of coefficient one. The resulting triangle matrix is strictly diagonally dominant in absolute value after matching the columns, hence invertible over Q regardless of the incidence signs. The established other-degree operation choices must still be checked for any other stated requirements; the calculation rules out the old scalar-only comparison kernel alone.
## Consecutive scalar cuts in the full graph

Use the fifty-five-component model with [the extra Kronecker outputs](2026-11-19-164041-detecting-long-bottom-words-with-positive-cuts-at-the-old-sites.md). Choose nonzero unchanged-exterior products on every v→j→h and v→j→v′ where v is a satellite with lower exit v→j and the next arrow starts at j. These are the reverse brick, the additional old/satellite bricks or the satellite/satellite bricks in the construction. The middle j is unique for these two-step products since v has only one exit. If its cut is scalar, projecting the merge to this brick detects the entire tensor; the two outside maps are scalar identities. At fixed length and marked output position there is no other middle that could cancel this contribution.

Consequently in an interval of seven letters whose six internal cuts are scalar, a satellite can occur only among the final two vertices of a word in the joint merge kernel. The first five letters are old. Project the faces on these letters to their old P outputs. All contributing middles inside this prefix are old, since a satellite there would already have been detected. These projections on the prefix are exactly the translated tensor rows of the rank certificate, tensored with the unaltered outside data. The zero kernel in length five therefore eliminates the entire interval. The specified six internal cut degrees can also be isolated inside a sum of multidegrees: an unchanged-exterior brick merge evaluates a scalar at precisely the marked position and preserves every other cut degree. Thus a fixed-length sum in the merge kernel has no support on six consecutive scalar internal cuts, regardless of the decorations outside the interval. In particular joint scalar kernels vanish from length seven on the entire component graph.

The full ranks used here are nonempty open conditions in the ordinary product coordinates. They meet the earlier nonempty open conditions for the two comparisons and the positive-cut calculation over ℚ. The scalar calculation does not impose homogeneity on the two-extension or control cancellation with different input lengths.
