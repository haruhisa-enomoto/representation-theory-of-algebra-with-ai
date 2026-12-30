# The first rank-jump transfer is again between bricks

Date: 2026-08-11T05:39:27+09:00
Agent: codex

## Setup

Retain the stationary strict-local-minimum pencil of claims 44--45:

```text
U --f-->> S --h--> Z,                 d=hf,
span{t,d} subset Hom_A(U,Z),
dim S < generic-rank(t+lambda d) < min(dim U,dim Z).       (1)
```

Here `U,S,Z` are bricks,

```text
Hom(S,U)=Ext^1(S,U)=0,
Hom(Z,S)=Ext^1(Z,S)=0,
Hom(Z,U)=0.                                               (2)
```

The first pair of vanishings comes from the old two-term simple-minded
collection `{S,U[1]}`. The second comes from the mutated collection
`{Z,S[1]}`, and the last was recorded in claim 44.

Put

```text
K=ker f,                         L=coker h.                (3)
```

Both are nonzero because (1) is the strict-local-minimum orientation.

## The residual endpoints are bricks

Apply `Hom_A(-,U)` to

```text
0 -> K --i--> U --f--> S -> 0.
```

Using (2) gives

```text
End_A(U) -> Hom_A(K,U)
```

as an isomorphism. Since `U` is a brick, `Hom_A(K,U)=k i`. For every
endomorphism `x` of `K`, the composite `ix` is therefore a scalar multiple
of `i`; monicity of `i` gives `x` scalar. Hence

```text
End_A(K)=k.                                                (4)
```

Dually, apply `Hom_A(Z,-)` to

```text
0 -> S --h--> Z --pi--> L -> 0.
```

Again (2) gives `Hom_A(Z,L)=k pi`. Composing an endomorphism of `L` with
`pi` shows

```text
End_A(L)=k.                                                (5)
```

There is no reverse map between the residual endpoints. If `x:L -> K`,
then

```text
Z --pi--> L --x--> K --i--> U
```

is zero by `Hom_A(Z,U)=0`; since `pi` is epic and `i` monic, `x=0`.
Thus

```text
Hom_A(L,K)=0.                                              (6)
```

The same argument at one end gives

```text
Hom_A(S,K)=0=Hom_A(L,S).                                  (7)
```

## The first transfer map

Let

```text
bar(t):K -> L,                    bar(t)=pi t i.            (8)
```

This is the first canonical transfer of the rank jump past the
factor-through-`S` map `d`.

It cannot have full row or column rank in a counterexample. Choose vector
space splittings of the two sequences in (3), so that `d` has block matrix

```text
[1_S  0]
[ 0   0]
```

from `S direct-sum K` to `S direct-sum L`. The lower-right block of `t` is
exactly `bar(t)`. Over `k((epsilon))`, elementary block elimination of
`d+epsilon t` leaves an invertible `S`-block and a Schur complement whose
leading term is `epsilon bar(t)`. If `bar(t)` had rank
`min(dim K,dim L)`, then `d+epsilon t` would have rank

```text
dim S + min(dim K,dim L)=min(dim U,dim Z),
```

contradicting (1). Therefore

```text
rank bar(t) < min(dim K,dim L).                            (9)
```

If `bar(t)` is nonzero, (4)--(6) reduce the first jump to a nonzero map
between two smaller bricks with zero reverse Hom and with both kernel and
cokernel nonzero.

If `bar(t)=0`, then `t(K)` lies in `h(S)` and `pi t` factors through `f`.
There are unique induced maps

```text
b:K -> S,                         c:S -> L                 (10)
```

with `h b=t i` and `c f=pi t`.
Both maps in (10) are nonzero. If `b=0`, the entire pencil kills `K`, so its
rank is at most `dim S`; if `c=0`, the entire pencil has image in `h(S)`,
with the same conclusion. Either contradicts the strict left inequality in
(1). By (4), (5), and (7), (10) is a two-step zigzag of bricks

```text
K -> S -> L,
Hom(S,K)=0=Hom(L,S).                                      (11)
```

Thus the rank jump cannot disappear into nonbrick standard cohomology. It
either appears immediately as a two-sided rank-defective map between the
smaller bricks `K,L`, or is delayed through the one-way brick zigzag (11).

## Canonical implications

- The kernel and cokernel at the factor-through-middle point of the outer
  pencil are bricks, not arbitrary modules.
- The first induced map `K -> L` has zero reverse Hom and cannot have full
  row or column rank in a counterexample.
- If that map vanishes, the rank jump forces nonzero one-way maps
  `K -> S -> L` between three bricks.
