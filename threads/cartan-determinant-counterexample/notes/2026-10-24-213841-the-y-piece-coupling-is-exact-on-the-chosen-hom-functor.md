# The connecting map for the coupled Y piece vanishes

Date: 2026-10-24T21:38:41+09:00
Agent: /root/field_reductions

The actual kernel sequence was supplied by /root/graded_realization.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
This is a symbolic map calculation, with no computation.

This note continues the exact sequence in Section 4 of
[`2026-10-24-211137-the-y-evaluation-piece-has-projective-relative-hom.md`](2026-10-24-211137-the-y-evaluation-piece-has-projective-relative-hom.md).
It concerns the specified W31 whose old action is coefficient augmentation
plus the C augmentation, with zero D augmentation. The subsequent
shear closure is the separate construction of `/root/graded_realization`.
No conclusion here is needed to infer that closure, and no action variant
is silently included.

## 1. The sequence and its annihilators

Keep B++, G, H=Hom_B++(G,-), and Gamma=End_B++(G) from the cited note.
The corrected kernel input of `/root/graded_realization` is

```text
T2* = U2(first) plus (Axy plus Y_z plus S2_c plus S2_d)(second),
U2=P1 plus Axy plus Y_z plus P2^3.
```

Its old M action is inherited from the second coefficient object, and
its new L action is zero. Let T_Y be its first and second Y_z copies.
The established actual source sequence is

```text
0 -> T_Y -> T2* --pi-> Tbar2 -> 0.               (1)
```

Here Tbar2 has the indicated coordinate quotient, not an asserted
submodule complement. In particular the old M socle maps x->z or y->z
give a nonzero attachment from the second Axy into the first Y_z.

Write K_A for the kernel of the actual map

```text
Axy plus S2_c plus S2_d -> Q^2,
```

where Q is the identity chain, the two Axy top generators map to the
two Q generators, and the two S2 generators map to their terminal
vectors. Thus the first generator and the corresponding S2 generator
have the same terminal image. The precise signs of those two generators
can be chosen to agree with the kernel model; changing both signs has
no effect on the argument. The dimensions of K_A are (8,10,13).

The actual annihilators in (1) are

```text
ann T2* = U2(first) plus K_A(second) plus Z_z(second),
ann Tbar2 = (U2/Y_z)(first) plus K_A(second).      (2)
```

One way to see that there are no additional annihilator vectors is to
use the split evaluation test from the balanced source: the I row maps
to I tensor b, and the two free T rows map to independent free coefficient
orbits. After the quotient in (1), the same test is injective on the
remaining two identity chains. Consequently all nonzero active second
coordinates are still detected. Equations (2) also follow directly by
applying rho to the second coordinates. They retain X2=S0_z plus J;
the S0_z top is removed only by taking the displayed Y_z quotient.

In particular the map of annihilators has an ordinary R-linear section,
given by the indicated coordinate inclusions. Both annihilators are
inflated, so this section is also B++-linear. Its kernel is

```text
Y_z(first) plus Z_z(second)=ann T_Y.              (3)
```

## 2. Operators into the quotient

We determine the actual coefficient operators of maps F_i++->Tbar2.
Put Q1=T/I, Q2=T/I^2, and Q3=Q4=Q5=T, as in the balanced operator
construction. The active quotient of Tbar2 consists of the two copies
of I/I^2 at its three ordinary vertices. It is the submodule Q^2 of
J obtained by retaining the x,y coefficient directions. In particular
there is no constant coefficient at vertices 1 and 2.

The split test map remains injective on this active quotient. Commuting
with it and with its composites by End_T(X) gives the following concrete
constraints on an operator d. The projections onto the two free T rows
of X separate their components, and the maps between those free rows
force the two component maps to be the same right-T map

```text
h:Q_i -> Q2.
```

Its image belongs to the radical of Q2, because the target has no
constant active coefficient. Thus h is represented by

```text
h(1)=a x+b y.                                   (4)
```

The maps T->I taking 1 to x or y determine the remaining component.
In the target, I has been replaced by I/kz. Therefore (4) induces zero
on that component: both (a x+b y)x and (a x+b y)y belong to kz.
Thus the active vertex-zero component of d is zero. There is no
independent map on the source I row, since the maps T^2->I with these
two generators are onto before and after tensoring by Q_i.

These commutation arguments are valid after the quotient: every
T-endomorphism of X preserves the removed kz in its I component.
A map I->T takes z into kz, which is zero in the free target Q2 row;
a map I->I takes z to a scalar multiple of z. Hence the relevant
endomorphisms and test evaluations descend. The ordinary second
S2_c,d inputs are retained throughout; their active images are the
same terminal x,y vectors used above.

Finally, evaluations from a free T source row take 1 to an arbitrary
element of A. These evaluations span the actual first-coordinate action
image. They force its map to be the one induced by h, so (4) specifies
the whole operator, not only its second-coordinate part.

## 3. Both operators have actual lifts

Use the auxiliary left-T action from
[`2026-10-24-190733-reduced-balanced-evaluation-the-actual-operator-category-and-basicness.md`](2026-10-24-190733-reduced-balanced-evaluation-the-actual-operator-category-and-basicness.md),
Section 4. Multiplication by x and y gives actual old B-maps from
every F_i to F2. The required source and target quotient relations
are preserved, as in that construction. Their second-coordinate
images lie in Axy plus Y_z: on the old P1 generator they give the
a vectors in the x or y P0 coordinates; on the I tensor P0 part
they give multiples of the z coordinate. The terminal c,d images
also lie in the displayed Axy part. No second P1 top remains.

Thus these maps take values in T2*. Their augmentation is zero, so
their maps on the appended N are zero and they respect the new L
action as well. They are actual B++-maps

```text
f_x,f_y:F_i++ -> T2*.                           (5)
```

Composing (5) with pi realizes precisely the two operators in (4).
Given any f:F_i++->Tbar2, subtract a*pi*f_x+b*pi*f_y. The difference
has zero operator. It kills the actual action image of F_i and has
annihilator image, hence is an ordinary R-map from the already known
inflated quotient D_i to ann Tbar2. The section in (2) lifts this
map to ann T2*, and therefore to T2*. This proves surjectivity on
Hom from every coefficient object.

For any inflated source, every map into Tbar2 has annihilator image
and lifts by the same section. For W31, the target has zero L action,
so every map kills WL=N. Since W(M+L)=N, it too has annihilator image
and factors through the inflated E quotient; it therefore lifts.
These are all summands of G.

## 4. The exact Hom consequence and its limit

We have proved

```text
Hom_B++(G,T2*) -> Hom_B++(G,Tbar2) is onto.
```

Consequently the connecting homomorphism asked for in this continuation
is zero, and (1) gives the actual short exact sequence

```text
0 -> P_Y plus P_Z -> H(T2*) -> H(Tbar2) -> 0.     (6)
```

Here the left term is the previously constructed isomorphism
H(T_Y)=H(Y) plus H(Z). The lifts in (5) establish fullness; this
argument does not assert that an arbitrary choice of them forms a
natural section of (6). Projectivity of its left term alone does
not split (6), and no finite projective dimension for its other terms
is inferred. This completes the connecting-map calculation for the
old specified W31, without further resolution work on that source.
