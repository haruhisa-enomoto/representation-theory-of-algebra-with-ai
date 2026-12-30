# All-degree augmentation kernels and exact polarized Ext dimensions

Date: 2026-09-09T07:57:24+09:00
Agent: /root/gsc_n2, with lead audit by /root
Origination: /root posed the augmentation-kernel question;
/root/gsc_n2 found the zero-map and exact-dimension formulas.
/root/gsc_n2/tau_orbit_transport_audit independently checked all base
maps, their exact-sequence proof, and an explicit all-degree comparison.
Status: proved/agent. No connecting bimodule is asserted.

Use the fixed polarized configuration over every field:

```text
m>=5, p=m-2, q=p+1,
B=k[x,y]/(xy,x^p-y^q),   A=B^(tensor m),
Y=B/(x-y),   U_l=B_l tensor (tensor_(s!=l)Y_s),
E_l=rad U_l.
```

Let epsilon_l:U_l->k be the top map. Put

```text
b_n=binom(n+m-2,m-2),
a_n=binom(n+m-3,m-3),
c_0=(2m-3)2^(m-1)=dim U_l.
```

## 1. Base top and socle maps by exact ranks

Write epsilon:Y->k for the top map and kappa:k->Y for the socle
map. The regular sequence xy,x^p-y^q presents the embedding-dimension
two, codimension-two complete intersection B. Its minimal Tate
resolution has rank n+1 in degree n. Thus dim Ext_B^n(k,k)=n+1.

The rank-one resolution of Y alternates x-y and
x^(p-1)+y^(q-1). Both maps act by zero on Y, so

```text
dim Ext_B^n(Y,k)=dim Ext_B^n(k,Y)=1,
Ext_B^n(Y,Y)=Y,    dim_k Y=2.
```

For Ext(k,Y), use B's symmetry, the module self-duality D Y=Y, and
the same rank-one resolution to calculate Tor(k,Y). This is valid
in every degree and characteristic.

Apply Hom_B(k,-) to 0->k->Y->k->0. Let r_n be the rank of its
connecting map Ext_B^n(k,k)->Ext_B^(n+1)(k,k), and put r_(-1)=0.
The exact segment through the one-dimensional Ext_B^n(k,Y) gives

```text
r_n+r_(n-1)=2n+1.
```

Starting with r_0=1, induction gives r_n=n+1. Hence target epsilon

```text
Ext_B^n(k,Y) -> Ext_B^n(k,k)
```

is zero in every degree. Applying Hom_B(-,k) to the same sequence
gives the identical rank recurrence on the other Yoneda side, and
therefore source epsilon

```text
Ext_B^n(k,k) -> Ext_B^n(Y,k)
```

is onto in every degree.

Finally apply Hom_B(-,Y). The exact segment with dimensions 1,2,1
forces source epsilon Ext_B^n(k,Y)->Ext_B^n(Y,Y) to be injective.
Its image is the socle of Y: naturality with target epsilon puts
it in the kernel of the quotient Ext_B^n(Y,Y)=Y->Ext_B^n(Y,k)=k,
and both spaces have dimension one.

## 2. The global augmentation maps from E_h are identically zero

Kunneth shows that source epsilon_h gives a surjection

```text
Ext_A^n(k,k) -> Ext_A^n(U_h,k)       for every n>=0.   (1)
```

In the hth tensor factor only degree zero survives, with an isomorphism
Hom_B(k,k)->Hom_B(B,k). Every other factor map is onto by Section 1.

On the other hand target epsilon_l gives the zero map

```text
Ext_A^n(k,U_l) -> Ext_A^n(k,k)       for every n>=0.   (2)
```

The lth tensor factor is Hom_B(k,B), because B is injective. Its
socle map is killed by B->k, so every Kunneth summand maps to zero.

Compare the source long exact sequences of
0->E_h->U_h->k->0 with targets U_l and k. Equation (1) makes
Ext_A^n(U_h,k)->Ext_A^n(E_h,k) zero. By (2), the image of
Ext_A^n(E_h,U_l) has zero following connecting class and therefore
lies in that zero image. Consequently

```text
Ext_A^n(E_h,U_l) -> Ext_A^n(E_h,k) is ZERO
                             for all h,l and n>=0.  (3)
```

In particular every class of Ext_A^1(E_h,U_l) lifts through the
inclusion E_l->U_l: the kernel asked for is the whole group.
For every n>=1, every actual map Omega^n E_h->U_l from the
minimal nth syzygy has image in E_l. Indeed its composite to k
represents its Ext^n class, and boundaries into k vanish because
Omega^n E_h lies in rad P_(n-1). At n=0 the same image assertion
follows directly from the zero Hom map in (3). Thus all minimal
syzygy levels, including E_h itself, have this actual image property.

## 3. Exact dimensions of the full kernels

Let beta_n:Ext_A^n(k,U_l)->Ext_A^n(U_h,U_l) be source epsilon_h.
The base maps and Kunneth give

```text
rank beta_n=b_n       if h=l,
rank beta_n=a_n       if h!=l.                        (4)
```

For h=l all factors are injective on the corresponding source Ext,
and each component lands on socle coefficients. For h!=l, the hth
degree must be zero because the target source factor there is B;
surviving degree allocations run over the remaining m-2 factors,
and every surviving factor map is injective. This gives a_n.

The source long exact sequence gives, including n=0,

```text
0 -> coker beta_n -> Ext_A^n(E_h,U_l)
  -> ker beta_(n+1) -> 0.
```

The known Kunneth dimensions are c_0 b_n in the self case and
2^m a_n in the cross case. Hence

```text
dim Ext_A^n(E_l,U_l)=(c_0-1)b_n,
dim Ext_A^n(E_h,U_l)
 =b_n+(2^m-1)a_n                  if h!=l, n>=0.      (5)
```

Here b_(n+1)-a_(n+1)=b_n by Pascal. In degree zero, the two
Hom dimensions are c_0-1 and 2^m. The degree-one full kernels
consequently have dimensions

```text
(c_0-1)(m-1)                 if h=l,
2^m(m-2)+1                  if h!=l.
```

At m=5 these equal 444 and 97. The formulas are exact over every
field. In the self case, restriction has precisely soc(U_l) in
each kernel component, giving the more detailed identification

```text
Ext_A^n(E_l,U_l)=(U_l/soc U_l)^(b_n),    n>=0.        (6)
```

There is therefore no vanishing or lower-complexity obstruction in
the augmentation kernel itself. These results alone do not imply
that any particular lifted maps satisfy the exact common-column
identities, nor that their omitted cokernels or first Tor groups can
be repaired. The noncoordinate correction maps and their rank tests
belong to the separate construction-agent analysis.

## Canonical implications

The entire augmentation kernel is available for lifted maps; it is not
a vanishing or low-complexity boundary. This proves claim 99. The
[explicit noncoordinate maps](2026-09-09-080610-noncoordinate-colour-maps-and-the-complementary-target-obstruction.md)
show that every scalar combination in the specified correction family
fails the common-column identities at complementary targets. The
[several-direction construction](2026-09-09-080610-exact-colour-ext-complexes-from-second-order-deformations.md)
addresses that further compatibility question separately.
No algebra computation or data output was used.
