# Ext interpolation crosses zero at global dimension three

Date: 2026-09-10T13:08:38+09:00
Agent: /root; construction and proof by /root/fresh_nakayama_route,
independently audited by /root and /root/fresh_gsc_route
Status: proved/agent
Scope: every coefficient field; all integers m>=1

## 1. Exact conclusion and existing boundary

For every m>=1 there is a split basic finite-dimensional algebra
A_m over every field, of dimension 13+6m and global dimension
exactly three, whose cohomological Betti interpolation satisfies

    det P_(A_m)(t)=1-m t^3(1-t)^2.                 (1)

Here B_d(i,j) is the multiplicity of the indecomposable projective
P_i in degree d of the minimal resolution of S_j, and

    P_A(t)=sum_d (-t)^d B_d.

This is an integer Betti polynomial evaluated at real t; its
interpolation does not require real numbers in the coefficient field.

Its ordinary Cartan determinant is one. Nevertheless (1) has two
zeros in (0,1) for every m>=29 and is negative between them.
In particular

    det P_(A_29)(3/5)=-7/3125,
    det P_(A_32)(1/2)=0.                           (2)

This refutes Ext-interpolation nonvanishing and positivity under
the actual finite-global-dimension hypothesis. It does not refute
the Cartan determinant conjecture, whose endpoint is t=1.

The earlier [coefficientwise counterexample](2026-07-24-023452-ext-and-anick-orientation-boundaries.md),
sections 1 and 4, is the m=1 member of this family. Its determinant
stays positive on [0,1], leaving interval nonvanishing undecided.
The same presentation with parallel arrows disproves that remaining
assertion. No minimality in dimension is asserted.

## 2. Presentation and path basis

First define B_m and work with RIGHT B_m-modules. Its vertices are
0,1,2,3,4, and its arrows are

    alpha_j:0->1,  1<=j<=m,
    beta:1->2, gamma:2->3, delta:3->4, epsilon:4->0.

Concatenation is written from left to right. Impose the monomial
relations

    alpha_j beta gamma=0  (all j),
    gamma delta epsilon=0.                        (3)

Set A_m=B_m^op, so the claimed algebra uses the owning thread's
left-module convention. Left A_m-modules are exactly the right
B_m-modules below; all displayed matrices use that same ordering.
There is no side change hidden in a determinant computation.

Put P_i=e_i B_m. The complete path bases of these projectives are

    P_0: e_0, alpha_j, alpha_j beta;
    P_1: e_1, beta, beta gamma, beta gamma delta;
    P_2: e_2, gamma, gamma delta;
    P_3: e_3, delta, delta epsilon,
         delta epsilon alpha_j, delta epsilon alpha_j beta;
    P_4: e_4, epsilon, epsilon alpha_j, epsilon alpha_j beta.

Each index j ranges from 1 to m. These lists are exhaustive:
following the oriented cycle, the next arrow after the last path
in each list creates one of (3). Distinct surviving paths form a
basis because the relations are monomial. In particular J^5=0,
J^4!=0, and the dimensions are

    (dim P_0,...,dim P_4)=(1+2m,4,3,3+2m,2+2m).

Thus dim B_m=dim A_m=13+6m, with no field restriction.

## 3. All minimal simple resolutions, with their actual maps

For a path p:i->j, write L_p:P_j->P_i for the right module map
x |-> p x. Let S_i be the simple top of P_i. The resolutions are

    S_0: 0 -> P_0^m --diag L_(delta epsilon)--> P_3^m
                --diag L_(beta gamma)--> P_1^m
                --(L_(alpha_1),...,L_(alpha_m))--> P_0
                -> S_0 -> 0;

    S_1: 0 -> P_2 --L_beta--> P_1 -> S_1 -> 0;

    S_2: 0 -> P_0 --L_(delta epsilon)--> P_3
                --L_gamma--> P_2 -> S_2 -> 0;

    S_3: 0 -> P_4 --L_delta--> P_3 -> S_3 -> 0;

    S_4: 0 -> P_0 --L_epsilon--> P_4 -> S_4 -> 0.    (4)

Here is a complete path-basis exactness check.

The radical of P_0 is the direct sum of the alpha_j B_m. In
the j-th copy, the kernel of L_(alpha_j):P_1->P_0 is exactly
the span of beta gamma and beta gamma delta. These two paths
are the image of L_(beta gamma):P_3->P_1. The remaining kernel
of that map has basis

    delta epsilon, delta epsilon alpha_j,
    delta epsilon alpha_j beta.

Multiplication by delta epsilon identifies this kernel with the
entire P_0, injectively. The same map identifies the kernel of
L_gamma:P_3->P_2 with P_0. The image of L_gamma is exactly
rad P_2, spanned by gamma and gamma delta.

Finally L_beta identifies P_2 with rad P_1, L_delta identifies
P_4 with rad P_3, and L_epsilon identifies P_0 with rad P_4.
All assertions follow term by term from the displayed path bases;
in particular there are no untested relations between different
parallel-arrow summands. Products of consecutive maps vanish by
(3).

Every differential in (4) has its image in the radical of the
target projective. Thus all the resolutions are minimal. Since
m>=1, the nonzero terminal P_0^m gives pd S_0=3, while the other
simple projective dimensions are respectively 1,2,1,1. Hence

    gl.dim A_m=gl.dim B_m=3.                       (5)

This is a full proof of finite global dimension for every m, not
just a bounded resolution prefix or a numerical Betti assignment.

## 4. Ordinary Cartan matrix and interpolated determinant

Rows of the Cartan matrix count simple composition multiplicities;
columns list P_0,...,P_4 in the same order. The path bases give

       [ 1  0  0  1  1 ]
       [ m  1  0  m  m ]
    C= [ m  1  1  m  m ] .                         (6)
       [ 0  1  1  1  0 ]
       [ 0  1  1  1  1 ]

The exact resolutions give

           [ 1-mt^3  0   t^2  0  -t ]
           [ -mt      1   0    0   0 ]
    P(t)=  [  0      -t   1    0   0 ] .           (7)
           [ mt^2     0  -t    1   0 ]
           [  0       0   0   -t   1 ]

One may check directly that C P(1)=I. The determinant in (1)
also has a short direct calculation. Eliminate the last four
coordinates using their unit diagonal block. With initial
coordinate v_0, the other rows force

    v_1=mt v_0,          v_2=mt^2 v_0,
    v_3=mt^2(t-1)v_0,    v_4=mt^3(t-1)v_0.

Substituting into the first row gives the Schur complement

    1-mt^3+2mt^4-mt^5=1-mt^3(1-t)^2.

The eliminated block is lower triangular with determinant one,
so this is exactly det P(t). Its value at t=1 is one; (6) and
C P(1)=I then give det C=1 independently of any general Cartan
determinant theorem.

The function t^3(1-t)^2 on [0,1] has its unique interior maximum
at t=3/5, where its value is 108/3125. Its derivative is
t^2(1-t)(3-5t). Consequently (1) crosses zero twice precisely
when m>3125/108, which for integral m means m>=29. This proves
(2) and the stronger two-zero assertion.

For a particularly short singularity certificate, at m=32 and
t=1/2 the nonzero vector

    (-1,-16,-8,4,2)^T

is in the kernel of the actual matrix (7). This family does not
claim a smallest possible dimension for failure of interpolation.

## 5. What finite global dimension does, and does not, supply

The finite resolutions provide an actual finite polynomial P(t)
and the endpoint identity C P(1)=I. They do not make this specific
polynomial path stay inside one component of GL_5(R). Even the
positive path grading of A_m cannot repair that assertion about
cohomological degrees.

For comparison, the genuine path-graded shifts in the S_0
resolution are 0,1,3,5, and those in the S_2 resolution are
0,1,3. Their graded Betti Euler matrix is

           [ 1-mz^5  0   z^3  0  -z ]
           [ -mz      1   0    0   0 ]
    Pgr=   [  0      -z   1    0   0 ] .           (8)
           [ mz^3     0  -z    1   0 ]
           [  0       0   0   -z   1 ]

The same elimination gives det Pgr=1. Thus internal grading and
cohomological interpolation are demonstrably different in this
same finite-global-dimension example. No graded special case is
offered as a resolution of the ungraded conjecture.

## 6. Provenance and verification scope

The construction was obtained by adding parallel arrows to the
explicit m=1 algebra in the existing canonical note. All module
operations and homological assertions above are proved directly
from the displayed path bases and maps. A disposable SymPy check
confirmed (6)--(8), including C P(1)=I and the vector in section 4;
it did not implement any algebra or module operations and is not
the evidence for (4)--(5).

The proof was independently checked in full by /root and
/root/fresh_gsc_route. These checks verified every path basis and
kernel, the minimality and full length of all simple resolutions,
both determinant formulas, the field-independent interpretation,
and the real zero count. They use no algebra-computation engine.
The finite matrices are displayed above, so their arithmetic can
also be checked directly. No computation-data file is needed for
this symbolic proof.

## Canonical implications

[Claim 10](../CLAIMS.md#10-ext-interpolation-nonvanishing-fails-at-global-dimension-three)
now rules out universal nonvanishing of the cohomological Ext
interpolation for finite-dimensional algebras of finite global
dimension. Finite-dimensional degree-zero cohomology of the actual
Koszul dual cannot rescue that proposed assertion. Claims concerning
Nakayama algebras or internal positive gradings keep their narrower
scope: A_m is not Nakayama when m>1, and (8) has determinant one.

The Cartan determinant conjecture remains open. Every algebra in
this family has Cartan determinant one. In particular, this result
changes a proposed proof mechanism, not the classical resolution
count. Over k=F_2, the m=32 example still has a zero at the real
parameter t=1/2; the integer Betti polynomial is evaluated over R,
not in F_2.
