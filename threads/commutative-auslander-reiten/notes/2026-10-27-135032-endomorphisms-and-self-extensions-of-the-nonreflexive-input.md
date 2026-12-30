# Endomorphisms and self-extensions of the nonreflexive JS input

Date: 2026-10-27 13:50:32 JST
Agent: /root/canonical_engineering; promoted by /root
New arguments are `proved/agent`, without independent audit or owner
checking. Exact native calculations below are over Q with alpha=2 only.
The parameter-uniform conclusions have separate proofs; they are not
inferred from that specialization.

## The module and its endomorphism algebra

Let k be any field and let alpha in k have infinite multiplicative order.
Use the Jorgensen--Sega algebra and module

    B=k[v,x,y,z]/(v^2,z^2,xy,vx+alpha*xz,vy+yz,vx+y^2,vy-x^2),
    L=coker [[v,y],[alpha*x,z]].

The matrix uses the source's column convention. B has basis
`1,v,x,y,z,vx,vy,vz` and Hilbert function `(1,4,3)`. The source gives a
linear B-free resolution of L of rank two in every degree, with ith
differential, i>=1,

    D_i=[[v,y],[alpha^i*x,z]].                       (1)

It also proves that L is nonreflexive and Ext_B^{>0}(L,B)=0. Source:
arXiv:math-0410257v2, `references/items/arxiv/math-0410257v2/source/arxiv-source.tex`,
lines 297--320, 426--445, and 483--544. These all-degree input claims
retain their literature provenance.

Write e1,e2 for the generators of L. A basis is

    e1,e2,w1=xe1,w2=ze1,w3=ve2,w4=xe2,w5=ye2,w6=ze2.

The remaining generator actions are

    ve1=-alpha*w4,  ye1=-w6,

and every generator kills the six w_j. To verify that no quadratic
part survives, multiply the two linear presentation relations by
v,x,y,z. Four independent quadratic-coordinate directions appear
immediately; the remaining two are spanned by `(vx,alpha*vy)` and
`(-vx,-vy)`, with determinant alpha-1. Thus the asserted basis and
Hilbert function `(2,6)` hold whenever alpha is nonzero and not one.
These weaker parameter assumptions suffice for the endomorphism result.

Put T=span(e1,e2) and W=span(w1,...,w6). We have rad L=soc L=W.
Every endomorphism preserves W. Its induced matrix A on T must preserve
the kernel of the multiplication map B1 tensor T -> W, namely the span
of

    v tensor e1+alpha*x tensor e2,
    y tensor e1+z tensor e2.

Applying a general two-by-two A to the first vector shows that its
off-diagonal coefficients are zero and its diagonal coefficients are
equal: the terms v tensor e2 and x tensor e1 cannot occur in that
two-dimensional relation space. Its action on W is consequently the
same scalar, since W=B1*T. Conversely, every map T->W, extended by zero
on W, is B-linear. Therefore

    E=End_B(L)=k*1 plus Hom_k(T,W),
    (a,h)*(b,j)=(ab,a*j+b*h).                       (2)

In particular E is commutative of dimension 13, its radical has dimension
12 and square zero, and its center is all of E. The scalar image of B is
the five-dimensional subalgebra B/m_B^2: the four generator actions above
are linearly independent. For every n,

    End_B(L^n)=M_n(E).

These identifications apply in characteristic two over F_2(alpha), the
field used with the canonical G58 factor. They do not require passage
from characteristic zero by a numerical specialization argument.

## The full graded self-Ext profile

Normalize L to degrees zero and one, with dimensions two and six, and
place the free generators of the ith term of (1) in degree i. Let r_i
be the rank of the induced differential Hom_B(D_i,L). Only the constant
parts of a pair of elements of L can contribute to its image. For

    h1=a*e1+b*e2,  h2=c*e1+d*e2,

the differential produces

    (alpha^i*c*w1+b*w3+(-alpha*a+alpha^i*d)*w4,
     c*w2+b*w5+(-a+d)*w6).

The b and c directions are independent. On (a,d), the relevant matrix
is `[[-alpha,alpha^i],[-1,1]]`, with determinant alpha^i-alpha.
Consequently

    r_1=3, and r_i=4 for every i>=2.               (3)

The second assertion uses the infinite multiplicative order of alpha.
It need not persist in arbitrarily high degrees after finite-field
specialization.

Each ungraded Hom term has dimension 16, so (3) gives

    dim End_B(L)=13,
    dim Ext_B^1(L,L)=9,
    dim Ext_B^i(L,L)=8 for every i>=2.             (4)

For the internal grading, the top-valued part in cohomological degree i
has weight -i and dimension four. Its outgoing map has rank r_(i+1)=4,
so it contributes no cohomology for i>=1. The radical-valued part has
weight 1-i and dimension twelve; its incoming image has rank r_i.
Thus Ext^1 is entirely of internal weight zero, and for i>=2 Ext^i is
entirely of weight 1-i. End has weight-zero dimension one and weight-one
dimension twelve.

This is an exact all-degree calculation from the source resolution, valid
over every field with alpha of infinite multiplicative order, including
F_2(alpha). It supplies more than the bounded rational computation below.

## Every finite iterated extension remains two-layered

Let Filt(L) denote modules possessing a finite filtration with all
successive quotients isomorphic to L. Every N in Filt(L) admits a grading
supported in degrees zero and one. If its filtration length is n, then

    H_N(t)=2n+6n*t,  rad N=soc N=N1,  m_B^2*N=0.  (5)

Here is an induction that does not assume the original filtration was
graded. Once an earlier stage N is graded with factors L in their
normalized degrees, the graded long exact Ext sequence and (4) show
that Ext_B^1(L,N) has no internal components other than zero. Indeed
for an extension `0->N'->N->L->0`, each weight component of Ext^1(L,N)
lies between the corresponding components of Ext^1(L,N') and Ext^1(L,L).
Both vanish away from zero. Therefore every ungraded extension of L by
N is represented by a degree-zero extension, supported in the same two
degrees. This completes the induction. The same argument in the first
variable gives the analogous Ext^1(N,L) support statement.

The radical and socle assertions follow during the induction. The old
radical lies in the new radical, and projection onto the quotient L
shows that it spans the entire degree-one piece. A degree-zero vector
annihilated by the radical would project to such a vector in L, hence
would lie in the preceding stage, where it is zero by induction.

Therefore no self-extension of L, and no finite iterated self-extension,
produces a coefficient module with m_B^2*N nonzero. This specifically
rules out the proposed way of changing its Loewy layers. It does not
exclude extensions mixing other coefficient modules or different module
operations.

## Exact finite calibration

The [native calibration and certificate](../../../results/commutative-auslander-reiten/js-nonreflexive-end.md) reconstruct the ring and module over Q at alpha=2, verifies the stated basis against the cokernel presentation, and checks End, its radical and center, and Ext in degrees one and two. Its finite scope is separate from the parameter-uniform proofs above. No high-degree vanishing is inferred from the computation.
