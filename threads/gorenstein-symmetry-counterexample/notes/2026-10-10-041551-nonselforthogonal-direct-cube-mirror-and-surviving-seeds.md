# A nonselforthogonal ordinary mirror of the complete direct-cube preimage

Date: 2026-10-10T04:15:51+09:00
Agent: /root/cotilting_construction and /root
Status: proved/agent construction and two-infinite-side conclusion, not
independently audited or owner-checked. Exact seed arithmetic was supplied
by /root as constructing proof development. No large endomorphism
presentation or QPA module allocation is used.

## 1. Fixed input and the change of construction

Work over Q. Use the A25 algebra, the tilting complex T=T_E direct_sum T_F direct_sum Z,
and the cube C=k(1->2->3)^tensor4 from the [direct-cube construction](2026-10-10-033506-direct-cube-completion-and-higher-extension-boundary.md) and [cube auxiliary](2026-10-10-031320-cube-auxiliary-with-nonzero-serre-return.md).
Put Gamma=A25 tensor C, and let M=J(M_T) be the ordinary staircase module.
Its dimension is8926 and its ordinary endomorphism algebra has dimension9752.
The latter is the chain endomorphism algebra, not the1383-dimensional
quotient by null-homotopies.

Let K_C be the80-term ordinary kernel generator of the cube quotient,
and set K_A=DA25 tensor K_C and H=M direct_sum K_A. The dimensions are

    dim(Gamma)=32400,  dim(K_A)=32000,  dim(H)=40926,
    dim End(K_A)=13600.

The value40926 corrects the earlier addition error41926: the summands
have dimensions8926 and32000. Their constructions and matrices are unchanged.

H is an ordinary generator of the full preimage of the exceptional
block under the cube quotient. It is not selforthogonal. The present
construction keeps its higher Ext rather than repairing or suppressing it:
the arbitrary inflated-mirror theorem only requires its ordinary end
algebra to have finite global dimension.

## 2. The chain endomorphism algebra is quasihereditary

All Hom in this section means actual chain maps of the fixed minimal
projective complexes. In the order(T_E,T_F,Z), their Hom matrix is

    C_M=[[7556,1511,206],
         [355,71,10],
         [35,7,1]].                                (1)

Here is an explicit derivation, retaining maps killed by homotopy. The
derived Hom matrix is

    [[1086,217,31],[5,1,0],[35,7,1]].

The dimensions of negative raw chain-Hom spaces, in the same order, are

    Hom^-1:[[7695,1539,210],[350,70,10],[0,0,0]],
    Hom^-2:[[1225,245,35],[0,0,0],[0,0,0]],

and all lower spaces vanish. These follow from the displayed projective
terms in the ordinary225 placement note and the source-row A-projective
Hom matrix [[1,0,0],[4,1,0],[13,5,1]]. Negative derived Hom vanishes,
so adding Hom^-1 minus Hom^-2 to the derived Hom matrix gives(1).
Its entries sum to9752.

The universal-extension triangles are represented by degreewise split
short exact sequences of complexes

    0 -> Z^7 -> T_F -> F[1] -> 0,
    0 -> T_F^5 -> T_E -> E -> 0.                    (2)

The only maps from Z to T_F and T_E are respectively the seven and35
subcomplex inclusions. Therefore evaluation Z^7->T_F and Z^35->T_E
is degreewise injective. It follows that composition through Z gives
injective maps

    Hom(Z,Y) tensor Hom(X,Z) -> Hom(X,Y)

for every X,Y among the three complexes. This proves that the ideal
through Z is a heredity ideal: its corner is k, multiplication from
the tensor of its two projective ideals is an isomorphism onto it,
and it is projective on both sides.

The ideal has dimension(206+10+1)(35+7+1)=9331. The quotient has
dimension421 and Hom matrix, in order(T_E,T_F),

    [[346,69],[5,1]].                              (3)

In this quotient the five maps T_F->T_E are the inclusions from(2).
They again give an injective composition map through T_F modulo the
Z ideal. Indeed, if a linear combination of compositions into T_F^5
lands in the Z trace of T_E, pass to T_E/Z^35. The resulting inclusion
F[1]^5->T_E/Z^35 is degreewise injective, so each source map to T_F
lands in Z^7 and was already zero modulo the Z ideal. This proves
the second heredity ideal. Removing it leaves the scalar T_E corner,
because 346-5*69=1.

Thus End(M) and its opposite have a three-step heredity chain. In
particular their global dimensions are at most4. One elementary bound
is obtained successively from a projective heredity ideal J=AeA with
eAe=k: modules over A/J have A-projective dimension at most their
(A/J)-projective dimension plus1, and the evaluation presentation
Ne tensor eA->N has kernel and cokernel over A/J. Hence
gl.dim A<=gl.dim(A/J)+2 at each step. This avoids inferring finite
global dimension from the Cartan determinant or the number of summands.

## 3. Triangularity of the full ordinary end algebra

The fixed A25 input has Hom_A(DA,A)=0. The exact nine rational Hom
calculations are recorded in
[the frozen nine-pair certificate and standalone replay](../../../results/gorenstein-symmetry-counterexample/a25-injective-projective.md); this is an existing verified-computational
input, not a new independent computation. Every grid component of M
is A-projective, while every grid component of K_A is a sum of A-injectives.
Thus every component of an ordinary map K_A->M is zero, giving

    Hom_Gamma(K_A,M)=0.                            (4)

The diagonal algebra End(K_A) is a tensor product of End_A(DA) with
the544-dimensional directed auxiliary kernel algebra. Both factors
have finite global dimension. Together with section2 and(4), this
shows that E_H=End_Gamma(H)^op is an ordinary triangular algebra whose
two diagonal blocks have finite global dimension. Its off-diagonal
bimodule is finite-dimensional, so E_H has finite global dimension.

For an explicit ordinary cross-Hom calculation, write a kernel word
w in the alphabet I=P2, P1, U=S2. If w contains U, all derived Hom
from the staircase image to I_Aj tensor w vanish. Otherwise w has
only I,P1, with at least one P1; let r be the last position occupied
by P1. The one-variable resolutions give

    RHom_Gamma(M, I_Aj tensor w)
      =D(e_j brutal-tail_(r-4,...,0) T).            (5)

For example RHom(I2,P1)=0, RHom(S3,P1)=k,
RHom(I2,I)=k[-1], RHom(S3,I)=k, and both staircase simples have
zero derived Hom to U. Tensoring these calculations truncates the
staircase at its last P1 position and gives(5), with the original
differentials and their duals. Therefore only the T_E row has
degree-zero maps to K_A. Its three entries over I_A1,I_A2,I_A3 are

    (3,2,1) if r<=3,   (3,12,39) if r=4.

There are seven words of the first type and eight of the second.
Consequently

    dim Hom(M,K_A)=7*6+8*54=474,
    dim E_H=9752+13600+474=23826.                  (6)

Equation(4) does not claim vanishing of higher Ext. In particular the
previous groups from DA tensor U^tensor4 to M in degrees4,5,6 remain
unchanged, with dimensions11782,294,19.

## 4. The actual ordinary mirror and retained seed formulas

Inflate the right Gamma-module DH to T(Gamma), and form

    R=End_(T(Gamma))(T(Gamma) direct_sum DH).

This is an ordinary finite-dimensional algebra to which the arbitrary
inflated-mirror theorem applies: Gamma and End(DH)=E_H both have
finite global dimension. Its dimensions are

    dim(R)=2*32400+2*40926+23826=170478,
    number of simples=243+243=486.

Its finite triangular base and square-zero ideal are

    B=[[Gamma,0],[DH,E_H]],
    X0=[[D Gamma,H],[0,0]].

Let a be top restriction and J top inflation. The actual return and
all regular seeds are

    Q=cone(H tensor_(E_H)^L DH -> D Gamma) tensor_Gamma^L -,
    W=a S_B^2(Bf),
    Z=J^R S_B^-1(Bf),

where Bf has all243 bottom projective summands. The right regular
dimension is finite iff some Q^n W vanishes; the left one is finite
iff some (Q^R)^n Z vanishes. The derived-endomorphism defect
cone(DH tensor_Gamma^L H -> D E_H) is generally nonzero and has not
been replaced by zero. In particular this Q is not identified with
the phantom projector times Serre.

## 5. Exact finite matrix interface for the seed decision

The following construction concerns Grothendieck classes of all the
actual seed generators; no numerical match is substituted for an
ordinary realization. Order Gamma vertices by the four cube coordinates,
then by the A vertex. Let

    C_Gamma=C_A3^tensor4 tensor C_A,
    C_A3=[[1,0,0],[1,1,0],[1,1,1]],
    C_A=[[1,0,0],[4,1,0],[13,5,1]].

Let G be the243-by243 matrix whose columns are the dimension vectors
of the three staircase modules and240 kernel modules. These columns
are an integral basis: the kernel words generate the kernel of the
cube quotient on K0, and their three remaining images are the tilting
basis of the full-rank exceptional block in K0(A).

The first three columns are obtained by the staircase rule. At the
Boolean corner with i leading ones, use the projective multiplicity
matrix R_i, and at other Boolean corners use zero:

    R0=[[0,0,0],[0,0,0],[35,7,1]],
    R1=[[0,0,0],[70,14,2],[15,3,0]],
    R2=[[35,7,1],[15,3,0],[12,0,0]],
    R3=[[5,1,0],[10,0,0],[0,0,0]],
    R4=[[3,0,0],[0,0,0],[0,0,0]].

The actual A dimension-vector block is C_A R_i. The cube grid map
sends coordinates1,2 to Boolean0 and coordinate3 to Boolean1.
Each kernel column for (w,j) is the tensor product of the ordinary
word dimension vector with the injective column C_A^t[:,j].

Let E denote the Cartan matrix of E_H, namely the source-row ordinary
Hom matrix of these generators. Its MM block is(1), KM block is zero,
and MK block is given by(5). The KK entries are the products of
the A-injective Hom entry C_A[j,j'] with the four auxiliary Hom
entries from

    [[1,1,1],[0,1,0],[0,0,1]]

in the alphabet order(I,P1,U). Finally put

    D=G^t C_Gamma^-t G,       S=D^-1 D^t.

In the G basis, the exact return and full seed classes are

    Q=(D^-1-E^-1)D^t,
    W=Q+E^-1 E^t,
    Z=-S^-1 E^-t E - E^-t(E-D)E^-t E,
    Q^R=D^-1 Q^t D.                               (7)

These identities follow from the block Cartan matrix
C_B=[[C_Gamma,0],[G^t,E]], the Serre matrix C_B^t C_B^-1, and
J^R S_B=S_Gamma a. In particular Z retains the second inverse Serre
power; no old seed simplification has been applied. The selforthogonality
of each diagonal block makes E-D supported on the two cross blocks,
so its rank is at most6. This reduces the finite arithmetic while
retaining all243 columns of each seed.

## 6. Both full regular seeds survive at every power

/root evaluated the exact recipe(7), with all243 generators retained,
using the [full matrix generator and small certificate](../../../results/gorenstein-symmetry-counterexample/direct-cube-mirror.md). This is finite integer/rational matrix arithmetic, not a new
implementation of algebra or module operations. The resulting return
has rank6; the Woodbury six-dimensional middle matrix has determinant1.
The reduced characteristic polynomial is

    t^6+1460t^5-78704t^4-268410t^3+288693t^2-5184t.

Write this polynomial as t*p(t), where

    p(t)=t^5+1460t^4-78704t^3-268410t^2+288693t-5184.

In particular p(0) is nonzero. The compact six-dimensional certificate
gives N*p(N)=0. Passing through the factorization Q=U V, N=V U, yields
Q^2*p(Q)=0; the same holds for Q^R. Since t^2 and p(t) are coprime,
the kernels of all positive powers stabilize by the second power.
Equivalently, any vector eventually killed by Q is already killed by
Q^2, and similarly for Q^R.

For the first seed generator, the first coordinate in the G basis is

    (Q^2 W)[1,1]       = 76,781,412,
    ((Q^R)^2 Z)[1,1] = -8,129,195,181.

Thus each actual regular seed has a class that survives every power.
The standard-library verifier supplied by /root checks N*p(N)=0 and
these nonzero scalars as u*N*v, using a six-by-six matrix and two
vectors for each side. This proves all-degree survival without further
ordinary module computations. Nonzero Grothendieck class implies
nonzero object.

The exact ordinary mirror criteria of section4 therefore prove that
both regular injective dimensions of R170478 are infinite. The retained
higher-Ext defects do produce an ordinary mirror with finite-global-
dimension end algebra, but they do not supply the sought finite regular
side in this construction. No GSC refutation is asserted.

## Canonical implications

The full direct-cube preimage has an ordinary generator of dimension40926,
correcting the earlier sum41926 in the predecessor note. Its ordinary
endomorphism algebra has dimension23826 and finite global dimension,
so selforthogonality is unnecessary for constructing its inflated mirror.
That actual170478-dimensional rational algebra has both regular injective
dimensions infinite, by the complete seed certificate above. A new
completion must change the surviving cross-block seed mechanism.
