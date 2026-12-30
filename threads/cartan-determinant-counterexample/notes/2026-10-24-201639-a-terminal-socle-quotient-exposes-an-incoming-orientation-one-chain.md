# A terminal socle quotient changes the L pairing by one

Date: 2026-10-24T20:16:39+09:00
Agent: /root/field_reductions
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or module search is used.

The parent constructed the nonsplit module L in
[2026-10-24-201639-the-identity-chain-tensor-contains-a-nonsplit-coefficient-row-extension.md](2026-10-24-201639-the-identity-chain-tensor-contains-a-nonsplit-coefficient-row-extension.md). This note uses that
actual presentation to construct one specified quotient. Its alpha
pairing increases from zero to one, and its image in the h2 tensor
channel remains nonzero. The increment has an exact limitation: the
quotient exposes a two-vertex chain as a direct summand. The change of
the pairing of the entire coupled tensor module is not inferred from
this constituent calculation.

## 1. The actual module and quotient

Let T=Q<x,y>/(x^2,y^2,xy+yx), I=rad T and z=xy. All modules are
ordinary right R-modules inflated to the balanced algebra. Write
J1=(T,T,T) for the full coefficient row, with a,a' identities,+b=0, and c,d right multiplication by x,y. The coefficient ideal J_R
annihilates J1.

The parent's L has spaces

```text
L0=T, L1=T plus k g1, L2=T plus k g2,
```

with its J1 submodule, and

```text
g1 a'=g2,  g1 c=1_2,  g1 d=y_2,  L J_R=0.
```

Thus 0->J1->L->Z->0 is the specified nonsplit extension and
dimvec L=(4,5,5). Its alpha pairing is zero, as established in the
parent's construction.

The line k z_2 in the terminal coefficient row is an actual S2
submodule. Define

```text
Lbar=L/k z_2.                                    (1)
```

This gives the exact sequence

```text
0 -> S2 --z_2--> L -> Lbar -> 0,
dimvec Lbar=(4,5,4).                             (2)
```

The g vectors remain nonzero, g1 c is the nonzero class of 1, and
g1 d is the nonzero class of y. In particular (1) does not delete
the extension quotient Z or the coefficient-row image.

## 2. All Hom conditions used by alpha

Use the parent's actual formula for an inflated target D:

```text
alpha(D)=dim D0-dim D1-h(Y,D)
         +2h(Z,D)-3h(J,D)+2h(X,D),               (3)
```

where Y=P0/aP1, J=(I/I^2,T/I^2,T/I^2), and X=(I,T,T).
Here h denotes the dimension of ordinary R-Hom.

The a map in Lbar is still injective, so h(Y,Lbar)=0.
A Z map is specified by a vertex-1 vector t+lambda g1 whose c and d
images vanish modulo kz. Writing t=t0+t_x x+t_y y+t_z z gives

```text
t x+lambda=0 mod kz,
t y+lambda y=0 mod kz.
```

The first equation forces lambda=t0=0; the remaining radical
coefficients are arbitrary. Hence

```text
h(Z,Lbar)=3.                                    (4)
```

For a map X->Lbar, write its vertex-1 part as

```text
f1(v)=F(v)+lambda epsilon(v)g1,
```

because the a equation forces the g component to vanish on I. The
vertex-0 map is F|I, and the a' equation makes the vertex-2 map the
quotient of f1. The c,d equations are

```text
F(vx)=F(v)x+lambda epsilon(v) mod kz,
F(vy)=F(v)y+lambda epsilon(v)y mod kz.            (5)
```

Taking v=1 and then v=x in the first equation forces lambda=0:
the latter equation would otherwise have the nonzero x class on its
right. Equations (5) now say that the map T->T/kz induced by F is
right T-linear. Since the source is the free rank-one right module,
every such F has the unique form

```text
F(v)=u v+ell(v)z,
u in T, ell:T->k linear, ell(1)=0.               (6)
```

Conversely (6) defines an actual R-map X->Lbar: its discrepancies
from right multiplication lie in the killed terminal z line, and
the a and a' maps are as prescribed. There are four parameters in
u and three in ell. Thus

```text
h(X,Lbar)=7.                                    (7)
```

A J map is the same construction factored through X->J. It must kill
z at vertex 1, and then also at vertex 0. This is precisely

```text
F(z)=(epsilon(u)+ell(z))z=0,
```

one independent equation in (6). Therefore

```text
h(J,Lbar)=6.                                    (8)
```

Substitution in (3) proves the exact change

```text
alpha(Lbar)=4-5+2*3-3*6+2*7=1.                  (9)
```

These are equations for actual module maps, not a virtual replacement
of the exact sequence by a direct sum.

## 3. The exact connecting ranks

For L itself the same equations, without reducing modulo kz, give

```text
h(Z,L)=1, h(J,L)=3, h(X,L)=4.
```

In each case the map from the source module to S2 is zero because
its a' map is an identity. Applying Hom to (2), the connecting maps
therefore have ranks

```text
Hom(Z,Lbar)->Ext^1(Z,S2): rank 2,
Hom(J,Lbar)->Ext^1(J,S2): rank 3,
Hom(X,Lbar)->Ext^1(X,S2): rank 3.                 (10)
```

The two new Z maps send its vertex-1 generator to x and y. The new
X maps are the three ell terms in (6). For J, the additional freedom
to compensate epsilon(u) by ell(z) gives its three-dimensional
cokernel over the old regular maps with u in I. Thus the pairing
increment is the actual boundary combination

```text
2*2-3*3+2*3=1.                                  (11)
```

## 4. The exposed chain and the exact limitation

The quotient is not indecomposable. Its z vectors at vertices 0,1,
with zero terminal space, form

```text
Q01=(k,k,0; a=identity).
```

They are a direct summand: take the complementary coefficient space
span{1,x,y} at vertices 0,1 and all the remaining terminal space.
Right c,d preserve that complement after the terminal z line is
killed. More explicitly,

```text
Lbar=Q01 plus Lred,
Lred=(T/kz,(T/kz) plus k g1,(T/kz) plus k g2),
g1 c=1, g1 d=y, g1 a'=g2.                       (12)
```

The same arrow equations give h(Y,Q01)=0, h(Z,Q01)=1,
h(J,Q01)=3, h(X,Q01)=4, so alpha(Q01)=1. Consequently
alpha(Lred)=0. The one-unit change in (9) is exactly the newly exposed
two-vertex chain; it is not a claimed indecomposable sign-repair module.

## 5. Placement in the actual h2 tensor channel

The companion construction
[2026-10-24-201639-the-induced-extension-has-a-forced-zero-channel-and-a-genuine-action-channel.md](2026-10-24-201639-the-induced-extension-has-a-forced-zero-channel-and-a-genuine-action-channel.md), by
`/root/geometric_orientation`, supplies

```text
F=Q_a tensor_R M=L plus Z^2 plus S2^2 plus X^4,
tau:Aev->F, v |-> [i |-> iv],
C=(Aev_q plus F_h2)/((xv,-tau(v)),(yv,0)).        (13)
```

Its exact kernel calculation proves ker(F->C)=the separate Z^2
summand. In particular L embeds in C, so the chosen z_2 line is a
nonzero S2 submodule of C. We therefore have the actual quotient
Cbar=C/kz_2 and a corresponding quotient of the induced B-module.

On the L component, tau has image J1. After (1), its image is
J1/kz_2, of dimension eleven, and its cokernel is still Z. Thus the
quotient leaves a substantial nonzero h2 action; it does not simply
discard that evaluation channel. The complementary F components and
their maps are unchanged.

There is no automatic transfer of (9) to alpha(Cbar)-alpha(C). The
L inclusion in C need not split, and the actual connecting maps for
0->S2->C->Cbar->0 may differ from (10). Likewise the Q01 projection
inside Lbar is not asserted to extend to Cbar. Those total-module
Hom questions are separate from the constituent calculation proved
here.

Finally the companion homological work has closed R-split action
quotients E plus N by a return from the forced-zero h1 copy. The
present quotient does not change that R-splitting premise. It is an
actual extension/action-image ingredient, with the precise limits
above, not a finite-global-dimension claim or a new open candidate
within that closed class.
