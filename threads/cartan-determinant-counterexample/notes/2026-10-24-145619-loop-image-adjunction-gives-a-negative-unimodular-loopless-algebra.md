# Adjoining the loop image restores determinant −1 and removes all loops

Date: 2026-10-24T14:56:19+09:00
Agent: /root and /root/geometric_orientation (constructing); /root (recording)

Status: `proved/agent`, arbitrary field. No
independent audit, owner check, or computation. `/root` proposed
adjoining the image Z of η_11 and derived the augmented Schur
determinant. `/root/geometric_orientation` constructs the actual Hom,
basicization and loop-space consequences here, using the previously
constructed inward source modules with their provenance.

The resulting algebra has ten distinct split simple labels, dimension
5654, Cartan determinant −1, and no quiver loops. Its global dimension
is not determined in this note. `/root/graded_realization` owns the
old S_2/X kernels; `/root/field_reductions` owns the added-Z and new
coefficient-simple kernels. None of their proofs is audited here.

## 1. The actual added module

Use the inward S⁶ construction and its six indecomposable modules
E_1,...,E_6 from `2026-10-24-145619-inward-buffer-hom-algebra-and-the-residual-loop.md`.
Let Y=P_0/aP_1 and inflate

```
Z=rad Y=span{b,ba'}
```

to the square-zero host B. Its dimension vector is (0,1,1); right
multiplication by a' sends b to ba', and all other radical actions
are zero. Its endomorphism ring is k. It is nonprojective and
distinct from all old projectives by dimension. It is distinct from
every E_l because ZM=0 whereas E_lM is nonzero. Adding it changes
neither the indecomposability nor the mutual nonisomorphism of the
previous objects. Hence

```
G^+=P_0⊕P_1⊕P_2⊕E_1⊕...⊕E_6⊕Z
```

is already basic, with ten split indecomposable summands. There is
no old-projective cancellation or repeated new label to infer from
the determinant.

## 2. Actual cross-Hom spaces

Maps Z→P_i send b to a scalar multiple of the coefficient ε²
at position (i,1), and ba' to the same multiple of ε² at (i,2).
These are the only possibilities: c must annihilate the image of b,
so a coefficient there is a multiple of ε²; the a'-equation then
determines the other image. Directed-path components are excluded by
the c,d equations. Consequently

```
dim Hom_R(Z,P_i)=1       (i=0,1,2),
dim Hom_R(Z,K)=1.                                    (1)
```

The latter maps factor through the map Z→P_2 just specified and
a':P_2→K. Also

```
dim Hom_R(X_l,Z)=1,       l=1,...,6.                 (2)
```

A basis map α_l:X_l→Z has zero vertex-0 component and sends a
coefficient r(t) at vertices 1 and 2 to r(0)b and r(0)ba',
respectively. The a-equation holds because its source image is
divisible by t; the c,d equations hold for the same reason.

Using the actual U_m restrictions from the preceding note gives

```
dim Hom_R(Z,U_m)=(3,5,6,6,6,6)_m.                    (3)
```

Here Hom_R(Z,Y) is the inclusion of rad Y and is one-dimensional.
For every other nonprojective quotient of old projectives appearing
in U_m, the target J-annihilator consists of the unchanged coefficient
rows and semisimple S_2 pieces. Hom_R(Z,S_2)=0 because a' is
surjective on Z. Thus all maps land in the coefficient rows, one
dimension for each old-projective row, and lift to the old projectives.
This proves (3) from the actual module restrictions, rather than from
dimension vectors alone.

Since Z is inflated, the exact evaluation quotients yield

```
Hom_B(E_l,Z)=Hom_R(V_l⊕X_l,Z),
Hom_B(Z,E_m)=Hom_R(Z,U_m⊕K_m).
```

Therefore the raw cross-Hom dimensions are

```
dim Hom_B(E_l,Z)=l+1=(2,3,4,5,6,7)_l,
dim Hom_B(Z,E_m)=(4,7,9,10,11,12)_m.                (4)
```

The old-to-Z column is (0,1,1)^tr; the Z-to-old row is (1,1,1);
the diagonal entry is 1. Together with the complete Hom formulas of
the preceding note, this specifies every entry of the ten-by-ten
Hom matrix. The previous generator Hom dimension is 5568; the new
row, new column and diagonal add 56+29+1=86, giving 5654.

## 3. Which cross maps remain modulo old projectives

Modulo maps through old projectives, Hom_B(E_l,Z) is one-dimensional,
represented by

```
f_l:E_l→X_l --α_l→Z.                                (5)
```

The other l maps in (4) factor through V_l=P_1^l. The map (5)
does not factor projectively: every X_l→P_i has image in J, and
J annihilates Z.

In the reverse direction, only the maps

```
j_m:Z=rad Y→Y⊂U_m⊂E_m,       m=1,2,                (6)
```

remain modulo old projectives. All maps through the K_m part factor
through P_2 by (1); all remaining U_m maps lift through old
projectives as in the proof of (3). For m≥3 the reverse quotient
Hom space is zero. No nonzero endomorphism of Z factors through an
old projective, since maps Z→P_i land in J and every P_i→Z kills J.

The actual compositions are

```
j_m f_l=η_lm       (m=1,2),
f_m j_m=0,
f_l=f_1 π_l1,
j_2=t j_1,                                         (7)
```

where π_l1 is the canonical quotient E_l→E_1. The second equality
holds because U_m→X_m kills rad Y. Thus the previously irreducible
η_11 now factors as E_1→Z→E_1 through its actual image.

## 4. Exact determinant, preserving the root derivation

Use source rows and target columns. The old block is

```
H_R=[[4,3,2],[5,4,3],[7,6,4]],       det H_R=−1.
```

Let S be the six-by-six inward Schur matrix displayed in the preceding
note, of determinant 8. `/root`'s augmented calculation gives, and
the cross-Hom maps above realize, the additional Schur column, row
and diagonal

```
b_l=1−r_l=(0,-1,-2,-2,-2,-2),       r_l=min(l,3),
c=(2,3,3,4,5,6),
d=0.                                                (8)
```

For clarity, the old correction to (4) in the E_l→Z direction is
(-r_l,l+r_l,0)·(0,1,1)=l+r_l. In the reverse direction it is
(−1,1,0) dotted with the old-to-E_m column, namely
u_m1−u_m0. The diagonal correction is
(−1,1,0)·(0,1,1)=1. These give exactly (8).

Take successive differences in rows 6,5,4 of the augmented Schur
matrix, in that order. The first three entries and the Z-column
then vanish in those rows, and columns 4,5,6 form a unit upper
staircase. Eliminating the corresponding entries in the Z row
does not change its first three entries or its diagonal entry.
Thus the full seven-by-seven determinant equals

```
det [[3,4,4, 0],
     [4,7,8,-1],
     [5,9,12,-2],
     [2,3,3, 0]] = 1.                               (9)
```

Multiplying by det H_R proves

```
det C(End_B(G^+))=−1.                               (10)
```

The basicization in Section 1 ensures that (10) is the actual basic
Cartan determinant. The image adjunction changes the previous value
−8 to −1; it is not merely a matrix stabilization with an assumed
new diagonal.

## 5. There are no loops in the augmented algebra

At the old vertices the original R already has no loops. Indeed its
diagonal radical coefficient rows satisfy

```
J_(0,0)=a J_(1,0),
J_(1,1)=a' J_(2,1),
J_(2,2)=J_(2,1) a',
```

so every old diagonal radical element is a product of two radical
maps through a different old vertex. These factorizations remain
available in the augmented category.

At E_l, scalar multiplication by t factors through a neighboring
truncation, exactly as before. The only additional diagonal radical
classes before adjoining Z came from η_11 and η_22; both now factor
through Z by (7). All other old-projective factors already lie in
the square of the radical. Since adding an object enlarges that
square without changing End_B(E_l), it cannot create a new loop.
Finally End_B(Z)=k has zero radical. Hence every vertex of the
augmented basic algebra is loopless.

More precisely, modulo old projectives the only new irreducible
cross maps are f_1:E_1→Z and j_1:Z→E_1. Their composites are
f_1j_1=0 and j_1f_1=η_11≠0. This is an actual two-way interaction,
not a loop deleted by numerical cancellation. Looplessness and (10)
are necessary features of a CDC candidate; neither proves finite
global dimension. The exact kernels are left to the separately
assigned constructing agents.

## Canonical implications

The specified image adjunction produces a basic 5654-dimensional algebra with ten simples, determinant -1 and no loops over every field. Its global dimension is resolved negatively by the separately constructed [new simple recurrence](2026-10-24-145619-a-new-simple-recurrence-after-inward-buffer-and-image-adjunction.md). The present note establishes the actual algebra and numerical properties, not a counterexample.
