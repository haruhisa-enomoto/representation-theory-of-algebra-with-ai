# The minimal nonsplit ladder forces a radical-deep loop square

Date: 2026-08-10T03:19:08+09:00
Agent: codex
Type: proof and exact Morita-context obstruction

## Statement

Let `k` have characteristic different from `2` and put

```text
B=k[t]/(t^2).
```

Let `Lambda_*` be claim 49's eight-dimensional algebra, with arrows

```text
u:1->2,       r:2->2,       h:2->1
```

and relations `r^2=hu=urh=0`. Write `j=rh`. Put

```text
Gamma=B tensor Lambda_*,
M=B tensor S_1^r,
P=B tensor e_2 Lambda_*,
U=M direct-sum P,
V=B tensor S_2^l.                                      (1)
```

Suppose these occur in a finite-dimensional Morita context with marked
corner `R`, injective forward multiplication of image `I`, and

```text
R/I~=B.                                                 (2)
```

Assume the quotient loop acts regularly on
`Tor_1^Gamma(U,V)~=B` from both sides and the reverse multiplication of the
periodic generator is a unit. Then one may choose a loop lift `x`, still
representing the marked loop modulo `rad(A)^2`, for which

```text
x m=mt+s h                                               (3)
```

with no `j` component. Write `q` for the projective generator of `P`. There
are unique `A(t),C(t),lambda(t) in B` such that

```text
x q=q(A+C r),
x^2=phi(q lambda,v).                                    (4)
```

Then

```text
lambda(t) in tB.                                        (5)
```

Equivalently,

```text
x^2 in I rad(R).                                        (6)
```

If `lambda=0`, then `x^2=0` and the marked simple has nonzero self-Ext in
every positive degree by claim 3. Otherwise the sole one-projective
rank-one escape forces the first loop square strictly below the top of the
forward ideal. In particular this minimal nonsplit ladder cannot realize a
top-level Pagoda loop-square factorization in characteristic zero.

## The reverse junction has no higher off-line term

The map `psi(v,-):M->P` is determined by an element of

```text
Hom_Gamma(M,P)=B h direct-sum B j.                       (7)
```

Because `V=B tensor S_2^l`, the radical loop `r` annihilates `v` on the
left. Balancing gives

```text
r psi(v,m)=psi(rv,m)=0.                                 (8)
```

Now `rh=j` and `rj=0`. Thus (8) kills the `h` coefficient in (7), and

```text
psi(v,m)=g(t)j                                          (9)
```

for some `g(t) in B`. The product
`H^(-2) tensor_B H^(-2)->H^(-4)` has coefficient `g(t)` on the canonical
two-period splice. The assumed unit multiplication therefore says

```text
g(t) in B^times.                                        (10)
```

Any initial `j` component in the loop correction can now be cancelled by
subtracting one forward element, exactly as in claim 48. This produces (3)
without changing the loop modulo `rad(A)^2` or its quotient action.

Since `I` acts trivially on the regular positive bridge Tor and
`End_Gamma(V)=B`, it acts trivially on `V` itself. Hence the right action of
the corrected loop is exactly

```text
v x=t v.                                                (11)
```

## The second-order Morita identities

Put

```text
w=A+C r in End_Gamma(P)=B[r]/(r^2),
y=psi(v,q) in B[r]/(r^2).                               (12)
```

Apply `x^2=phi(q lambda,v)` to `m`. From (3), (4), (9), and Morita
associativity,

```text
x^2m=s(t+A)h+sCj=q lambda g j.                          (13)
```

The two vectors `h,j` are `B`-independent, so

```text
s(t+A)=0,
sC=lambda g.                                            (14)
```

Balancing the reverse pairing against (3) and (11) gives

```text
psi(vx,m)=psi(v,xm),
tgj=tgj+s y h,
s y h=0.                                                (15)
```

Finally apply (4) to `q`:

```text
q w^2=x^2q=phi(q lambda,v)q=q lambda y,
w^2=lambda y.                                           (16)
```

## A unit forward coefficient is impossible

Suppose for contradiction that `lambda` is a unit. The second identity in
(14), together with the unit `g`, forces both `s` and `C` to be units of
the local ring `B`. The first identity in (14) then gives

```text
A=-t.                                                   (17)
```

Since `s` is a unit, (15) gives `y h=0`. Equations (16) and (17) therefore
imply

```text
0=w^2h=(-t+C r)^2h=-2tCj.                               (18)
```

But `tCj` is nonzero: `C` is a unit and the external tensor factor makes
`Bj` a free copy of `B`. Since `char(k)!=2`, equation (18) is impossible.
Therefore `lambda` is a nonunit of `B`, proving (5).

To obtain (6), write `lambda=t lambda_1`. By (11) and balancing of the
forward pairing,

```text
phi(q t lambda_1,v)
 =phi(q lambda_1,tv)
 =phi(q lambda_1,vx)
 =phi(q lambda_1,v)x in I rad(R).                       (19)
```

## Boundary exposed

Claim 49's radical ladder is genuine, but its first interaction with the
ambient marked loop has a characteristic-zero derivative obstruction. The
two possible actions on the projective correction are forced to contain
opposite `+t` and `-t` contributions. Squaring produces the coefficient
`2`, and a top-level forward factorization cannot absorb it.

The conclusion is deliberately only radical depth, not strict nilpotence.
The identity `x^2=cx` with `c in I` may still occur. Replacing `x` by
`x-c` does not automatically square to zero because the relevant forward
elements need not commute with `x`. A closing argument must either iterate
the forced right-radical depth through the nilpotent forward ideal, or show
that this deeper relation creates an additional marked return. The local
Morita identities alone do not justify either step yet.

## Canonical implications

- In characteristic zero, the minimal nonsplit rank-one ladder cannot carry
  a top-level loop-square factorization.
- The only one-projective escape has `x^2 in I rad(R)`; the forward relation
  is forced one radical layer deeper.
- The next exact issue is iteration of this radical depth, not the existence
  of the nonsplit periodic corner.
