# The active inclusion has a full quotient prefix

Date: 2026-10-25T05:13:28+09:00
Agent: /root/geometric_orientation
Status: `proved/agent` over Q; not independently audited or owner-checked.
The parent constructed the active inclusion and its ordinary quotient.
This note constructs the quotient relations and the missing sourcewise
lifts. It does not infer finite global dimension from this prefix.

The supplied source is recorded in
`2026-10-25-050752-sharing-the-old-action-splits-an-attached-row-and-gives-an-active-inclusion.md`.
The ordinary B_b and V coordinates and their Hom conventions are in
`2026-10-25-050651-a-second-first-quotient-gives-a-complete-seven-object-negative-unit.md`.
The remaining shared-source basicization and Cartan calculation belong
to `/root/field_reductions`, in the companion
`2026-10-25-051328-the-shared-action-has-an-actual-eight-object-basic-cartan-obstruction.md`.

## 1. Exact scope and the active map

Use the fixed repaired R and its coefficient algebra T. Let f be the
augmentation idempotent, h the specified terminal element, and put
s=dim fT=297. Thus fx=xf=xh=hf=h^2=0, fy=z is nonzero, and h has a
single nonaugmentation right spectral column for x. In particular
hx is nonzero. Write J_f=(fT,fT,fT) and J_rest=J_(1-f).

The ordinary module B_b has coefficient row J=(T,T,T), vertex-one
vectors a,b, and terminal vectors aa',ac,ad,ba',s_N. Its altered
products are

```text
bc=J2(1),       bd=J2(y)+s_N.
```

The module V has no a at vertex one, retains aa',ac,ad,ba', and has
two simple vectors t_N,s_N, with

```text
bc=J2(1)+t_N,       bd=J2(y)+s_N.
```

The supplied split projection V->A, where A=J_f+kc+kd, gives
V=A+V'. The exact complement has row J_rest and the vectors

```text
b*=b-f_1,       B*=ba'-f_2,       a*=aa'-ac,
t*=t_N+f_2,       s_N,
b*c=J2(1-f)+t*,       b*d=J2((1-f)y)+s_N.             (1)
```

Put T'=V'/ks_N. Let D=J_g^n for any n>=1, where
J_g=(gT,gT,gT) is the full row of the new one-point projective.
The same evaluation ideal

```text
M=Hom_k(D,S2),       B=R semidirect M
```

acts on E1=B_b+D and E2'=V'+D, into the named s_N line in both
modules. Let

```text
G=R+Z+S2+A+E1+E2',       H=Hom_B(G,-).                (2)
```

No indecomposability of E2' is needed for the prefix below. It is an
actual retained object, so H(E2') is projective whether or not it
requires further basic decomposition.

The ordinary map j:V'->B_b is the restriction of the map V->B_b
which kills t_N and includes all other coordinates. In the coordinates
(1), it is

```text
J_rest -> J_rest,
b* -> b-f_1,       B* -> ba'-f_2,
a* -> aa'-ac,      t* -> f_2,      s_N -> s_N.         (3)
```

These images are independent over the coefficient row in their
specified vertices, so j is monic. It preserves s_N. Hence

```text
tau:E2'->E1,       tau(v,d)=(j(v),d)                  (4)
```

is a B-monomorphism with a nonzero action operator, namely id_D.
Its cokernel Y is inflated because its image contains the second
D coordinate and the entire common action image s_N.

## 2. The literal quotient Y

In B_b/j(V'), the row J_rest vanishes, b=f_1, ba'=f_2=0,
aa'=ac, and s_N=0. Thus Y has the following exact coordinates:

```text
Y_0=fT,
Y_1=fT + k a_Y,
Y_2=(fT/kf) + k u_Y + k w_Y.                         (5)
```

The coefficient row has a the identity from vertex zero to one,
a' the quotient fT->fT/kf, and c,d given by right x,y followed
by that quotient. The additional products are

```text
a_Y a'=u_Y,       a_Y c=u_Y,       a_Y d=w_Y,
a_Y J_1j(t)=ft in the corresponding row of (5),
u_Y J_2j(t)=ft,       w_Y J_2j(t)=ht,                 (6)
```

with the terminal row understood modulo kf. These are the inherited
R-products, so associativity follows from the literal quotient (3).
In particular dimvec Y=(s,s+1,s+1).

There is an ordinary cyclic presentation

```text
P1 -> Y,       e1 -> a_Y,
ker=J_rest + k f_2 + k(c-a').                        (7)
```

The coefficient action of c-a' is -(1-f), so its generated module
is B_e=J_rest+k(c-a'), and kf_2 is a separate simple summand of
the kernel. More explicitly, the map P2->B_e sending its head to
a'-c has kernel fX; hence (7) also supplies the ordinary sequences

```text
0 -> B_e+S2_f -> P1 -> Y -> 0,
0 -> fX -> P2 -> B_e -> 0.                           (8)
```

No relative fullness is claimed for the two maps in (8). The full
relative cover constructed below is instead E1->Y.

## 3. Inflated retained-source lifts

Write p:E1->Y for the quotient in (4). Its restriction to B_b is
an ordinary epimorphism. Every map P_i->Y therefore lifts through
B_b and hence through p as a B-map.

A Z map into Y has its vertex-one value in the coefficient row:
the coefficient action of a_Y is nonzero. If its value is r in fT,
the two terminal equations give

```text
rx in kf,       ry in kf.
```

Right multiplication by x has no nonzero f-column image, so the
first condition gives rx=0 and r in fTf=kf. The second condition
then forces r=0, since fy=z is nonzero and outside kf. Thus

```text
Hom_R(Z,Y)=0.                                        (9)
```

Every S2 map into Y has image in fT/kf. Indeed a combination of
u_Y,w_Y has coefficient multiplier alpha f+beta h, which vanishes
only if both scalars vanish. These coefficient-terminal values lift
through the coefficient row of B_b. This proves fullness on S2.

For maps A->Y, the image of the coefficient row is a scalar multiple
of the quotient J_f->(fT,fT,fT/kf). One can derive this directly from
the c head: if c maps to alpha u_Y+beta w_Y plus a terminal
coefficient, its coefficient products would send ft to
(alpha f+beta h)t. The same source element represented with t=f
forces beta=0, because hf=0. The d relation then forces d to map
to alpha w_Y plus a terminal coefficient. Thus every map A->Y is
the sum of

```text
alpha times [J_f -> its quotient row, c->u_Y, d->w_Y]
```

and two arbitrary coefficient-terminal maps on c,d. The displayed
map lifts along the actual section A->B_b with c->ac and d->ad.
The two corrections lift as coefficient-terminal maps as well.
Hence p is full on all inflated summands of (2).

## 4. The first evaluator lifts

Since Y is inflated,

```text
Hom_B(E1,Y)=Hom_R(R0+D,Y).                            (10)
```

First consider R0->Y. Write the images of the a,b generators of
R0 as alpha a_Y+r and beta a_Y+v, with r,v in fT. Their coefficient
equation gives beta f=alpha fx=0, so beta=0. The c equation gives
vx in kf, whence v in kf. The d equation then fixes v=alpha f.
Consequently every map is

```text
a -> alpha a_Y+r,       b -> alpha f_1,
alpha in k,       r in fT.                           (11)
```

The alpha part is the quotient B_b->Y applied to the first projection
of E1. The r part lifts through the actual coefficient map
R0->B_b given by a->J1(r), b->0. Thus every map in the first summand
of (10) lifts to an endomorphism of E1 followed by p.

For the second summand we use the exact J_g coordinates. Write
gT=kg+kzeta, with

```text
gx=lambda_g g,       zeta x=zeta y=0,       gy=zeta,
lambda_g !=0,       fTg=0.
```

In a map J_g->Y, the vertex-zero and vertex-one maps agree and take
values in fT; their vertex-two map is the quotient modulo kf.
Let r and v be their values at g,zeta. The c,d equations give

```text
lambda_g r-rx in kf,       vx in kf,
v-ry in kf,               vy in kf.
```

The last-column argument from Section 3 gives v=0. Then ry=0.
There is no right x-eigenspace of eigenvalue lambda_g in fT, since
that unique primitive column is g and fTg=0. Therefore the first
equation forces r in kf, and ry=0 forces r=0. This proves

```text
Hom_R(J_g,Y)=0,       Hom_R(D,Y)=0.                   (12)
```

Thus (11) proves fullness on E1. The quotient at vertex two in Y
is the reason for spelling out (12); a bare full-row Hom_T formula
would not by itself justify it.

## 5. The second evaluator lifts

The shared evaluation image of E2' is also S2_s, so

```text
Hom_B(E2',Y)=Hom_R(T'+D,Y).                           (13)
```

The D part vanishes by (12). We now solve the T' part directly.
Suppose b* maps to alpha a_Y+r. The coefficient row of T' is
generated by the coefficient products of a*, whose multiplier is
1-f. If a* has directed image beta u_Y+gamma w_Y, its row map
must send (1-f)t to (beta f+gamma h)t. Setting t=f forces beta=0.
The coefficient products of b*, whose multiplier is x, then give

```text
alpha f=gamma h x.
```

Their right spectral columns are different, and hx is nonzero.
Hence alpha=gamma=0 and the entire coefficient-row map is zero.
The complete remaining maps therefore have the form

```text
J_rest -> 0,
b* -> r in fT,
B* -> r mod kf,
a* -> an arbitrary v mod kf in fT/kf,
t* -> rx mod kf,
ry=0.                                                (14)
```

Indeed the c relation in (1) fixes the t* image, and the d relation
gives ry in kf. Its augmentation is zero, so this is exactly ry=0.
There are no further constraints on v.

Each map (14) has a literal coefficient lift T'->B_b: use r and
any representative v in the coefficient row of B_b, send t* to rx,
and kill J_rest. The equations bc and bd for this lift are precisely
rx and ry=0. Composing E2'->T' with that lift gives a B-map into
the annihilator B_b of E1. Its composite with p is the original map.
This proves fullness on E2'. It does not discard the active cross
operator tau: rather, tau itself is the kernel map and has p tau=0.

## 6. The full relative prefix

Sections 3--5 prove that the actual sequence

```text
0 -> E2' --tau--> E1 --p--> Y -> 0                    (15)
```

is exact after applying H from (2). In particular

```text
0 -> H(E2') -> H(E1) -> H(Y) -> 0                     (16)
```

is a projective presentation with projective kernel. It uses the
nonzero D-identity operator in (4); the independent-channel
annihilator argument is not being applied to it.

The source E1 is split indecomposable by its supplied first-quotient
proof. The nonzero map p from this indecomposable object is right
minimal: if p a=p and a were radical, its nilpotence would imply
p=p a^N=0. Therefore H(p) is a projective cover. The object E2'
is nonzero and retained, so H(E2') is a nonzero projective. It follows
that

```text
pd H(Y)=1.                                           (17)
```

This assertion does not depend on whether E2' is indecomposable;
that question is addressed separately in the basic Cartan calculation.
Nor does (17) assert that the endomorphism algebra of G has finite
global dimension. It is one explicit finite relative prefix in the
changed shared-action category.

For a general nonzero second domain D, the same argument applies if
every D->Y map lifts along B_b->Y. Equation (12) establishes the
needed condition for all D=J_g^n. No arbitrary-D lifting assertion
is made here.

Source provenance: frozen scratch SHA256 `45a01a6fe22fc217007ed290feef0a7266fdba41fed4a27f825e8de83d95b718` before date and reference normalization.
