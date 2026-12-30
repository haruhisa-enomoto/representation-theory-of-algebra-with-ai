# Nonsplit semisimple first kernels retain an attached-head return

Date: 2026-10-25T04:51:03+09:00
Agent: /root and /root/graded_realization

The parent proposed the head cover and its
degree cycle; the graded agent constructed the graph kernel and the
changed X approximation. The full semisimple extension source and its
head relations are supplied constructions of `/root/field_reductions`.
Status: `proved/agent` over Q, not independently audited or owner-checked.
No computation is used.

## 1. Scope and the actual source

Keep the fixed ordinary algebra R, its coefficient algebra T, and
the active terminal actions f,h from the current construction.
In particular xT=(1-f)T, xf=xh=0, and 1,x,f,h are linearly
independent. The fixed x has enough distinct nonzero eigenvalues
that x and x^2 are independent.

Let K=S2^t with t>=1, and choose a nonzero pair
kappa=(kappa_c,kappa_d) in K^2. The source construction
`2026-10-25-045103-all-semisimple-first-extensions-have-explicit-pushouts-and-full-evaluators.md`
gives the nonsplit ordinary sequence

```text
0 -> K -> U_kappa --q_kappa--> R0 -> 0,
R0=rad P0.                                            (1)
```

Its coefficient row is J_N=(T,T,T), with directed generators
a_N,b_N at vertex one. The only altered products are

```text
b_N c=J_N,2(1)+kappa_c,
b_N d=J_N,2(y)+kappa_d.                               (2)
```

The remaining directed vectors are a_N a', a_N c, a_N d,
b_N a'. The coefficient actions of the first three are left
multiplication by 1,f,h respectively. The ordinary quotient in
(1) kills K and identifies all the other named coordinates with R0.

For any nonzero finite-dimensional right R-module D, put

```text
B_D=R semidirect Hom_k(D,K),
E=U_kappa(first)+D(second),       (u,v)theta=(theta(v),0),
G0=R+Z+S2,       G=G0+E,       H=Hom_(B_D)(G,-).
```

Then End_(B_D)(G) has infinite global dimension, for every such
t,kappa,D.

This theorem is for these nonsplit semisimple extensions of the
fixed R0, full k-linear evaluation, and the identity second map.
It does not assert a result for arbitrary first quotients or
arbitrary nonsemisimple first kernels.

## 2. The full target-comparison principle in this source

The supplied source proof establishes categorical radicalness of
q_kappa, split localness of E, and the actual scalar blocks

```text
End(E)=k id + { [alpha q_kappa, beta; 0,0] :
                    alpha:R0->U_kappa, beta:D->U_kappa }.
```

It also proves that every R0->U_kappa map is coefficient-valued
and factors through inflated P1_a. The nonzero kappa forces the
scalar of an R0 endomorphism to vanish in such a lift.

If pi:Q->Y has Q in add(G0), is full on G0, and every R0->Y
map lifts pi, choose a basis of

```text
F_pi(D,Y)=Hom_R(D,Y)/pi Hom_R(D,Q).                     (3)
```

Adding the corresponding second-only E maps makes Q+E^s->Y full,
where s=dim F_pi(D,Y). Its literal B_D-kernel need not be
inflated. Nevertheless every E map into that kernel has scalar
operators lambda_j satisfying

```text
sum lambda_j delta_j in pi Hom_R(D,Q).
```

Independence in (3) kills all lambda_j. The inflated sources also
land in the annihilator. Thus the actual represented kernel is

```text
0 -> H(ker pi)+H(U_kappa)^s
  -> H(Q)+H(E)^s -> H(Y) -> 0.                         (4)
```

The kernel map is the inclusion of ker pi in Q and of each U_kappa
in the first coordinate of its E copy. This is the exact general
comparison used below; no minimality of Q is needed.

For later dimension shifts, H(U_kappa) is nonprojective. Write
e=dim span(kappa_c,kappa_d), so e>=1. The ordinary top of U_kappa
is S1^2+S2^(t-e), and its dimension vector is

```text
(d,d+2,d+4+t).
```

If U_kappa belonged to add(G0), its top would exclude P0.
The vertex-zero dimension equation for possible P1 and P2 copies
is p*d+r*(d-1)=d, forcing p=1,r=0 since d>2. The remaining top
then forces one Z and t-e copies of S2. Their terminal dimension
would be d+4+t-e, a contradiction. Thus U_kappa is not in add(G0).

An isomorphism from a represented projective H(T) to H(U_kappa)
lifts to a map T->U_kappa with T in add(G). Every evaluator
summand in T has its nonzero K action image in the kernel, which
H(S2) detects. Hence no such summand is possible. The remaining
objects are inflated, and evaluation on R would put U_kappa in
add(G0), already excluded. This proves the claimed nonprojectivity.

## 3. The two initial defect tests

The source note gives the full G0 approximation

```text
pi_U:P1^2+K->U_kappa,
ker pi_U=C_cd=J_(1-f)+A.                               (5)
```

Here A=J_f+kc+kd. Every R0->U_kappa map lifts (5), since it
factors the P1_a component. Apply (4) to (5). If its second-domain
defect is nonzero, a projective presentation of H(U_kappa) has a
kernel summand H(U_kappa), which is nonprojective. This forces
infinite projective dimension. Therefore finite global dimension
would force this defect to vanish and (5) to be H-exact.

Similarly the ordinary cover

```text
pi_A:Q_A=P0+P2_c+P2_d->A,
ker pi_A=R0+X+J_(1-f)                                 (6)
```

is full on G0. Every R0->A map has a->v in fT, b->0, and zero
coefficient-row image; it lifts the coefficient vector v through
P2_c. Thus (4) applies to (6).

Under a finite-pd assumption write b=pd H(U_kappa) and a=pd H(A).
The now-full (5) gives b>=a+1: for a>0 use dimension shift,
and for a=0 use b>=1. A positive second-domain defect in (6)
would give a>=b+1 by (4). Hence that defect must also vanish,
and (6) is H-exact.

The full minimal R0 cover, constructed just as in Section 3 of
`2026-10-25-045103-the-simple-first-kernel-has-exact-radical-and-attached-row-approximations.md`, consists of one
first-only E map q_kappa and a basis of the second-domain quotient

```text
Hom(D,R0)/q_kappa Hom(D,U_kappa).
```

Its represented kernel is H(K) plus copies of H(U_kappa).
It is nonzero even when that quotient vanishes, since t>=1.
Minimality follows from the scalar identity class in End(R0)
and independence of the chosen second classes. Consequently
H(R0) is nonprojective. The full sequence (6) therefore gives

```text
a>=2.                                                 (7)
```

We do not need to eliminate the remaining R0 defect or calculate
its exact degree for the rest of the proof.

## 4. The actual head module and its full ordinary cover

Let

```text
T_kappa=ker[U_kappa->S1 selecting a_N].                 (8)
```

Its exact coordinates are recorded in
`2026-10-25-045103-deleting-the-first-head-gives-an-explicit-attached-module.md`.
They are the coefficient row J_N, the directed vectors b_N,b_Na',
a_Na',a_Nc,a_Nd, and K. Define

```text
Q_T=P0_f+P1_b+P2_aa'+P2_ac+P2_ad+K -> T_kappa          (9)
```

by sending the heads to f_0,b_N,a_Na',a_Nc,a_Nd, and by the
identity on K. This is an ordinary epimorphism. The coefficient
row is generated by fT from P0_f and xT=(1-f)T from P1_b,
and the remaining directed terminal generators are explicit.

It is full on G0. Projectives lift the epimorphism. A Z map
into T_kappa cannot have a b_N component, because b_N has
nonzero coefficient multiplier x; its remaining path image is
the zeta coefficient chain and lifts P2_aa'. A terminal simple
image is coefficient-valued or belongs to K: independence of
1,x,f,h excludes an annihilated linear combination of the four
directed terminal vectors. These images lift P2_aa' and the
explicit K summand.

Every R0->T_kappa map is also coefficient-valued. If its a,b
images had b_N coefficients alpha,beta, comparison of their
coefficient products would give beta*x=alpha*x^2. Independence
of x and x^2 forces both coefficients to vanish. Its remaining
images have a->v in T and b->mu zeta, and lift those same
coefficient vectors through P2_aa'. Thus (9) meets every
hypothesis of (4).

## 5. The graph kernel is independent of kappa

The kernel of (9) is literally

```text
R0+C_cd+X^2.                                          (10)
```

We give the isomorphism, including its K coordinate. The head
of the P0_f component must be zero in a kernel vector: at vertex
zero it contributes an augmentation unit, whereas the other
coefficient images belong to I. Thus that component lies in R0.
The P1_b head is the only source for b_N, so it vanishes. At
vertex two, the three P2 heads and the P1 directed a' coefficient
map to the four independent directed vectors of T_kappa, so
they vanish too. Hence the P1 component lies in C_cd, and the
three P2 components lie in X.

Define the actual R-maps

```text
rho_f:R0->X,
rho_f(a)=f_1, rho_f(aa')=f_2, rho_f(ad)=z_2,
rho_f(b)=rho_f(ac)=rho_f(ba')=rho_f(J0)=0;

g_b:C_cd->X,
g_b(J1(t))=xt,       g_b(c)=1_2,       g_b(d)=y_2;

delta_kappa:C_cd->K,
delta_kappa(J1)=0,   delta_kappa(c)=kappa_c,
delta_kappa(d)=kappa_d.                               (11)
```

The first map is the restriction of the P0_f row map. For g_b,
its vertex-zero values lie in I because xT is contained in I.
The coefficient products of c,d are killed correctly because
xf=xh=0. The map delta_kappa is R-linear since C_cd has no
incoming directed head at vertex one and K is terminal simple.

The P1_b map on C_cd is exactly g_b plus its K component
delta_kappa. Thus the following is the graph isomorphism from
(10) to the kernel of (9):

```text
(r,v,eta,xi) |->
 (r, v, -rho_f(r)-g_b(v)-f eta-h xi,
           eta, xi, -delta_kappa(v)).                 (12)
```

All terms in the third coordinate belong to X, including at
vertex zero. The coefficient equation determines that coordinate
uniquely, and the independent K equation determines the last
coordinate uniquely. Projection onto r,v,eta,xi is the inverse.
Both maps are R-linear, proving (10) without a dimension argument.

Applying (4) to (9), with whatever second-domain defects actually
occur, therefore yields a projective presentation whose kernel
contains H(C_cd), and hence H(A), as a literal represented
summand. By (7), this gives

```text
pd H(T_kappa)>=a+1.                                   (13)
```

No vanishing of those second-domain defects is needed.

## 6. The corrected X cover returns this head module

There is one missing first-R0 map in the old coefficient-row
cover of X: g(a)=f,g(b)=0. P0 labels cover only I, maps R0->P1
are coefficient-valued and killed by the row cover, and Z gives
only zeta. Thus this map cannot be discarded.

The exact repair is the construction in
`2026-10-25-045103-the-missing-first-radical-map-changes-the-coefficient-row-kernel.md`, with U0 replaced by U_kappa.
Put

```text
Q'=(I tensor_k P0)+Z+S2_T,
pi':Q'+U_kappa->X,
pi'|U_kappa=g q_kappa.
```

Use one first-only E map g q_kappa, together with Q', and add a
basis of Hom(D,X)/pi' Hom(D,Q'+U_kappa) as second-only E maps.
This is full. The nonliftable first class forces the scalar of
the first E component into its kernel to be zero; the chosen
second classes force all the other scalars to be zero.

Its represented annihilator kernel is

```text
H(T_kappa+R0+B01^(d-2)+S2)+H(U_kappa)^s_X.              (14)
```

For clarity, the vertex-one ordinary graph equation is
r+beta*f+zeta*z_1=0 with r in I and beta the a_N coefficient.
Augmentation forces beta=0, giving exactly T_kappa. Its remaining
image is terminal and is removed by the free S2_T graph coordinate.
The other graph is R0 in the zeta-labelled P0 copy, B01 in the
remaining d-2 copies, and a terminal S2. The extra K in U_kappa
has zero image and lies inside T_kappa, so no new relation changes
this graph. These are actual maps, not an identification of the
whole active B_D-kernel with an inflated module.

Write x0=pd H(X). Since the head term in (13) is nonprojective,
the projective presentation with kernel (14) gives

```text
x0>=pd H(T_kappa)+1>=a+2.                              (15)
```

But the already proved full A cover (6) has H(X) as a kernel
summand, so a>=x0+1. This contradicts (15). Hence finite global
dimension is impossible.

The argument allows unused direct simple summands in K and any
second-domain defect in the head or X cover. Only the first two
defect tests, for U_kappa and A, were forced to vanish. The
terminal graph (12) and the corrected first-R0 map in Section 6
are the new maps responsible for the obstruction.

Source provenance: frozen scratch SHA256 `ee50741a6cd3f5197971eb08e491ba86ce9d92ce8e2b239318d6be14c86a77af` before date and reference normalization.
