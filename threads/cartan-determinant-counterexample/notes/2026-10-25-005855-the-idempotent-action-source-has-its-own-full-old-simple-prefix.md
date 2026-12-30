# The old S2 prefix for the current idempotent-terminal source

Date: 2026-10-25T00:58:55+09:00
Agent: /root/geometric_orientation
Recorded by: /root
Constructing attribution: `/root/geometric_orientation`.
Status: `proved/agent` over Q; not independently audited or owner-checked.
This is a narrow new-source companion to
`2026-10-25-005812-the-old-simple-cover-requires-an-actual-socle-pullback.md`, SHA256
`1ac80148c9d353503d8b238da560ea13442ef127a3d77655d06ca60bb7e96840`.
It does not transfer the old source's global-dimension verdict.

The current multiplication is the parent's idempotent repair, constructed
in `/root/graded_realization`'s
`2026-10-25-005812-an-idempotent-terminal-action-removes-the-loop-but-retains-a-derived-socle-defect.md`:
SHA256 `85834d9bcbde01a352fce5873f6f31d7d34c0cc3ece792e241c9f7a27a49ca3d`.
left b=L_x, left c=L_f, left d=L_h, where x has eigenvalue zero
only at f, its other distinct rational eigenvalues are at least two,
and h is the specified nonzero element of fTe0. Thus xf=xh=0.
The right actions and the products bc=z02(1), bd=z02(y) remain the
same. The coefficient algebra T, its seven projective representatives,
the augmentation D, and the unique right augmentation socle k zeta
in gTf are unchanged.

All U,K,E and ordinary kernels below refer to THIS new R and B.

## 1. Changed kernel actions and unchanged structural inputs

Let X=(I,T,T), U=(I tensor P0)+P1, K=ker(rho:U->X), and
B=R semidirect Hom_left-T(X,K). The strict coefficient action and
vertexwise left-T section of rho still hold: a:P1->P0 is injective
with its same directed basis, and all right coefficient actions used
by rho are unchanged. Thus X contains T as a left summand and embeds
split into K, and the supplied general evaluator lemma applies.

For the path module Z=(0,k,k), put

```text
K_Z=ker(P1->Z).
```

Its vector space is J1+kc+kd, but its ACTUAL new products are

```text
c z2j(t)=z1j(ft),       d z2j(t)=z1j(ht).                    (1)
```

In particular c is not an ordinary simple summand. Every occurrence
of K_Z in this companion uses (1); no old nilpotent-terminal action
or splitting is reused.

For the coefficient projectives C, U_C is a direct sum of P0 and
P1. The evaluator identities remain

```text
E_C M=K_C(first),
ann_M E_C=U_C(first)+K_C(second),
E_C/E_C M=X_C(first)+U_C(second).
```

The coefficient-image lemma needed for maps X_C->U is also valid
for the new source. At vertex one it tests only the a,b left actions,
giving (lambda 1+mu x)t=0; 1,x are independent. At vertex two it
uses surjectivity of a' in X_C. It does not assume left c,d vanish
or are nilpotent. Consequently rho Hom_R(X_C,U)=0.

## 2. The actual first two maps

The only map Z->X, up to scalar, is

```text
iota(1)=zeta at vertices one and two,
zeta I=0,       zeta in gTf.
```

This depends on the unchanged right coefficient action. Both
Hom(E_C,S2) and Hom(Z,S2) are zero: the first follows from the
displayed inflated quotient and the ordinary tops of U_C, and the
second from a' being onto. Thus P2->S2 is still full.

With G=R+sum_C E_C+Z, H=Hom_B(G,-), the actual map

```text
q:E_T+Z->X,       q((v,w),z)=rho(v)+iota(z)                 (2)
```

is full. Old projective maps lift through rho and the first-U
inclusion in E_T. An E_C map on X_C corresponds to Hom_T(C,T)
and lifts canonically; its U_C component lifts by ordinary
projectivity. The added Z map is exactly iota. Hence, for
L_zeta=ker q,

```text
0->H(L_zeta)->H(E_T)+H(Z)->H(P2)->H(S2)->0                  (3)
```

is an exact projective prefix for the CURRENT algebra. H(S2) is
the nonprojective old vertex-two simple.

## 3. The new pullback and all its intertwiner corrections

Define

```text
Y_zeta=ker[U+Z --(rho,iota)->X].
```

The ordinary representation and B action are exactly

```text
L_zeta|R=Y_zeta+U_second,
(y,w)theta=(theta rho(w),0),
ann_M L_zeta=Y_zeta+K_second.                              (4)
```

For pi_f:U_f->X_f->Z and the canonical coefficient map
zeta_U:U_f->U, the actual correction is

```text
r:E_f->L_zeta,
r(v,w)=((zeta_U(v),-pi_f(v)),zeta_U(w)).                    (5)
```

The equation rho zeta_U=iota pi_f proves that (5) lands in the
pullback. Evaluation compatibility follows from coefficient
linearity on both copies. No product zeta f is set to zero: in
the current coefficient algebra zeta f=zeta.

Conversely, an E_C->L_zeta map with intertwiner a:C->T satisfies
a=-zeta lambda, where lambda:C->D is its first-copy Z component.
This follows by applying (2) and using the coefficient-image lemma
in Section1 for all zero-intertwiner corrections. Only C=fT admits
a nonzero lambda. After subtracting a multiple of (5), the map is
annihilator-valued. Therefore

```text
0 -> H(Q_f^bal)
  -> H(Y_zeta)+H(K)+H(E_f)
  -> H(L_zeta) -> 0                                      (6)
```

is exact, with actual kernel

```text
Q_f^bal=U_f(first)+V_f(second),
V_f=ker(U_f->Z)=(fI tensor P0)+K_Z.                        (7)
```

The actions in (7) are inherited evaluation, with K_Z given by
(1). The inflated terms in (6) are not asserted projective.

## 4. Both ordinary quotient descriptions and the exact Hom defect

The map

```text
j:P1->Y_zeta,       v |-> (zeta tensor av,-pi_Z(v))          (8)
```

is an actual monomorphism for the current source. Its intersection
with K is zeta tensor aK_Z. The strict left action gives
zeta K=zeta tensor aK_Z; this identity uses zeta I=0 and the
projection of K onto the P1 coordinates, whose image is K_Z.
Thus the ordinary exact sequences are

```text
0->K_Z->K+P1->Y_zeta->0,
0->P1->Y_zeta->K_(T/k zeta)->0.                            (9)
```

The first remains exact after H. The actual test for a map from
X_C or Z into Y_zeta is unchanged: a directed vertex-one vector
has the form lambda(zeta tensor a,-1_Z)+b0 tensor b. Its J_c
action forces

```text
lambda zeta tensor 1+b0 tensor x=0.
```

The independence of 1,x forces both coefficients zero. Hence such
maps factor K; maps from U_C and old projectives lift by projectivity.
The proof never uses (1) as a zero action.

The second sequence in (9) is still NOT H-exact. The coefficient
fact I/I²=0 follows from the unchanged Ext_T^1(D,D)=0. For
A=T/k zeta, A tensor_T I=I and ker(mu_A)=k zeta. The actual
K_A coordinates therefore contain the retained Tor-carrier Z,
spanned by B_zeta,B'_zeta. Its products vanish because its
multiplication index in A is zero, independently of f,h.
It cannot lift to Y_zeta by the preceding vertex-one test.

This verifies all maps, action images, and exactness dependencies
of the old-S2 package for the current idempotent repair. It supplies
no infinite-return assertion and no finite-projective-dimension
conclusion. In particular the old source's augmentation loop and
its nilpotent-terminal quotient are not used.

## Canonical implications

The old-S2 projective prefix is now constructed for the current idempotent
terminal actions themselves. Finite versus infinite projective dimension
remains open. The original source loop is not transferred to this repair.
This argument remains proved/agent, unaudited and not owner-checked.

Source provenance: frozen scratch SHA256 `20abe450923e0539ea8e9e3eace313195ca06eddabdf05caa924651b1bf52dde` before date, link, and
record normalization.
