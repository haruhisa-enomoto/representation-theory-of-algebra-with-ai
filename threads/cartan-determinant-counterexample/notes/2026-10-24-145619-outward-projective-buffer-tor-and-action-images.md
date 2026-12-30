# The outward projective buffer has a nonzero action-kernel defect

Date: 2026-10-24T14:56:19+09:00
Agent: /root/graded_realization (constructing); /root (recording)

Status: proved/agent over every field; not independently audited or
owner-checked. No computation or endomorphism-algebra calculation.

Use the source and maps from
[`2026-10-24-145619-relative-source-tensor-actions-and-the-strict-lift-obstruction.md`](2026-10-24-145619-relative-source-tensor-actions-and-the-strict-lift-obstruction.md):
0→I→U --rho→X→0, A^3=0, rho A=t rho. That sequence splits over
S3=k[t]/t^3 by the explicit section there. This note constructs only
the indicated buffer's tensor defects and action images.

## 1. Buffer and exact quotient coordinates

Let S4=k[t]/t^4, U'=U⊕U, rho'(u,v)=rho(u), and

```text
A'(u,v)=(Au,u),       I'=ker rho'=I⊕U.
```

Then (A')^r(u,v)=(A^r u,A^(r-1)u) for r≥1. In particular
(A')^3(u,v)=(0,A^2u), (A')^4=0, and rho'A'=t rho'. The source
quotient X has S4-module type Z_3^2⊕Z_2, where Z_j=S4/(t^j).

For 1≤l≤4, there is the actual R-module isomorphism

```text
U'_l=U'/(A')^lU' → U⊕(U/A^(l-1)U),
[(u,v)]↦(u−Av,[v]).                               (1)
```

At l=1 the second summand is zero. Its inverse sends (n,[z]) to
[(n+Az,z)], which is independent of the representative. The induced
quotient map is

```text
rho'_l(n,[z])=rho(n)+t rho(z) modulo t^lX.          (2)
```

The second term is well-defined modulo t^lX because rho A=t rho.
Thus the action image can be described by literal R-linear maps,
not only abstract dimension counts.

## 2. Kernel of the induced I' map

Write Delta_l=ker(I'/(A')^lI'→U'/(A')^lU'). By definition

```text
Delta_l=(I' intersect (A')^lU')/(A')^lI'.
```

Let G_l(u)=(A^l u,A^(l-1)u). The intersection condition is
t^l rho(u)=0. Its quotient by G_l(I), using
ker G_l=ker A^(l-1), gives a natural R-module isomorphism

```text
Delta_l ≅ X[t^l]/rho(ker A^(l-1))
        = X[t^l]/X[t^(l-1)].                       (3)
```

The last equality follows from the explicit S3-linear section of rho.
Here X[t^0]=0 and X[t^3]=X. More explicitly, for x in X[t^l],
choose any u with rho(u)=x and send it to

```text
(A^l u,A^(l-1)u) modulo (A')^lI'.                 (4)
```

Changing u by an element of I changes this by (A')^lI'. Classes
in X[t^(l-1)] vanish because they have lifts in ker A^(l-1).
This gives the actual embedding of the defect into I'_l. It is
R-linear, although the optional section used to choose lifts need
not be R-linear.

In the fixed A38 representation of X, the modules (3) are

```text
Delta_1 ≅ Delta_2:
    dimension vector (1,1,1), a and a' identities, all other arrows zero;
Delta_3:
    dimension vector (0,1,1), a' identity, all other arrows zero;
Delta_4=0.
```

In all these modules J acts zero. Thus the defect is nonzero and
has dimensions 3,3,2 at the first three lengths. It is precisely the
image of the Tor connecting map in the tensor exact sequence; no
claim is made that the entire Tor group equals that image.

For reference the ranks of A,A^2 on U are 29,13, and on I are
24,11. These follow from the established S3-types
U=S3^13⊕Z_2^3 and I=S3^11⊕Z_2^2. Consequently

```text
l                         1    2    3    4
dim I'_l                 45   58   71   82
dim U'_l                 45   61   77   90
dim Delta_l               3    3    2    0
dim action image J_l     42   55   69   82
dim X/t^lX                3    6    8    8.
```

In particular the S4 sequence is not split. Equivalently its module
types are U'=S4^13⊕Z_3^3⊕Z_1^29 and
I'=S4^11⊕Z_3^2⊕Z_1^32; the nonzero defect already establishes the
failure without relying on these types.

## 3. Correct action image and annihilator

Set D'=S4 tensor S1, V'=S4 tensor P1,
M'=Hom_S4(D',I'), B'=R semidirect M', and E'=U'⊕V'. Define
E'_l=Z_l tensor_S4 E'. The action is evaluation followed by the
actual map I'_l→U'_l. Therefore

```text
E'_l M'=J_l=im(I'_l→U'_l)=ker rho'_l,              (5)
```

where rho'_l is the explicit map (2). In particular its image is
not generally I'_l. At length one, (1) identifies J_1 with I+AU
inside U; the higher images are the kernels of (2).

Nevertheless J_l is faithful as a Z_l-module, so there is no extra
annihilator on the D'_l action top. Here is an actual vector detecting
this rather than a freeness assumption. Let

```text
tau=(-ac,0,d) in I,
A tau=(ad,−ac,0),       A^2 tau=(0,ad,0).
```

The vector (tau,0) in I' has nonzero t^(l-1) image in U'_l for
every l: for l=1 its first U-coordinate has nonzero z component;
for l=2 its first coordinate A tau has nonzero x component, whereas
(A')^2U' has first coordinate in A^2U; for l=3 its first coordinate
A^2 tau is nonzero, whereas (A')^3U' has first coordinate zero;
and for l=4 its image is (0,A^2 tau), nonzero. Over Z_l, a module
with t^(l-1) acting nontrivially is faithful.

Evaluation against all elements of M' now proves the exact formulas

```text
ann_M' E'_l=U'_l⊕(Z_l tensor K1),
E'_l/E'_lM'=X/t^lX ⊕ (Z_l tensor P1).              (6)
```

The dimensions of E'_l are 58,87,116,142. These follow from (1)
and V'_l=P1^l. They are not endomorphism-algebra dimensions.

This freezes only the tensor kernel, its actual embedding, and the
action images/annihilators. It asserts no Cartan determinant or
projective dimension for a new endomorphism algebra.

## Canonical implications

This operation creates actual tensor kernels in three truncations. These nonzero kernels alone do not remove the old recurrence; the separate outward-buffer obstruction identifies the correct approximation.
