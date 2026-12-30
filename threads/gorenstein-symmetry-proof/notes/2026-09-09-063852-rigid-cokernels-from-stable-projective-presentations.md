# Rigid cokernels from projective-dimension-one stable modules

Date: 2026-09-09T06:38:52+09:00
Agent: /root, with /root/gsc_n2
Origination: /root proposed the one-step rectangular Kronecker construction
and its general projective-dimension-one formulation. /root/gsc_n2 checked
the ordinary-module proof and both pencil orientations. The independent
agent /root/gsc_n2/tau_orbit_transport_audit checked the complete rectangular
construction, including the all-field matrix calculations.
Status: proved/agent. The module construction is conditional on its stated
inputs; no algebra satisfying the canonical application is constructed.

All modules over A are finite right modules. Put T=D(A) and
B=T^{perp>0}. Quotient Hom means quotient by maps factoring through
injective A-modules, and is denoted Hombar. Endomorphisms have ordinary
composition. No triangulated stabilization is used.

## 1. A general projective-dimension-one lifting theorem

Let W belong to B, assume Ext_A^{>=2}(W,W)=0, and put

```text
S=End_A(W)/[injectives],    E=Ext_A^1(W,W).
```

The left action on E is target pushforward and its right action is source
pullback. Both actions factor through S. Suppose V is a nonzero finite
right S-module satisfying

```text
pd_S V <= 1,
Ext_S^1(V,V)=0,
V tensor_S E = Tor_1^S(V,E)=0.                       (1)
```

Then there is a noninjective C in B with

```text
Hombar_A(W,C) = V,
Ext_A^{>0}(W,C)=0,
Ext_A^{>0}(C,C)=0.                                  (2)
```

If pd_A W and pd_A T are finite, it may be chosen with

```text
pd_A C <= max{pd_A W+1, pd_A T}.                     (3)
```

The theorem is valid over every field and does not assume that S is
hereditary or that the quotient functor is a derived equivalence.

### Lifting the projective presentation

First discard injective summands of W. This changes none of S, E, or the
quotient Hom groups in question: injectives are both projective and
injective for the exact structure on B. For W without injective summands,
the ideal [injectives] lies in the radical of End_A(W). Idempotents lift
modulo this ideal. Consequently the functor

```text
P_Z=Hombar_A(W,Z),    Z in add(W),
```

identifies the quotient of add(W) with the finite projective right
S-modules. In particular a projective presentation

```text
0 -> P_1 --u--> P_0 -> V -> 0                       (4)
```

is represented by an actual map g:Y->X between modules in add(W).
The module map g need not be injective. Choose an embedding i:Y->I into
an injective and set

```text
0 -> Y --j=(g,i)--> X+I --pi--> C -> 0.             (5)
```

Closure of B under cokernels of monomorphisms shows C belongs to B.

### Tensor vanishing gives the required Ext isomorphism

For each Z in add(W), target evaluation gives a natural isomorphism

```text
P_Z tensor_S E  = Ext_A^1(W,Z).                     (6)
```

This is first the evident identity for sums of W and then its direct
summands. Tensoring (4) and using (1) says that

```text
P_1 tensor_S E -> P_0 tensor_S E
```

is an isomorphism. By (6), it is exactly the map
Ext_A^1(W,Y)->Ext_A^1(W,X) induced by g. The ordinary Hom-Ext sequence
of (5) therefore gives Ext_A^{>0}(W,C)=0. It also gives

```text
Hombar_A(W,Y) -> Hombar_A(W,X)
     -> Hombar_A(W,C) -> 0.                         (7)
```

For precision, passing to quotient Hom is exact here. A map from an
injective J to C lifts through X+I because Ext_A^1(J,Y)=0. Thus a map
W->C through J produces no new kernel after quotienting. Comparing
(7) with (4) proves Hombar_A(W,C)=V.

### The self-Ext calculation is an ordinary cokernel

Since X,Y are in add(W) and C is in B, all positive Ext from X+I or Y
into C vanish. Applying Hom_A(-,C) to (5) gives

```text
Ext_A^1(C,C)
 = coker[Hom_A(X+I,C) -> Hom_A(Y,C)],
Ext_A^{>=2}(C,C)=0.                                 (8)
```

The first cokernel is unchanged by quotienting all Hom groups by maps
through injectives. Indeed any such map Y->J->C extends across j because
J is injective. The I-summand contributes zero in quotient Hom. For
Z in add(W), the elementary representability identity is

```text
Hombar_A(Z,C) = Hom_S(P_Z,V).
```

Hence (8) becomes

```text
Ext_A^1(C,C)
 = coker[Hom_S(P_0,V) -> Hom_S(P_1,V)]
 = Ext_S^1(V,V)=0.                                  (9)
```

Nonzero V in (2) excludes injectivity of C. Finally (5) gives (3).
In particular there is no need to calculate End(C), reverse quotient
Hom groups, or negative morphism groups.

## 2. Explicit one-step construction for a singular Kronecker pencil

Suppose W=X+Y, and its quotient Hom spaces are

```text
Hombar(X,X)=Hombar(Y,Y)=k,
Hombar(Y,X)=k f_1+k f_2,
Hombar(X,Y)=0.
```

Thus S is the split Kronecker algebra with f_r=e_X f_r e_Y. Left
S-modules have two maps from their Y-space to their X-space. Assume
Ext_A^{>=2}(W,W)=0 and W belongs to B. Assume that E as a left
S-module is isotypic of one nonzero sincere singular pencil:

```text
I_m: dimensions (m,m+1),
      f_1=[I_m 0], f_2=[0 I_m],
or
P_m: dimensions (m+1,m),
      f_1=(I_m;0), f_2=(0;I_m),       m>=1.         (10)
```

No condition on the right S-action on E is needed for this section.

For I_m set (p,q)=(m+1,m). Take g:Y^q->X^p to have f_1 on its
diagonal, f_2 directly below, and all other entries zero. For P_m set
(p,q)=(m,m+1), and instead use the horizontal bidiagonal matrix with
f_1 on the diagonal and f_2 directly to its right. In both cases put

```text
C=coker[(g,i):Y^q -> X^p+I]
```

for any injective embedding i:Y^q->I.

### Evaluation on the Ext pencil is invertible

For I_m the evaluated map is square, of dimension m(m+1). If
v_1,...,v_m are vectors in k^{m+1} in its kernel, its equations are

```text
f_1 v_1=0,
f_2 v_j+f_1 v_(j+1)=0       (1<=j<m),
f_2 v_m=0.
```

Write v_(i,j) for coordinate j of v_i. The first boundary kills
v_(1,j), 1<=j<=m; the last kills v_(m,j), 2<=j<=m+1. The middle
equations give

```text
v_(i,j+1)=-v_(i+1,j).
```

Every antidiagonal of this rectangular coordinate array reaches one of
the zero boundary entries. Therefore all entries vanish. The square
map is invertible. The P_m case is the transpose of this calculation.
Only coefficients 1 and -1 occur, so it holds in every characteristic.

Consequently Ext_A^1(Z,Y^q)->Ext_A^1(Z,X^p) is an isomorphism for
Z=X,Y. The exact sequence defining C gives

```text
Ext_A^{>0}(X,C)=Ext_A^{>0}(Y,C)=0.                  (11)
```

### The remaining degree-one cokernel is surjective

Let G_1,G_2 be the scalar coefficient matrices of f_1,f_2 in g, and
write G:k^q->k^p tensor_k k^2 for the combined column map. It is
injective in both displayed orientations. The quotient Hom sequence
therefore gives

```text
Hombar(X,C)=k^p,
Hombar(Y,C)=(k^p tensor_k k^2)/G k^q.               (12)
```

The source restriction in the self-Ext calculation is the map

```text
Mat_p(k) -> Hom_k(k^q,(k^p tensor_k k^2)/G k^q),
H |-> H G modulo G Mat_q(k).                       (13)
```

It is surjective. To see this, consider its unquotiented differential

```text
Mat_p(k)+Mat_q(k) -> Mat_(p by q)(k)^2,
(H,K) |-> (H G_1-G_1 K, H G_2-G_2 K).              (14)
```

Its kernel consists precisely of scalar pairs. For the vertical
inclusion/shift pencil, commuting with the two inclusions first forces
each successive column to be the shift of the preceding one; the last
boundary forces all off-diagonal entries to vanish and all diagonal
entries to agree. The horizontal pencil follows by transposition.
This is also the direct calculation End(P_m)=End(I_m)=k. Since
|p-q|=1, the rank of (14) is

```text
p^2+q^2-1=2pq,
```

the full target dimension. This proves (13). Notice that
q(2p-q)=p^2-1 is precisely the dimension of the target in (13).

By (11), all self-Ext of C in degree at least two vanish. Equation
(13), and extension of injective-factor maps across (g,i), show that
the ordinary cokernel computing Ext_A^1(C,C) vanishes too. Thus

```text
C in B,  Ext_A^{>0}(C,C)=0,  C noninjective.        (15)
```

Noninjectivity follows already from Hombar(X,C)=k^p, which is nonzero.
If pd X,pd Y,pd T<=2, then pd C<=3. This construction simultaneously
handles an arbitrary number of copies of the same left pencil.

The calculation is also an explicit verification of Section 1: the
right S-module V=coker(P_Y^q->P_X^p) is exceptional, has projective
dimension at most one, and its tensor complex with E is invertible.

## 3. Conditional canonical consequence

The [canonical classification](2026-09-09-063852-canonical-self-tor-and-kronecker-extraction.md) proves that
for the canonical n=2 GSC kernel W, with S exactly the split two-arrow
Kronecker algebra, both positive diagonal first-Ext groups force

```text
E=(P_(n+1) tensor_k D P_n)^r
  or (I_n tensor_k D I_(n+1))^r,        n,r>=1.
```

The first type uses (p,q)=(n+1,n+2) in Section 2, and the second
uses (p,q)=(n+1,n). Each therefore yields the module C in (15), of
projective dimension at most three. If a diagonal Ext group is zero
instead, its corresponding noninjective summand of W is already
self-orthogonal of projective dimension at most two.

In every case this canonical two-arrow stratum supplies a noninjective
finite-pd self-orthogonal module C_0 in B. One may take a noninjective
indecomposable summand of C if necessary. Consequently T+C_0 is a
finite-pd self-orthogonal module with strictly more indecomposable types
than T, and D C_0 is a nonprojective left module satisfying

```text
Ext_A^{>0}(D C_0,D C_0+A)=0.
```

These are conditional Boundedness and left Auslander--Reiten witnesses.
The existence of the canonical high branch, or of its split Kronecker
stable endomorphism algebra, has not been proved. In particular the
argument neither constructs a GSC counterexample nor resolves GSC.

## Canonical implications

This proves the stable-projective-presentation lifting criterion in claim 96.
Its canonical Kronecker application is claim 97. Neither input occurrence
nor any additional classical conjecture resolution is asserted.
