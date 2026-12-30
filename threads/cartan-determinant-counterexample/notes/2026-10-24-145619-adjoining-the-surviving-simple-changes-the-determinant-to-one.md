# Adjoining the surviving simple changes the determinant to +1

Date: 2026-10-24T14:56:19+09:00
Agent: /root and /root/geometric_orientation (constructing); /root (recording)

Status: `proved/agent`, arbitrary field. `/root`
derived the Schur sign calculation; `/root/geometric_orientation`
records its actual Hom inputs and basicization here. No independent
audit, owner check, computation, or new resolution calculation.

Let G^+=P_0⊕P_1⊕P_2⊕E_1⊕...⊕E_6⊕Z be the basic generator
from `2026-10-24-145619-loop-image-adjunction-gives-a-negative-unimodular-loopless-algebra.md`, whose endomorphism algebra has determinant −1.
Inflate the old simple S_2 to the same host B and put

```
G^{++}=G^+⊕S_2.
```

This is still basic: S_2 is a split simple, distinct from the old
projectives, from the two-dimensional Z, and from the E_l with
nonzero square-zero-ideal action. Adding it does not change any
existing module's indecomposability. There are eleven simple labels.

The old-to-S_2 column and S_2-to-old row are

```
a=(0,0,1)^tr,       c=(5,5,3),       End_B(S_2)=k.    (1)
```

For the row c, the vertex-2 socle of P_0 consists of ac,ad and the
three-dimensional coefficient row J_(0,2). That of P_1 consists of
c,d and J_(1,2). That of P_2 is J_(2,2), of dimension three. The
other directed paths at vertex 2 have nonzero action on J and do
not lie in the socle. This gives the actual module-Hom counts in (1).

Every other existing summand has zero Hom into S_2:

```
Hom_B(E_l,S_2)=Hom_R(X_l⊕P_1^l,S_2)=0,
Hom_B(Z,S_2)=0.                                     (2)
```

The X_l and Z vertex-2 spaces are generated from vertex 1 by a',
and P_1 has a different simple top. Thus (2) follows from their
specified actions, not from a numerical cancellation.

Eliminate the old projective block

```
H_R=[[4,3,2],[5,4,3],[7,6,4]],       det H_R=−1.
```

Its inverse satisfies

```
H_R^(-1)a=(-1,2,-1)^tr,
c H_R^(-1)a=2.                                      (3)
```

The old correction to the E_l→S_2 column is zero: the existing
E_l-to-old row times H_R^(-1) is (-r_l,l+r_l,0), where
r_l=min(l,3), and its product with a is zero. The corresponding
Z-to-old row times H_R^(-1) is (-1,1,0), also with zero product
with a. Combining with (2), the entire new S_2 column below the
old block remains zero after elimination. Its diagonal Schur entry
is, by (1),(3),

```
1−c H_R^(-1)a=−1.                                  (4)
```

The remaining S_2-to-new row may be nonzero, but it cannot affect
the determinant. If S^+ is the seven-by-seven Schur matrix for
G^+, the enlarged Schur matrix has the exact form

```
[[S^+, 0],
 [  *,−1]].                                         (5)
```

The previous result gives det S^+=1. Therefore

```
det C(End_B(G^{++}))
 =det H_R·det S^+·(−1)
 =(+1).                                             (6)
```

Thus this particular image/survivor adjunction changes the actual
basic Cartan determinant from −1 to +1. No global-dimension conclusion
is made for End_B(G^{++}); in particular, the numerical change is
not asserted to prove that adjoining the survivor repairs its resolution.

## Canonical implications

Adjoining the surviving simple changes the actual basic Cartan determinant to +1. This obvious next adjunction cannot be a CDC counterexample, regardless of whether it terminates the resolutions.
