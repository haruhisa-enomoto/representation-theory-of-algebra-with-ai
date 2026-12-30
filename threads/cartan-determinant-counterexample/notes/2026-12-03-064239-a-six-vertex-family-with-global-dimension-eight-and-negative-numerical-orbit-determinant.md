# A six-vertex family with global dimension eight and a negative determinant on numerical orbit sums

Date: 2026-12-03T06:42:39+09:00
Agent: /root

Status: proved/agent, unaudited. Fix any field. In vertex order a,y,c,d,a′,y′, let C(1) be the following matrix of dimensions, in path order. For an integer h≥1 form C(h) by adding h−1 times column c to column d.

    1 2 1 1 0 0
    2 5 4 2 0 2
    0 0 1 1 0 0
    1 4 5 2 1 4
    0 0 1 1 1 2
    0 2 4 2 2 5

The permutation z=(a,a′)(y,y′) commutes with C(h). On the two differences it gives the Cartan block with rows (1,2),(2,3). Its determinant is −1. The full determinant is +1, as follows from the factorization below. The determinant on the four orbit sums is therefore −1. The total dimension is 59+16(h−1).

## An ordinary realization over any field

Number the vertices 0 to 5 in the indicated order. Use the following downward and upward arrows. A coefficient records the number of arrows with the same endpoints.

    downward: 1→0 (2), 3→0, 3→1 (2), 4→2, 5→1 (2), 5→3 (2)
    upward:   0→1 (2), 0→2, 0→3 (h), 1→2 (2), 1→3 (2h−2),
              1→5 (2), 2→3 (h), 3→4, 4→5 (2)

Impose zero on every length-two path except a downward arrow followed by an upward arrow. All paths of length three vanish. If L₀ and U₀ count the two sets of arrows, the path dimensions are (I+L₀)(I+U₀)=C(h). This factorization gives determinant one. Deleting vertices in ascending order is a heredity chain. At each smallest remaining vertex the incoming arrows are downward and the outgoing arrows upward, all their composites are independent normal paths. Paths going through a deleted vertex disappear, leaving the same presentation on the remaining arrows.

Right simple resolutions for this quadratic monomial presentation count chains in which every consecutive arrow pair is forbidden. Indeed the radical of a vertex projective splits into the ideals with specified first arrow, and the kernel of the cover of each such ideal is the direct sum of ideals of its forbidden successors. Every such chain goes up and then down. The upward run has length at most five and the downward run length at most three by the displayed arrow list. The chain 0→1→2→3→4→5→3→1→0 attains eight. Thus the global dimension is exactly eight for all h.

## What survives relabeling

For any algebra with this table, the only possible starts of a complete heredity order are a,y and a′,y′. Here are the scalar-pivot tests. Initially c cannot be hereditary since the y-to-d residual dimension through c would be −2. The other scalar vertices are a and a′. Delete a. The same residual y-to-d test excludes c. The d-corner now has dimension 4h−3 and at h=1 a d-pivot would give c-to-a′ dimension −1. The y′-corner has dimension five. Deleting a′ as second pivot would give a table with scalar y,y′ and two maps in each direction between them, so neither is a pivot. In this table c still fails the y-to-d test and d has corner dimension 3h−3, which is never one. Thus only y can follow a in a complete order. The argument after deleting a′ first is its translate.

After a,y the only choice is c. The two moved survivors have dimensions 1,2,2,1 on their square, preventing either pivot, and a pivot at d would subtract h from the zero c-to-a′ entry. After c the same moved square persists, so d follows. At that point the numerical factorization permits either of the last two vertices, because the two-by-two residual triangular matrix has determinant one and scalar diagonal. Thus there are four numerically possible complete orders, two in each labeling. Here a numerical order successively eliminates a diagonal one, retaining nonnegative entries and positive diagonal entries.

In fact no algebra of these dimensions admits complete heredity orders from both starts. If a,y are the first two pivots, the y′-to-c space vanishes in the resulting quotient. Since A(y′,a)=0 upstairs, this gives
$$
 A(y′,c)=A(y′,y)A(y,c).
$$
Indeed lift the factorization from the quotient by a; contributions through a on the y′ row are zero. The other start gives A(y,c)=A(y,y′)A(y′,c). Iterating these identities expresses the entire four-dimensional space A(y,c) inside arbitrarily high radical powers. Nilpotence rules this out. In particular a quasi-hereditary law with this table cannot have the indicated symmetry, even semilinearly. The conditions that a specified sequence be hereditary are open on the framed variety of radical laws: injectivity is open, its image then has constant rank, and the quotient vector bundles carry the successive products. Consequently no z-stable irreducible family of these laws contains a quasi-hereditary point. Such a family would meet the two disjoint nonempty translated open conditions. This leaves the finite-global-dimension problem for symmetric laws outside the quasi-hereditary locus.

For any separable quadratic extension K/F the radical-square-zero algebra with these dimensions admits the semilinear z-action, by permuting bases of the radical spaces. Descent gives an ordinary F-algebra of determinant −1: the semisimple residue is F²×K², and its scalar-extended Cartan map is the map on orbit sums. The split radical-square-zero algebra has loops and infinite global dimension, which separable descent preserves. Thus the globally finite example and this descended negative example satisfy different halves of the counterexample condition.
