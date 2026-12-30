# Partial direct-cube mirrors with rectangular complete seed formulas

Date: 2026-10-10T04:35:31+09:00
Agent: /root/cotilting_construction
Status: proved/agent construction, not independently audited or owner-checked.
Field: Q. Subset seed decisions are separate finite arithmetic, not yet
asserted in this note.

## 1. An actual ordinary mirror for every subset

Use the [complete-cube input and its Hom data](2026-10-10-041551-nonselforthogonal-direct-cube-mirror-and-surviving-seeds.md).
Retain Gamma=A25 tensor k(1->2->3)^tensor4, the ordinary staircase
module M=J(M_T) of dimension8926, and its three indecomposable summands.
The ordinary algebra End(M) has dimension9752 and global dimension at
most4, by the completed three-step heredity construction. The complete
cube kernel consists of the80 tensor words in

    I=P2=(0,1,1), P=P1=(1,1,1), U=S2=(0,1,0),

excluding I^tensor4. Let S be any subset of these words, and set

    K_S=DA25 tensor (direct_sum_(w in S) w),
    H_S=M direct_sum K_S,
    E_S=End_Gamma(H_S)^op.

Every E_S has finite global dimension. The module Hom(K_S,M) is zero,
by the same componentwise Hom_A(DA,A)=0 used in the complete cube.
The diagonal End(M) is the fixed quasihereditary algebra just stated.
The other diagonal is End_A(DA) tensored with the auxiliary word end
algebra. The latter is an incidence algebra of an induced finite poset
and is directed; End_A(DA) is also directed. Thus this diagonal has
finite global dimension. The full ordinary end ring is triangular,
so it too has finite global dimension. This argument works for an
arbitrary subset; closure under faces is not required.

Consequently every member

    R_S=End_(T(Gamma))(T(Gamma) direct_sum D H_S)

is an ordinary inflated mirror to which the complete arbitrary-module
criterion applies. No selforthogonality of H_S is assumed. Its finite
triangular base and actual square-zero ideal are

    B_S=[[Gamma,0],[D H_S,E_S]],
    X_S=[[D Gamma,H_S],[0,0]].

Thus the family is defined before any numerical test, with all higher
derived-endomorphism defects retained.

## 2. Ordinary data and dimensions

The words form the nonempty face poset of the four-dimensional
cross-polytope: I means an unset coordinate and P,U are the two signs.
Write u<=v if every non-I coordinate of u has the same value in v.
The auxiliary Hom dimension is1 exactly when u<=v and otherwise0.

Put

    d(S)=sum_(w in S) 2^(number of I) 3^(number of P),
    h(S)=number of ordered comparable pairs(u,v) in S^2,
    c(S)=sum_(w in S) c_w,

where c_w=0 if w contains U, c_w=6 if it contains no U and its last
P is in positions1,2,3, and c_w=54 if that last P is in position4.
Then

    dim(H_S)=8926+25d(S),
    dim(E_S)=9752+25h(S)+c(S),
    dim(R_S)=92404+50d(S)+25h(S)+c(S),
    number of simples of R_S=246+3|S|.             (1)

The empty subset gives dimension92404. The complete subset has
d=1280,h=544,c=474 and gives dimension170478, agreeing with the
completed whole-kernel calculation.

The Cartan data are obtained by retaining the corresponding columns
and rows from the complete cube input. Explicitly, C=C_Gamma has
size243, and G is the243-by-m matrix of the retained generator
dimension vectors, where m=3+3|S|. The ordinary Cartan matrix E of
E_S is the source-row Hom matrix of these generators. Its MM block is

    [[7556,1511,206],[355,71,10],[35,7,1]],

its KM block is zero, and its KK entry for(w,j),(w',j') is the
auxiliary incidence value times

    C_A[j,j'],   C_A=[[1,0,0],[4,1,0],[13,5,1]].

Only the T_E row of MK can be nonzero: its three entries over a word
are(3,2,1) when the last P is at most3, or(3,12,39) when it is4;
words containing U give zero. All classes and maps refer to ordinary
modules, not to the quotient1383-dimensional derived end algebra.

## 3. Rectangular complete seed formulas

Define

    T=C^t C^-1,
    D=G^t C^-t G.

The matrix G is now rectangular and D need not be invertible. Neither
is inverted in the following formulas. The ordinary triangular base has
Cartan matrix

    C_B=[[C,0],[G^t,E]].

The exact return on Db(Gamma) is

    Q=cone(H_S tensor_(E_S)^L D H_S -> D Gamma) tensor_Gamma^L -.

Let a be top restriction, J top inflation, and f the bottom idempotent.
The actual forward and reverse seeds are the sums of all m generators

    W=a S_B^2(Bf),       Z=J^R S_B^-1(Bf).

In Gamma dimension-vector coordinates their matrices are

    [Q]=T-G E^-1 G^t C^-1,
    [W]=[Q]G+G E^-1 E^t,
    [Z]=-T^-1 G E^-t E-G E^-t(E-D)E^-t E,
    [Q^R]=C^t[Q]^t C^-t.                         (2)

For a derivation, S_B=C_B^t C_B^-1 has top-left block[Q] and
top-right block G E^-1. The bottom projective columns are[0;E],
so a S_B^2[0;E]=[Q]G+G E^-1E^t. For the reverse seed, the adjunction
identity J^R S_B=S_Gamma a gives Z=S_Gamma a S_B^-2[0;E]. Block
inversion gives the displayed expression; its bottom-right intermediate
block is(E-D)E^-t. The final adjoint formula follows from the Euler
matrix C^-t.

The complete ordinary-algebra criteria are

    id((R_S)_(R_S)) finite iff Q^n W=0 for some n,
    id(_(R_S) R_S) finite iff (Q^R)^n Z=0 for some n.

Vanishing of the matrices in(2) is only necessary for object vanishing.
A nonzero matrix at a power after stabilization of the linear kernels
proves permanent survival. The m columns must not be reduced merely to
the three original M summands: removed and retained auxiliary seeds
change with S, and(2) accounts for all of them.

## 4. Near-complete subsets admit small-rank updates

Suppose S is obtained from the full80-word set by deleting k words,
or r=3k indecomposable kernel generators. Partition the full E matrix
into retained and removed blocks. Both full and retained E are invertible,
by their finite-global-dimension proofs. The block inverse identity
shows that

    E_full^-1 - diag(E_retained^-1,0)

has rank r: it factors through the r-by-r Schur complement. Multiplying
by the full G on the left and its transpose on the right shows that
the two return matrices differ by rank at most r. The complete return
has rank6, hence

    rank([Q_S]) <= 6+3k.                          (3)

The same bound holds for its right adjoint. Thus a remove-one-word
stratum admits rank-at-most9 tests and finite small matrix certificates,
without recomputing any ordinary End algebra. The seed matrices must
still be recalculated by(2), not copied as a submatrix of the old seeds.

## 5. Derived meanings of useful strata

The fixed staircase breaks coordinate and sign symmetries. No folding
by cube permutations is justified merely by the auxiliary poset.
The following strata have actual categorical meaning.

* Rank ideals: all faces of size at most r, of sizes0,8,32,64,80.
  Rank filters have sizes80,72,48,16.
* Coordinate tensor faces: all nonempty words supported on a specified
  set of r coordinates, of size3^r-1.
* Principal signed-face ideals: the nonempty faces of a fixed signed
  face of size r, of size2^r-1.
* Positive faces: the15 words using only I,P. Their outgoing Ext is
  governed by the last P coordinate and the actual brutal tails below.
* Subsets containing only words with at least one U. The outgoing
  derived Hom from M to the kernel subcategory is exactly zero in all
  degrees, not merely numerically zero.

For the last assertion, the one-coordinate source simples of the
staircase are I2=(1,1,0) and S3=(0,0,1). Both have zero derived Hom
to U=S2. Kunneth and the staircase filtration prove the assertion.
Hence for these subsets E_S is a product of its two diagonal blocks.
Let P_M,P_K be the projection functors h h^R for the two selforthogonal
diagonal generators, and write T_M=cone(P_M->Id), T_K=cone(P_K->Id).
The vanishing P_M P_K=0 and the evaluation octahedron identify the
actual return as

    Q=T_M T_K S_Gamma.                            (4)

Equation(4) retains the order of the two projections. It is not a
projection onto the whole generated subcategory and does not by itself
settle either regular seed orbit.

## 6. Only five incoming kernel types

There is a further exact compression of the derived cross data.
For a kernel word w let r be the number of initial consecutive U's,
from0 through4. The first non-U factor, if any, is I or P. On the
staircase simple at position i, source Hom from w is nonzero exactly
when i<=r, and is one-dimensional in degree i. This follows from

    RHom(U,I2)=k, RHom(U,S3)=k[-1],
    RHom(I,I2)=RHom(P,I2)=k,
    RHom(I,S3)=RHom(P,S3)=0.

The nonzero consecutive maps are the actual Yoneda maps from the
short projective resolutions. Tensoring gives

    RHom_Gamma(I_Aj tensor w,M)
      =RHom_A(I_Aj, brutal-head_(-4,...,r-4) T)[-4]. (5)

For r=4 this recovers the retained high-degree defect of U^tensor4.
For positive faces r=0, it reduces to RHom_A(I_Aj,T^-4), independent
of the chosen positive word. On the other side, a word without U and
with last P at position s gives

    RHom_Gamma(M,I_Aj tensor w)
      =D(e_j brutal-tail_(s-4,...,0) T),            (6)

while every U-containing word gives zero. Equations(5)-(6) explain
the structural stratification and allow further coefficient compression.
They do not replace the ordinary incidence information in E or any
of the actual seed columns in(2).

For a completely integral Euler recipe, use the projective multiplicity
matrices R_0,...,R_4 of the completed cube construction, and put

    B_A=C_A C_A^-t C_A.

The three-by-three block of the derived Euler matrix with source the
three A-injectives over w and target the three staircase summands is

    B_A sum_(i=0)^r (-1)^i R_i.                   (7)

For a U-free word whose last P is s, the reverse block is

    (C_A sum_(i=s)^4 (-1)^i R_i)^t;              (8)

it is zero for every U-containing word. Thus the cross Euler data use
only five incoming and four outgoing blocks. The derived diagonal
blocks equal their ordinary Hom matrices, because M and K_S separately
are selforthogonal. The ordinary off-diagonal block in section2 must
still be distinguished from(8).

## 7. A common forward seed on the U-only subfamily

Suppose every retained word contains U. Then all derived Hom from M
to K_S vanish. The ordinary end algebra is the product E_M times E_K,
and the higher-endomorphism correction in the complete right seed has
zero component at each of the three M summands: the corresponding
row of RHom(H_S,H_S) equals its degree-zero ordinary row. The actual
seed triangle from the arbitrary inflated-mirror criterion therefore
identifies those three forward seed objects with

    S_Gamma M_1, S_Gamma M_2, S_Gamma M_3.         (9)

In particular the first seed is S_Gamma M_{T_E}, independently of S.
The matrix identity gives the same simplification. If G_M denotes the
first three columns, then

    QG_M=T G_M-G_M E_M^-1 E_M^t,
    W_M=T G_M.                                   (10)

Here the lower component G_K^t C^-1 G_M vanishes because it is the
transpose of the outgoing derived Euler block.

This does not prove that the common seed survives every return power.
There is no general monotonicity under adding kernel blocks: already
for a full exceptional pair A,B with RHom(B,A)=0 and
RHom(A,B)=k^r in degree zero, the wrong-order return
L_B L_A S has numerical matrix [[-r^2,-r],[0,0]] in the basis(A,B),
while the Serre seed of B has class(-r,1). Its next image is
(r(r^2-1),0), which is zero for r=1 and permanently nonzero for r>1.
Thus the exact head/tail data, not a monotonicity principle, are needed
to pass from the tested subsets to a uniform statement.

The complete all-subset ordinary realization and formulas(1)-(10) are
proved/agent. No uniform exclusion of all 2^80 subsets is asserted here.
The exploratory finite screens are not part of this theorem.
