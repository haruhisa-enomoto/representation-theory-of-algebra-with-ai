# Graded Cartan cancellation and linear exceptional strands

Date: 2026-09-10T00:12:24+09:00
Agent: /root; independent derivation and audit contributions by /root/fresh_arc_route
Status: proved/agent
Audit: /root/fresh_arc_route and /root/fresh_gsc_route independently checked the Euler identities, all-field descent, exceptional parity, and the actual linear-strand splitting.

## 1. Statements and conventions

Let A have basis 1,a,b,c,w0,w1 with ac=ba=w0, bc=ca=w1 and
all other radical products zero. Let R=C_m(A), m>=0, have A at
vertices 0,...,m, DA on adjacent lower blocks, and zero products of
two DA blocks. Give A its natural grading (1,3,2), and give D(A_j)
degree 3-j in each adjacent block. Then R_0=k^(m+1), R_+=rad R.

Suppose a finite RIGHT R-module X satisfies

    Ext_Rop^q(X,R direct_sum X)=0 for every q>0.       (1)

If X is graded, the coefficientwise alternating series of its actual
minimal projective generator polynomials is a finite integral Laurent
polynomial at every vertex. In particular every vertex Hilbert polynomial
vanishes at z=-1. Without any grading assumption and over every field,

    6 divides dim_k(X e_i) for every i,
    6 divides dim_k End_Rop(X).                       (2)

There is no assertion of finite projective dimension. The finiteness here
concerns an alternating series, not the terms of the resolution.

For m>=1 put M=DX and I_i=D(e_iR), and use the actual minimal injective
coresolution of M. In the nonzero exceptional-boundary case of HI108,
its eventual multiplicity t of I_0 is EVEN. More precisely, for an actual
graded core write the eventual boundary generator polynomials as
p_n(z)=z^(-n)q(z). Then

    q(-1)=0.                                         (3)

Separately, for any graded M satisfying only Ext_R^{>0}(I_0,M)=0,
the stabilized boundary from HI108 is graded-chain-isomorphic over
every field to the direct sum of its exact linear constant-rank strands,
one for each normalized generator degree. This last splitting uses no
self-orthogonality and no finite-field hypothesis. It does not lift
the strands to summands of the entire R-coresolution.
Exactness of a retained one-sided tail means exactness at every interior
degree; its first free term may instead be augmented by its kernel.

## 2. Actual graded Euler identities

Put Q_i=e_iR. Define the graded Cartan matrix by

    C_ij(z)=Hilb(e_i R e_j).

Let N have ones immediately below the diagonal and zeros elsewhere. Then

    C(z)=(1+z)K(z),
    K(z)=(1+2z)I+z(2+z)N.                            (4)

The adjacent block has polynomial 2z+3z^2+z^3, as follows from the
specified shift of DA. For m=0 the formulas hold with N=0.

Let h(z) be the column with entries Hilb(X e_i). For the n-th term P_n
of the actual minimal graded right projective resolution, let g_n(z)
record the degrees of its Q_i generators, also as a column. Set

    b(z)=sum_(n>=0) (-1)^n g_n(z).

This is initially a Laurent-series column bounded below. The least
generator degree tends to infinity because every minimal differential
has entries in R_+. At each fixed degree, only finitely many terms
contribute. Exactness therefore proves

    h(z)=C(z)^t b(z).                                (5)

In particular b=C^(-t)h is a rational column, with possible finite
nonzero poles only at z=-1 and z=-1/2.

Write X*=Hom_Rop(X,R), a LEFT R-module using multiplication on the
target. Hom_Rop(Q_i,R)=R e_i with this action. A generator shift changes
sign after taking Hom, so the Euler calculation using the first half
of (1) gives

    h_(X*)(z)=C(z)b(z^-1).                            (6)

This calculation is coefficientwise finite in the completion bounded
above: the degrees of Hom(P_n,R) tend to minus infinity. After inversion,

    C(z^-1)b(z)=h_(X*)(z^-1)

is an integral Laurent polynomial column. Finally all homogeneous maps
are retained in End, and the second half of (1) gives

    E_X(z)=Hilb End_Rop(X)=h(z)^t b(z^-1).            (7)

There is no numerical evaluation of a divergent alternating series in
these steps. These are coefficientwise Euler identities, then rational
identities, as in the completed Euler argument of HI76.

## 3. Cancellation of all possible poles

At z=-1/2, the matrix C(z^-1) is invertible: its diagonal is
(1+z^-1)(1+2z^-1), which is nonzero there. Equation (6) therefore
removes every possible pole of b at -1/2, including any higher pole
coming from the triangular inverse of K. Equation (5) shows that its
possible pole at -1 is at most simple, since K(-1)=-I-N is invertible.
Consequently

    l(z)=(1+z)b(z)

is a finite Laurent polynomial column. Its coefficients are integers:
it is also the coefficientwise product of 1+z with the original integral
series b. Equation (5) becomes h=K^t l. Substitute this into (7):

    E_X(z)=l(z)^t K(z)l(z^-1)/(1+z^-1).              (8)

Its numerator must vanish at -1. For v=l(-1), this says

    v^t(I+N)v=0.

The quadratic form is positive definite over the real numbers. Explicitly,

    v^t(I+N)v
      = (v_0^2+v_m^2+sum_(i=1)^m (v_i+v_(i-1))^2)/2.

For m=0 the two endpoint squares are the same coordinate, giving v_0^2.
For m>0 vanishing of the endpoint and adjacent squares forces every
coordinate to vanish. These are integer dimensions and real-number
positivity, independent of the characteristic of k. Hence l_i(-1)=0
for every i. Division by 1+z is integral on Laurent polynomials, proving

    b(z) belongs to Z[z,z^-1]^(m+1).                 (9)

It follows from (5) that every h_i(-1)=0.

## 4. Ordinary dimension consequences and their field scope

Now evaluating the polynomial identity (5) at 1 is legitimate. Put
d_i=dim X e_i and u=b(1), an integer column. Then

    d=6(I+N^t)u,
    dim End_Rop(X)=d^t u=6u^t(I+N)u.                (10)

This proves (2) in the graded setting. Eliminating u also gives

    dim End_Rop(X)
      = [sum_i d_i^2+(sum_i (-1)^i d_i)^2]/12.       (11)

The main new restriction is the integral conclusion (9) and vertex
divisibility. The numerical identity (11) by itself is already obtainable
from the graded self-Ext Euler identity and the invertible Cartan matrix
at 1; it is not being presented as a separate closing theorem.

For arbitrary k, extend scalars to an algebraic closure. The algebra R
is split with radical R_+, so its presentation, vertex dimensions,
minimal-resolution multiplicities, and all the groups in (1) commute
with this extension. Rigidity Ext^1(X,X)=0 gives gradability over the
algebraic closure by the Amiot–Oppermann theorem already source-matched
in HI76–77. Its right-module convention applies directly. Applying the
graded proof there proves (2) for the original dimensions over k.
This does not assert that X is gradable over the original field.

The checked gradability ingredient is Claire Amiot and Steffen Oppermann,
The image of the derived category in the cluster category,
arXiv:1010.1129v1, local source
references/items/arxiv/1010.1129v1/source/arxiv-source.tex:
line 264 for the algebraically closed field; lines 446–489 for twisting;
lines 491–496 for rigidity implying gradability. HI76–77 preserve the
source check and the passage between module sides.

## 5. Even exceptional multiplicity

Return to m>=1 and dualize X to the LEFT R-module M=DX. The two parts
of (1) give Ext_R^{>0}(DR,M)=Ext_R^{>0}(M,M)=0. Write its minimal core
I^n=direct_sum_i I_i^{r_i(n)}, with I_i=DQ_i. With the dual grading,
the exceptional free boundary C^n=Hom_R(I_0,I^n) has the generator
polynomial p_n(z) used in HI108. That theorem gives eventually

    p_n(z)=z^(-n)q(z).

The Q_0 generator polynomial of P_n=DI^n is therefore

    (g_n)_0(z)=p_n(z^-1)=z^n q(z^-1).

For some N, its alternating sum is a finite Laurent prefix plus

    (-z)^N q(z^-1)/(1+z).

By (9), the sum b_0 is Laurent polynomial. Thus q(-1)=0. Since q has
nonnegative integral coefficients and q(1)=t, its even-degree and
odd-degree coefficient sums are equal. In particular t is even.

For an ungraded module over any k, apply this argument after scalar
extension and gradability as in Section 4. The exceptional multiplicities
of the minimal core are unchanged because R remains split. Thus their
eventual parity conclusion is also valid over every field.

## 6. Exact linear strands in the graded exceptional boundary

This section needs only Ext_R^{>0}(I_0,M)=0 and an actual graded core,
not Ext_R^{>0}(M,M)=0. Use the stabilized HI108 boundary, with

    C^n=A tensor_k V_n,  Hilb V_n=z^(-n)q(z),
    q(z)=sum_j t_j z^j,
    rad(im delta_n)=W C^(n+1),  W=J^2.

Only finitely many t_j are nonzero. A degree-zero minimal differential
from a generator of degree j-n to a target generator of degree l-(n+1)
has coefficient degree 1+j-l. The only allowed degrees are 1 and 2.
Thus it has a linear diagonal block D_(n,j) on each normalized j and
a quadratic block alpha_(n,j) from j to j-1. Write delta_n=D_n+alpha_n.

Multiplication by J kills all quadratic entries. The identity
rad(im delta_n)=W C^(n+1) therefore says that each D_(n,j) maps the
radical of its source free module ONTO the corresponding W space.
Its map on the scalar top is injective as well. Indeed, if a nonzero
scalar vector in block j has zero linear image, its delta_n-image lies
in W C^(n+1)=rad(im delta_n). Subtracting a radical preimage would give
a kernel vector with nonzero top, contradicting
ker delta_n=im delta_(n-1) contained in J C^n.

It follows that ker D_n lies in J C^n. Any delta_n-cycle also has zero
top by the injectivity just proved, and alpha_n kills J C^n. Hence

    ker delta_n=ker D_n.

Also im D_n contains W C^(n+1), using the radical surjectivity, and
every quadratic alpha_n-image lies in this space. Conversely every
such correction has a radical D_n-preimage on which alpha_n is zero.
Therefore im delta_n=im D_n. Exactness now gives ker D_n=im D_(n-1).
Each normalized-degree diagonal strand is an exact linear minimal
A-free complex of constant rank t_j.

These strands split at the level of chain complexes, not just kernels
and images. Seek a graded basis change F_n=1+H_n where H_n is linear
from normalized degree j to j-1. The chain equation

    delta_n F_n=F_(n+1)D_n

is precisely

    D_(n,j-1)H_(n,j)
       =H_(n+1,j)D_(n,j)-alpha_(n,j).                (12)

All omitted products have radical degree at least three and are zero.
For any fixed H_(n+1,j), the right side has quadratic entries. Since
D_(n,j-1) maps radical onto W, it lifts to a matrix H_(n,j) with linear
entries. Any finite window of (12) is therefore solvable backwards,
starting with zero H just beyond its final equation.

Global solvability over any field follows from elementary linear algebra.
Regard the entries of all H_n as scalar variables. Each equation uses
finitely many variables; every finite subsystem is consistent by the
preceding construction. In the direct sum of the variable-coordinate
spaces, assign to each equation row its prescribed constant. Every
finite linear relation among rows has the same relation among constants,
by finite consistency. This defines a linear functional on their span.
Extend it to the full direct sum and evaluate on coordinate basis vectors.
The resulting assignment solves every equation. No finite-field descent,
topological compactness, or unverified inverse-limit exactness is needed.

Each H_n strictly lowers the finitely many normalized-degree blocks, so
1+H_n is invertible. Equation (12) provides the claimed chain splitting
of the actual graded boundary over every field. This does not split
the complete injective core, whose adjacent DA maps are additional data.

## 7. Nonzero boundary data still pass these tests

The exact minimal LEFT A-free complex with every differential given by
right multiplication by a satisfies ker(r_a)=im(r_a)=Aa. Take two copies
whose normalized generator degrees are 0 and 1. Then q(z)=1+z and
t=2. It is already a direct sum of linear strands, and the corresponding
alternating Q_0 generator series is polynomial. Thus neither (3) nor
the chain splitting forces this boundary to vanish. This is a boundary
complex only; it is not an actual R-module counterexample.

The full classical goal remains open. These results constrain actual
replicated ARC witnesses and isolate their boundary structure without
turning an Euler cancellation into finite projective dimension.


## Canonical implications

Homological-implications claim 109 records integral graded Cartan
cancellation, vertex divisibility over every field, and even exceptional
multiplicity for actual replicated ARC modules. Claim 108 is strengthened
by the all-field graded chain splitting of its boundary.

The [adjacent obstruction calculation](2026-09-10-001224-the-periodic-return-and-its-adjacent-obstruction.md)
explains why the resulting linear strands and their periodic maps do not
automatically lift through the rest of the core. The nonzero rank-two
boundary in Section 7 also passes the divisibility condition. Neither
finite projective dimension nor a full classical resolution is established.
No computational engine or data output is used.
