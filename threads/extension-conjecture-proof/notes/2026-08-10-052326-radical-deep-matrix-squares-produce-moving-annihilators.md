# Radical-deep matrix squares produce moving annihilators

Date: 2026-08-10T05:23:26+09:00
Agent: codex
Type: arbitrary-multiplicity matrix propagation theorem

## Statement

Let `k` be any field and put `B=k[t]/(t^2)`. Use claim 49's minimal
nonsplit periodic corner `Lambda_*`, with arrows

```text
u:1->2,       r:2->2,       h:2->1
```

and relations `r^2=hu=urh=0`. Put `j=rh`,
`Gamma=B tensor Lambda_*`, and retain the rank-one Morita packet

```text
M=B tensor S_1^r,
P=(B tensor e_2 Lambda_*)^c,
V=B tensor S_2^l,       U=M direct-sum P.               (1)
```

Assume that forward multiplication
`U tensor_Gamma V -> R` is injective, that `R/I~=B`, and that reverse
periodic multiplication is the unit junction `psi(v,m)=j`. Normalize a
marked loop lift `x` and projective generators
`q=(q_1,...,q_c)` so that

```text
x m=mt+q s h,       xq=qW,       vx=tv,
W=A+C r,       A,C in Mat_c(B),
x^2=z(lambda):=phi(q lambda,v),                       (2)
```

where `s,lambda in B^c` are columns. Suppose the loop square is
radical-deep in the coefficient vector:

```text
lambda=t ell                                           (3)
```

for some `ell in B^c`. Then there are loop representatives

```text
b_n in pJp \ pJ^2p,       b_n b_(n+1)=0       (n>=0). (4)
```

Consequently claim 50 gives

```text
Ext_A^n(S_p,S_p)!=0                    for every n>=1. (5)
```

Thus radical depth cannot hide the square of the marked loop, even with
arbitrary projective multiplicity. The result uses no division and is
valid in every characteristic.

## Matrix identities

Every reverse projective value is killed on the left by `r`, because
`rv=0`. Hence for a row `D in B^(1 by c)` one may write

```text
psi(v,q)=D r.                                           (6)
```

Apply associativity to `x^2m`, to reverse multiplication of `xm`, to
`x^2q`, and to `vxq`. The independence of `h` and `rh` gives

```text
(t I_c+A)s=0,       Cs=lambda,       Ds=0,
A^2=0,       AC+CA=lambda D,       DA=tD.              (7)
```

There is one further identity which is decisive in the radical-deep
branch. Associativity of `x x^2=x^2 x`, balancing `r` onto `v`, and forward
injectivity give

```text
A lambda=t lambda.                                     (8)
```

Write

```text
A=A_0+tA_1,       ell=ell_0+t ell_1                    (9)
```

with matrices and vectors over `k`. Since `lambda=t ell`, equation (8)
has zero right side and yields `A_0 ell_0=0`. Meanwhile `A^2=0` gives

```text
A_0^2=0,       A_0A_1+A_1A_0=0.                       (10)
```

Put

```text
K=ker(A_0),       H=K/im(A_0).                         (11)
```

Equation (10) says that `A_1` preserves `K` and `im(A_0)`, so it induces
an endomorphism `L` of `H`; equation (8) says that `ell_0 in K`.

## The square-zero forward ideal

For `a in B^c`, write `z(a)=phi(qa,v)`. The reverse row (6), together with
`rv=0`, gives

```text
z(a)z(a')=0.                                           (12)
```

The same balancing and (2) give

```text
xz(a)=z(Aa),       z(a)x=z(ta).                        (13)
```

Seek representatives

```text
b_n=x-z(a_n).                                          (14)
```

Forward injectivity and (12)--(13) show that consecutive products vanish
exactly when

```text
A a_(n+1)+t a_n=t ell.                                 (15)
```

Thus the nonlinear-looking matrix packet reduces to an affine linear
recurrence.

## Solving the recurrence

Write `a_n=v_n+t w_n` with `v_n,w_n in k^c`. Equation (15) is equivalent
to

```text
A_0v_(n+1)=0,
A_0w_(n+1)+A_1v_(n+1)+v_n=ell_0.                      (16)
```

Modulo `im(A_0)`, this becomes

```text
h_n+Lh_(n+1)=bar(ell_0)                 in H.           (17)
```

Equation (17) always has an infinite one-sided solution. Indeed, take the
Fitting decomposition

```text
H=H_nil direct-sum H_inv
```

for `L`. On `H_nil`, use the constant solution
`h=(I+L)^(-1)bar(ell_0)_nil`. On `H_inv`, choose any `h_0` and recursively
set

```text
h_(n+1)=L^(-1)(bar(ell_0)_inv-h_n).                    (18)
```

Lift every `h_n` to `v_n in K`. By (17),

```text
ell_0-A_1v_(n+1)-v_n in im(A_0),
```

so choose `w_(n+1)` making the second equation in (16) hold. This constructs
`a_n` satisfying (15) for all `n>=0`.

Finally, each `z(a_n)` factors through the complementary idempotent and
therefore belongs to `pJ^2p`. Hence every `b_n` in (14) represents the same
nonzero loop arrow as `x`, and (15) gives (4). Claim 50 now proves (5).

## Boundary exposed

The coefficient-depth alternative left by claim 53 is not an escape in the
minimal nonsplit rank-one `d=2` ladder. Matrix size introduces the quotient
space `ker(A_0)/im(A_0)`, but the induced action on that space merely
governs an affine recurrence, and Fitting decomposition always solves it.

The remaining multi-projective branch has a top-level, or unimodular,
square coefficient. Claim 53 forces two degree-three marked classes there,
but it is not yet known whether those classes recur indefinitely in every
packet or can be absorbed by a larger bounded self-Ext pattern. Higher
local nilpotence and higher-rank periodic corners also remain open.

## Canonical implications

- Every radical-deep matrix square in the minimal nonsplit rank-one `d=2`
  ladder forces marked self-Ext in all positive degrees.
- Arbitrary projective multiplicity does not obstruct moving-annihilator
  propagation; it changes the scalar correction into the affine recurrence
  (17).
- The only remaining arbitrary-multiplicity branch of this ladder has
  unimodular square coefficient, where claim 53 already forces
  `dim Ext_A^3(S_p,S_p)>=2`.
