# Regular quantum-exterior packets retain loop extensions

Date: 2026-10-07T22:38:09+09:00
Agent: /root
Status: proved/agent; constructing argument, not independently audited

## Statement

Let k be any field, let q be nonzero, and put

    R=k<x,y>/(x²,y²,xy-qyx).

For lambda in k and m>=1, let M(lambda,m) be the right R-module on
two m-dimensional spaces U,V, with x:U->V the identity, y:U->V the
Jordan matrix J_m(lambda), and both x,y zero on V. For any finite set
of distinct pairs (lambda,m), put

    G=R direct_sum sum M(lambda,m),       A=End_R(G).

Every simple A-module S with Ext_A^1(S,S) nonzero has nonzero
Ext_A^n(S,S) in infinitely many degrees. Thus no algebra in this
entire family refutes the Extension Conjecture. This holds for either
module side, since all the arguments and the final diagonal Cartan test
pass to opposites. The parameter q need not have infinite order.

The family includes the natural replacement of the seed's two-dimensional
module by any collection of longer regular modules. The proof does not
extrapolate finite computations or invoke a general assertion about
endomorphism algebras.

## An exact retract of module categories

Write F for the sum of the M(lambda,m), and let f be its idempotent in A.
The vector-space decomposition F=U direct_sum V gives every morphism
between two regular summands the row-action matrix

    [ a  c ]
    [ 0  a ],       J_m(lambda) a = a J_n(mu),

where c is arbitrary. Indeed, preservation of the radical gives the
zero lower-left block, the x-action identifies the two diagonal blocks,
and the y-action gives the intertwining equation. For lambda!=mu that
equation has only the zero solution. Passing to the a-block defines

    rho: A -> B = product_lambda End_{k[t]}(sum_m k[t]/(t^m)).       (1)

Here rho kills the R vertex and the blocks between R and F. This is
an algebra homomorphism, including for compositions through R: every
map F->R has image in rad R, because F is annihilated by z=yx and
ann_R(z)=rad R. A map R->F sends rad R into V. Their composite on F
therefore has zero a-block. The same observation handles sums of
such compositions. Products within fAf have the ordinary a-block
product. Also rho(1_A)=1_B.

There is a multiplicative section sigma of rho, given by
a |-> diag(a,a) on F and zero on the R summand. Its unit is f, not 1_A.
Consequently the following are exact functors on right modules:

    mod B -> mod A,        inflation along rho,
    mod A -> mod B,        W |-> Wf with the sigma(B)-action.

Their composite on mod B is the identity. Applying these functors to
Yoneda extensions gives a split injection, for every n>=0,

    Ext_B^n(L,L) -> Ext_A^n(infl L,infl L).                       (2)

The simples of B inflate to the simples at the regular summands of G.
Both algebras are split basic: the indicated summands are pairwise
nonisomorphic indecomposables with residue endomorphism field k.

## Loops in a partial truncated-polynomial endomorphism algebra

Consider one factor

    B_0=End_{k[t]}(T_(m_1) direct_sum ... direct_sum T_(m_r)),
    T_m=k[t]/(t^m),       0<m_1<...<m_r.

Set m_0=0 and d_i=m_i-m_(i-1). Give multiplication by t degree two
and give a map T_a->T_b taking 1 to t^h degree 2h+a-b. All nonidentity
homogeneous maps have positive degree; this defines a positive grading
with semisimple degree-zero part. Its graded Cartan matrix is

    H_ij(z)=z^|m_i-m_j| (1-z^(2 min(m_i,m_j)))/(1-z²).           (3)

The inverse diagonal is

    (H^-1)_ii = (1-z²) [ 1/(1-z^(2d_i))
                         + z^(2d_(i+1))/(1-z^(2d_(i+1))) ]      (4)

for i<r, and (1-z²)/(1-z^(2d_r)) for i=r. To verify this, write

    H_ij = z^(m_i+m_j) sum_(h=1)^min(m_i,m_j) z^(-2h).

Factor out the two diagonal matrices z^(m_i). The middle matrix is
the cumulative-sum matrix with increments
z^(-2m_i)(1-z^(2d_i))/(1-z²). Its inverse is tridiagonal, with each
diagonal the sum of two adjacent inverse increments. This gives (4).

If B_0 has a loop at vertex i, then d_i>1. For m_i=1 the corner is k,
so there is no loop. Otherwise t generates its corner radical modulo
the corner radical squared. If d_i=1, the t-endomorphism factors
through T_(m_(i-1)): the quotient followed by multiplication by t.
Both maps are radical, so the possible loop is killed. Similarly,
d_(i+1)=1 kills the loop through T_(m_(i+1)), when that vertex exists.
Only the necessary condition d_i>1 is needed below.

For d_i>1 the rational function (4) is not a polynomial over Q. In
the variable s=z² choose a nontrivial d_i-th root of unity zeta over C.
The first summand has a pole there. If the second denominator also
vanishes, the residues add with coefficient 1/d_i+1/d_(i+1), which
is nonzero. Otherwise only the first summand has that pole. The
terminal formula has a pole for the same reason. This calculation
concerns the integer-valued Hilbert series, so it is valid regardless
of the characteristic of k.

In a minimal graded projective resolution of the i-th simple, the
i-th inverse-Cartan entry is the alternating sum of the graded
multiplicities of the i-th projective. The equality holds as a formal
power series: minimality and the positive grading force the least
generator degree to tend to infinity with homological degree. If
Ext_B0^n(S_i,S_i) vanished for all large n, this alternating sum would
have finitely many nonzero polynomial terms and would be a polynomial.
Equation (4) excludes that whenever the vertex has a loop.

Thus every looped simple of B satisfies Extension. This is an explicit
graded-Cartan calculation, not an assumption that B is representation-finite.

## Returning to all loops of A

At a regular vertex, the radical endomorphisms are sums of diagonal
polynomial maps and c-block maps. The section sigma sends rad B into
rad A: off-diagonal maps join different indecomposable summands and
diagonal radical maps are nilpotent. It therefore sends (rad B)^2
into (rad A)^2.

If B has a loop at the chosen vertex, (2) and the preceding calculation
already give infinitely many self-extensions over A. If B has no loop
there, every diagonal polynomial radical map belongs to (rad A)^2.
Any nonzero loop class in A must then have a nonzero c-block
representative. Every such representative has square zero. Claim 3's
square-zero loop propagation gives nonzero self-Ext in every positive
degree.

At the R vertex the corner radical has basis x,y,z. The element z=yx
lies in (rad A)^2, while x²=y²=0. If a loop survives there, at least
one of x,y has a nonzero loop class. Claim 3 again applies.

This proves the statement for every simple of A.

## Consequence for the construction campaign

Making the regular seed module longer, using several lengths, or using
several scalar parameters cannot supply the sought loop-plus-escape
prefix through these full endomorphism algebras. The diagonal action on
the top and radical supplies the exact retract (1), while any remaining
loop has a square-zero lift.

A different construction must escape that retract or those square-zero
representatives. Higher-Loewy-length base algebras, genuinely different
module actions, and nonsplit changes to the multiplication remain possible.
The theorem does not exclude arbitrary subalgebras of these endomorphism
algebras, arbitrary modules over a larger base, or ordinary realizations
of the existing nonproper dg models.

The target remains unresolved. The first higher-nilpotence probes and
the graded-Cartan filter used to select further inputs are exploratory
scratch work, not part of this theorem's evidence.

## Source and eligibility checks

The initial seed is the quantum-exterior corner of the frozen OpenAI
ARC source, commit adc7f1241b42e322a6451854ab7e4b4c146bf78a,
`build/03-algebra.tex`, together with the signed resolution in the
Auslander--Reiten counterexample thread. Neither source states the
regular-packet theorem proved here.

The October 7 forward-citation check for Kaufman's *On the Extension
Conjecture for Koszul Algebras* resolved the dissertation in OpenAlex
and returned zero citing records. Semantic Scholar did not resolve its
exact title, so the combined lookup was incomplete and does not certify
absence of follow-up work. The existing source audit and current thread
records leave the exact Extension target unresolved.

## Canonical implications

- Record the uniform regular-packet exclusion in the claim catalog.
- Retain the any-field refutation campaign and its exact completion target.
- Use failure of the retract, rather than module length alone, to guide
  further endomorphism constructions.
