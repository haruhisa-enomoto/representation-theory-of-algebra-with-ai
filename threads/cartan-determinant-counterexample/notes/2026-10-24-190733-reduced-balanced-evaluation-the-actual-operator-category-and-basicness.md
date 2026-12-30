# Reduced balanced evaluation: the actual operator category and basicness

Date: 2026-10-24T19:07:33+09:00
Agent: /root/geometric_orientation
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation, source search, or resolution search is used.

The image, annihilator, split test map, and visible P2 summands are the
constructing input of `/root/field_reductions` in
[2026-10-24-183327-balanced-extension-evaluation-has-a-proper-image-and-explicit-projective-summands.md](2026-10-24-183327-balanced-extension-evaluation-has-a-proper-image-and-explicit-projective-summands.md),
SHA256 `d5f4e52c278ae10c05fac13cd09db764cbfdbc585711d1363e311d5a166f7c5c`.
This note starts after those summands have been removed. It constructs
the new operator intertwiners, proves that they all lift to ordinary
B-module maps, and proves indecomposability of all five reduced modules.
The old full-S intertwiner formula is not used.

## 1. Reduced actual modules

Retain the exterior T, its nine-dimensional cover S, and the source
U'->X from the cited note. Write I=rad T, N=ker(S->T), and

```text
A=ann_N K'=K_old direct_sum X_root direct_sum X_s direct_sum X_t,
M=Hom_T(X,A), B=R semidirect M.
```

The universal balanced module is U'_first direct_sum U'_second, with
evaluation from the second copy into the first. The five original
coefficient modules are C_i=S/rad(S)^i, i=1,...,4, and C_5=T.
Let U_i=C_i tensor_S U' and X_i=C_i tensor_S X.

The supplied actual B-splitting removes second-copy buffers
P2^(b_i), where b=(1,3,3,3,3). Write

```text
U_i=O_i direct_sum P2^(b_i),
F_i=U_i(first) direct_sum O_i(second)
```

for the reduced module. Here O_i is the old-U quotient, with no buffer
summands. Let K_i^o=ker(O_i->X_i). Its action image is the same A_i as
before the splitting. The exact supplied formulas become

```text
F_i M=A_i in the first copy,
ann_M F_i=U_i direct_sum K_i^o,
F_i/F_iM=(X_i direct_sum S2^(b_i)) direct_sum O_i.  (1)
```

The image dimensions are (29,78,93,95,90). The ordinary dimensions of
F_i are (56,144,178,182,172).

## 2. The image defects in effective T coordinates

Put L=span{ell1,ell2,ell3,m1,m2}, the five directed terminal relations,
and L_s=span{m1,m2}=I L. The effective coefficient modules acting on
X and A are

```text
Q_i=C_i tensor_S T:
Q_1=T/I, Q_2=T/I^2, Q_3=Q_4=Q_5=T.
```

The actual images A_i are quotients of Q_i tensor_T A. Their kernels
Delta_i are

```text
Delta_1=0,
Delta_2=L/(L intersection I^2 A),
Delta_3=L_s,
Delta_4=0,
Delta_5=L,                                       (2)
```

of dimensions (0,3,2,0,5). In the second line L intersection I^2 A=L_s.

To see the intersections directly, the five subspaces removed from U'
are

```text
R_1=I U direct_sum P2_s direct_sum P2_t,
R_2=I^2 U+L,
R_3=L_s,
R_4=0,
R_5=L.
```

The old left-T splitting gives K_old intersection I^r U=I^r K_old.
The buffer part of A has left module (T/I^2) tensor_k X. Thus
A intersection R_1=I A and A intersection R_2=I^2 A+L; the other
intersections are displayed already. Finally C*,D* are independent
free-T kernel directions and

```text
ell1=xC*, ell2=yC*+xD*, ell3=yD*,
m1=xy C*, m2=xy D*.
```

Their degree-one classes are independent modulo I^2 A, while m1,m2
belong to I^2 A. This proves (2).

## 3. Classification of the evaluation intertwiners

An ordinary B-map F_i->F_j induces a pair

```text
a:A_i->A_j,
d:X_i->X_j,
```

commuting with every evaluation operator induced by theta in Hom_T(X,A).
Such operator pairs are exactly the maps

```text
h in Hom_T(Q_i,Q_j)
such that (h tensor A)(Delta_i) is contained in Delta_j.         (3)
```

Here and below T maps between Q_i are maps of right T-modules.
The map d is h tensor X, and a is the induced quotient of h tensor A.

For the proof, use the supplied split test map phi0:X->A. For every
gamma in End_T(X), the map phi0 gamma is another evaluation operator.
Commutation with phi0 and phi0 gamma, together with injectivity of
the target base change of phi0, implies

```text
d (Q_i tensor gamma)=(Q_j tensor gamma) d.
```

Since X as a left-T module contains T as a direct summand, this
forces d=h tensor X for a unique right-T map h:Q_i->Q_j. Explicitly,
the projection onto the T summand recovers h; commutation with its
endomorphisms makes h right-T-linear; maps from that T summand to
every element of X then determine d on all tensors. No projectivity
of the other summand I of X is needed.

Every element of A is the value of a T-linear map T->A, extended by
zero on the other summands of X. Commutation with these evaluations
therefore forces a on all their images to be h tensor A. These images
span A_i. It descends precisely under the condition in (3), proving
both necessity and sufficiency at the level of operator pairs.

Using the exterior algebra and (2), the operator-Hom dimensions are

```text
H_op=[[1,2,1,1,1],
      [1,3,3,1,3],
      [1,3,4,3,4],
      [1,3,4,4,4],
      [1,3,3,1,4]].                              (4)
```

Here is the full rule behind the counts. Write a right-T map as left
multiplication by t in the target quotient. The usual annihilator
condition defines Hom_T(T/I^p,T/I^q). A source leaf space L imposes
tL contained in the target removed leaf space; a source L_s imposes
the analogous condition on L_s. In the target indexed 3 the removed
space is L_s, so a source L requires t in I. In target 4 the removed
space is zero, so L requires t in I^2, and L_s requires t in I.
Targets 1,2,5 impose no additional leaf restriction. These conditions
give every entry of (4). The diagonal operator rings are

```text
T/I, T/I^2, T, T, T,
```

all local with residue Q.

## 4. Every operator pair has an actual B-linear lift

Define an auxiliary left T action on the ordinary R-module U'. On old
U use its strict T action. On the three buffer copies use T/I^2 on
the index: x sends the root to the s buffer, y sends it to the t
buffer, and both kill the two latter buffers. In particular this
auxiliary action has zero leaf maps. It commutes with R.

On A this auxiliary T action agrees with its actual T action: buffer
radicals are killed by all leaf maps. It also agrees with the action
on X. Hence every auxiliary T operator acting simultaneously on the
two copies of U' commutes with all evaluations theta:X->A.

All R_i of Section 2 are auxiliary T-submodules. If Q_i=T/I^p and
Q_j=T/I^q, the condition tI^p contained in I^q handles the I^p U
and buffer-index portions of R_i. Condition (3) handles precisely
the remaining leaf part. Therefore it is equivalent to

```text
t R_i contained in R_j
```

for the auxiliary action, together with the indicated coefficient
annihilator condition. Left multiplication by t consequently induces
an actual map on the first U_i and on the second old quotient O_i,
and their direct sum is B-linear. It realizes exactly the pair in (3).

Changing t by I^q does not change this map, because the target U_j
is annihilated by the auxiliary I^q action. Composition is ordinary
multiplication of the representing t's. Thus these lifts give an
actual functorial section of the operator category, not merely an
existence of individual lifts.

This construction is different from descending original S coefficient
maps. For example an operator from Q_1 to Q_4 with value xy has a
lift by this auxiliary action although the corresponding old S-Hom
restriction would miss it.

## 5. The exact remaining Hom spaces

The zero-operator maps kill A_i and have image in ann_M F_j.
Conversely every R-map between the quotient and annihilator in (1)
is B-linear. Together with the section just constructed, this gives
the exact vector-space decomposition

```text
Hom_B(F_i,F_j)
 = H_op(i,j)
   direct_sum Hom_R(X_i direct_sum S2^(b_i) direct_sum O_i,
                    U_j direct_sum K_j^o).        (5)
```

In (5), H_op(i,j) denotes the actual operator space in (3), not just
the integer in (4). Formula (5) is a usable ordinary Hom problem for
the specified modules. Its correction term contains O_i and K_j^o,
which are generally nonprojective; it is not the old projective-source
correction formula.

For any inflated ordinary target Y there are also exact identifications

```text
Hom_B(F_i,Y)=Hom_R(X_i direct_sum S2^(b_i) direct_sum O_i,Y),
Hom_B(Y,F_i)=Hom_R(Y,U_i direct_sum K_i^o).          (6)
```

These supply the remaining old-projective and inflated-image borders.
No Cartan determinant is inferred before evaluating the actual
ordinary Hom spaces in (5),(6).

## 6. Nilpotence after the visible projectives are removed

The kernel K_i^o is contained in rad_R O_i. Indeed O_i->X_i induces
an isomorphism on ordinary tops: the generators x,y (and z when it
survives) in the old P0 coordinates give the vertex-0 top, and the
old P1 generator gives its vertex-1 top. The relations removed from
the old U do not create additional top generators.

Every map X_i->U_j has radical image, by the supplied quotient-target
Hom calculation: its images are coefficient rows or radicals of Y
summands. Every map S2->U_j also has radical image. The displayed
U_j summands are P1,P2,Y,Axy,Z0 and P0 copies; none has an S2 direct
summand. For Axy,Z0,Y this follows already from their tops at vertex 0,
and the old projectives are indecomposable nonsimple modules.

A zero-operator correction, viewed on the ordinary R-top of
F_i=U_i direct_sum O_i, therefore has block form

```text
[[0,*],
 [0,0]].
```

The first-to-first block factors through X_i direct_sum S2^(b_i),
so has radical image. Both blocks entering the second target factor
through K_j^o, also radical. Thus any pair of zero-operator corrections
has image in the ordinary radical of the target reduced module.
If ell is a nilpotence bound for rad R, every product of 2ell such
corrections is zero, since all maps are R-linear. Their ideal is
therefore nilpotent in End_B(direct_sum_i F_i).

The diagonal operator rings listed after (4) are local. It follows
that all five F_i are split indecomposable. They are pairwise
nonisomorphic because their dimensions 56,144,178,182,172 are distinct.
Their evaluation images are nonzero, so none is an inflated ordinary
module. In particular no further old R-projective summand remains
after the visible second-buffer P2 splittings.

Consequently, if the same inflated Z is retained, the list

```text
P0,P1,P2,F1,F2,F3,F4,F5,Z
```

is basic with nine objects. Its actual Hom spaces are specified by
(3)--(6). This note establishes basicization and the new operator
comparison; it makes no determinant or global-dimension claim.
