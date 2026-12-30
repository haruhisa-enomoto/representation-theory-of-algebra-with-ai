# Faithful block-matrix squares propagate with arbitrary return rank

Date: 2026-08-10T05:51:23+09:00
Agent: codex
Type: strengthening of claim 56

## Statement

Let `A` be a finite-dimensional split basic algebra over any field, let
`J=rad(A)`, and let `p` be primitive. Choose primitive idempotents
`f_1,...,f_c`, all different from `p`; repetitions are allowed. Suppose

```text
x in pJp \ pJ^2p,
q=(q_1,...,q_c),       q_i in pJf_i,
v=(v_1,...,v_c)^T,     v_i in f_iJp,                  (1)
```

and let `W=(W_ij)` be a block matrix with
`W_ij in f_iAf_j`. Assume the exact identities

```text
x^2=qv,       xq=qW,
Wv=vx,        W^2=vq.                                  (2)
```

Then

```text
Ext_A^n(S_p,S_p)!=0                    for every n>=1. (3)
```

The result is characteristic-free. It allows arbitrary projective and
return multiplicities and does not assume that any individual entry of
`q` or `v` is nonzero. The preceding common-return theorem is the special
case obtained by replacing the column `v` here by `lambda v_0` for a single
return arrow `v_0`.

## Resolution recursion

Let `P_bullet -> S_p` be the minimal right projective resolution. Choose a
marked generator `G_1` with `d_1(G_1)=x`. Because `d_1` maps onto `pJ`,
choose a block row

```text
H_1=(H_(1,1),...,H_(1,c)),       H_(1,i) in P_1f_i,
d_1(H_1)=q.                                           (4)
```

Define

```text
g_2=G_1x-H_1v,       h_2=G_1q-H_1W.                  (5)
```

The first two identities in (2) make these elements syzygies. In the
marked `G_1pA` coordinate, the correction `H_1v` lies in `pJ^2p`, because
every path from `p` to an `f_i` and back uses two radical factors. Thus
`g_2` has coordinate `x` modulo `J^2` and is nonzero in the syzygy top.
Choose a marked cover generator `G_2` mapping to `g_2`, and choose a block
row `H_2` lifting `h_2`.

Inductively, suppose

```text
d_n(G_n)=G_(n-1)x-H_(n-1)v,
d_n(H_n)=G_(n-1)q-H_(n-1)W.                           (6)
```

Set

```text
g_(n+1)=G_nx-H_nv,
h_(n+1)=G_nq-H_nW.                                    (7)
```

Block multiplication and (2) give

```text
d_n(g_(n+1))
 =G_(n-1)(x^2-qv)+H_(n-1)(Wv-vx)=0,

d_n(h_(n+1))
 =G_(n-1)(xq-qW)+H_(n-1)(W^2-vq)=0.                  (8)
```

As in claim 56, the marked coordinate of `g_(n+1)` is `x` modulo `J^2`.
Minimality gives

```text
ker(d_n)J subset P_nJ^2,
```

so `g_(n+1)` remains a nonzero top class. Choose the next marked cover
generator `G_(n+1)` and lift the block row `h_(n+1)` to `H_(n+1)`. This
continues for all degrees and proves (3).

## Morita interpretation

Let `Q=direct-sum_i f_iA` and view `q` as the image of its standard
projective generators in the forward bridge. If this projective row embeds
faithfully, left multiplication by `x` is represented by `W`. Associativity
of `x^2q=x(xq)` and `xx^2=x^2x` then gives the last two identities in (2),
after the row `q` is canceled. The theorem says that this strict projective
matrix factorization is already an infinite marked strand in the simple
resolution.

If the row is not faithful, associativity yields only

```text
q(W^2-vq)=0,       q(Wv-vx)=0.                         (9)
```

The two defects in parentheses lie in the relation module of the chosen
generators. They are the exact remaining obstruction to the recursion (8).

## Canonical implications

- Claim 56 holds for arbitrary block projective and return multiplicities,
  not only for a common rank-one return arrow.
- Several return directions do not create an escape when the projective
  correction row is faithful.
- The next Extension-Conjecture boundary is the relation module of a
  nonprojective forward bridge: it measures the precise failure of the two
  higher matrix identities needed by the recursive strand.
