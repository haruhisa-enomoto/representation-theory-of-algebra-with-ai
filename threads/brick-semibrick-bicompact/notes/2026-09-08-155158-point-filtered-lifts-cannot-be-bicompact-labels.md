# Point-filtered lifts cannot be bicompact labels

Date: 2026-09-08T15:51:58+09:00
Agent: codex
Status: proved/agent

## Statement

Use the 21-dimensional algebra A over C, its subalgebra and quotient
C=A/(e_1,e_2), the smooth elliptic point curve E, and its nonperiodic
correspondence rho from claims 108--110. Let P_C be the wide extension
closure of the C-point modules Z_p. Here restriction to C means forgetting
the two e-arrows, which may be nonzero.

Every A-brick whose restriction belongs to P_C lies in an infinite
semibrick of A-modules of the same dimension vector. It also lies in an
algebraic curve of pairwise nonisomorphic bricks through that prescribed
module. Consequently its orbit is not open, its homogeneous wide
category is not functorially finite, and it cannot be a canonical lower
or upper label of a bicompact torsion pair.

This includes all e-gluings of all mixed point intervals. It closes the
remaining gap in the [compatible-parameter reduction](2026-09-08-153527-mixed-point-extensions-have-a-compatible-nilpotent-parameter.md).
It does not classify bricks whose underlying C-modules are outside P_C,
or exclude every bicompact completion containing B.

## The relation matrix reconstructs either end

Write a C-module as

    R=(U,V,W; X_x,X_y,X_z:U->V; Y_x,Y_y,Y_z:V->W).

For any triple T of maps with the same source and target, put

             [ c T_x   b T_z   a T_y ]
    M(T) =   [ a T_z   c T_y   b T_x ].
             [ b T_y   a T_x   c T_z ]

Let X_col:U->V^3 be the column of the X-maps and Y_row:V^3->W
the row of the Y-maps. The three Sklyanin relations are, equivalently,
either of the following matrix equations:

    M(Y) X_col=0,                 Y_row M(X)=0.       (1)

The fact that the same matrix works on both sides follows directly
from the cyclic order of the three displayed relations in Claim 108.
For example, the first component on either side is

    c Y_x X_x + b Y_z X_y + a Y_y X_z.

Suppose R belongs to P_C and has dimension (n,n,n). Then X_col is
injective and Y_row is surjective. Both assertions hold for each point
module and are preserved by extensions.

The point matrix M(p)=R_(b,a)(p) has rank two at every p in E. A
point filtration of R therefore makes each of M(X),M(Y) block
triangular with n rank-two diagonal blocks. Their ranks are at least
2n. Equation (1), the injectivity of X_col and the surjectivity of
Y_row give the reverse inequalities. Thus

    ker M(Y)=im X_col,            coker M(X)=W,       (2)

where the second identification is induced by Y_row. These
identifications are natural in R.

In particular the restrictions F_1(R)=R_12 and F_2(R)=R_23 to the
three-arrow Kronecker algebra are both fully faithful on P_C. A
morphism between first-stage restrictions extends uniquely to W by
the cokernel in (2); a morphism between second-stage restrictions
extends uniquely to U by the kernel in (2).

## An exact shift on the whole point category

Define

    Sigma R=(V,W,coker M(Y); Y,Z),

where Z_row:W^3->coker M(Y) is the quotient map. Equation (1) for
Sigma R holds by construction. This operation is exact on P_C.
Indeed, in a short exact sequence of objects of P_C, apply the snake
lemma to the corresponding maps M(Y). Their kernels are naturally
the first vertex spaces U by (2). The map on these kernels is
surjective at the last term, so the cokernels form a short exact
sequence as well.

On a point module, Sigma Z_p=Z_(rho p): its first-stage tuple is
rho p, and the second-stage tuple is its point-correspondence
successor. Induction on a point filtration now shows that Sigma
takes values in P_C.

There is an inverse operation

    Psi R=(ker M(X),U,V; K,X),

where K_col is the kernel inclusion in U^3. Its relations again
follow from (1). Its exactness follows from the same snake-lemma
argument, now using the natural cokernel W in (2). It takes Z_p
to Z_(rho^(-1)p), and hence preserves P_C. Formula (2) gives natural
isomorphisms Psi Sigma R=R and Sigma Psi R=R. Thus Sigma is an
exact autoequivalence, with

    F_2=F_1 Sigma.

Combining this with the full faithfulness of F_1 gives a natural
identification of the entire e-lift space:

    L(R)=Hom_(3-Kronecker)(R_12,R_23)
        =Hom_C(R,Sigma R).                            (3)

An A-lift is therefore equivalently an object R of P_C together
with a morphism eta:R->Sigma R. A C-morphism f between two such
objects is an A-morphism precisely when

    (Sigma f) eta=eta' f.

This argument uses the finite quiver presentation directly; it
does not assume that first-extension dimensions determine longer
extensions in the Kronecker category.

## Constant Hom dimensions for the remaining intervals

The compatible-parameter reduction gives a natural nilpotent
endomorphism t on P_C, preserved by every e-lift. Choose its
formal coordinates compatibly along full rho-orbits, as in that
note. Sigma carries a homogeneous jet at p to the same jet at
rho p in those coordinates. Uniqueness of the lift of t through
the ordered homogeneous blocks therefore gives

    Sigma(t_R)=t_(Sigma R).

Naturality now gives eta t_R=t_(Sigma R) eta=Sigma(t_R) eta.
The morphism criterion above therefore also verifies directly
that t_R is an A-endomorphism of every lift.

Consequently Sigma preserves the category killed by t. This
category is the category of finite-support representations of
the disjoint oriented chains on rho^3-orbits. Its indecomposables
are the intervals J(p,n) of Claim 111, and

    Sigma J(p,n)=J(rho p,n).                           (4)

For an A-brick, t_R=0. Thus its underlying C-module is a finite
direct sum of these intervals. Moreover it is supported on one
full rho-orbit. To see the latter assertion, split R by full
rho-orbits. Sigma preserves each such summand, and there are no
Hom spaces between different summands and their shifts. Equation
(3) makes eta block diagonal. More than one nonzero summand would
give a nontrivial A-idempotent.

Fix a base point p on this orbit, and write

    J_i^m=J(rho^(-i)p,m),

whose point factors have indices i,i+3,...,i+3(m-1). In these
indices Sigma J_i^m=J_(i-1)^m. The usual interval calculation for
the oriented chain gives

    dim Hom_C(J_i^m,J_j^n)=1

exactly when i=j modulo 3 and

    j <= i <= j+3(n-1) <= i+3(m-1);                  (5)

otherwise the Hom space is zero. This follows by comparing the
overlap of the two intervals: a nonzero map is scalar on that
overlap, and compatibility at both endpoints gives the displayed
inequalities.

For a fixed finite direct-sum pattern of intervals, equations
(3)--(5) compute both dim End_C(R) and dim L(R) from the integer
indices, lengths and multiplicities alone. They are independent
of p. Nonperiodicity ensures that no additional point coincidences
arise at a special value of p. This is the constancy missing from
the preceding reduction.

## Extending a prescribed lift while the point moves

Let H be an A-brick in the stated scope, and choose its expression
as a lift of such an interval sum R at p_0. Each mixed interval
J(p,n) varies algebraically with p locally on E, as established
in the compatible-parameter note: the successive extension lines
have constant rank, and the farther-block Ext^2 groups vanish.
Applying the finitely many powers of rho in our direct-sum pattern
therefore gives a family R(p) on an open neighborhood of p_0.
Trivialize its vertex bundles locally, choosing the identifications
at p_0 to recover the prescribed R.

The spaces L(R(p)) are kernels of a matrix of regular functions:
these are the linear e-commutation equations. Their dimension is
constant by (3)--(5), so they form a vector bundle after shrinking
the neighborhood. Every vector in its fibre at p_0 extends to a
local regular section. In particular the prescribed e-arrows of H
extend, giving a family H(p) of A-modules with H(p_0)=H.

The brick locus is open, by upper semicontinuity of endomorphism
dimension. Shrinking once more gives bricks throughout a nonempty
open subset U of E containing p_0.

Distinct p in U give nonisomorphic modules. Indeed, the multiset
of C-point factors of R(p) has the form

    {rho^(-i)p, with multiplicity m_i},

for one fixed nonzero finite multiplicity function i->m_i on Z.
Equality of two such multisets first forces their base points
onto the same rho-orbit. It then forces this finite multiplicity
function to be invariant under the corresponding integer shift.
Only the zero shift can do so, since the support is finite and
rho has no finite orbit. Hence the base points are equal.

If the orbit of H were open in its representation variety, its
inverse image under this family would be an open subset of U
containing p_0. That inverse image is the singleton p_0, which
cannot be open in the curve. Thus the orbit is not open.

Finally choose infinitely many points in U, starting with p_0,
so that their finite C-point supports are pairwise disjoint. Each
previous choice excludes only finitely many new points, by the
fixed finite support of i->m_i. Modules filtered by disjoint sets
of a semibrick have no Hom in either direction. Their C-Hom spaces,
and therefore their A-Hom spaces, vanish. The chosen H(p) form
the asserted infinite semibrick, all in the same dimension vector.

## Canonical implications

Claim 111 now excludes every brick lift with underlying C-module
in P_C, including arbitrary e-gluings of mixed intervals. Claim
100 supplies both the failure of functorial finiteness for its
homogeneous wide category and the exclusion from bicompact
canonical boundaries.

The remaining Sklyanin completion problem must use canonical
labels outside this whole point-filtered category. No full
campaign conjecture is resolved. The proof uses no algebra
computation and produces no data files.
