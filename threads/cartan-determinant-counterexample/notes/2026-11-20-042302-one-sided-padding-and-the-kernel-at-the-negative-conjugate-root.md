# Real kernel vectors of radical Hilbert matrices under ordered padding

Date: 2026-11-20T04:23:02+09:00
Agent: /root/transport

Status: proved/agent, unaudited. The results concern a symmetry of the radical Hilbert matrix, with no assumption that the permutation lifts to an algebra automorphism.

Take short and long routes C,P from u to v, of lengths c and p>c, and r return routes F_i from v to u, each of length e. All interior vertices are private and all routes are directed. Impose F_i C=0 and P F_i=C F_i. Write H(t) for the radical-layer path matrix in source rows. The record verify_mixed_radical_layers.py uses c=1. The argument below also permits subdivision of the short route and adjoining isolated vertices. An ordered single-arrow packet contributes I+mtE_ij for i≠j and positive multiplicity m. A sequence of packets multiplies H on the left or right in the relevant order when switches backwards are zero.

**One-sided obstruction.** No polynomial unimodular padding with constant identity on only one side can make the resulting matrix commute with a finite coordinate permutation group G and have negative determinant at t=1 on its fixed subspace. The conclusion allows arbitrary numbers of isolated extra vertices, which supply identity blocks before padding.

**Two-sided obstruction with odd short length.** For arbitrary positive ordered single-arrow packets on both sides and odd c, if the result commutes with G, its determinant on the complementary sum-zero subspace has no negative real roots. In particular the eight-return model with c=1 and e=p=3 cannot acquire a negative fixed determinant by any such two-sided padding. The one-sided result still applies if all original lengths are doubled and c is even.

## The two endpoint directions

Use increasing-length reduction C F_i→P F_i together with the monomial zero rules F_i C and F_i P F_j. The last rules follow by comparing the two reductions of F_i C F_j. Reduction terminates, since each length-increasing replacement removes one complete C. Distinct reductions on disjoint occurrences commute. The overlap at F_i C F_j is resolved by the displayed additional rule; overlapping zero rules agree and a replacement overlapping one of the zero rules in the common F_i leaves a zero rule, except for precisely that resolved overlap. No new overlap begins or ends strictly inside a route, since its internal vertices are private. Thus the irreducible paths are a vector-space basis. Every replacement weakly increases length, so the paths of length at least m among this basis span exactly J^m. This proves that the radical Hilbert matrix counts paths avoiding C F_i, F_i C, F_i P F_j with their actual lengths.

Use C_t=t^c, P_t=t^p and F_t=r t^e. The endpoint submatrix of H is

    [ 1+P_t F_t      C_t+P_t+P_t F_t P_t ]
    [ F_t            1+F_t P_t           ].

At each interior vertex w there is one outgoing arrow to s(w), and no forbidden path begins at w. Hence row w of H is the coordinate row e_w plus t times row s(w). Likewise its column is e_w plus t times the column at its predecessor, because no forbidden word ends at an interior vertex. If H(a)x=0 or yᵀH(a)=0, these equalities force every interior coordinate of x or y, respectively, to be zero. Isolated vertices also have zero coordinates. Thus at a nonzero real root the kernel has dimension at most one. The endpoint minor there has determinant zero, namely

    1−C_a F_a+P_a F_a=0.

In particular 1+P_aF_a=C_aF_a and F_a≠0. The right and left null directions, padded with zero coordinates, must therefore be

    x(a)=(−a^c,1),                  y(a)=(1,−a^c).                    (1)

In fact the whole determinant equals 1−r t^(c+e)+r t^(p+e). To compute it, subtract t times its successor's row from each original interior row simultaneously. This operator has determinant one: ordered along each private route, its interior-to-interior part is triangular with diagonal one and it fixes the endpoint rows. The new interior rows are e_w. Expanding on them leaves the displayed endpoint minor.

## Proof for an arbitrary finite permutation group

Let E be the real fixed subspace and V its orthogonal complement. The coordinates of any vector of V sum to zero on each orbit; in particular their total sum is zero. A polynomial matrix commuting with the permutation representation preserves E and V, as does its transpose. Its determinant is the product of their two determinants.

Any unimodular padding with constant identity has determinant one. The original total determinant at t=1 is 1. Thus negative determinant on E at one requires a negative determinant on V there. Since the latter determinant starts at 1, it has a root a∈(0,1). If the padding is on the left only, the full right kernel at a is the span of x(a). Its coordinate sum 1−a^c is positive, so it cannot contain the required nonzero null vector in V. If the padding is on the right only, apply the transpose and use y(a). This argument uses no specific factorization of the route determinant. It also gives a necessary condition on two-sided padding LHR: at every complementary positive root, both R(a)⁻¹x(a) and L(a)⁻ᵀy(a) must have zero sum on every orbit.

## Signs after inversion of a packet

At a negative argument −a, a>0, the inverse of a positive ordered packet is I+maE_ij. Thus the inverse of any product of these packets is entrywise nonnegative and invertible. The same holds for a simultaneous packet I+tN with nonnegative nilpotent N, by the finite geometric series for (I−aN)⁻¹.

For c odd the direction x(−a) has two positive coordinates and all others zero. Under padding on both sides the right kernel at a negative root is spanned by the nonzero nonnegative vector R(−a)⁻¹x(−a). Its coordinate sum is positive. Therefore a negative root cannot belong to the complementary determinant. This proves the two-sided statement. Its conclusion only uses the positivity of the inverses of the packets on the right; the left pads may be arbitrary unimodular matrices with constant identity. The transposed statement holds with the sides reversed.

For r=8, c=1, e=p=3 the determinant is

    1−8t⁴+8t⁶ = (1−2t²)(1+2t²−4t⁴).

Both factors are irreducible over ℚ and even. For the quartic, its two roots as a polynomial in t² are (1±√5)/4 and are conjugate with negative product. Consequently (1+√5)/4 is not a square in ℚ(√5), since the norm of a square is nonnegative. A square root thus has degree four over ℚ, proving irreducibility. The complementary determinant is a rational polynomial (take a rational basis of the sum-zero subspace), with constant one. If it is negative at one it has a real root in (0,1), hence contains an entire one of the even irreducible factors. It would have a negative real root as well, contrary to the sign argument. The normalized determinant on the fixed space is consequently positive. Nothing here excludes padding on both sides in the version with c even and a mixed-sign kernel at its negative roots.
