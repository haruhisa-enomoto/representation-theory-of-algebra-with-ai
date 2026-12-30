# Complete rank-two-tail closure of `G=(8,5), Aker=(7,5)`

Date: 2026-07-23T19:04:51+09:00
Agent: codex, with proof by `dim16_22_seed_deformations`
Status: proved/agent

## Outcome

Every top-safe rank-two-tail presentation in the dimension-sixteen cell

```text
G=(8,5),       Aker=(7,5)
```

has a strict syzygy-summand recurrence over `A` or over `A^op`. More
precisely, for `R=rad(P1)`, an invariant tensor intersection gives

```text
R | Omega_A^2(R)                                         (1)
```

whenever it is nonzero. It is automatically nonzero for every cubic type
except possibly `(1,2)` and `(1,3)`; those two types satisfy the same
criterion after passing to `A^op`. Thus every rank-two tail has infinite
global dimension over its original field.

Together with claim 59's rank-one module cycle, this closes the whole
`G=(8,5), Aker=(7,5)` cell over arbitrary fields.

All modules below are right modules and paths multiply left-to-right. A
recurrence over `A^op` is sufficient because a finite-dimensional algebra
has finite left global dimension exactly when it has finite right global
dimension.

## Algebra and first kernel

Use the normal form from claim 59:

```text
X=<a,b,f>:0->1,       Y=<c,d,e>:1->0,
z=ac,       p=aca,       q=cac,       w=acac,

bd=fe=w,
ad=ae=bc=be=fc=fd=0.
```

Let

```text
E=(Y tensor X)/T=k u direct-sum V,
u=ca,       dim T=5,       dim V=3,
```

where `T` has zero `ca` coefficient. The remaining products include

```text
a ell=zeta(ell)p,       ell c=zeta(ell)q,
aq=w,       qX=0,       VY=0,       caca=0.              (2)
```

Put `D=<d,e>` and, for `t in T`, let `A(t),B(t),F(t)` be its `a,b,f`
columns. If

```text
r=dim[Q intersect (c* tensor X*)],
s=dim[Q intersect (Y* tensor a*)],
A0=A(T)<=D,
```

then orthogonality gives

```text
dim A0=3-s.                                               (3)
```

For `R=rad(P1)`, the complete first kernel is

```text
Omega(R)e0=D_z direct-sum Y_w,
Omega(R)e1=T direct-sum Y_p,                             (4)
```

with actions

```text
t c=zA(t),       t d=wB(t),       t e=wF(t),
(zx)a=px,        (py)c=wy.                               (5)
```

## Complete second kernel

Choose a complement `D=A0 direct-sum C`, so `dim C=s-1`, and let `g=p_c`
be the residual vertex-one top generator. Then

```text
top Omega(R)=C direct-sum (T direct-sum kg)
            ~=S0^(s-1) direct-sum S1^6,                 (6)
```

and the second cover is

```text
(P0 tensor C) direct-sum (P1 tensor (T direct-sum kg))
   -> Omega(R).                                          (7)
```

At vertex zero write its radical coordinates as

```text
(ell_top,ell_z,ell_w;
 t_c,t_d,t_e,t_q;
 gamma_c,gamma_d,gamma_e,gamma_q).
```

The full kernel equations are

```text
ell_top+A(t_c)=0,
ell_z+B(t_d)+F(t_e)+A(t_q)+gamma_c c=0.                  (8)
```

Because `D=A0 direct-sum C`, the first equation is equivalently
`ell_top=0=A(t_c)`; the coordinates
`ell_w,gamma_d,gamma_e,gamma_q` are free. At vertex one the full kernel is

```text
(b,f,p) tensor C
 direct-sum V tensor T
 direct-sum u tensor ker A
 direct-sum E tensor kg.                                (9)
```

In particular,

```text
dim Omega^2(R)=(3s+16,4s+18).                            (10)
```

These formulas retain every cubic type and hold over every field.

## The invariant section space

Put `B0=<b,f>` and define

```text
I(T)=T intersect (A0 tensor B0) <=D tensor B0.           (11)
```

Suppose `0!=t0 in I(T)`. Then

```text
A(t0)=0,       B(t0),F(t0) in A0.                       (12)
```

Choose a section `sigma:A0->T` of `A:T->A0` and define

```text
P_t0(lambda d+mu e)=lambda B(t0)+mu F(t0).               (13)
```

Inside the cover (7), define `i:R->Omega^2(R)` by

```text
i(c)=c tensor t0,
i(x)=x tensor t0-q tensor sigma(P_t0(x))       (x in D),
i(q)=q tensor t0,
i(ell)=ell tensor t0                           (ell in E).
                                                                    (14)
```

Equations (8)--(9) show that all vectors in (14) lie in the second kernel.
The `d,e` errors are `wB(t0),wF(t0)`; the `q` corrections cancel them
because `A sigma=1` and `aq=w`. The formulas respect every arrow action by
`qX=0`, `VY=0`, and `ell c=zeta(ell)q`.

Choose

```text
lambda:T direct-sum kg->k
```

with

```text
lambda(t0)=1,
lambda(sigma(A0))=0,
lambda(g)=0.                                             (15)
```

Apply `lambda` to the `P1` radical coordinates in (7) and kill the
`P0 tensor C` coordinates. This coordinate projection restricts to an
`A`-linear map

```text
pi:Omega^2(R)->R
```

and (14)--(15) give `pi i=1_R`. Therefore

```text
I(T)!=0  =>  R | Omega_A^2(R).                           (16)
```

The vanishing of (11) obstructs this particular coordinate split, not every
possible occurrence of `R`.

## Why one orientation always works

If `s=1`, then `A0=D`. Both `T` and `D tensor B0` lie in the
eight-dimensional hyperplane of `Y tensor X` with zero `ca` coefficient;
their dimensions are five and four. Hence

```text
dim I(T)>=1.                                             (17)
```

This already covers the entire tight locus and every other type with
`s=1`, without a grading or secondary genericity assumption.

Top-safety restricts the possible cubic types. Since the row and column
intersections of `Q` meet in `k(c* tensor a*)`, one first has `r+s<=5`.
Equality would have type `(2,3)` or `(3,2)`. In type `(2,3)`, the full
`a` column lies in `Q`; the additional row-`c` covector has a nonzero
kernel in `<b,f>`, producing a common right radical. The transpose handles
`(3,2)`. Thus

```text
r+s<=4.                                                  (18)
```

If `(r,s)=(2,2)`, write the extra row and column elements of `Q` as

```text
c* tensor beta,       eta tensor a*.
```

Then `A0=ker(eta|D)` is a line. The two-plane `A0 tensor B0` annihilates
these two tensors and `c* tensor a*`; the fourth basis element of `Q`
imposes at most one equation. Consequently `I(T)!=0`, so (16) applies.

The only remaining types with `s>1` are

```text
(r,s)=(1,2),(1,3).                                      (19)
```

Passing to `A^op` swaps `r` and `s`. In both cases in (19), the opposite
presentation has `s_op=1`, so (17) proves the opposite recurrence. This
establishes the direct-or-opposite alternative for every top-safe
rank-two-tail presentation.

## Audit of the orientation issue

The stronger assertion that the direct recurrence (1) always holds is
false and is not used. An exact `GF(2)` top-safe presentation of type
`(1,2)` has `I(T)=0` and no direct `R` summand in `Omega^2(R)`: the span of
all composites

```text
Hom(R,Omega^2 R) Hom(Omega^2 R,R) <=End(R)
```

has dimension three and omits the identity in the four-dimensional
endomorphism algebra. The opposite orientation is covered by (17).

As a finite sanity audit, `I(T)` is nonzero on 1,280 of the 1,325 exact
top-safe `GF(2)` rank-two orbits. Among the 45 vanishing cases, direct
recurrence can fail only in type `(1,2)`; the proof above does not rely on
this census.

## Canonical implications

- Remove the complete rank-two-tail branch of
  `G=(8,5), Aker=(7,5)` over arbitrary fields.
- Together with claim 59, remove the entire cell from the dimension-sixteen
  `(3,3)` frontier.
- Preserve the orientation qualifier: the direct recurrence alone is not
  universal, although a direct-or-opposite recurrence is.
