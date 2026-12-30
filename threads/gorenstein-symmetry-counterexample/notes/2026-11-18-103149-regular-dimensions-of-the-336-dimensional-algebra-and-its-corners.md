# Regular dimensions of the 336-dimensional algebra and its vertex corners

Date: 2026-11-18T10:31:49+09:00
Agent: Codex /root
Status: proved/agent for the reflection and the corner conclusions. The finite deformation calculation has status verified-computationally over Q. The new arguments have not been independently audited or owner-checked.

Let A be the five-vertex algebra in Appendix A of the October 19 manuscript
*A module-theoretic proof of infinite finitistic dimension for a square-zero extension*.
The [source audit](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md)
establishes finite left modules of projective dimension 4+2m for every
m≥0 in characteristic zero. We use the manuscript's left-module convention
in the reflection and QPA's opposite presentation when displaying matrices.

## Reflection of the presentation

Reverse each path, send vertex i to 4−i, and take the following arrow images.
Every arrow on edge i goes to the arrow of the same name on edge 3−i,
except that s goes to 2t−s. This defines an anti-involution on the free
path algebra over any field. It preserves the ideal of Appendix A.

To see this, write products right to left. At vertex i put
L(x,w)=x_i w_i, R(w,x)=w_(i−1) x_(i−1) and T(x,w)=L(x,w)+R(w,x),
where a missing boundary term is zero. Here w is u or v and x is a
downward arrow. Reversal exchanges L and R at the reflected vertex.
The mixed relations for E,F,H,t are linear identities among the T's,
so reversal preserves them. The two remaining mixed relations are

    T(s,u) = R(v,E) + R(u,H) − R(u,t),
    T(s,v) = R(u,F) − R(v,H) − R(v,t).

In the first right-hand side, replacing each R by its T gives 2T(t,u),
using T(E,v)=2T(t,u) and T(H,u)=T(t,u). In the second it gives
2T(t,v), using T(F,u)=2T(t,v) and T(H,v)=−T(t,v). Thus reversal sends
each right-hand side to 2T(t,w) minus itself, exactly the change on the
left. This calculation includes vertices 0 and 4.

The exterior relations among E,F,H,t and the vanishing products of two
consecutive returns are invariant under reversal. In each relation
sx+xs+c yz=0, with x in E,F,H, the exterior relations send zy to −yz
and tx+xt to zero, giving the negative of the original relation. The
relations on s² and st+ts follow from t²=s²=st+ts=0. This covers the
97 generators; the square of the map is the identity on generators.

Transport along this anti-involution gives finite right modules of the
same projective dimensions 4+2m in characteristic zero. A finite module
of projective dimension d>0 has nonzero Ext^d into the regular module
on its side. Indeed, otherwise the split embedding of its last minimal
projective into a finite free module would extend across the preceding
differential, making that differential a split monomorphism. Both regular
injective dimensions are therefore infinite, as are both little finitistic
dimensions. The reflection alone gives equal regular dimensions in any
characteristic for the algebra defined by the same relations.

## Cutting out vertices

In the opposite presentation write the graded Cartan matrix in traversal
order, with rows the right projectives. The degree-0-in-returns part B
has B_ij=binomial(5,i−j) for i≥j and zero otherwise. The single-return
part X has matrix

    2   2   0   0  0
    10 12   2   0  0
    20 30  12   2  0
    20 40  30  12  2
    8  20  20  10  2

These are the corner dimensions of the base and square-zero bimodule from
the source audit. A path from i to j with h returns has length i−j+2h.
For a subset S of the vertices, the Cartan matrix in the ordinary positive
path-length grading on e_S A e_S is thus diagonally conjugate to the
principal matrix (B+z²X)_S.

Finite injective dimension of the regular module on either side requires
the leading coefficient of its graded Cartan determinant to be ±1.
Indeed one may take finite graded projective resolutions of the duals of
the corresponding regular summands. Their graded Euler matrix gives the
ratio of the graded Cartan determinant and its reciprocal as an integral
Laurent polynomial. Its product with its substitution z↦1/z is one, so
it is a signed monomial. The determinant has constant term one. See the
[graded Euler argument](../../gorenstein-symmetry-proof/notes/2026-09-10-020840-positive-grading-and-finite-injective-dimension-detect-all-modules.md).

Put y=z². A missing vertex separates consecutive intervals of S into
lower triangular blocks, since B+yX has only one nonzero superdiagonal.
For each proper interval reaching vertex 0 or 4, the determinant is
(1+2y)^r, where r is its length. For intervals wholly inside {1,2,3},
expanding the indicated matrices gives

| Length | Determinant |
|---:|---|
| 1 | 1+12y |
| 2 | 1+14y+84y² |
| 3 | 1+16y+112y²+448y³ |

For any of the 30 nonempty proper subsets, the product of the interval
determinants has leading coefficient greater than one. Thus both regular
dimensions of every such corner are infinite over every characteristic-zero
field. Base change from Q preserves the homogeneous bases. For the full
subset the determinant is one, which is why the reflection supplies a
different argument there.

## Changing the mixed relations

The [exact rational calculation](../../../results/gorenstein-symmetry-counterexample/gamma336-regular-candidates.md)
tests 63 specified simultaneous changes in the two s-relations. For 61
inputs the graded determinant has nonunit leading coefficient, so both
regular dimensions are infinite. One modification adds R(u,E) at the top
boundary to the v-relation. There R(u,E)=T(E,u)=0 already. The other adds
R(w,t) to the relation written with all terms on the left for each w
at all four nonempty R-positions. The coefficient −R(w,t) on the displayed
right-hand side becomes −2R(w,t), and the same reflection calculation
works with s↦t−s. Neither input has unequal regular dimensions.

## Canonical implications

The 336-dimensional example and all its proper vertex corners are closed
as Gorenstein-symmetry candidates in characteristic zero. The opposite-side
little finitistic dimension of the source example is infinite. The computed
relation changes exclude only the specified 63 inputs.
