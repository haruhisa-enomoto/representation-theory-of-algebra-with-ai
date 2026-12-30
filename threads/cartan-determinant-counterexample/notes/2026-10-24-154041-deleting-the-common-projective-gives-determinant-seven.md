# Deleting the common degree-zero projective gives determinant seven

Date: 2026-10-24T15:40:41+09:00
Agent: `/root/geometric_orientation`
Status: `proved/agent`, every field, no independent audit or owner check.
This is the single projective deletion proposed by `/root` after the
finite-relative-dimension closure. It uses the actual Hom matrix already
constructed, with exact integer arithmetic and no module computation.

Let

```
Mnew=Mbar⊕Delta_u⊕Delta_c⊕Delta_d
```

be the basic fourteen-object source of 2026-10-24-154041-three-relation-graphs-give-a-negative-fourteen-simple-algebra.md.
Delete its retained Lambda-projective P_(E_3), leaving the other
eight retained projectives, D_1,D_2, and the three graph cokernels.
Call the resulting actual module list Mdel. No module is modified
or replaced in making this deletion. Its objects remain distinct
split indecomposables, so End_Lambda(Mdel) is basic and its
Hom-Cartan matrix is the indicated principal submatrix.

We prove

```
det C(End_Lambda(Mdel))=7.                         (1)
```

Use the retained order

```
P_0,P_1,P_2,E_1,E_2,E_3,E_4,E_5,E_6,D_1,D_2
```

for the eleven-by-eleven matrix Hbar of 2026-10-24-152234-paired-projective-quotients-preserve-cartan-determinants.md.
The exact integer vector

```
x=(-2,0,-6,1,-1,3,-1,0,0,-2,-1)^tr               (2)
```

satisfies Hbar x=e_(E_3), by multiplication with that displayed
matrix. If V is the three-by-eleven block of outgoing graph rows
from 2026-10-24-154041-three-relation-graphs-give-a-negative-fourteen-simple-algebra.md, the same entries give

```
Vx=(-3,-3,-4)^tr.                                 (3)
```

Put w=e_(E_3)−e_(P_2). Each graph's incoming column is Hbar w,
and the residual graph block after subtracting those columns is I_3.
Consequently, if H is the full fourteen-by-fourteen Hom matrix,

```
H · ( x−10w ; 3,3,4 ) = e_(E_3).                 (4)
```

Indeed the top part of the product is
Hbar(x−10w)+Hbar w·(3+3+4)=e_(E_3), and the bottom
part is Vx+(3,3,4)^tr=0 after using the residual identity. Thus
(4) is an explicit inverse-column certificate with no denominator.
Its E_3 coordinate is 3−10=−7, so

```
(H^(-1))_(E_3,E_3)=−7.
```

The full determinant is −1. The cofactor formula for the principal
deletion therefore gives

```
det H_(delete E_3)=det H·(H^(-1))_(E_3,E_3)
                  =(−1)(−7)=7,
```

which proves (1). This is a principal minor of an actual ordinary
endomorphism algebra, not a matrix proposed without a module source.

Finite global dimension would force its ordinary Cartan determinant
to be a unit in the integers. Hence this specified deletion is
excluded already by (1). No resolution or further deletion is
investigated here.
