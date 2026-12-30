# One-projective rank-one d=2 packets force recurrence

Date: 2026-08-10T04:43:11+09:00
Agent: codex
Type: proof and closure of the full one-projective rank-one d=2 stratum

## Statement

Let `char(k)!=2` and `B=k[t]/(t^2)`. Retain the rank-one periodic
Morita-context setup with

```text
U=M direct-sum P,       P=q Gamma,
R/I~=B,       I=im(U tensor_Gamma V -> R),              (1)
```

where the forward multiplication is injective,
`M tensor_Gamma V=0`, and `P tensor_Gamma V` is free of rank one over `B`.
Suppose

```text
End_Gamma(P)=B tensor E_0,
Hom_Gamma(M,P)=B tensor H_0,                             (2)
```

where `E_0` is a finite-dimensional split local algebra and `H_0` is an
arbitrary finite left `E_0`-module under postcomposition. Let
`n=rad(E_0)`. Assume that `V` is the scalar extension of the simple at the
projective vertex, the quotient loop acts regularly on the rank-one
positive bridge Tor from both sides, and reverse periodic multiplication is
a unit.

Then

```text
Ext_A^i(S_p,S_p)!=0                    for every i>=1.   (3)
```

No cyclicity, invariant-complement, uniseriality, commutativity, or
fixed-direction condition on `Hom_Gamma(M,P)` is required. Thus the full
one-projective rank-one `d=2` packet is excluded in characteristic
different from two. The next projective-correction stratum has multiplicity
at least two and is intrinsically matrix-valued.

## Arbitrary reverse-junction direction

Write the reverse junction as

```text
j=psi(v,-)=j_0+t j_1 in B tensor H_0,       j_0!=0.     (4)
```

The nonzero reduction expresses the unit periodic multiplication. Since
`n v=0`, left `Gamma`-linearity gives

```text
n j_0=n j_1=0.                                          (5)
```

Choose a marked loop lift `x`. As in the cyclic proof, its actions and
square have the form

```text
x m=mt+f,       xq=qw,       vx=tv,
x^2=phi(q lambda,v),                                  (6)
```

with `f in B tensor H_0`, `w in B tensor E_0`, and `lambda in B`. Put
`y=psi(v,q)`. Morita associativity and balancing give

```text
(t+w)f=lambda j,
yf=0,
w^2=lambda y,                                           (7)
```

and full left `Gamma`-linearity gives

```text
b y=0                         for every b in n.          (8)
```

The forward ideal acts trivially on `V`, as in the preceding cyclic proof,
so the displayed formula `vx=tv` is exact.

## The unit branch is impossible

Suppose `lambda` is a unit. Rescale `j` by this central unit, or equivalently
write `u=lambda`; retaining a separate scalar unit in (4) changes only the
nonzero coefficients below. Equations (7) imply

```text
w j=t j.                                                (9)
```

Indeed `w^2f=0`, while `(t+w)f=lambda j`, so
`w^2f=lambda(wj-tj)`.

Decompose

```text
w=w_0+t w_1,       f=f_0+t f_1,
lambda=lambda_0+t lambda_1.                             (10)
```

The radical loop `x` is nilpotent, hence `w_0 in n`. Equations (5) and (9)
give

```text
w_1j_0=j_0.                                             (11)
```

Thus `w_1=1+a` for some `a in n`.

Since `lambda` is a unit, (8) says `b w^2=0` for all `b in n`. The
coefficient of `t` is

```text
2b w_0+b w_0a+b a w_0=0.                               (12)
```

The nilpotent-radical induction from
[`2026-08-10-042929`](2026-08-10-042929-cyclic-junction-modules-force-recurrence.md)
uses only this ring identity and gives

```text
n w_0=0,       w_0^2=0,       a w_0=0.                 (13)
```

The two coefficients of the first equation in (7) are

```text
w_0f_0=lambda_0j_0,
w_0f_1+(2+a)f_0=lambda_0j_1+lambda_1j_0.                (14)
```

Let `z=(2+a)^(-1)`. By (5) and (13), left multiplication by `z` acts as
`1/2` on `w_0`, `j_0`, and `j_1`. The second equation of (14) therefore
gives

```text
f_0=(lambda_0/2)j_1+(lambda_1/2)j_0-(1/2)w_0f_1.       (15)
```

Applying `w_0` and using (5), (13), and `w_0 in n` makes the right side
zero. This contradicts the first equation in (14), because
`lambda_0j_0!=0`. Hence

```text
lambda in tB.                                           (16)
```

This is precisely where cyclicity disappears from the proof: the possible
off-direction coefficient `j_1` need not be divisible by `w_0`; it is
already annihilated by `w_0` because it is another coefficient of a
`Gamma`-linear map from the simple bridge.

## Radical branch and recurrence

If `lambda=0`, (6) is a square-zero loop lift. Otherwise write

```text
lambda=t ell,       ell in B^times,
c=phi(q ell,v).                                          (17)
```

The scalar image of the nilpotent projective action `w` in
`(B tensor E_0)/(B tensor n)=B` is `ta` for some `a in k`. Balancing the
forward product and using that `n` and the forward ideal annihilate `V`
gives

```text
cx=x^2,       xc=a x^2,       c^2=0.                    (18)
```

If `a!=-1`, a scalar correction makes the loop square zero. If `a=-1`,
the loop representatives `b_i=x+i c` satisfy
`b_i b_(i+1)=0`. Claim 50's moving-chain theorem proves (3) in the latter
case, and ordinary square-zero propagation proves it in the former cases.

## Boundary exposed

One projective correction cannot absorb a bounded one-loop pattern when
the local quotient is the dual numbers. The proof does not depend on how
many generators or radical strings occur in `Hom(M,P)`; every coefficient
of the reverse junction is killed by the complementary radical, and that is
enough.

For projective multiplicity `c>=2`, the action `w` lies in
`Mat_c(B tensor E_0)` and the forward square coefficient is a row or column
rather than a scalar. The matrix algebra is not local, so the nilpotence and
socle argument above does not reduce `w_1` to `1+rad`. This is the first
uncovered correction packet.

## Canonical implications

- Claim 51 needs no cyclicity or fixed-direction hypothesis: every
  one-projective rank-one `d=2` junction packet forces recurrence.
- A `t`-dependent tilt of the reverse junction does not escape the proof;
  all of its coefficients are radical-annihilated by `Gamma`-linearity.
- Any remaining rank-one `d=2` Pagoda realization requires at least two
  projective correction summands.
