# A hereditary nonlocal coefficient algebra and its unbuffered balanced evaluator

Date: 2026-10-24T23:46:21+09:00
Agent: /root/graded_realization
Recorded by: /root
Contributing construction: /root proposed the finite-global-dimension,
nonnilpotent-augmentation pilot. The general associative source and independent
return cocycle are inputs of /root/field_reductions; the strict minimal cover
and left-coefficient splitting are inputs of /root/geometric_orientation.
Status: proved/agent over Q; not independently audited or owner-checked.
No computation is used in this symbolic construction.

The source inputs are `2026-10-24-165614-an-augmented-noncommutative-negative-source-and-its-first-kernel.md`,
`2026-10-24-165614-independent-cocycle-returns-retain-the-source-simple-summands.md`, and
`2026-10-24-165614-noncommutative-endomorphisms-and-a-strict-minimal-projective-cover.md`.
The specialization and balanced construction below are new constructing work.
All modules over the ordinary source R are right modules. The coefficient
algebra acts on the left of X,U,K, and coefficient modules Z are right modules.

## 1. The coefficient algebra and the associative ordinary source

Let k=Q and let T be the upper triangular two-by-two matrix algebra. Write
e=e11, f=e22, n=e12. Thus

```text
1=e+f,  e²=e, f²=f, en=nf=n,
ef=fe=fn=ne=n²=0.
```

Take the augmentation epsilon(f)=1, epsilon(e)=epsilon(n)=0. Its kernel
I=ke+kn=eT satisfies I²=I. Put x=e and y=n. These elements generate T as a
unital algebra. In particular the augmentation ideal is not the radical:
rad T=kn. The exact right-module sequence

```text
0 → fT --(f↦n)→ eT → S_e → 0
```

and the fact that fT is simple projective prove gldim T=1. The three
indecomposable right modules are eT,fT,S_e: this also follows directly by
putting the single linear arrow in a representation of T into rank normal
form. No semisimplicity of T is being asserted.

The directed quotient Gamma has arrows a,b:0→1 and a',c,d:1→2, with
bc=bd=0. Its square-zero coefficient bimodule Jc has a copy of T in every
position (i,j), except that position (2,0) is I. Left a,a' and right a,a'
transport coefficients identically. The other nonzero actions are left
b=L_e, right c=R_e, and right d=R_n; left c,d and right b are zero.
The left and right actions commute by associativity of T. In particular
neither commutativity of T nor nilpotence of I is needed.

Define R=Gamma plus Jc by Jc²=0 and the two cocycle values

```text
bc=z_02(1),       bd=z_02(n).
```

These are the independent-return source construction specialized to z=n.
One can also check associativity directly: there are no three composable
directed arrows; the two displayed cocycle values lie in position (0,2),
which has no further directed radical multiplication on either side; and
all mixed associativity identities are exactly the bimodule identities.
Here z_ij(t) denotes the coefficient t in position (i,j).

The coefficient idempotents e,f do not become idempotents of R: their
copies lie in Jc and have square zero. Since R/Jc=Gamma is split basic
and Jc is nilpotent, R is split basic with three simples. Also
(rad R)^3 is contained in Jc, hence (rad R)^6=0. The Cartan matrix with
RIGHT PROJECTIVES AS ROWS is

```text
             [4 5 7]
C_R,row =    [3 4 6],       det C_R,row=-1,    dim R=38.
             [2 3 4]
```

Thus dim P0=16, dim P1=13, dim P2=9. The thread's usual simple-row
Cartan is the transpose; the determinant is unchanged.

The coefficient row and the second-projective radical are

```text
J1=(T,T,T),       X=rad P2=(I,T,T).
```

Their arrows a,a' are respectively the inclusion I→T and the identity
(both identities for J1); b is zero, c is right multiplication by e,
and d is right multiplication by n. Jc annihilates both modules.
The source endomorphism argument gives End_R(X)=End_R(J1)=T via left
multiplication. It therefore gives actual R-direct sums

```text
X=J_e ⊕ Z,       J1=J_e ⊕ Q_f,
J_e=(eT,eT,eT),  Z=(0,kf,kf),  Q_f=(kf,kf,kf).
```

In Z only a' is nonzero; in Q_f the maps a,a' are identities. Both have
c=d=0. The left action of n sends Z into the n-chain in J_e.

## 2. A strict minimal cover and all three tensor quotients

Put U=(I tensor_k P0)⊕P1. The R-projective cover rho:U→X sends the two
P0 generators to e,n and the P1 generator to 1. It has the strict left
T action

```text
t(i tensor p,v)=(ti tensor p+(t-epsilon(t)1) tensor av, epsilon(t)v).
```

In the three R-projective coordinates U=P0_e⊕P0_n⊕P1 this reads

```text
e(u,v,w)=(u+aw,v,0),
n(u,v,w)=(0,aw,0),
f(u,v,w)=(-aw,0,w).
```

The augmentation identity delta(st)=s delta(t)+delta(s)epsilon(t)
proves strict multiplication, without assuming I nilpotent. The explicit
left-T section of rho is

```text
sigma_0(i)=(i tensor e0,0),
sigma_1(t)=(delta(t) tensor a,epsilon(t)e1),
sigma_2(t)=(delta(t) tensor aa',epsilon(t)a').
```

This section is not R-linear. It proves, for every right T-module Z,
the actual exact sequence

```text
0 → K_Z → U_Z --rho_Z→ X_Z → 0,                 (1)
K=ker rho,  K_Z=Z tensor_T K,  U_Z=Z tensor_T U,  X_Z=Z tensor_T X.
```

Here dim U=45 and dim K=37. As left T-modules the supplied strict-source
decomposition specializes to

```text
X=(Te)^4 ⊕ (Tf)^2,
U=(Te)^19 ⊕ (Tf)^13,
K=(Te)^15 ⊕ (Tf)^11.                            (2)
```

For the three indecomposable right coefficient modules, (1) becomes

```text
Z       U_Z             X_Z                 dim K_Z
eT      P0²             J_e                    26
fT      P1              Z                      11
S_e     P0⊕Y            Q_c⊕S0                  15.
```

Here Y=P0/aP1 has basis e0,b,ba'. The module Q_c has one-dimensional
spaces at all three vertices, a=a'=c=1, and b=d=0. To see the final
line, n:fU→eU is the inclusion a:P1→P0 into the second P0 coordinate.
Its cokernel is P0_e⊕Y_n. On X the corresponding quotient has vertex
spaces (ke⊕kn,ke,ke), with n in the kernel of a, giving Q_c⊕S0.
The Y_n summand maps to the displayed S0 by its top quotient.

The U_Z all have R-projective dimension at most one. This fact says
nothing by itself about the global dimension of an endomorphism algebra.

## 3. Four explicit ordinary simple summands in K

Use the coefficient indices e,n on the P0 copies. The directed terminal
relations in K are

```text
C_e=ac_e-aa'_e,    C_n=ac_n,
D_e=ad_e-aa'_n,    D_n=ad_n,
C_*=c-aa'_e,      D_*=d-aa'_n.
```

For r,s in I and scalars alpha,beta, the terminal action into the
coefficient rows is controlled by

```text
mu(r,s,alpha,beta)=r e+s n+alpha e+beta n.
```

Its kernel is four-dimensional, with the four simple vectors

```text
C_n, D_n, C_e-C_*, D_e-D_*.
```

They are killed by rad R and are independent of K rad R, whose directed
vertex-two part consists of the b_i a' directions. The directed-coordinate
projection therefore splits an actual S2^4 from K as an R-module.

There is in fact a T–R splitting. In fK the two summands c,d of
ker(P1→Z)=J1⊕S2² map under n to ac_n,ad_n in eK. The fK projection
kills J1; the eK projection kills the coefficient rows, b_i, b_i a',
C_e,D_e and retains C_n,D_n. These projections commute with n and R.
Thus

```text
K ≅ (Tf tensor_k S2²) ⊕ K_red                  (3)
```

as T–R bimodules. This is source-kernel information. It is not alone a
claim about any new relative projective resolution.

## 4. The balanced evaluation modules

Set M=Hom_left-T(X,K), with its R-bimodule structure

```text
(r theta r')(x)=theta(xr)r'.
```

Put B=R⋉M and E=U_first⊕U_second. Define

```text
(u,v) theta=(theta rho(v),0).
```

This is a B action because the two R actions on M were chosen precisely
for evaluation to be balanced, and a second application of M is zero.
Each theta is left T-linear, so the action descends to E_Z=Z tensor_T E
for every right coefficient module, including the three in Section 2.
No postcomposition T action on Hom_T(X,K) is assumed.

By (2), X contains a regular left T summand and admits a split T-linear
injection into K. Evaluations from the regular summand span K; the split
injection detects a nonzero tensor in X_Z. Consequently

```text
E_Z M=K_Z(first),
ann_M E_Z=U_Z(first)⊕K_Z(second),
E_Z/E_Z M=X_Z(first)⊕U_Z(second).                (4)
```

All statements in (4) are actual image or annihilator identities, rather
than dimension formulas. Moreover

```text
dim M=4 dim(eK)+2 dim(fK)=4·26+2·11=126,
dim B=164,
dim E_e=64, dim E_f=26, dim E_s=38.
```

We need one restricted intertwiner fact below. A B-map E_Z→E_T induces
maps on X_Z(second) and K_Z(first) satisfying every evaluation square.
Choose a split T-injection i:X→K. Testing theta=i and theta=i gamma
for every gamma in End_T(X) forces the induced X map to commute with
End_T(X). Since X contains T as a summand and is a left T-projective
generator, restriction to that regular summand and its inclusion and
projection gives a unique h in Hom_right-T(Z,T); the induced map is
h tensor X. Testing all theta then gives h tensor K on the image,
because their images span K. Conversely h tensor U on both copies is
an actual B-map. After subtracting it, a map E_Z→E_T kills K_Z(first)
and lands in U(first)⊕K(second). This proves the fact used below; it
does not require a locality assumption on T.

## 5. The unbuffered family has an exact simple-module recurrence

The scope in this section is exactly

```text
G=R_inflated ⊕ E_e ⊕ E_f ⊕ E_s,
H=Hom_B(G,-),       Lambda=End_B(G).
```

No inflated J_e,Z,X or other image completion is included. Since
E_T=E_e⊕E_f, it belongs to add G.

First, Hom_R(Y,X)=0: Y is generated at vertex zero with a killing
its generator, whereas a:X0→X1 is injective. Thus every U_Z→X lifts
through rho:U→X, using projectivity of the other summands of U_Z.
Also the tensor-Hom adjunction and End_R(X)=T give

```text
Hom_R(X_Z,X)=Hom_right-T(Z,T).                 (5)
```

Finally rho Hom_R(X_Z,U)=0. Indeed X_Z is annihilated by Jc and a'
is surjective. Any map to P0 or P1 must have coefficient-row image:
the directed terminal simples cannot be hit because a' is surjective,
and the directed vertex-one vectors fail the Jc-annihilation equations.
The coefficient rows are killed by rho. Equivalently one can use the
three explicit X_Z in Section 2; the Q_c and S0 summands have no maps
to P0 or P1, while the J_e and Z maps have coefficient-row image.

It follows that the actual B-map

```text
q:U_inflated⊕E_T→X,
q(u,(v,w))=rho(u+v)                             (6)
```

is a full right add(G)-approximation and is onto. For a source E_Z,
use (4): its X_Z-first component lifts by (5) to the canonical E_h,
and its U_Z-second component lifts through the old projective U.
Old R-projective maps lift because rho is onto.

Write L=ker q. On its underlying R-module define

```text
p_R:L→K,       (u,(v,w))↦u+v,
s:K→L,         k↦(k,0).
```

The section s is B-linear. The projection p_R need not be B-linear
on every vector of L, so we instead prove the required functor statement.
For a map F:E_Z→L, let h be the induced intertwiner of its E_T component.
Restricting qF=0 to the first U_Z copy and then passing to X_Z gives
h tensor X=0: the old-U component and the zero-intertwiner correction
have zero rho image by the preceding coefficient-row statement. Thus
h=0. Both components of F therefore kill K_Z(first), which is the
action image of the source. It follows that p_R F is a B-map to the
inflated K. For sources in add R the same conclusion is immediate.
Postcomposition by p_R consequently defines a natural Lambda-map
H(L)→H(K), split by H(s). Therefore

```text
H(K) is a direct summand of H(L).              (7)
```

For every coefficient Z, Hom_B(E_Z,S2)=0: in (4), X_Z has a'
surjective, and U_Z is built from P0,P1,Y, none of which has S2 in
its top. Hence P2→S2 is still a full approximation and gives
0→H(X)→H(P2)→H(S2)→0. The module H(S2) is the old vertex-two simple
and is nonprojective: H(P2) is indecomposable, and H(X) is nonzero.
Combining this sequence with (6), (7), and (3) shows that the second
projective kernel of H(S2) contains H(S2)^4, up to projective summands.
A finite positive projective dimension would strictly decrease along
these two syzygies and cannot have such a summand. Therefore

```text
pd_Lambda H(S2)=infinity,       gldim Lambda=infinity.             (8)
```

This proof concerns the unbuffered family just displayed. If J_e and Z
are adjoined, X itself belongs to add G, and its identity does not lift
through rho. Then (6) is no longer a full approximation. In fact the
first syzygy of H(S2) becomes projective. The different completion must
be treated by new maps.

## 6. What changes when the coefficient algebra is nonlocal

The construction demonstrates that source associativity, the determinant
-1, the strict minimal cover, its left-T section, and the balanced
evaluation do not require a nilpotent augmentation ideal. They remain
actual finite objects for this hereditary T. Finite global dimension of
T, however, supplies no finite-global-dimension conclusion for R, B, or
the displayed endomorphism algebra.

Several previous compiler choices genuinely fail here. Since I²=I,
all augmentation truncations T/I^r are the same one-dimensional module.
A local free-word truncation cannot surject onto T: its nilpotent
augmentation generators cannot map to the nonzero idempotent e.
The exterior terminal vectors used for old inward buffers are not
relations now: rho(x ac)=e and rho(y ac+x ad)=n. Only the individual
vectors satisfying the present kernel equations may be used. Finally,
X and J1 already split according to e,f, so old local-endomorphism
basicness arguments and all old exterior Cartan matrices are inapplicable.

The canonical image-completed list R⊕E_e⊕E_f⊕E_s⊕J_e⊕Z is a separate
constructing task. This note neither imports (8) into that list nor
adds any further completion object to it.

## Canonical implications

This closes the specified triangular-coefficient operation at its stated
scope. It does not constrain arbitrary coefficient algebras or other
generators. The campaign remains open. The constructing-agent argument is
not independently audited or owner-checked.

Source provenance: frozen scratch SHA256 `c024c098229a33f4123542e2e270c7b2dbcabf1f564570b437c3e54324a2436f` before date, link, and
record normalization.
