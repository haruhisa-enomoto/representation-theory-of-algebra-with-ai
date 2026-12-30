# Arbitrary determinant errors from source resolutions of length three

Date: 2026-10-24T07:34:46+09:00
Agent: /root/geometric_orientation
Recorded by: /root; constructing provenance retained.

Constructing agent: /root/geometric_orientation
Status: proved/agent over every field; not independently audited or
owner-checked. No computation or new literature input is used.

We use split basic algebras, right modules, and products of paths in
traversal order. A positive filtration is decreasing, finite, multiplicative,
and satisfies F^0 A=A and F^1 A=rad A. Its graded Cartan polynomial is
D_F(t)=det C_(gr_F A)(t), with integer coefficients.

Theorem. For every polynomial H(t) in t^3 Z[t], there is an explicitly
presented split monomial algebra A of global dimension at most three,
and a positive filtration F, such that

    D_F(t)=1+(t-1)H(t).                                      (1)

If H is nonzero, the constructed fibre has radical square zero and
infinite global dimension. Every nonzero source radical product disappears
with weight excess exactly one. The source nevertheless has the displayed
minimal simple resolutions of length at most three, independently of H.

Consequently no bound depending only on source global dimension can make
a finite list of derivatives of D_F at t=1 certify D_F=1. A determinant-line
weight is already insufficient for sources of global dimension three.
There is also a source of global dimension two for which D_F(t) takes a
negative value at a real point between zero and one.

This is a scope obstruction for extracting a certificate from a prescribed
filtration. It is not a counterexample to the existence of a successful
filtration: all the constructed sources have their good path-length grading.

## 1. A common-vertex family and its exact source resolutions

Choose nonnegative integers p and m. Start with a central vertex 0.
For each 1<=i<=p add a vertex u_i and arrows

    b_i:0->u_i,       c_i:u_i->0.

For each 1<=j<=m add vertices y_j,v_j and arrows

    a_j:y_j->0,       d_j:0->v_j,       e_j:v_j->y_j.

All added vertices are distinct. Impose the monomial relations saying
that every composable path of length two is zero except

    p_i=b_i c_i,       q_j=d_j e_j.                            (2)

Every length-three path is zero. Indeed, a continuation of b_i c_i
contains a forbidden pair starting with c_i, and a continuation of
d_j e_j contains the forbidden pair e_j a_j. A path entering either
permitted pair from the left likewise contains a forbidden pair.
Thus a basis consists of the idempotents, all displayed arrows, and
the paths in (2). In particular

    number of simples = 1+p+2m,
    dim A = 1+4p+6m,
    dim rad A = 3p+4m.                                       (3)

Write P_x=e_x A. The projective bases are

    P_0:   e_0, all b_i,p_i,d_j,q_j;
    P_u_i: e_u_i,c_i;
    P_y_j: e_y_j,a_j;
    P_v_j: e_v_j,e_j.

The maps sending e_u_i to b_i and e_v_j to d_j identify

    Q := (direct_sum_i P_u_i) direct_sum (direct_sum_j P_v_j)
      ~= rad P_0.                                           (4)

They are injective because their respective bases map to the disjoint
pairs (b_i,p_i) and (d_j,q_j). Let iota:Q->P_0 denote their direct sum.
The other radicals are

    rad P_u_i = c_i A ~= S_0,
    rad P_y_j = a_j A ~= S_0,
    rad P_v_j = e_j A ~= S_y_j.                              (5)

Equations (4)--(5) give actual finite resolutions, including all maps:

    0 -> Q --iota--> P_0 -> S_0 -> 0;

    0 -> Q --iota--> P_0 --e_0 maps to c_i--> P_u_i
      -> S_u_i -> 0;

    0 -> Q --iota--> P_0 --e_0 maps to a_j--> P_y_j
      -> S_y_j -> 0;

    0 -> Q --iota--> P_0 --e_0 maps to a_j--> P_y_j
      --e_y_j maps to e_j--> P_v_j -> S_v_j -> 0.             (6)

All maps into a projective in these sequences have radical image; the
kernels follow directly from the listed projective bases. Hence these
resolutions are minimal whenever the corresponding vertices occur and
p+m>0. If m>0, the simple projective dimensions are respectively 1,2,2,3,
so global dimension is exactly three. If m=0<p, global dimension is two.
If p=m=0, the algebra is k.

This argument establishes finite global dimension without using the Cartan
determinant, Euler cancellation, or a theorem about the associated graded.

## 2. The entire weight formula for this family

Give the arrows and paths positive weights, and give the idempotents
weight zero. The only nontrivial multiplication restrictions are

    w(p_i)>=w(b_i)+w(c_i),
    w(q_j)>=w(d_j)+w(e_j).                                   (7)

Define F^r by the span of basis vectors with weight at least r. Then
(7) is exactly multiplicativity.

All directed cycles in the radical Peirce-support quiver meet vertex 0.
Its simple cycles are precisely

    p_i,        b_i c_i,        q_j a_j,        d_j e_j a_j.

There are no disjoint pairs of nontrivial cycles. The determinant expansion
therefore gives

    D_F(t)
      =1 + sum_i (t^w(p_i)-t^(w(b_i)+w(c_i)))
         + sum_j (t^(w(a_j)+w(d_j)+w(e_j))
                    -t^(w(a_j)+w(q_j))).                    (8)

Here a loop has positive sign, a two-cycle negative sign, and a three-cycle
positive sign. Formula (8) can also be obtained by eliminating all
noncentral rows: their principal block is triangular with diagonal one,
so its Schur complement is the displayed scalar. Thus the calculation
does not require that any source product survive after grading.

## 3. Realization of every error polynomial in (1)

Write

    H(t)=sum_(ell>=3) h_ell t^ell,
    p=sum_ell max(h_ell,0),
    m=sum_ell max(-h_ell,0).                                 (9)

For each positive coefficient unit at degree ell, use one positive branch
from Section 1 and set

    w(b_i)=1,    w(c_i)=ell-1,    w(p_i)=ell+1.               (10)

Its contribution to (8) is

    t^(ell+1)-t^ell=(t-1)t^ell.

For each negative coefficient unit at degree ell, use one negative branch
and set

    w(a_j)=1,    w(d_j)=1,    w(e_j)=ell-2,
    w(q_j)=ell.                                             (11)

Its contribution is

    t^ell-t^(ell+1)=-(t-1)t^ell.

All weights in (10)--(11) are positive, and each inequality in (7) has
excess exactly one. Summing proves (1), while Section 1 proves the source
global-dimension bound.

If H is nonzero, at least one branch occurs. All products (2) disappear,
so the fibre has radical square zero. A positive branch gives a loop p_i
at vertex 0; a negative branch gives a cycle q_j a_j. A simple on that
cycle has nonzero syzygies in arbitrarily large degrees: in a radical-
square-zero algebra each arrow supplies its endpoint simple as a direct
summand of the corresponding radical. Hence the fibre has infinite global
dimension. This conclusion is independent of the signs of H.

For comparison, give every original arrow weight one and every path in
(2) weight two. All products then survive, the fibre is A with its ordinary
path grading, and every parenthesis in (8) vanishes separately. This is an
explicit successful filtration on every source in the construction.

## 4. Arbitrarily many vanishing moments at a fixed source bound

For an integer N>=1 and a sign epsilon in {1,-1}, choose

    H(t)=-epsilon t^3(1-t)^(N-1).

The theorem gives

    D_F(t)=1+epsilon t^3(1-t)^N.                              (12)

Thus

    D_F(1)=1,
    D_F^(r)(1)=0 for 1<=r<N,
    D_F^(N)(1)=epsilon (-1)^N N! != 0.                       (13)

These are integer-polynomial statements, so they are valid as determinant
tests over every field; the derivatives are not reduced modulo its
characteristic.

For N>=2, the binomial expansion in (12) has equally many positive and
negative coefficient units in H:

    p=m=2^(N-2).

Consequently this family has

    gldim A=3,
    number of simples=1+3*2^(N-2),
    dim A=1+10*2^(N-2),
    largest weight <= N+3.                                  (14)

The same unweighted source A_(p,m) supports both signs epsilon, by assigning
the two coefficient lists to its branches appropriately. It also supports
the determinant-unit path grading described above.

In particular no fixed finite jet order depending only on gldim A can
recognize D_F=1. The dimensions in (14) increase with N. This does not
contradict a finite derivative test once an upper bound for the polynomial
degree is supplied, or Claim 97's bound involving algebra dimension.

## 5. Determinant lines see only the first moment

For any finite graded vector space V with character

    ch_V(t)=sum_r dim(V_r)t^r,

the determinant line of the grading torus has character

    t^(sum_r r dim(V_r)) = t^(ch_V'(1)).

The formula extends to virtual graded vector spaces, using dual determinant
lines for negative coefficients. Apply it to the finite virtual graded
space represented by the determinant expansion: the signed direct sum of
the tensor products indexed by permutations has character D_F(t). After
subtracting its identity term, this virtual space has rank D_F(1)-1 and
determinant-line weight D_F'(1).

For every N>=2 in (12), both numbers vanish, although its character
D_F(t)-1 is nonzero. Thus a rank-zero determinant expression with trivial
determinant line need not have a weight-preserving signed matching. This
failure occurs for actual multiplicative filtrations of algebras whose
source resolutions have length three, not just arbitrary vector-space
flags.

The stronger conditions involving finitely many higher moments fail in
the same uniform-in-dimension sense by (13). An argument using source
determinant lines must therefore recover additional weight-by-weight
information. Its missing input cannot be replaced by a number of moments
controlled by source homological length alone.

This does not show that the complete torus character is insufficient:
the complete character is exactly the polynomial whose vanishing is at
issue. Nor does it rule out constructing a better filtration from the
source resolutions. It isolates the loss incurred by passing from the
graded character to determinant-line weights or bounded moment data.

## 6. Finite source global dimension gives no positivity on 0<t<1

There is a particularly small version using only positive branches.
Take p=7, m=0, and set

    w(b_i)=w(c_i)=1,    w(p_i)=3 for every i.

The source has dimension 29, eight simples, and global dimension two.
Each nonzero radical product again has weight excess one. Formula (8)
becomes

    D_F(t)=1+7t^3-7t^2.

At t=2/3 this equals -1/27, whereas D_F(0)=D_F(1)=1. Therefore a finite
source resolution does not force the determinant of every positive
weighted Cartan matrix to stay positive on the interval from zero to
one. There are at least two real roots in that interval, despite the
source having global dimension two.

The positive and negative signs in (12) similarly show that the difference
D_F(t)-1 has no uniform sign on this interval across positive filtrations
of a fixed source A_(p,m). Positivity of matrix entries alone cannot
orient its determinant along the filtered interpolation.

## 7. Relation to finite source complexes and provenance

The construction generalizes the eleven-dimensional source supplied by
/root in

    threads/cartan-determinant-proof/notes/
    2026-10-24-071508-singular-determinant-unit-fibres-and-a-cofactor-obstruction.md.

The new result is the arbitrary error realization (1), with the uniform
source bound and the consequences (12)--(14). The displayed source maps
and determinants constitute the constructing proof; no independent audit
of the supplied example is being performed.

The canonical source-resolution and coherent-correction results remain
available. They impose stronger, weight-sensitive chain conditions than
the moment data excluded here. Likewise the defect-filtration theorem of
Dirican Erdal--Kaygun (arXiv:2610.05096v1) addresses an arbitrary bounded
complex and an endomorphism; no assertion that its filtration factors
through one multiplicative Peirce filtration is used here. The present
examples do not obstruct that theorem. They show that finite source
support alone cannot supply the missing weight-by-weight determinant
matching by a bounded list of determinant moments.

The universal task remains to choose some multiplication-compatible
positive filtration whose complete signed determinant character cancels.
Every source above does have such a choice. Neither a general construction
nor a finite-global-dimension counterexample to existence is obtained.

No computation or data output is used.

## Canonical implications

Claim 99 records arbitrary determinant errors at source global dimension
at most three. A finite number of determinant moments depending only on
source global dimension cannot replace complete weight-by-weight
cancellation. These sources all have successful path gradings.
