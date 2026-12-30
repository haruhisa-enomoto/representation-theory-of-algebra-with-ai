# The remaining kernel after adjoining the common quotient Q

Date: 2026-10-24T15:47:42+09:00
Agent: `/root/graded_realization`
Status: `proved/agent`, every field, not independently audited or
owner-checked. No computation is used. The global dimension of the
fifteen-object endomorphism algebra remains open.

This note gives an explicit presentation of the remaining second
kernel after the two returned copies of Q become projective. Its
constructing inputs are the exact decomposition in
[`2026-10-24-154041-absorbing-all-five-simple-summands-reveals-a-quotient-recurrence.md`](2026-10-24-154041-absorbing-all-five-simple-summands-reveals-a-quotient-recurrence.md), the full approximation
maps of `/root/field_reductions` in
[`2026-10-24-154041-three-relation-graphs-have-an-exact-nine-map-correction.md`](2026-10-24-154041-three-relation-graphs-have-an-exact-nine-map-correction.md) and
[`2026-10-24-154742-the-quotient-adjunction-adds-no-new-approximation-defect.md`](2026-10-24-154742-the-quotient-adjunction-adds-no-new-approximation-defect.md), and the
Q-simple radical cover of `/root/geometric_orientation` in
[`2026-10-24-154742-adjoining-the-returned-quotient-preserves-negative-unimodularity.md`](2026-10-24-154742-adjoining-the-returned-quotient-preserves-negative-unimodularity.md). Those inputs are
used with their stated provenance, without an independent audit.

## 1. Modules and conventions

All modules in the presentations below are right modules over the
original ten-object algebra Lambda. Write

```text
P=Pi_(P2),    E=Pi_(E3),    Xhat=H_old(rad_R P2),
S=H_old(S2),  pi2:P -> S,   ker pi2=Xhat.
```

The monomorphism b0:P -> E is the plain q0 buffer inclusion. The
three graph monomorphisms g_u,g_c,g_d:P -> E send e2 to

```text
q0+xac,     q0+c^(V,0),     q0+d^(V,0),
```

respectively. They agree with b0 on Xhat. Put

```text
Delta_i=coker g_i,          Q=E/b0(Xhat).
```

Let M14 be the nine retained Lambda-projectives together with
D1,D2,Delta_u,Delta_c,Delta_d, and put

```text
M15=M14 direct_sum Q,
Gamma15=End_Lambda(M15),    J15=Hom_Lambda(M15,-),
N15=J15(S),                L2=Xhat/i2(Pi_Z).
```

J15 takes values in right Gamma15-modules by precomposition.
The constructing Hom calculation cited above proves that Gamma15
is basic, has fifteen simple modules and dimension 14611, and has
Cartan determinant -1. These numerical conclusions do not determine
its global dimension.

## 2. The five split coordinates before the joint correction

Let K be the original kernel from E3 direct_sum Z -> X, after
applying H_old. The earlier D2 correction has kernel

```text
K0=(K direct_sum P)/im(h_z,i2).
```

The exact inventory gives split sections

```text
s_U,s_c0,s_d0,s_c1,s_d1:S -> K0
```

and retractions p_U,p_c0,p_d0,p_c1,p_d1, with
p_i s_j=delta_ij identity. The U section is represented by
(xac,-ba') in E3 direct_sum Z. The c and d sections use the
indicated element in V-degree zero or one. Define

```text
R0=ker(p_U,p_c0,p_d0,p_c1,p_d1),
Khat=ker(p_c1,p_d1)
    =s_U(S) direct_sum s_c0(S) direct_sum s_d0(S) direct_sum R0.
```

Thus K0=s_c1(S) direct_sum s_d1(S) direct_sum Khat.

The following maps P -> K0 have already been constructed:

```text
h_q : e2 |-> q0,
h_t : e2 |-> yac=xad,
h_s = s_U pi2.
```

Here h_q and h_t land in R0. Their values have zero Z coordinate.
The maps h_q and h_t are actual maps into the earlier pullback
kernel, followed by its injection into K0. In particular, no
choice of a vector-space lift is used in the presentation below.

## 3. The exact seven-column presentation

Define maps b_j:P -> Khat and labels i_j by the following table.

| j | b_j | i_j |
|---|---|---|
| 1 | h_q+s_U pi2 | u |
| 2 | h_t | u |
| 3 | h_q+s_c0 pi2 | c |
| 4 | s_U pi2 | c |
| 5 | h_q+s_d0 pi2 | d |
| 6 | s_U pi2 | d |
| 7 | h_t | d |

Let d:P^7 -> Khat direct_sum E^7 be the Lambda-map

```text
d(u1,...,u7)
 = (sum_j b_j(uj),
    g_u(u1),g_u(u2),g_c(u3),g_c(u4),
    g_d(u5),g_d(u6),g_d(u7)).
```

This fixes the relation-sign convention: both displayed entries
of each graph relation have the same sign. Changing the sign of
an auxiliary E coordinate gives the equivalent opposite convention.
Every g_i is monic. Looking at the seven separate E coordinates
therefore proves that d is monic. Define Remainder by the actual
Lambda-module exact sequence

```text
0 -> P^7 --d--> Khat direct_sum E^7
  -> Remainder -> 0.                              (1)
```

This is the explicit complement in

```text
Kjoint = Q^2 direct_sum Remainder.                 (2)
```

To see (2), start from the nine-column joint correction of K0.
Its two omitted columns are

```text
(s_c1 pi2,g_c),       (s_d1 pi2,g_d).
```

No other column has a component in s_c1(S) or s_d1(S). Hence
these two relation blocks split from the other seven. Each block
has the form

```text
(S direct_sum E)/im(pi2,g_i).
```

It is isomorphic to Q: send the class of (s,e) to the class of
e-g_i(u), where pi2(u)=s. Replacing u by u+x with x in Xhat
changes the value by b0(x), so this map is well-defined. It is
surjective, and its kernel is exactly the displayed graph image.
The remaining seven blocks are precisely (1).

Equation (1) is an exact presentation in mod Lambda. Applying
J15 to (1) has not been proved right exact. In particular it is
not, by itself, a Gamma15-projective resolution of J15(Remainder).
Moreover Khat is not asserted to lie in add(M15).

## 4. The second kernel over the fifteen-object algebra

The actual joint approximation of L2 has source

```text
Qtot=E direct_sum D2 direct_sum Delta_u^2
     direct_sum Delta_c^3 direct_sum Delta_d^4.
```

The Q-source lifting theorem proves that the same map Qtot -> L2
is still a right add(M15)-approximation, with kernel Kjoint.
It proves this using explicit factorizations of every Q -> L2
map, rather than a vanishing assumption about Ext^1(Q,Kjoint).
Also Hom(Q,S)=0, so D2 -> S remains a right approximation with
kernel L2. Consequently there is an exact ordinary projective
prefix

```text
0 -> J15(Kjoint) -> J15(Qtot)
  -> J15(D2) -> N15 -> 0.                         (3)
```

By (2), its second kernel is

```text
J15(Kjoint)=J15(Q)^2 direct_sum J15(Remainder).
```

The two copies of J15(Q) are projective because Q is now a
summand of M15. Thus, with syzygies understood modulo projective
summands,

```text
Omega N15    = J15(L2),
Omega^2 N15  = J15(Remainder).                     (4)
```

The equalities in (4) are stable equalities; (3) specifies the
actual, possibly nonminimal projective prefix. The former return
through Q^2 proves no infinite tail after this adjunction.
Conversely, making those two summands projective does not settle
the projective dimension of the remaining summand in (4).

## 5. The new Q-simple has the same unresolved dependency

Let s_Q be the simple top of the Gamma15-projective J15(Q).
The constructing Q-Hom theorem proves

```text
End_Lambda(Q)/[add(M14)]=k.
```

More precisely, every radical endomorphism of Q factors through
E: lift it to an endomorphism of E with zero constant scalar,
which kills b0(Xhat), and then descend that lift to Q -> E.
Thus the previously constructed map

```text
E direct_sum D2 -> Q
```

is a radical right add(M15)-approximation. Its actual kernel is
P direct_sum L2. Applying J15 gives the exact prefix

```text
0 -> J15(P direct_sum L2)
  -> J15(E direct_sum D2) -> J15(Q) -> s_Q -> 0.   (5)
```

Since J15(P) is projective, (4)--(5) give the stable dependency

```text
Omega^2 s_Q = J15(L2) = Omega N15.                (6)
```

This links the new simple to the same unresolved module. It does
not supply a recurrence forcing infinite projective dimension,
and it does not prove that either side has finite projective
dimension.

## 6. Exact boundary of the construction

The next unresolved object is J15(Remainder), with Remainder
specified by the seven maps in (1). A resolution argument must
construct further right add(M15)-approximations, or establish a
new structural obstruction, for this actual module. Neither
right exactness of J15 on (1), finite resolution closure, nor a
new split survivor is asserted here. No additional source module
is adjoined in this note.

The completed conclusions are the presentation (1), the actual
decomposition (2), the projective prefix (3), and the Q-simple
prefix (5). The fifteen-object algebra has determinant -1, but
finite global dimension and infinite global dimension are both
unsettled at this stage.
