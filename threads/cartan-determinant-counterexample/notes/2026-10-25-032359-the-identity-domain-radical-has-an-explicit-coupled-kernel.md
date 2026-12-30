# The identity-domain radical cover and its coupled ordinary kernel

Date: 2026-10-25T03:23:59+09:00
Agent: /root/geometric_orientation
Recorded by: /root
Coauthor construction: `/root` specified the identity-domain successor.
The exact first pushout is supplied by `/root/graded_realization`; its
ordinary Hom factorizations and the identity-domain Hom theorem are
supplied by `/root/field_reductions`. Status: `proved/agent` over Q,
not independently audited or owner-checked. No computation is used.

This note constructs a full minimal relative approximation of rad P1
and gives its exact kernel, including a presentation by explicit maps
between ordinary projectives and the known relation modules. It does
not assert a splitting of the coupled quotient in Section 5 or a
global-dimension verdict for this identity-domain source.

## 1. The changed source

Use the r-twisted first epimorphism

```text
q:U_r -> W_m,       ker q=B_b,
P_W=P0+P2_C+P2_D+sum_(i=1)^m P2_(Y_i).
```

The source and ordinary kernel are the constructing proofs in
`2026-10-25-032359-an-opposite-corner-pushout-reverses-the-incoming-hom-defect.md` and
`2026-10-25-032359-the-identity-domain-source-has-full-first-source-and-simple-covers.md`.
Write Jrest=J_(1-f). The natural cover P_W->U_r has exact kernel

```text
J=X+Jrest+S2^(m-1).                                     (1)
```

Its literal embeddings are

```text
j_X(eta)=D eta-C(h eta)-Y_m(f eta)-P0(r eta),
j_J(a)=C a,
j_k(1)=Y_k z-Y_(k-1) f,       2<=k<=m.                   (2)
```

The P0 term in j_X is a coefficient-row map. There is no relation
killing Y_1 z. All signs in (2) retain the supplied source convention.

Now change the second source, rather than the first target:

```text
D=A_C=A/kz_2,       V=D,       pi=id_D,
M=Hom_k(D,B_b),     B=R semidirect M,
E=U_r(first)+D(second),
(u,v)theta=(theta(v),0),
G=R+Z+S2+E,        H=Hom_B(G,-).
```

Thus

```text
EM=B_b(first),       ann_M E=U_r(first),
E/EM=W_m(first)+D(second).                              (3)
```

The source is basic and its evaluator is split local, by
`2026-10-25-032359-the-identity-second-quotient-has-a-complete-negative-unit-cartan-matrix.md`.
Its scalar-zero endomorphisms are exactly

```text
[ alpha q    beta ]
[    0         0  ],
alpha:W_m->U_r,       beta:D->U_r.                       (4)
```

The supplied ordinary maps factor through old projectives and have
ordinary radical image. For beta this also follows by composing
with A->D and using the proved A->U_r factorization. The removed
second kernel L does not occur in (3) or (4).

## 2. The complete minimal R1 cover

Put R1=rad P1. The 2m+1 directed maps from W_m are

```text
ell_i:Y_i head -> a'-c,       1<=i<=m,
d_i:Y_i head -> d,           1<=i<=m,
j_A:W_m -> A -> R1.
```

The first two families are the zero-Q_A extensions of the tower
maps; the last is the actual quotient followed by inclusion. They
are the ordinary maps constructed in
`2026-10-25-023143-the-loopless-negative-unit-tower-retains-an-actual-cut-target-return.md`.

Every D->R1 map has coefficient-terminal image. Indeed, the only
directed A->R1 map is its scalar inclusion. It sends the coefficient
z_2 nontrivially, so cannot descend to D=A/kz_2. The remaining maps
from A factor its two terminal-head quotients through S2. Hence D
adds no directed component to the approximation.

Compose the 2m+1 maps with q on first U_r and put zero on second D.
Their sum is

```text
Theta:E^n -> R1,       n=2m+1.                           (5)
```

This map is full for G. The ordinary cover P0+P2^3->R1 factors
through the first-W maps; its lift through P_W->U_r supplies that
same factorization for (5). Old projective, Z and S2 maps lift the
ordinary cover. Every E-source map factors W_m+D in (3), where
the displayed directed maps handle W_m and the remaining maps
factor retained projectives or S2. In particular the second D maps
just proved terminal-valued require no additional evaluator copy.

The map is right minimal. On Hom(E,R1), use the 2m+1 independent
directed-head functionals on first W_m. Composing with (4) kills
these functionals, since both alpha and beta have ordinary radical
image in U_r and q preserves that radical image. The classes of
all components of (5) therefore remain independent modulo
rad End_B(E). Fullness and split localness give an actual minimal
projective cover after applying H.

## 3. Actual B-kernel and its represented annihilator reduction

Let

```text
varphi:U_r^n -> R1
```

be the sum in (5) restricted to first copies. Define the ordinary
R-module

```text
N_R1=ker varphi.                                        (6)
```

The actual B-kernel C=ker Theta has underlying R-module

```text
C=N_R1(first)+D^n(second).                              (7)
```

The inherited evaluation sends its j-th second D into the j-th
copy of B_b inside N_R1. Thus

```text
CM=B_b^n,       ann_M C=N_R1.                            (8)
```

This action is not discarded in (7). Nevertheless it disappears
sourcewise after H for a precise reason. For E->C, the coordinate
maps into E have scalar parts lambda_j. Composing with Theta and
using the independent minimal classes from Section 2 forces every
lambda_j=0. Formula (4) then puts the whole image in N_R1. Every
inflated retained source is already annihilator-valued. Therefore
the inclusion gives a natural equality

```text
H(C)=H(N_R1),
0 -> H(N_R1) -> H(E)^n -> H(R1) -> 0.                   (9)
```

Unlike the previous second-kernel case, (8) supplies no literal
second X summand. The relative syzygy is the genuinely coupled
ordinary kernel (6).

There is also an exact ordinary pullback sequence

```text
0 -> B_b^n -> N_R1
  -> ker[W_m^n --(ell_i,d_i,j_A)--> R1] -> 0.            (10)
```

It follows by taking kernels in q^n:U_r^n->W_m^n. No splitting
of (10) is asserted.

## 4. A split projective map supplies a usable presentation

Set

```text
Q1=P0+P2_a+P2_c+P2_d,
psi:Q1->R1,
psi(p,xi,eta,zeta)=nu(p)+a'xi+c eta+d zeta,
nu:P0->J1,       nu(e0)=1.
```

Its actual ordinary kernel is

```text
Omega_R R1=R0+X+X,
kappa_1(t,eta,zeta)=(t,-nu(t)-f eta-h zeta,eta,zeta).       (11)
```

Indeed a kernel vector has no P2 head, because a',c,d are independent
directed terminal heads. Its P0 head is zero as well: at vertex
zero the other terms have augmentation zero. Thus t lies in R0
and all three P2 coordinates lie in X. The coefficient equation
then uniquely eliminates xi as in (11). Conversely (11) is an
R-map and lies in the kernel. This proves the decomposition with
its embedding, rather than by a dimension count.

Label the n copies of P_W by ell_1,...,ell_m,d_1,...,d_m,j.
There is an explicit projective map

```text
F:P=P_W^n -> Q1                                         (12)
```

lifting varphi. On projective heads its only nonzero values are

```text
ell_i-copy:  Y_i -> P2_a head - P2_c head;
d_i-copy:    Y_i -> P2_d head;
j-copy:      C -> P2_c head,       D -> P2_d head,
             P0 e0 -> (e0,z20(f-1),0,0).
```

The last coefficient vector is a legitimate P0->P2 map because
f-1 belongs to I. Its psi image is 1+(f-1)=f, exactly the first
row of the A inclusion. All other projective-head values of F are
zero. Thus `psi F=varphi p_U^n`, where p_U:P_W->U_r is the supplied
cover.

The map F is split onto. Here is one actual section sigma. Put

```text
sigma_c=C in the j-copy,
sigma_d=D in the j-copy,
sigma_a=Y_1 in the ell_1-copy + C in the j-copy.
```

Let mu:P0->P2 send e0 to z20(f-1). Then

```text
sigma_0=P0 in the j-copy - sigma_a mu.                   (13)
```

Equations (12)--(13) give F sigma=id_Q1. In particular

```text
P=Q1+P_extra,
P_extra=ker F
       ≅ P0^(n-1)+P2^(n(m+2)-3).                       (14)
```

These are elementary projective-coordinate operations, with the
section specified; they do not split the subsequent relation quotient.

## 5. The exact coupled relation map

The n copies of J in (1)--(2) inject into P and lie in ker(psi F).
Using (11)--(14), the precise presentation of (6) is

```text
N_R1 ≅ (R0+X+X+P_extra) / image(J^n),                    (15)
```

where a relation vector v in J^n maps to

```text
( kappa_1^(-1) F(v),       v-sigma F(v) ).               (16)
```

Every symbol in (16) is an actual map defined above. This gives a
reproducible ordinary module presentation without selecting bases
of the large coefficient algebra.

The following table makes its first three coordinates explicit.
Entries are in order (R0,X_c,X_d); unspecified entries are zero.

| Source relation and copy | kappa_1^(-1) F(v) |
| --- | --- |
| j_X(eta) in the j-copy | `(-P0(r eta),-h eta,eta)` |
| j_J(a) in the j-copy | `(0,a,0)` |
| j_X(eta) in the ell_m-copy | `(0,f eta,0)` |
| j_X(eta) in the d_m-copy | `(0,0,-f eta)` |
| j_k in an ell_i-copy, k=i>=2 | `(0,-z,0)` |
| j_k in an ell_i-copy, k=i+1 | `(0,f,0)` |
| j_k in a d_i-copy, k=i>=2 | `(0,0,z)` |
| j_k in a d_i-copy, k=i+1 | `(0,0,-f)` |

In particular the displayed R0 and X summands in (15) are not
asserted to survive as direct summands. The relation maps can
reach them, and (16) retains their simultaneous P_extra coordinates.
Discarding those graph coordinates would change the ordinary
kernel and is not justified.

For bookkeeping only,

```text
dim U_r=(3m+3)d-m+3s+9,
dim N_R1=(2m+1)dim U_r-(3d+3),       s=dim fT.             (17)
```

The proof of (15) is the exact quotient construction, not this
dimension identity.

## 6. Current dependencies and the subsequent closure

The companion source proof
`2026-10-25-032359-the-identity-domain-source-has-full-first-source-and-simple-covers.md`
constructs the full current cover P_W->U_r and the unchanged full
X cover. Its consequences include

```text
Omega H(U_r) ≅ H(X)+H(Jrest) modulo projectives,
Omega H(X) contains H(R1)+H(R0) modulo projectives.
```

Combining these inputs with (9) gives a precise intermediate module:
N_R1 is the quotient (15)--(16). An actual U_r or X return inside
its represented functor would have a homological consequence, but
none is established in this note. Conversely the existence of the
presentation does not prove finite projective dimension.

The identity-domain source has basic determinant -1 at m=d-1,
by the separate source/Hom note. The former fixed-second-kernel
obstruction does not apply, because its second L has been removed
literally. Equations (9) and (15) retain the new coupled kernel
rather than transferring that earlier return.

## Subsequent closure

The same identity-domain algebra has infinite global dimension by
[the attached-row projective-dimension argument](2026-10-25-032359-the-identity-domain-construction-has-incompatible-projective-dimension-bounds.md).
That proof uses the actual full approximations and a nonsplit kernel
extension; it does not require a direct-summand return from the coupled
radical kernel. The present calculation remains its construction evidence.

Source provenance: frozen scratch SHA256 `bc2c1b1b21dfffa0fadc71a886485e150f1b435f207050155be76aa8eb716890` before date, link, and current-status normalization.
