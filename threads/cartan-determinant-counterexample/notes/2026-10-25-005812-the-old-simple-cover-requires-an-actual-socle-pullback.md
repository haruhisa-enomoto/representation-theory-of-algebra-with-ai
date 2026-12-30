# The old vertex-two simple and the socle-corrected pullback

Date: 2026-10-25T00:58:12+09:00
Agent: /root/geometric_orientation
Recorded by: /root
Constructing attribution: `/root/geometric_orientation`.
Status: `proved/agent`, for the specified rational encoded coefficient
source; not independently audited or owner-checked. No large-basis
calculation or projective-resolution computation is used.

The input is the actual encoded algebra in
`2026-10-25-004405-a-two-generator-morita-encoding-gives-an-explicit-eleven-simple-negative-unit-algebra.md`
by `/root`. Its coefficient construction, augmentation maps, and one-point
extension are supplied by the full-row and regular-family notes linked
there. The ordinary K_A coordinates and the general coefficient-kernel
comparison are the separate construction of `/root/graded_realization` in
`2026-10-25-004405-tensor-defects-have-a-fixed-path-carrier-and-an-embedding-dependent-next-kernel.md`.
This note owns the old S2 prefix and its actual socle pullback; it does
not assume those coefficient comparisons imply termination.

## 1. The one socle map

Use right modules. The coefficient algebra T has augmentation epsilon
at the old simple D, primitive augmentation idempotent f, and new one-point
idempotent g. Its supplied properties include

```text
gldim T=5,       Hom_T(D,T)=k,       Ext_T^1(D,D)=0,
gT has radical D and simple quotient S_g.
```

Write zeta for a nonzero generator of the unique copy of D in gTf.
Then

```text
zeta I=0,       epsilon(zeta)=0,
zeta:fT->gT is the quotient fT->D followed by D->gT,
ker(zeta:fT->gT)=rad(fT).                                  (1)
```

The actual encoded generator x is diagonal, nonzero, and
augmentation-zero. Thus 1,x are linearly independent. The terminal
left actions u,v and the rest of the ordinary source R are exactly
those in the input note.

Let X=rad P2=(I,T,T), let rho:U=(I tensor P0)+P1->X be the strict
minimal cover, and put K=ker rho. The unbuffered algebra is
B=R semidirect Hom_left-T(X,K). Its balanced modules are
E_C=U_C(first)+U_C(second), for the seven indecomposable coefficient
projectives C. The actual generator is

```text
G=R_inflated + (direct_sum_C E_C) + Z,
Z=(0,k,k), a'=identity,
H=Hom_B(G,-),       Lambda=End_B(G).
```

The regular module T belongs to add of the seven C, with its recorded
multiplicities. Hence E_T belongs to add G.

Every map Z->X is the scalar multiple of

```text
iota:Z->X,       1 |-> zeta at vertices one and two.          (2)
```

Indeed its coefficient parameter must satisfy tx=ty=0, equivalently
tI=0, and that space is Hom_T(D,T)=k zeta. This map does not lift
through rho: maps Z->U are coefficient-valued, and rho kills the
coefficient rows.

## 2. The exact first two projective maps

Every E_C and Z has zero Hom into S2. For E_C this follows from its
inflated quotient X_C+U_C: a' is onto in X_C, and U_C is R-projective
using only P0,P1 because C is coefficient-projective. Hence P2->S2
is a full right add(G) approximation with kernel X. The module H(S2)
is the nonprojective old vertex-two simple.

Define the actual B-map

```text
q:E_T+Z -> X,
q((v,w),z)=rho(v)+iota(z).                                  (3)
```

It is a full right add(G) approximation. Old R-projective maps lift
through rho and then through the inflated first U inside E_T. For a
source E_C, the X_C(first) component of its inflated quotient maps to
X through Hom_T(C,T); its canonical coefficient map E_C->E_T gives
a lift. The U_C(second) component lifts through the ordinary projective
U and its first-U inclusion in E_T. Finally (2) is supplied by the
added Z term. This uses actual projectivity of U_C, not an assumption
about an arbitrary coefficient module.

Thus, writing L_zeta=ker q, there is an exact projective prefix

```text
0 -> H(L_zeta) -> H(E_T)+H(Z) -> H(P2) -> H(S2) -> 0.        (4)
```

The often-used extra old U in the cover of X is redundant here: its
map factors through the first-U inclusion in E_T. No minimality of
(4) is asserted.

## 3. The actual pullback module and its action

Put

```text
Y_zeta=ker[U+Z --(rho,iota)-> X].                            (5)
```

Then L_zeta has the following underlying R-module and B action:

```text
L_zeta|R = Y_zeta + U_second,
(y,w) theta=(theta rho(w),0),                              (6)
```

where K is included in Y_zeta by k |-> (k,0). In particular

```text
L_zeta M=K inside Y_zeta,
ann_M L_zeta=Y_zeta + K_second.                             (7)
```

The image and annihilator statements use the supplied split evaluation
detector X->K and the regular T summand in X. They also follow directly
from the corresponding identities for E_T, since only its first copy
was replaced by the pullback (5).

The ordinary sequence 0->K->Y_zeta->Z->0 is generally nonsplit.
It cannot be replaced by K+Z or by the old uncorrected kernel.

## 4. All intertwiners into L_zeta and a complete relative cover

Let pi_f:U_f->Z be rho_f followed by the augmentation quotient
X_f->Z. The coefficient map zeta:fT->T induces an actual map
zeta_U:U_f->U. There is a canonical B-map

```text
r:E_f->L_zeta,
r(v,w)=((zeta_U(v),-pi_f(v)), zeta_U(w)).                    (8)
```

The first pair lies in Y_zeta because rho zeta_U=iota pi_f.
The evaluation squares commute since zeta_U is the canonical
coefficient map on both copies and pi_f kills the first action image.

These are precisely the missing intertwiner maps. Given F:E_C->L_zeta,
compose with L_zeta->E_T and let h:C->T be its induced coefficient
intertwiner. Restrict qF=0 to the first U_C copy. Its zero-intertwiner
correction has zero rho image, because X_C->U is coefficient-valued.
The Z component there factors through X_C and corresponds to a map
lambda:C->D. Hence

```text
h=-zeta lambda                                             (9)
```

up to the harmless sign chosen for the Z component. Since C is an
indecomposable coefficient projective, lambda is zero except at f,
where it is a scalar multiple of the augmentation quotient. Thus
subtracting a scalar multiple of (8) leaves an ann_M L_zeta-valued
map. Old projective and Z sources are inflated and already land in
that annihilator.

Consequently the ordinary map

```text
(Y_zeta+K)_inflated + E_f -> L_zeta,
(a,e) |-> a+r(e)                                           (10)
```

is a full right add(G)-surjective comparison. Its inflated summands
are not asserted to belong to add G. Applying H gives an epimorphism.
The exact B-kernel is the graph of -r on

```text
Q_f^bal = U_f(first) + V_f(second),
V_f=ker[U_f --pi_f-> Z].                                  (11)
```

Indeed r(v,w) is annihilated exactly when pi_f(w)=0, since iota is
injective. The action on (11) is inherited evaluation into its first
U_f. Therefore the precise H-exact comparison is

```text
0 -> H(Q_f^bal)
  -> H(Y_zeta)+H(K)+H(E_f)
  -> H(L_zeta) -> 0.                                      (12)
```

In an actual R-decomposition U_f=(fI tensor P0)+P1, the map pi_f
is zero on the P0 terms and is the standard quotient on P1. Thus

```text
V_f=(fI tensor P0)+K_Z,
K_Z=ker(P1->Z)=J1+kc+kd as a vector space.                   (13)
```

The c,d directions in K_Z have the active coefficient actions u,v;
no splitting of K_Z as J1+S2² is asserted.

## 5. Two different exact descriptions of Y_zeta

Let pi_Z:P1->Z be the standard path-chain quotient. There is an
actual monomorphism

```text
j:P1->Y_zeta,       j(v)=(zeta tensor av,-pi_Z(v)).          (14)
```

The first component is injective because zeta is nonzero and a:P1->P0
is injective. Its intersection with K is zeta tensor aK_Z. Therefore

```text
0 -> K_Z -> K+P1 -> Y_zeta -> 0,                           (15)
```

where K+P1 maps by inclusion plus j, and the kernel is the graph
k |-> (-zeta tensor ak,k).

Sequence (15) remains exact after H. For E_C, maps from its U_C
quotient lift because U_C is R-projective. Maps from X_C, and maps
from Z, into Y_zeta have zero composite to the quotient Z in (5).
Here is the explicit obstruction. At vertex one a general directed
vector of Y_zeta has the form

```text
lambda(zeta tensor a,-1_Z) + b_0 tensor b,
```

apart from coefficient rows, with b_0 in I. Its coefficient-ideal
action is lambda zeta tensor t+b_0 tensor xt. A J_c-annihilated
source forces, at t=1,

```text
lambda zeta tensor 1+b_0 tensor x=0.
```

Since 1,x are linearly independent, lambda=b_0=0. Surjectivity of
a' in X_C and Z then kills the quotient at vertex two as well.
Thus these maps factor K. Old projective sources lift along the
ordinary epimorphism (15), proving its H-exactness.

There is also a different, useful ordinary quotient. The strict
coefficient action gives

```text
zeta K=zeta tensor aK_Z.
```

Indeed zeta I=0 and epsilon(zeta)=0, so it kills the I tensor b
directions; its images of the two free terminal generators and the
coefficient-row generators are exactly zeta tensor ac, zeta tensor
ad, and zeta tensor aJ1. Quotienting (5) by the P1 in (14) gives

```text
0 -> P1 -> Y_zeta -> K_A -> 0,
A=T/(k zeta),       K_A=A tensor_T K.                       (16)
```

The coefficient A is the direct sum of the other regular projective
summands and S_g=gT/D. Its nonprojective summand has coefficient
projective dimension five. Equation (16) is an actual ordinary
identification; it is not an H-exactness assertion.

## 6. The explicit failure of H-exactness in (16)

The supplied Ext_T^1(D,D)=0 implies I/I²=0: apply Hom_T(-,D)
to 0->I->T->D->0 and identify Hom_T(I,D) with the dual of I/I².
Thus I=I². Tensoring 0->k zeta->T->A->0 with I gives

```text
A tensor_T I isomorphic to I,
mu_A:I->A,       i |-> i mod k zeta,
ker mu_A=k zeta.                                           (17)
```

In the exact K_A coordinates supplied by the coefficient-kernel note,
the vectors B_zeta,B'_zeta therefore form an actual Z direct summand.
Their images under c,d and J_c vanish because their multiplication
index in A is zero. This inclusion Z->K_A does not lift to Y_zeta.
The vertex-one test in Section5 says that every map Z->Y_zeta has
coefficient-row image; its image in K_A cannot contain B_zeta.

Thus (16) cannot be used to replace H(Y_zeta) by H(K_A) up to
projectives. The missed map is exactly the retained path-carrier
defect, not an unquantified tensor-exactness problem. Its correction
belongs to the separate K_A comparison construction.

Equations (4), (6), (12), and (15) give the complete established
old-S2 prefix and its first relative comparison. They do not prove
finite or infinite projective dimension of H(S2). In particular the
old unbuffered K-retraction is not imported: its surviving intertwiner
is the actual socle map (8), whose correction is indispensable.

## Canonical implications

The original nilpotent-action encoded algebra is excluded by its actual
new-vertex loop. The specified idempotent-action repair has the same
Cartan matrix and determinant minus one; its global dimension remains
open. Quotient singularity and a conditional tensor splitting do not
settle that repaired algebra. These arguments remain proved/agent,
unaudited and not owner-checked.

Source provenance: frozen scratch SHA256 `1ac80148c9d353503d8b238da560ea13442ef127a3d77655d06ca60bb7e96840` before date, link, and
record normalization.
