# The triangular balanced image completion has a singular Cartan matrix

Date: 2026-10-24T23:46:21+09:00
Agent: /root/field_reductions
Recorded by: /root
Status: `proved/agent`, over Q; not independently audited or owner-checked.

This note constructs the operator quotient, basicness and complete Hom
matrix for the single image completion

    G=P0+P1+P2+E_e+E_f+E_s+J_e+Z.

Its endomorphism algebra is split basic, has dimension412, and has
Cartan rank7 and determinant0. Hence it has infinite global dimension.
No subset search, exterior-source matrix, or transported resolution is
used. In particular the earlier uncompleted-generator recurrence is not
used after J_e and Z have been added.

The actual ordinary source, strict action and tensor exactness are
constructing inputs of `/root/graded_realization`, supplied in the
source/action messages and preserved in
[`2026-10-24-234621-a-hereditary-coefficient-algebra-and-its-balanced-simple-return.md`](2026-10-24-234621-a-hereditary-coefficient-algebra-and-its-balanced-simple-return.md).
The parent specified this image completion. The full operator proof,
nilpotence argument and Hom matrix below are new constructing work.

## 1. Source conventions and the three actual modules

Let T be the algebra of upper triangular 2-by-2 matrices, with basis
e=e11, f=e22, n=e12. Thus en=nf=n, ne=fn=n^2=0, and e,f are
orthogonal idempotents. Its augmentation sends f to1 and e,n to0.
Use the ordinary source R with x=e, y=n, coefficient ideal J_R,
and independent return values bc=z02(1), bd=z02(n). Modules are right
modules. The three projectives have dimension vectors

    P0=(4,5,7), P1=(3,4,6), P2=(2,3,4).

The source X=rad P2 has dimension8 and decomposes as

    X=J_e+Z,
    J_e=(eT,eT,eT),  Z=(0,k,k).

In J_e the a,a' maps are identities, and c,d act by right e,n.
The a' map of Z is identity and its other radical actions are zero.
Write Q_c=(k,k,k), with a,a',c identities and d,b,J_R zero. Finally
Y=P0/aP1 has basis e0,b,ba', and S0 is the vertex0 simple.

The strict presentation U=P0_e+P0_n+P1 -> X has kernel K, dimension37.
Its left-T action is

    e(u,v,w)=(u+aw,v,0),
    n(u,v,w)=(0,aw,0),
    f(u,v,w)=(-aw,0,w).

As left-T modules, X=Tf^2+Te^4 and K=Tf^11+Te^15. Both are
projective generators; the source exact sequence is left-T split.
Put M=Hom_T(X,K), B=R semidirect M, so dim M=126 and dim B=164.

For the right coefficient modules C_e=eT, C_f=fT, C_s=S_e, set
U_i=C_i tensor_T U, X_i=C_i tensor_T X, K_i=C_i tensor_T K, and

    E_i=U_i(first)+U_i(second),
    (u,v)theta=(theta(rho_i(v)),0).

The actual ordinary decompositions are

| i | U_i | X_i | dimvec K_i |
|---|---|---|---|
| e | P0^2 | J_e | (6,8,12) |
| f | P1 | Z | (3,3,5) |
| s | P0+Y | Q_c+S0 | (3,5,7) |

Here X_s includes S0. The balanced module dimensions are64,26,38.
Since X is a left-T generator, the evaluation maps span K_i. A split
left-T inclusion X -> K separates every nonzero vector of X_i. Consequently

    E_i M=K_i(first),
    ann_M E_i=U_i(first)+K_i(second),
    E_i/E_i M=X_i(first)+U_i(second).                         (1)

## 2. The full operator comparison

A B-map E_i -> E_j restricts to a map tau:K_i -> K_j on the action
images and induces sigma:X_i -> X_j on the quotients by annihilators.
They satisfy

    tau (C_i tensor phi)=(C_j tensor phi) sigma
    for every phi in Hom_T(X,K).                            (2)

We prove directly that such pairs are exactly

    (sigma,tau)=(h tensor id_X,h tensor id_K),
    h in Hom_T(C_i,C_j).                                    (3)

Choose split left-T inclusions of T into both X and K, with
projections p_X,p_K. The test phi=i_K p_X shows that tau preserves
the selected C_i tensor T subspace in K_i. Its restriction defines
a k-linear map h:C_i -> C_j, also equal to the selected block of
sigma. Testing i_K R_t p_X for every right multiplication R_t on T
shows h(ct)=h(c)t. Thus h is right-T linear.

For every left-T map lambda:X -> T, the test i_K lambda now gives

    (C_j tensor lambda) sigma=h (C_i tensor lambda).

Since X is finite projective, it embeds as a direct summand in a
finite sum of copies of T. Those lambda separate its tensor factors,
so sigma=h tensor id_X. Finally the tests kappa p_X, for all
kappa:T -> K, determine tau because their images generate K. This
proves (3), including for the nonprojective right coefficient S_e.
No flatness of that right coefficient is assumed.

Every h in (3) lifts canonically by h tensor id_U on both copies of
U. Subtracting that lift, the remaining map kills K_i(first) and
has image in ann E_j. Therefore the zero-operator space is exactly

    Hom_R(X_i+U_i,U_j+K_j).                                  (4)

All four blocks are present. In particular the reverse block
Hom_R(X_i,K_j) is generally nonzero. The resulting vector-space
splitting is

    Hom_B(E_i,E_j)
      = Hom_R(X_i+U_i,U_j+K_j) + Hom_T(C_i,C_j).              (5)

The last term has dimension matrix, in order e,f,s,

       [1 0 1]
    t= [1 1 0].                                              (6)
       [0 0 1]

## 3. Ordinary maps and the nilpotent correction ideal

We need the actual vanishing

    rho_j Hom_R(X_i,U_j)=0 for every i,j.                    (7)

For maps from J_e into P0,P1 or P2, a' transport and the c relation
exclude directed-row images. Their remaining row maps are exactly
the right-T maps eT -> T, a one-dimensional space with image eT.
The source presentation kills these coefficient-row images. For Z,
the c,d equations leave precisely the coefficient vectors in
span{n,f}; again rho kills them. The sole map Z -> Y is its radical
b chain, which rho also kills. Neither J_e nor Q_c maps nontrivially
to Y: their vertex0 vectors have b action zero, and their a image
is the whole vertex1 space. S0 has no map to Y because its top has
nonzero b image.

A Q_c map to any projective would have a row parameter t satisfying
te=t and tn=0. The first equation forces t in ke and the second
forces t=0. An S0 map to a projective is zero because a is injective
at its vertex0. These facts prove (7) and give

                      U_e  U_f  U_s
    h(X_i,U_j)=        [ 2    1    1 ]
                       [ 4    2    3 ]
                       [ 0    0    0 ].                      (8)

Each K_j is contained in the ordinary radical of U_j: the maps
U_j -> X_j induce isomorphisms on ordinary tops. Each K_j also
has injective a at vertex0. This last assertion follows from its
inclusion in U_j for j=e,f. For j=s, the Y contribution to K_s is
rad Y=Z and has zero vertex0, leaving the injective P0 contribution.
Thus Hom_R(Y,K_j)=0.

These observations also prove basicness. For a zero-operator map in
(4), the first-to-first and first-to-second blocks land in K_j,
by (7); the second-to-second block does so by definition. Modulo
the ordinary radicals of the U_j, only a second-to-first block can
remain. A product of two zero-operator maps consequently has image
in the ordinary radical. R-linearity then makes a product of 2L such
maps zero, where J(R)^L annihilates the sum of the U_j. Hence the
zero-operator ideal of End_B(E_e+E_f+E_s) is nilpotent.

Its quotient is the coefficient endomorphism algebra in (6). The
diagonal coefficient endomorphism rings are all k, so each E_i is
split indecomposable. Any isomorphism between E_i and E_j would
induce an isomorphism C_i -> C_j, which is impossible for i!=j.
Their nonzero ideal images, of dimensions26,11,15, distinguish them
from every inflated summand. The inflated P0,P1,P2,J_e,Z are
pairwise distinct split indecomposables. Thus G is already basic.

## 4. All ordinary blocks used in the matrix

From the projective dimension vectors, Y=P0/aP1, and the preceding
row calculations, one obtains

    h(U_i,U_j)=[16 6 10; 10 4 6; 8 3 6],
    h(U_i,K_j)=[12 6 6; 8 3 5; 6 3 3].                     (9)

For the second matrix use Hom_R(P_l,K_j)=K_j e_l and the proved
Hom_R(Y,K_j)=0. By (7), Hom_R(X_i,K_j)=Hom_R(X_i,U_j).
Combining (5),(6),(8),(9), the balanced-to-balanced block is

    h(E_i,E_j)=[33 14 19; 27 12 17; 14 6 10].               (10)

For inflated V, the two cross-block formulas are actual factorizations:

    Hom_B(V,E_j)=Hom_R(V,U_j+K_j),
    Hom_B(E_i,V)=Hom_R(X_i+U_i,V).                           (11)

In particular there is no assumption that the annihilator functor
is fully faithful. In the inflated order P0,P1,P2,J_e,Z, the Hom
matrix itself is

    [4 3 2 2 0]
    [5 4 3 2 1]
    [7 6 4 2 1].                                             (12)
    [1 1 1 1 0]
    [2 2 2 1 1]

For example Hom_R(Z,J_e) is its n-socle line, whereas
Hom_R(J_e,Z)=0. The projective-to-balanced block, followed by the
J_e,Z rows, is

    [14  6  8]
    [18  7 11]
    [26 11 15]
    [ 4  2  2]
    [ 8  4  6].                                              (13)

The reverse block has rows

    [9 7 5 5 0]
    [7 6 5 3 2]
    [4 3 2 2 0].                                              (14)

All these are Hom dimensions of the displayed actual modules.

## 5. The complete matrix and its exact obstruction

In the fixed order (P0,P1,P2,E_e,E_f,E_s,J_e,Z), the Hom matrix is

    H=[4 3 2 14  6  8 2 0]
      [5 4 3 18  7 11 2 1]
      [7 6 4 26 11 15 2 1]
      [9 7 5 33 14 19 5 0]
      [7 6 5 27 12 17 3 2]
      [4 3 2 14  6 10 2 0]
      [1 1 1  4  2  2 1 0]
      [2 2 2  8  4  6 1 1].                                  (15)

Its entries sum to412, its rank is7, and

    H*(-1,2,-2,0,0,0,1,1)^tr=0,
    (0,0,0,1,-1,-1,-2,2)*H=0.                               (16)

Thus det H=0. Exact scalar arithmetic is recorded alongside this
note in `triangular-image-completion-arithmetic.json`, generated by
`triangular-image-completion-arithmetic.py`. The mathematical Hom
proof is Sections2--4; the script performs no module operations.

Since G is split basic, (15) is a Cartan matrix up to the harmless
source/target transpose convention. Finite global dimension would
provide an integral inverse by Euler characteristics of finite simple
resolutions. The actual image-completion algebra therefore has
infinite global dimension.

## 6. A concrete annihilator-functor defect remains

Even on these indecomposable balanced objects, restriction to the
annihilator loses actual maps. Choose a nonzero coefficient-row
inclusion i:J_e -> U_e. Then

    theta:E_e -> E_e, (u,v) -> (i rho_e(v),0)                 (17)

is B-linear and nonzero. It vanishes on ann E_e=U_e+K_e, and its
square is zero. Therefore Hom_B(R,-), which reads the annihilator
for inflated R, is not faithful on this additive category. Adding
J_e and Z changes the represented simple syzygy but does not erase
this precise restriction defect. Conversely, no failure of the full
Hom_G functor on add G is asserted.

This note closes only the specified eight-object completion by its
actual singular Cartan matrix. It makes no finite-global-dimension
claim for arbitrary coefficient changes or other added modules.

## Canonical implications

This closes the specified triangular-coefficient operation at its stated
scope. It does not constrain arbitrary coefficient algebras or other
generators. The campaign remains open. The constructing-agent argument is
not independently audited or owner-checked.

Source provenance: frozen scratch SHA256 `8fe198019a0ea1030bf58cf3b9434a31788d408791debd16ca399597b99d0cf2` before date, link, and
record normalization.
