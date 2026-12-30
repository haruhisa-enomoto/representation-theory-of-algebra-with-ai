Date: 2026-07-13 09:33 JST
Agent: codex
Type: proof

# The connected non-Nakayama prefix peel passes independently on both sides

## 0. Outcome

Let `Q` have arrows

```text
a:0 -> 1,       b:1 -> 2,       c:1 -> 3
```

and, writing paths in traversal order, let

```text
A=kQ/(ab,ac).                                             (0.1)
```

I independently checked the proposed example using **right** `A`-modules.
Thus a right representation has maps

```text
M_0 --a--> M_1 --b--> M_2,       M_1 --c--> M_3,
```

with both composites from `M_0` equal to zero.  On this convention the
example is correct.  There are eight indecomposables, and

```text
R_Q(A;q)=R_S(A;q)
        =[3]_q[2]_q[3]_q[4]_q
        =1+4q+9q^2+14q^3+16q^4+14q^5+9q^6+4q^7+q^8.     (0.2)
```

The independent length-two rows on the two sides are not the same
coordinate set:

```text
Q row: (S_0,P_0),        S row: (S_1,P_0).               (0.3)
```

Each gives the exact multiplier `[3]_q`.  Both residual profiles are
`[2]_q[3]_q[4]_q`, but the S residual is not literally the module category
of the hereditary fork obtained by deleting vertex `0`.  This distinction
is load-bearing if the example is used as a model for a recursive theorem.

The proof below is a direct Hom/trace calculation, so no single-module
quotient or submodule shortcut is being used.

## 1. Indecomposables and convention check

The algebra is a representation-finite string algebra.  Its strings, up to
inversion, are the four trivial strings, the three arrows, and the one
two-arrow string joining vertices `2` and `3` through `1`.  Hence the
indecomposables are

```text
S_0, S_1, S_2, S_3,
P_0=(1 --1--> 1,0,0),
M_12=(0,1 --1--> 1,0),
M_13=(0,1,0,1),
P_1=(0,1,1,1),                                    (1.1)
```

where both outgoing maps of `P_1` are identities.  More explicitly, their
dimension vectors in vertex order `(0,1,2,3)` are

```text
P_0  =(1,1,0,0),       M_12=(0,1,1,0),
M_13 =(0,1,0,1),       P_1 =(0,1,1,1).                  (1.2)
```

Thus `P_0` has top `S_0` and socle `S_1`; `P_1` has top `S_1` and radical
`S_2 plus S_3`.  This confirms that the previously proposed list

```text
U={S_1,S_2,S_3,M_12,M_13,P_1}                           (1.3)
```

is the hereditary-fork residual on the Q side.  Under a left-module
convention these descriptions would be reversed; no such reversal is made
here.

## 2. Exact Fac closure and the Q peel

For a set `C` of indecomposables, an indecomposable `Y` belongs to
`Fac(add C)` exactly when the sum of the images of **all** maps from members
of `C` to `Y` is `Y`.  Computing these traces gives the following complete
nontrivial implication basis:

```text
P_0  => S_0,
M_12 => S_1,
M_13 => S_1,
P_1  => M_12, M_13.                                    (2.1)
```

Here the last two factors of `P_1` are its quotients obtained by killing
one radical summand.  There is no hidden direct-sum generator.  Indeed:

- only `P_0` has a map whose image covers vertex `0` of `P_0`;
- only `P_1` covers all three vertices of `P_1`;
- apart from the identity, only `P_1` covers all of `M_12` or `M_13`;
- the simple targets are covered exactly as displayed in `(2.1)`.

Consequently `(S_0,P_0)` is semantically independent from its complement:
every Q-closed fiber contains precisely

```text
empty,       {S_0},       {S_0,P_0}.                    (2.2)
```

This proves

```text
R_Q(A;q)=[3]_q R_Q(U;q).                                (2.3)
```

Inside `U`, the simples `S_2,S_3` are free coordinates, while the remaining
four coordinates form the implication poset

```text
             P_1
            /   \
          M_12 M_13
            \   /
             S_1.                                      (2.4)
```

Its order-ideal polynomial is

```text
D(q)=1+q+2q^2+q^3+q^4.                                 (2.5)
```

Therefore

```text
R_Q(U;q)=(1+q)^2 D(q)=[2]_q[3]_q[4]_q.                 (2.6)
```

## 3. Exact Sub closure and the different S peel

Dually, `X` belongs to `Sub(add C)` exactly when the intersection of the
kernels of **all** maps from `X` to members of `C` is zero.  The complete
nontrivial implication basis is

```text
P_0          => S_1,
M_12         => S_2,
M_13         => S_3,
P_1          => S_2,S_3,
{M_12,M_13}  => P_1.                                   (3.1)
```

The only multi-source implication is essential: the two quotient maps give
a monomorphism

```text
P_1 -> M_12 plus M_13,                                  (3.2)
```

because their kernels are `S_3` and `S_2`, respectively.  Thus the
direct-sum condition has again been included exactly.

No implication other than `P_0 => S_1` crosses the partition

```text
{S_1,P_0}  disjoint union
V={S_0,S_2,S_3,M_12,M_13,P_1}.                          (3.3)
```

Hence `(S_1,P_0)` is an independent S-prefix row, every residual fiber has
the three prefixes

```text
empty,       {S_1},       {S_1,P_0},                    (3.4)
```

and

```text
R_S(A;q)=[3]_q R_S(V;q).                                (3.5)
```

The coordinate `S_0` is free in the residual.  Put

```text
x=M_12, y=M_13, z=P_1, u=S_2, v=S_3.
```

The remaining rules are

```text
x=>u,       y=>v,       z=>u,v,       {x,y}=>z.          (3.6)
```

Their closed-set polynomial is obtained by conditioning on `(x,y)`:

```text
(x,y)=(0,0):  (1+q)^2+q^3,
(x,y)=(1,0):  q^2(1+q)+q^4,
(x,y)=(0,1):  q^2(1+q)+q^4,
(x,y)=(1,1):  q^5.                                      (3.7)
```

The sum is

```text
1+2q+3q^2+3q^3+2q^4+q^5=[3]_q[4]_q.                   (3.8)
```

After restoring the free `S_0` coordinate,

```text
R_S(V;q)=[2]_q[3]_q[4]_q.                              (3.9)
```

Equations `(2.3)`, `(2.6)`, `(3.5)`, and `(3.9)` prove `(0.2)`.

## 4. Audit verdict

The proposed connected example is valid, over any field for which the
standard no-band string classification above is used (in particular over
an algebraically closed field).  It is genuinely non-Nakayama: the
projective `P_1` has decomposable radical `S_2 plus S_3`.

What it establishes is a useful non-Nakayama **example** of paired
independent prefix factors.  It does not yet prove a class theorem.  The
precise paired mechanism is

```text
Q: top-S_0 quotient row (S_0,P_0),
S: socle-S_1 submodule row (S_1,P_0),
equal but coordinate-different residual rank polynomials. (4.1)
```

In particular, an induction must allow the Q and S residual coordinate
sets to differ and must prove their equality by an additional mechanism;
the shared factor `[3]_q` alone is not OP.

## Proposed ledger changes

None without owner instruction.  The example and its exact profile are
`proved/agent`; general OP remains open.
