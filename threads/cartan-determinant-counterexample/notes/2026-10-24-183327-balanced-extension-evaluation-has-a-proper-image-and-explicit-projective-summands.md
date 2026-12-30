# Balanced use of the strict extension: image, annihilator, and visible splittings

Date: 2026-10-24T18:33:27+09:00
Agent: /root/field_reductions
Status: `proved/agent`, over Q; no independent audit or owner check.
No computation or source scan is used.

The parent proposed using the actual strict source extension as the
evaluation source: V=U', D=X, and V->D=rho, with evaluation into
the same K'=ker rho. This note constructs the resulting image and
annihilator and identifies explicit old-projective summands. It makes
no Hom-dimension, basicness, determinant, or global-dimension claim
for the remaining endomorphism source. The further Hom/intertwiner
problem is assigned separately to `/root/geometric_orientation`.

## 1. Source and notation

Use the exterior R,T,S and strict source from
[`2026-10-24-172237-an-exterior-coefficient-source-with-a-nonmonomial-inward-action.md`](2026-10-24-172237-an-exterior-coefficient-source-with-a-nonmonomial-inward-action.md).
Thus T=Q<x,y>/(x^2,y^2,xy+yx), I=rad T,

```text
U=(I tensor P0) direct_sum P1,       K=ker(U->X),
U'=U direct_sum P2_root direct_sum P2_s direct_sum P2_t,
K'=K direct_sum P2_root direct_sum P2_s direct_sum P2_t,
X=rad P2.
```

The coefficient algebra S has basis
1,s,t,s^2,st,ts,t^2,u=s^2t,v=st^2, and its quotient to T
sends s,t to x,y. Write

```text
N=ker(S->T)=span{s^2,t^2,st+ts,u,v}.
```

The five fixed right-S coefficients are C_i=S/rad(S)^i,
i=1,2,3,4, and C_T=T. Write U_C=C tensor_S U',
K_C=C tensor_S K', and X_C=C tensor_S X. The strict
source sequence is left-S-split, so K_C embeds in U_C
and is the kernel of rho_C.

Set

```text
M=Hom_S(X,K'),       B=R semidirect M,
E=U'_(first) direct_sum U'_(second).
```

The first copy is the evaluation target and the second is
the source. Define

```text
(u,v)m=(m(rho(v)),0).                              (1)
```

As before, precomposition on the right-R module X and
postcomposition on K' make M an R-bimodule. Equation (1)
is compatible with R and a second M action is zero. It
is therefore an actual ordinary B-module action commuting
with S. Put E_C=C tensor_S E.

## 2. The image lies in a proper annihilator

Since NX=0, every S-linear map X->K' has image in
A:=ann_N K'. This annihilator can be computed exactly.
The old K is killed by N. On the three buffer tops,
the five basis elements of N act by the following table:

```text
             root       q_s       q_t
s^2          ell1        0         m1
t^2          ell3        0         0
st+ts        ell2       -m1         0
u            m1          0         0
v            m2          0         0.
```

All leaf maps kill the buffer radical X. The t^2 row
first forces the root top coefficient to vanish; the
st+ts and s^2 rows then force the other two top
coefficients to vanish. Thus, as an actual right-R
submodule,

```text
A=K direct_sum X_root direct_sum X_s direct_sum X_t.             (2)
```

It has dimension 62+3*11=95, whereas dim K'=98.
As a left-T--right-R bimodule the buffer part is

```text
(T/I^2) tensor_k X:
```

x,y send the root radical identically to the s,t radical
copies, and kill those copies. Consequently

```text
M=Hom_T(X,A).                                      (3)
```

The evaluation trace is all of A, not a smaller subspace.
Indeed X as a left T-module is I direct_sum T direct_sum T.
For any vector a in A, a T-linear map from either free
T summand to A can send its generator to a and be zero
on the other summands. Hence

```text
E M=A_(first).                                    (4)
```

This is a proper submodule of the former full image K'.
Its S action factors through T, and is therefore not
faithful as an S action.

For an optional exact size check, the known left-T source
decomposition gives

```text
A ~= T^14 direct_sum I^2_(copies) direct_sum (T/I^2)^11.
```

Here I^2_(copies) means two copies of I, not its square.
The dimensions Hom_T(I,T), Hom_T(I,I), and
Hom_T(I,T/I^2) are respectively 3,3,4. Therefore
dim Hom_T(I,A)=92 and dim M=92+2*95=282.
This dimension is not a Hom formula for the later generator.

## 3. A split test map detects the entire second-source quotient

Although the evaluation image is smaller, the maps in M
still separate X after every right-S base change. Here
is an explicit split test map.

The old K contains the left-T submodule I tensor b,
isomorphic to I. It also contains free T orbits

```text
theta_j(t)=(delta(t) tensor a j, epsilon(t)j)
```

for coefficient vectors j in J1. Choose
j0=z_10(1) and j2=z_12(1). Their two free orbits and
I tensor b occupy independent coordinates. They define
an S-linear map

```text
phi0:X=I direct_sum T direct_sum T -> A,
(i,t1,t2) |-> i tensor b+theta_j0(t1)+theta_j2(t2).               (5)
```

There is an S-linear left inverse U'->X: read the I
coefficient of b, and the two selected free-orbit
coordinates; kill all other old coordinates and all
buffers. On the old U this is T-linear by the explicit
strict action. It remains S-linear on the buffers
because their leaf images lie in the directed terminal
space L, which this projection kills. Thus (5) is split
even as a map into U'.

For every right-S module C, C tensor phi0 is injective.
If an element of the second U_C is annihilated by all
evaluation maps, testing phi0 forces its rho_C image
to vanish. Conversely every element of K_C is killed
by evaluation. Hence the exact annihilator is

```text
ann_M E_C=U_C_(first) direct_sum K_C_(second).       (6)
```

No inference from dimension alone is used in (6).

## 4. The actual base-change images

The image of the evaluation on E_C is

```text
A_C^im=image(C tensor_S A -> U_C),                 (7)
```

in the first copy. The trace proof in Section 2 shows
that every vector in this image occurs as an evaluation.

The actual bimodule quotient U'/A is

```text
X direct_sum ((T/I^2) tensor_k S2).                (8)
```

The old U contributes X. The three buffer tops have
the root-to-s,t coefficient action, while all leaf
outputs disappear in A; this gives the second term.
Tensor right-exactness identifies (7) with the kernel
of the map from U_C to the base change of (8).

For the five fixed coefficients put b_C=(1,3,3,3,3).
Their actual inflated R-quotients are

```text
U_C/A_C^im ~= X_C direct_sum S2^(b_C),
E_C/E_CM ~= U_C direct_sum X_C direct_sum S2^(b_C).               (9)
```

Using dim U_C=(34,90,107,109,104) and
dim X_C=(4,9,11,11,11), the image dimensions in (7)
are (29,78,93,95,90). These are dimensions of images;
no injectivity of C tensor A->U_C is asserted.

In particular the previous quotient Xi plus an
R-projective evaluation source is no longer present.
The second-source U_C in (9) has its actual earlier
quotient structure, including nonprojective pieces.

## 5. Visible old projective summands and the failed hypotheses

The second U_C has the displayed R-direct buffer
summands P2^(b_C), with rho_C zero on them. Their
inclusions into E_C are B-linear by (1). Projection
back onto these second-copy buffer coordinates is
also B-linear: it is R-linear and kills every M
image, which lies in the first copy. Thus

```text
E_C ~= P2^(b_C) direct_sum E_C^red                 (10)
```

as actual B-modules. No assertion that the remaining
E_C^red is indecomposable is made.

These projections are nonzero idempotents among the
maps whose image is annihilator-valued and which kill
the evaluation image. For example, the projection
onto the second root buffer of E_4 does not commute
with s: s takes that root into the s buffer. Hence
it is an ordinary B-endomorphism invisible to the
old coefficient-intertwiner description.

The exact failures of the preceding compiler are now
visible. Its faithful S-action-image hypothesis fails
because N annihilates A. Its nilpotent-correction/basicness
argument fails because the corresponding correction
maps include the idempotents in (10). Finally its
projective-source quotient hypothesis is replaced by
(9). These facts require removing the visible old
projectives and constructing a new Hom comparison;
they do not determine the residual endomorphism algebra.

No determinant or global-dimension verdict for that
residual source is claimed here.
