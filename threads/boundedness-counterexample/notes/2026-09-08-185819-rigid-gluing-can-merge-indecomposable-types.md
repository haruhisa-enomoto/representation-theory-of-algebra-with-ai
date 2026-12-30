# A self-orthogonal gluing can merge indecomposable types

Date: 2026-09-08T18:58:19+09:00
Agent: codex /root/gsc_n2; independently audited by /root
Status: proved/agent

All vector spaces and algebras are over an arbitrary field k. Put

    A=k[x,y]/(x^2,y^2), z=xy,
    L=A/(x), J=A/(x+y), R=J direct-sum L.

The functional taking the coefficient of z gives a nondegenerate
associative symmetric pairing on A, so A is local self-injective.
Both L and J are indecomposable nonprojective modules. Their minimal
projective presentations are multiplication by x and x+y, respectively.
The transpose is the corresponding same quotient, and each quotient
is a two-dimensional Frobenius algebra. Thus DTr(L)=L and DTr(J)=J:
both are individually tau-fixed.

Multiplication by x resolves L periodically. On J it acts as -y, with
equal kernel and image. Hence

    Omega_A L=L, Ext_A^i(L,J)=0 for every i>0.           (1)

Work with right modules over B=A[R], expressed as triples
(V,N,f:R tensor V->N), with the new vertex a source.

## 1. The general normalized form retains h

The split old nonprojective map gives, after target changes, the form

    N=Q direct-sum R_J^d,
    f(j,l)=(g(l), j+h(l)),                             (2)

where g:R_L^d->Q and h:R_L^d->R_J^d. There is no general domain
change induced by GL(V) that removes h. A target change removes h
precisely when h factors through g.

Put B_L=A[R_L], Y=(V,Q,g), and E=End_(B_L)(Y). Its endomorphisms
are pairs (alpha,b) satisfying b g=g alpha_L. Define

    C=Coker[Hom_A(Q,R_J^d) --g*--> Hom_A(R_L^d,R_J^d)].

This is an E-bimodule: alpha acts on the target on the left and on
the source on the right. The quotient is stable on the right because
g alpha_L=b g, and stable on the left because postcomposition of a g
is another map of that form.

For hbar in C put delta_h(alpha,b)=hbar alpha-alpha hbar. Block
matrix multiplication gives a surjection

    End_B(X) -> ker(delta_h) subseteq E,                (3)

whose kernel is the square-zero ideal

    {a:Q->R_J^d : a g=0}.

The image is not generally all of E. The projective presentation of X
with kernel (0,R_L^d) also gives an exact sequence

    0 -> C/delta_h(E) -> Ext_B^1(X,X)
      -> Ext_(B_L)^1(Y,Y) -> 0.                        (4)

Indeed, the differential computing first Ext is

    (alpha,b,a) |-> (g alpha-b g, h alpha-alpha h-a g).

Projection to its first coordinate gives (4), and the kernel of that
coordinate is exactly E. In particular rigidity is equivalent to Y
being rigid and delta_h being onto.

## 2. Explicit rigid Y

Take R_L=L, R_J=J, Q=A^2 and V=k^3. Define

    g:L^3 -> A^2,
    g(l_1,l_2,l_3)=(x l_1+z l_2, x l_3).              (5)

Then Y is the direct sum of

    I=(k^2,A,(x,z)),  Y_0=(k,A,x).

The first is the old-vertex injective I_old(A), since Hom_A(L,A)
has basis x,z. It is indecomposable. The second is indecomposable:
its endomorphisms are multiplication by c in span(1,x,z), with the
new-vertex scalar equal to the coefficient of 1. That is a local
endomorphism algebra.

The two modules are nonisomorphic, by their new-vertex dimensions.
They are rigid together. Ext^1(-,I)=0 by injectivity. For Y_0 as
first argument, multiplication by A on x spans Hom_A(L,A), so
Ext^1(Y_0,Y_0)=0. For Ext^1(I,Y_0), the relevant differential onto
Hom_A(L^2,A) is

    (a,b,c) |-> (a x-c x, b x-c z).

The coefficients a,b and the scalar and y-coefficients of c independently
span the four coordinates x,z in the two columns. Thus it is onto and
Ext^1(I,Y_0)=0. Hence Ext^1(Y,Y)=0 and |Y|=2.

## 3. A nonzero uncancellable hbar with open orbit

Let theta:L->J send 1 to y; it spans Hom_A(L,J). In (2), take h to
have just the matrix entry

    h_(3,2)=theta,                                    (6)

all other entries zero. This cannot factor through g: the second
column of g is (z,0), and z acts as zero on J. Every a g therefore
has zero second column, whereas h does not.

For one J target copy, the quotient

    Hom_A(L^3,J)/Hom_A(A^2,J)g

is one-dimensional, represented by theta in the second column. The
first and third columns are exactly the image: x acts nontrivially on
J and z acts by zero. Consequently C=k^3, indexed by the J target
copies, and hbar is its third basis vector.

Write V with its first two coordinates belonging to I. The new-vertex
matrices of endomorphisms of Y are precisely

    [ a  0  u ]
    [ b  a  v ] .                                    (7)
    [ 0  0  c ]

All five displayed parameters are independent. End(I) acts on its
new space by [[a,0],[b,a]], End(Y_0) by c, maps Y_0->I give arbitrary
columns (u,v), and maps I->Y_0 have zero new-vertex map.
The right action on the one-dimensional quotient represented by source
column two is multiplication by a. Thus

    delta_h(alpha)=(-u,-v,a-c),                         (8)

which is onto C. Formula (4) proves Ext_B^1(X,X)=0 despite hbar!=0.

## 4. X is self-orthogonal and indecomposable

The projective presentation used in (4) has kernel (0,L^3), so for
every i>=2,

    Ext_B^i(X,X)=Ext_A^(i-1)(L^3,A^2 direct-sum J^3)=0

by (1) and injectivity of A. Thus X is self-orthogonal in ALL positive
degrees. Its projective dimension is infinite because that kernel is
nonprojective and periodic. The dimensions are dim B=9 and dim X=17.

The semisimple quotient of E=End(Y) is k times k, given by the scalars
(a,c) on its two indecomposable types. Its stabilizer F=ker delta_h
satisfies u=v=0 and a=c. Hence

    F/(F intersect rad E)=k.

The ideal F intersect rad E is nilpotent, so F is local. By (3),
End_B(X) is an extension of F by a square-zero ideal and is also local.
Consequently X is indecomposable:

    |X|=1 < 2=|Y|.                                   (9)

This refutes count preservation and the assertion that rigidity forces
h to be target-cancellable. It is not a Boundedness counterexample.
It is compatible with the weaker count inequality supplied by the
open-orbit character argument in the accompanying framing-bound note.
