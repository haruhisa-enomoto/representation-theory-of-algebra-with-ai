# All finite uniserial junction ladders force recurrence

Date: 2026-08-10T03:53:32+09:00
Agent: codex
Type: proof and closure of the one-projective uniserial ladder stratum

Scope note: this theorem is subsumed by
[`2026-08-10-044311`](2026-08-10-044311-one-projective-rank-one-d2-packets-force-recurrence.md),
which removes uniseriality and every restriction on the junction module.

## Statement

Let `char(k)!=2`, put `B=k[t]/(t^2)`, and retain the one-projective
rank-one Morita-context setup developed in claims 47--49 and the subsequent
minimal-ladder notes. Replace the two-step
endomorphism ladder by an arbitrary finite uniserial ladder of length
`L>=2`. Precisely, suppose that for the nonprojective summand `M`, the
projective summand `P=q Gamma`, and the opposite bridge `V=Bv`, one has

```text
End_Gamma(P)=E=B[r]/(r^L),
Hom_Gamma(M,P)=E h,
P tensor_Gamma V=B(q tensor v),
r v=0,                                                   (1)
```

where `E h` is free cyclic, while `M tensor_Gamma V=0` and
`Hom_Gamma(P,M)=0`. Assume that

```text
R/I~=B,       I=im(U tensor_Gamma V -> R),
U=M direct-sum P,                                       (2)
```

the forward multiplication is injective, the quotient actions on the
rank-one positive bridge Tor are the regular `B`-actions, and the reverse
periodic junction is

```text
psi(v,m)=g(t) r^(L-1)h,       g(t) in B^times.           (3)
```

Then the marked simple has

```text
Ext_A^n(S_p,S_p)!=0                    for every n>=1.   (4)
```

Thus no bounded one-loop Extension pattern with local quotient
`k[t]/(t^2)` can use one projective correction and a finite cyclic
uniserial radical ladder. The three preceding minimal-ladder notes treat
the case `L=2`.

The structural packet (1) is nonvacuous for every `L`. One model has
arrows

```text
u:1->2,       r:2->2,       h:2->1
```

and relations

```text
r^L=0,       hu=0,       u r^(L-1)h=0.                  (5)
```

Its right simple at vertex `1` has the rank-one two-periodic resolution
alternating left multiplication by `u` and `r^(L-1)h`; the junction is the
bottom of the uniserial chain

```text
h, rh, ..., r^(L-1)h.                                  (6)
```

## Normalized loop action

Choose a loop lift and cancel its component along the junction line exactly
as in claim 48. The correction lies in the forward ideal and hence in
`p rad(A)^2p`. The resulting loop lift `x` still represents the marked
arrow and has

```text
x m=mt+q f(r)h,       deg_r f<=L-2,
x q=q w(r),
v x=t v.                                                 (7)
```

The last identity uses the regular quotient action and the fact that the
forward ideal acts trivially on `V`. Since `x^2` maps to zero in `R/I=B`,
forward injectivity and (1) give a unique `lambda in B` with

```text
x^2=phi(q lambda,v).                                    (8)
```

Put

```text
y=psi(v,q) in E.                                        (9)
```

Four elementary Morita identities now contain the entire ladder. Acting
with (8) on `m`, balancing the reverse product on `m` and on `q`, and
acting with (8) on `q`, respectively, give

```text
f(t+w)=lambda g r^(L-1),
y f=0,
t y=y w,
w^2=lambda y.                                          (10)
```

Here the equality `yf=0` uses the faithful cyclic identification
`Hom_Gamma(M,P)=E h`.

## A unit square coefficient is impossible

Suppose that `lambda` is a unit and write `u=lambda g`, also a unit. The
second and fourth equations of (10) give `w^2f=0`. The first equation then
gives

```text
0=f w^2
 =u r^(L-1)w-tfw
 =u r^(L-1)(w-t).                                      (11)
```

As `E` is free over `B` on `1,r,...,r^(L-1)`, (11) says that the constant
coefficient of `w` is exactly `t`.

Write `D=k[r]/(r^L)` and decompose uniquely

```text
f=f_0+t f_1,       w=w_0+t w_1,       f_i,w_i in D.     (12)
```

Equation (11) says

```text
ord_r(w_0)=n>=1,       w_1(0)=1.                        (13)
```

Reducing the first equation of (10) modulo `t` gives

```text
f_0 w_0=u_0 r^(L-1),       u_0 in k^times.              (14)
```

If `m=ord_r(f_0)`, then

```text
m+n=L-1.                                                (15)
```

The coefficient of `t` in the same equation is

```text
f_1w_0+f_0(1+w_1)=u_1 r^(L-1).                         (16)
```

If `n>m`, the first summand on the left has order at least `n`, whereas the
second has order exactly `m`: the constant coefficient of `1+w_1` is `2`.
It cannot disappear because `char(k)!=2`, and `m<L-1`. Hence

```text
n<=m,       so       2n<=L-1<L.                         (17)
```

The last two equations of (10), using that `lambda` is a unit, also give

```text
w^2(w-t)=0.                                             (18)
```

Expanding (18) with (12) yields

```text
w_0^3+t w_0^2(3w_1-1)=0.                               (19)
```

If the leading coefficient of `w_0` is `b`, the coefficient of
`t r^(2n)` in (19) is `2b^2`: equation (13) gives
`(3w_1-1)(0)=2`, while (17) ensures that `r^(2n)` is still nonzero in
`D`. This is impossible in characteristic different from two. Therefore

```text
lambda in tB.                                           (20)
```

The argument is the higher-ladder form of the opposite `+t` and `-t`
obstruction in
[`2026-08-10-031908`](2026-08-10-031908-the-minimal-nonsplit-ladder-forces-a-radical-deep-loop-square.md).
The extra reverse-balancing identity `ty=yw` prevents
intermediate radical coefficients from absorbing the derivative term.

## The radical branch reduces to moving annihilators

If `lambda=0`, equation (8) gives a square-zero loop lift and claim 3 proves
(4). Otherwise write

```text
lambda=t ell,       ell in B^times,
c=phi(q ell,v).                                          (21)
```

Because `x` lies in the radical of the finite-dimensional marked corner,
it is nilpotent. Hence its action `w` on `P` is nilpotent in the local
algebra `E`, so the constant coefficient of `w` belongs to `tB`; write it
as `ta` with `a in k`. Balancing the forward pairing and using `rv=0`
gives

```text
cx=x^2,       xc=a x^2.                                 (22)
```

Moreover `I` acts trivially on `V`, so `yv=0`, and Morita associativity
gives

```text
c^2=0.                                                  (23)
```

These are exactly the product identities isolated in
[`2026-08-10-033047`](2026-08-10-033047-radical-iteration-ends-at-an-anticommuting-loop-packet.md),
now independent of the ladder length. If `a!=-1`, the loop lift
`x-(a+1)^(-1)c` has square zero. If `a=-1`, the elements

```text
b_n=x+n c
```

all represent the marked loop and satisfy `b_n b_(n+1)=0`. Claim 50 then
proves (4).

## Verification of the uniserial boundary family

For the algebra (5), the residue classes

```text
e_1,e_2;
r,...,r^(L-1);
u,ur,...,ur^(L-1);
h,rh,...,r^(L-1)h;
uh,urh,...,ur^(L-2)h
```

form a basis, so its dimension is `4L`. Left multiplication by `u` from
`e_2 Lambda_L` to `e_1 Lambda_L` has kernel `k r^(L-1)h` and image
`rad(e_1 Lambda_L)`. Left multiplication by `r^(L-1)h` has that line as
its image and `rad(e_1 Lambda_L)` as its kernel. This proves exact
two-periodicity. Furthermore

```text
End(e_2 Lambda_L)=k[r]/(r^L),
Hom(S_1,e_2 Lambda_L)=k[r]h/(r^Lh),                     (24)
```

with periodic junction `r^(L-1)h`. After tensoring with `B`, this is
exactly (1), (3), and (6).

## Boundary exposed

Finite length by itself does not allow a radical ladder to absorb the
marked return. The cyclic uniserial action turns all higher coefficients
into one truncated valuation, and the two reverse-balancing equations
leave the characteristic-not-two term detected above.

The first one-projective rank-one escape must therefore be non-uniserial:
the radical endomorphism algebra must branch, or its action on
`Hom(M,P)` must have more than one cyclic string. Independently, several
projective corrections replace the scalar polynomial `w` by a matrix and
also remain outside this theorem.

## Canonical implications

- Claims 50--52 extend from the two-step ladder to every finite cyclic
  uniserial junction ladder.
- In characteristic different from two, a unit forward loop-square
  coefficient is incompatible with the two reverse-balancing identities.
- Every remaining radical coefficient gives either a square-zero loop lift
  or claim 50's moving chain, so marked recurrence holds in all degrees.
