# Moving square-zero chains force all-degree recurrence

Date: 2026-08-10T03:38:29+09:00
Agent: codex
Type: propagation theorem and closure of the minimal nonsplit ladder

## Statement

Let `A` be a finite-dimensional split basic algebra, let `J=rad(A)`, let
`p` be a primitive idempotent, and let `S=pA/pJ` be the corresponding
simple right module. Suppose there are elements

```text
b_n in pJp \ pJ^2p                 (n>=0)
```

such that

```text
b_n b_(n+1)=0                      (n>=0).               (1)
```

Then

```text
Ext_A^n(S,S)!=0                    for every n>=1.        (2)
```

The statement is side-independent by passing to `A^op`.

In particular, the exceptional anticommuting packet isolated in
[`2026-08-10-033047`](2026-08-10-033047-radical-iteration-ends-at-an-anticommuting-loop-packet.md)
already satisfies (1). Namely, if

```text
x^2=cx,       cx=x^2,       xc=-x^2,       c^2=0         (3)
```

with `x in pJp \ pJ^2p` and `c in pJ^2p`, put

```text
b_n=x+n c.                                                (4)
```

Then every `b_n` represents the same nonzero loop class as `x`, and
`b_n b_(n+1)=0`. Consequently the exceptional branch has marked self-Ext
in every positive degree. Combined with claims 47--51, this closes the
entire one-projective rank-one `d=2` minimal-ladder packet in
characteristic different from two.

## Moving-chain propagation

Take a minimal right-projective resolution

```text
... -> P_n --d_n--> P_(n-1) -> ... -> P_0 -> S -> 0.
```

Because `b_0` is a nonzero class in `pJp/pJ^2p`, the projective cover of
`Omega S=pJ` contains a summand `u_1A~=pA`; choose its generator so that

```text
d_1(u_1)=b_0.                                             (5)
```

Inductively suppose that `P_n` contains a distinguished summand
`u_nA~=pA` with

```text
d_n(u_n)=w_(n-1),       w_(n-1)=u_(n-1)b_(n-1).          (6)
```

Define

```text
w_n=u_n b_n.                                              (7)
```

Then (1) gives

```text
d_n(w_n)=u_(n-1)b_(n-1)b_n=0,                            (8)
```

so `w_n` lies in `Omega^(n+1)S=ker(d_n)`. It is nonzero because the
distinguished summand is a copy of `pA` and `b_n!=0`.

It remains to see that `w_n` is nonzero in the top of this syzygy. Let
`pi_n:P_n->u_nA` be the coordinate projection. Minimality of the
projective cover `P_n->Omega^nS` implies

```text
pi_n(ker d_n) subseteq pJ.                                (9)
```

Indeed, a kernel element with a nonzero scalar coefficient on `u_n`
would give a nontrivial linear relation among the chosen projective-cover
generators modulo `Omega^n(S)J`.

If `w_n` belonged to `(ker d_n)J`, applying `pi_n` to an expression
`w_n=sum_i z_i a_i`, with `z_i in ker d_n` and `a_i in J`, would give

```text
b_n=sum_i pi_n(z_i)a_i in pJ^2p,                          (10)
```

contrary to the hypothesis on `b_n`. Thus `w_n` is a nonzero marked top
class of `Omega^(n+1)S`. Its projective cover supplies a new distinguished
summand `u_(n+1)A~=pA` mapping to `w_n`, completing the induction.

Hence `pA` occurs in every positive term of the minimal resolution. Its
multiplicity in `P_n` is `dim_k Ext_A^n(S,S)`, proving (2).

## Application to the anticommuting packet

In that packet, the forward element `c=phi(q ell,v)` factors through the
complementary idempotent. Both bridge factors lie in `J`, so

```text
c in pJ^2p.                                                (11)
```

Therefore every element (4) lies in `pJp \ pJ^2p`. Using (3), for every
integer `n>=0` (viewed in `k`) one has

```text
b_n b_(n+1)
 =x^2+(n+1)xc+n cx+n(n+1)c^2
 =x^2-(n+1)x^2+n x^2
 =0.                                                       (12)
```

The moving-chain theorem applies. Notice that no single `b_n` need be
square-zero: the right annihilator of one loop lift is the next loop lift.
Possible repetition of the sequence in positive characteristic is harmless,
because every term still has the fixed nonzero image of `x` in
`pJp/pJ^2p`.

## Boundary exposed

The anticommuting normal form was not a surviving relation-syzygy
obstruction. It is a two-step version of square-zero propagation in which
the chosen loop representative changes at each stage of the minimal
resolution.

This closes the smallest nonsplit rank-one escape from the pure-power
argument: one projective correction, local quotient `k[x]/(x^2)`, and the
two-step radical ladder of claim 49. It does not settle the Extension
Conjecture. The cases not covered include longer nonsplit radical ladders,
several interacting projective corrections, higher local nilpotence
`k[x]/(x^d)` with `d>2`, and periodic corners of higher rank or multiplicity.

## Canonical implications

- A fixed square-zero loop representative is unnecessary: a sequence of
  loop representatives with consecutive products zero forces marked
  recurrence in every degree.
- The exceptional anticommuting packet satisfies this criterion via
  `b_n=x+nc`.
- The one-projective rank-one `d=2` minimal nonsplit ladder therefore cannot
  realize a bounded self-Ext Pagoda pattern.
