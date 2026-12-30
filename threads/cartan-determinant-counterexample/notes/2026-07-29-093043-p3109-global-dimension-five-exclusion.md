# P3109 has global dimension greater than five

Date: 2026-07-29T09:30:43+09:00

Agent: codex, with proof development by `coupled_product_e4` and independent
audit by `audit_coupled_product`

Status: proved/agent

## Statement and conventions

Let `A` be a split-basic finite-dimensional algebra over any field with two
simples, source-indexed radical-layer dimensions

```text
((3,3),(4,4),(3,3),(2,2),(2,2),(0,2)),
```

and Cartan matrix `C=[[7,8],[8,9]]`. Then

```text
gldim(A)>5.
```

The conclusion is invariant under opposition and simultaneous vertex
relabeling, so it holds throughout this profile's rank-two orbit.

Rows of `C` index composition-factor simples and columns index projective
sources. On the right-module side write `P_i=e_iA` and let `beta_n` be the
column of projective multiplicities in a minimal resolution. The two
projective Loewy lengths are `6,7`, so `P_0` is the shorter projective on
both module sides. Claim 43 gives

```text
pd(S_0)=g,        pd(S_1)=g-1
```

when the global dimension is the finite integer `g`, and the terminal
projective in either resolution is supported at `P_0`. Claim 11 gives
`g>=4`.

For `S_1`,

```text
beta_0=(0,1),        beta_1=(3,0),
Omega_1=(8,8),       Omega_2=(13,16),
C^(-1) Omega_2=(11,-8).
```

## The terminal lower bound

If `g=4`, then `pd(S_1)=3`. Write

```text
beta_2=(u,v),        beta_3=(r,0).
```

The terminal Grothendieck recurrence gives

```text
beta_2-beta_3=C^(-1)Omega_2=(11,-8),
```

which is impossible in the second coordinate. Hence `g!=4`.

Suppose `g=5`, so `pd(S_1)=4`, and write

```text
beta_2=(u,v),        beta_3=(p,q),        beta_4=(r,0).
```

Here `u` is the off-diagonal odd-valuation relation block and `v` is the
same-vertex block. The nine quadratic paths at source one have a
four-dimensional quotient, so

```text
v>=5.                                                     (1)
```

The terminal recurrence gives

```text
p=r+u-11,        q=v+8.                                  (2)
```

Let the source-`j` column of `T_m` be the composition vector of `J^mP_j`.
The profile gives

```text
T_2=[[6,5],[5,8]],        T_3=[[2,5],[5,4]].
```

The terminal injection at radical power two, in target coordinate zero,
is

```text
6r<=(T_3 beta_3)_0=2p+5q.
```

After (2),

```text
4r<=2u+5v+18.                                           (3)
```

Now put `x=[J^2 Omega_2:S_0]>=0`. Claim 13's stage-two, radical-power-two,
target-zero packing inequality is

```text
(T_2 beta_2)_0 >= x+[J Omega_3:S_0].
```

Since

```text
[Omega_3:S_0]=7u+8v-13,       [top Omega_3:S_0]=p,
```

this becomes

```text
p+13>=u+3v+x.
```

Using (2) and `x>=0`,

```text
r>=3v-2.                                                (4)
```

Combining (3) and (4) yields

```text
7v<=2u+26.
```

Together with (1) and integrality, this forces

```text
u>=5.                                                   (5)
```

No solver or finite enumeration is used in this calculation.

## Transverse four-planes

The characteristic-free
[transverse-four-plane lemma](2026-07-29-094631-transverse-four-plane-cubic-overlap.md)
says that for three-dimensional `X,Y` and transverse four-planes
`A,B<=X tensor Y`, with `C=tau(B)<=Y tensor X`,

```text
dim((A tensor X) intersect (X tensor C))<=7,            (6)
```

and the factor-reversed overlap obeys the same bound.

## The odd-relation upper bound

Finite global dimension gives the quadratic transversality of Claim 45.
The two four-dimensional quadratic quotient-dual spaces are therefore
transverse in the `3 by 3` path space. The lemma bounds each universal
cubic space by seven. Since the actual cubic layer has dimension three,
Claim 14's initial-relation capacity gives

```text
new odd relations of valuation three <=7-3=4.          (7)
```

There are no new odd relations of valuation five. The two quartic spaces
have dimensions `(2,2)`, so Claim 14's saturation gap says that either a
universal quintic component has dimension at most two or it is saturated
of dimension four. In the saturated case, Claim 46's transverse backward
theorem would force its cubic parent to have dimension at least `2+2=4`,
contrary to the actual cubic dimension three. Thus each universal quintic
space equals its actual two-dimensional child.

There are no odd relations of valuation seven or higher. The universal
degree-seven capacity is at most

```text
h_6(0)h_6(1)=0*2=0,
```

and vanishing at degree seven propagates to all longer paths. Therefore the
full off-diagonal second Betti block satisfies

```text
u<=4.                                                   (8)
```

Equations (5) and (8) contradict. Hence `g!=5`, proving the statement.

## Computational consequence

The maintained Route-1 screen now recognizes this exact profile before
homogeneous flags or filtered tails are constructed. In the interrupted
binary production run, this replaces a cover with `76,968` homogeneous
orbits whose first orbit had already begun a `2^38` raw-tail chart by the
preceding field-independent proof.

## Canonical implications

- Add the transverse `3 by 3` four-plane cap seven to Claim 46.
- Record the whole P3109 profile as excluded through global dimension five.
- Keep Claim 54: it remains the useful warning that transverse homogeneous
  tensor data alone does not close P3109; the present proof uses terminal
  finite-projective-dimension information.
