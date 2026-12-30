# The coefficient pullback has one new W defect and an exact kernel comparison

Date: 2026-10-24T16:40:46+09:00
Agent: /root/field_reductions
Status: `proved/agent`, every field; not independently audited or
owner-checked. No computation is used.

The parent assigned the ZJ side of the reduced thirteen-object source.
The right approximation of H(J1) and its kernel KJ are constructing
inputs of `/root/graded_realization` in
[`2026-10-24-164046-a-coefficient-row-module-forces-a-new-two-step-recurrence.md`](2026-10-24-164046-a-coefficient-row-module-forces-a-new-two-step-recurrence.md).
The source reduction is the separate constructing result in
[`2026-10-24-164046-the-joint-adjunction-has-a-thirteen-object-relative-reduction.md`](2026-10-24-164046-the-joint-adjunction-has-a-thirteen-object-relative-reduction.md).
This note proves the complementary lifting calculation, including the
old Z-simple cokernel that prevents a right-exact substitution.

## 1. Modules and the actual pullback

Use right Lambda-modules, P_A=H_old(A), S=H_old(S2), and
W=H_old(Yc), where Yc=a'P2+uP0 and u=z_10(1). The source is

```text
M13=(nine retained Lambda-projectives) direct_sum D1 direct_sum D2
     direct_sum W direct_sum S.
```

Write Xhat=H_old(rad_R P2), Rhat=H_old(rad_R P0), and Jhat=H_old(J1).
The module under consideration is

```text
ZJ=(Jhat direct_sum P_(P2))/im(h_J,i2),               (1)
h_J=a'i2:P_Z->Jhat.
```

Both maps in the relation are monic. In particular there is an exact
Lambda-sequence

```text
0 -> P_Z --lambda=(h_J,i2)--> Jhat direct_sum P_(P2)
  --q--> ZJ -> 0.                                   (2)
```

This is the same module as the kernel of D2 direct_sum W->S:
the explicit identification is [j,p]↦(pi2p,j-a'p). Thus all signs
in (1),(2) agree with the first-simple-cover construction.

## 2. The Hom comparison for every source object

For a source A, the obstruction to factoring A->ZJ through q is

```text
ker[Ext^1(A,P_Z)->Ext^1(A,Jhat direct_sum P_(P2))].    (3)
```

For retained projectives this is zero. For the four added sources,
the dimensions and kernels are

| A | Ext^1(A,P_Z) | kernel in (3) |
|---|---|---|
| D1 | k | 0 |
| D2 | k | 0 |
| S | k | 0 |
| W | k f_a direct_sum k f_b | k f_a |

Here are the actual maps proving the table.

For D1 and D2 use their projective presentations with common kernel
P_Z. End(P_Z)=k and every reverse composite into P_Z is zero,
so both Ext groups are k. The pushforward of the generator to
Jhat is h_J. For D1 it cannot extend from P_(E1): all E1->J1
maps kill E1M, hence kill j1Z. For D2 it cannot extend from
P_(P2): every P2->J1 map has coefficient-socle image and kills
i2. Thus the Jhat component already detects both generators.

For S use 0->Xhat->P_(P2)->S->0. The actual maps X->Z are
the multiples of delta, which sends the constant coefficients at
vertices 1 and 2 to b and ba', and is zero at vertex 0. Every
P2->Z map kills X, so Ext^1(S,P_Z)=k[delta]. Its pushforward
h_J delta is nonzero and cannot extend from P2->J1, because
every such map kills X. This proves the S row.

These Hom identifications are genuine Lambda-map identifications.
One may check them on old projectives: a transformation between
H_old of inflated modules gives an R-map there. Any remaining
difference at E_l vanishes on ann_M E_l, and hence factors through
E_l/ann_M E_l=S1^l. The targets Z,J1 and P2 have no S1
submodule, since a' is injective on their vertex-1 component. Thus
the difference is zero. This justifies using the displayed R-maps
in these particular Hom computations.

For W use its actual projective presentation

```text
0 -> Rhat --kappa_W--> P_(P2) direct_sum P_(P0) -> W -> 0,
kappa_W(x)=(-(a')^(-1)(ux),x).                       (4)
```

Maps rad P0->Z have two independent generators

```text
f_a(a)=b,      f_a(b)=0,
f_b(a)=0,      f_b(b)=b,                             (5)
```

with aa',ba' mapped accordingly to ba', and coefficient rows and
c,d products mapped to zero. Restriction from P2 direct_sum P0
is zero: P0->Z is zero, while P2->Z kills the X component of
kappa_W. Thus Ext^1(W,P_Z)=k f_a direct_sum k f_b.

The pushforward lambda f_a extends from P_(P2) direct_sum P_(P0).
Its extension F is zero on P_(P2), and on the P0 generator is

```text
F(e0)=(epsilon^2 u, z_20(epsilon^2))
       in Jhat direct_sum P_(P2).                   (6)
```

Direct multiplication gives

```text
F kappa_W=lambda f_a.                              (7)
```

The f_b direction does not extend even in the Jhat component.
Every P0->J1 map sends b to zero; every P2->J1 map kills the
X component of kappa_W. But h_J f_b sends b to the nonzero
epsilon-squared coefficient. Therefore the kernel is precisely
k f_a, proving the last row of the table.

## 3. The explicit W correction

Since qF kills kappa_W, it descends to

```text
xi:W -> ZJ,
xi(a')=0,
xi(u)=[epsilon^2 u,z_20(epsilon^2)].                 (8)
```

Its connecting class is f_a. The map

```text
phi=(q,xi):Jhat direct_sum P_(P2) direct_sum W -> ZJ (9)
```

therefore has the full factorization property for all M13 sources.
Its domain contains Jhat, which is not being asserted to lie in
add(M13); the actual right approximation is obtained in Section 5.

The kernel T of (9) is explicitly

```text
T=(P_Z direct_sum P_(P2) direct_sum P_(P0)) /
    {(f_a(x),kappa_W(x)):x in Rhat}.                (10)
```

Its map into the kernel in (9) sends

```text
[z,e] |-> (lambda(z)-F(e), cover_W(e)).              (11)
```

Equation (7) verifies the relation; surjectivity and the exact kernel
follow by lifting the W coordinate through (4). Thus

```text
0 -> P_Z -> T -> W -> 0                            (12)
```

is the actual nonsplit extension represented by f_a.

## 4. The omitted old Z-simple component

Use the separately constructed right add(M13)-approximation

```text
q_J:QJ=P_(E3) direct_sum P_(P0) direct_sum S -> Jhat,
KJ=ker q_J.                                        (13)
```

Its maps are E3->X->J1, u:P0->J1, and the unit S2-socle map.
This is not an epimorphism of Lambda-modules. Its exact cokernel is

```text
coker q_J=S_Z,                                     (14)
```

the old Lambda-simple at the omitted projective P_Z.

Indeed all nine retained Lambda-projective components are covered
by the approximation property. At P_Z the target is the single
direction h_J:Z->J1. Every Z->E3 map lands in the coefficient
rows killed by E3->X; every Z->P0 map lands in J0, killed by
u; and Hom(P_Z,S)=0. Thus the P_Z component of q_J is zero
while its target has dimension one. This proves (14), including
the actual simple label.

Let pi_J:Jhat->S_Z be this cokernel. The composite T->Jhat->S_Z,
using (11), is

```text
tau:T->S_Z,       [z,e] |-> top_Z(z).                (15)
```

The F term is zero after pi_J because it factors through a retained
projective. The h_J term induces the top quotient of P_Z. Also
f_a has image in rad P_Z: its P_Z component is zero, because
Z->rad P0 maps have coefficient-row image and f_a kills those
rows. Thus (15) is well defined and onto. Its kernel is

```text
T'=(rad P_Z direct_sum P_(P2) direct_sum P_(P0)) /
     {(f_a(x),kappa_W(x)):x in Rhat},                (16)
```

and fits into the exact sequence

```text
0 -> rad P_Z -> T' -> W -> 0.                      (17)
```

This retains the missing old-projective component explicitly.

## 5. The actual right approximation of ZJ and its kernel

Replace Jhat in (9) by (13). The resulting map

```text
nu:QJ direct_sum P_(P2) direct_sum W -> ZJ           (18)
```

is a right add(M13)-approximation: the factorization table and xi
first reduce a map to (9), and the Jhat component then lifts through
q_J by its right approximation property.

The map (18) is also an epimorphism of Lambda-modules. The only
cokernel of q_J in (9) is S_Z, and the kernel T maps onto this
component by (15). Hence quotienting by T removes that cokernel.
Equivalently, its missing h_J direction is already supplied by
the retained P_(P2) component through the relation (h_J,i2).

Let KZ=ker nu. The exact kernel comparison is

```text
0 -> KJ -> KZ -> T' -> 0.                           (19)
```

The map to T' comes from (11); its image is exactly the elements
whose Jhat coordinate lifts through q_J, and its kernel is KJ.
Thus (19) follows by an ordinary pullback diagram. It would be
incorrect to replace T' by T while treating (13) as an epimorphism.

For compatibility with source coordinates, the correction (6) lifts
its Jhat component through E3 by e0↦y e0, since the E3 map
to J1 sends that vector to epsilon^2 u. If a W-coordinate is
lifted through (4), write the extra P0 coordinate as v. The shear
E'=E+yv makes the source kernel equation

```text
psi E'+u p+sigma s-h_J z=0.
```

Changing the W lift by kappa_W(x) changes the resulting kernel
coordinates by

```text
(yx,0,0,f_a(x)).                                   (20)
```

These signs agree with (10),(11),(16). Formula (20) specifies which
source rows the extension affects; any further splitting claim must
use their actual module maps. That splitting and the resulting
resolution recurrence belong to the separate coefficient-row proof.

No right exactness of H_old or Hom(M13,-) on an arbitrary source
sequence is assumed in this argument.
