# Every nonzero rank-two top-layer quotient is singular

Date: 2026-07-29T00:01:09+09:00

Agent: codex

Status: proved/agent

## Statement and conventions

Let `A` be a finite-dimensional split-basic algebra over a field with two
simple modules, finite global dimension, and `det C(A)=-1`. Use the
mathematical Cartan convention

```text
C_ij=dim e_i A e_j,
```

with paths written left to right. Let `L=LL(A)`. In Claim 44's notation,
let `t` and `s` index the longer left and right projectives, so

```text
J^(L-1)=e_s J^(L-1)e_t.
```

If `s!=t`, then

```text
C_(t,s)
 >= #(arrows t->s)+(L-4)/2
 >= L/2
 >= 3.                                               (1)
```

For every nonzero vector subspace

```text
0!=U<=J^(L-1),
```

`U` is a two-sided ideal and `A/U` has nonunit Cartan determinant. Hence

```text
gldim(A/U)=infinity.                                 (2)
```

This exhausts top-layer descent by algebra dimension. It does not prove that
the original algebra `A` has infinite global dimension.

## Opposite-corner lower bound

Assume `s!=t`. Claim 44 says that the peak vertices coincide exactly when
`L` is odd, so `L` is even. Claim 10 gives `J^4!=0`, hence `L>=5`, and
therefore `L>=6`.

Since there are only two vertices, `s` indexes the shorter left projective
in this case. Choose a nonzero length-`L-2` path

```text
w=alpha_1 ... alpha_(L-2)
```

in `J^(L-2)/J^(L-1)` ending at `s`. Its even length and bipartite support
mean that it also starts at `s`. For every odd

```text
1<=d<=L-3,
```

the length-`d` suffix `v_d` starts at `t` and ends at `s`. Its image in
`J^d/J^(d+1)` is nonzero: otherwise multiplication by the complementary
prefix would put `w` in `J^(L-1)`.

Thus `e_tAe_s` has a nonzero graded component in every odd degree

```text
1,3,...,L-3.
```

The degree-one component contributes every arrow `t->s`; the remaining
`(L-4)/2` degrees contribute at least one dimension each. This proves the
first inequality in (1). Claim 46 and Claim 10 imply at least two arrows in
each direction for a determinant-minus-one finite-global-dimension
rank-two algebra, giving

```text
C_(t,s)>=2+(L-4)/2=L/2>=3.
```

The first inequality is sharp. Happel's determinant-one two-simple algebra
of global dimension five and Loewy length six has two arrows in the
opposite direction and one surviving cubic path, so the relevant corner has
dimension `3=2+(6-4)/2`. The example stresses the path bound; it is not in
the determinant-minus-one branch.

## Determinants of top-layer quotients

Put `T=J^(L-1)=e_sTe_t` and `u=dim U>0`. Since `JT=TJ=0`, every subspace of
`T` is a two-sided ideal, and

```text
C(A/U)=C(A)-u E_(s,t).
```

If `s=t=i`, the two-by-two determinant update is

```text
det C(A/U)=-1-u C_(1-i,1-i),
```

whose absolute value is greater than one.

If `s!=t`, the update is

```text
det C(A/U)=-1+u C_(t,s).
```

By (1), this is at least two. Thus `C(A/U)` is nonunimodular in every case.
Finite global dimension implies a unimodular Cartan matrix, so (2) follows.

The previously possible arithmetic exception

```text
u=1,       C_(t,s)=2,       det C(A/U)=1
```

is therefore empty. No square-zero repair or Yoneda multiplication analysis
remains at this boundary.

## Maintained-runner convention

The maintained `repository_cartan` is transposed: rows are path targets and
columns are source projectives. If `r_src` is its longer source-projective
index and `ell_src` the shorter one, (1) appears as

```text
repository_cartan[r_src][ell_src]
 >= arrows[ell_src]+(L-4)/2.
```

The existing radical-layer generator already implies this inequality from
the nonzero length-`L-2` layer and its odd suffixes. On the complete D29/G6
one/two-arrow Route-1 residual before the present checkpoint, the condition
applied to `147` of `185` profiles, rejected none, and was sharp on five.
It therefore warrants no separate runner screen.

## Canonical implications

- Claim 44 gains (1) and the all-top-subspace quotient conclusion (2).
- The former partial off-diagonal line exception is removed from the
  present theory map.
- Radical truncation and every proper top-layer quotient are now exhausted
  as minimal-algebra-dimension descent mechanisms in rank two.
