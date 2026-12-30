# P3208 has global dimension greater than five

Date: 2026-07-29T10:12:40+09:00

Agent: codex, with proof development by `coupled_product_e4`, independent
audit by `audit_coupled_product`, and a second relation-cap audit by
`audit_dim3_canonical`

Status: proved/agent

## Statement and conventions

Let `A` be a split-basic finite-dimensional algebra over any field with two
simples, Cartan matrix

```text
C=[[7,8],[8,9]],
```

and source-indexed radical-layer dimensions

```text
((3,3),(4,5),(3,3),(1,1),(1,1),(1,1),(1,1),(0,1)).
```

Then `gldim(A)>5`. The conclusion is invariant under opposition and
simultaneous vertex relabeling.

Use right modules `P_i=e_iA`. Betti vectors are columns indexed by
`(P_0,P_1)`, and `C beta` is the composition vector of the indicated
projective module. The two projective Loewy lengths are `8,9` on both
module sides. Claim 43 therefore gives

```text
pd(S_0)=g,       pd(S_1)=g-1
```

when the global dimension is the finite integer `g`, and makes `P_0` the
only terminal-projective index. Claim 11 gives `g>=4`.

For the right simple `S_1`,

```text
beta_0=(0,1),       beta_1=(3,0),
Omega_2=(13,16),    C^(-1)Omega_2=(11,-8).            (1)
```

## The terminal lower bound

If `g=4`, then `pd(S_1)=3`. Write `beta_3=(r,0)`. The terminal Euler
recurrence gives

```text
beta_2-beta_3=(11,-8),
```

which is impossible in the second coordinate. Hence `g!=4`.

Suppose `g=5`, so `pd(S_1)=4`, and write

```text
beta_2=(u,v),       beta_3=(p,q),       beta_4=(r,0).
```

Here `u` is the off-diagonal odd-valuation relation block and `v` is the
same-vertex block. The nine quadratic paths at source one have a
five-dimensional quotient, so

```text
v>=4.                                                   (2)
```

The terminal recurrence gives

```text
p=r+u-11,       q=v+8.                                 (3)
```

Let `T_m` record in its columns the composition vectors of `J^mP_i`. The
needed target-one rows are

```text
row_1(T_3)=(5,3),       row_1(T_4)=(2,3).
```

The terminal injection at radical power three gives

```text
5r<=2p+3q,
3r<=2u+3v+2.                                           (4)
```

Put

```text
x=[J^2 Omega_3:S_1],       y=[J^3 Omega_2:S_1].
```

Claim 13's first-radical-layer capacity for `Omega_3`, in target coordinate
one, is

```text
16+3p-8u-9v+q+x>=0.
```

After (3),

```text
x>=5u+8v+9-3r.                                         (5)
```

Claim 13's kernel packing at radical power three gives

```text
5u+3v>=x+y>=x.                                          (6)
```

Equations (5)--(6) imply `5v+9<=3r`. Combining this with (4) gives

```text
2v+7<=2u.
```

By integrality and (2),

```text
u>=v+4>=8.                                              (7)
```

No solver or presentation enumeration is used.

## The odd-relation upper bound

Finite global dimension gives Claim 45's quadratic transversality.
Claim 46's outer-wedge theorem bounds each universal cubic space by

```text
binom(3,2)3=9.
```

The actual cubic layer has dimension three, so Claim 14's
initial-relation capacity bounds the valuation-three off-diagonal
relations by

```text
9-3=6.                                                  (8)
```

There are no later odd relations.

- At valuation five, the two degree-four parent spaces are lines. The
  universal degree-five capacity is therefore either zero or the saturated
  line. It contains the actual degree-five line, so universal capacity minus
  actual child dimension is zero.
- The same argument from the two degree-six lines to the actual degree-seven
  line excludes valuation-seven relations.
- The degree-eight dimensions `(0,1)` make both universal degree-nine
  components zero. Thus the lower-generated initial ideal contains the
  entire degree-nine path space, and multiplication contains every higher
  path space.

Consequently the full off-diagonal block satisfies

```text
u<=6.                                                   (9)
```

Equations (7) and (9) contradict. Hence `g!=5`, proving the statement.

## Computational consequence

The maintained Route-1 screen recognizes this profile before homogeneous
quotient construction. In the interrupted binary production run, the old
path had already tested more than 235 million graph maps and built
2,547,278 quadratic orbits before starting degree three.

## Canonical implications

- Record P3208 as excluded through global dimension five.
- Apply this exact profile floor in later larger-global-dimension runs, so
  the already-impossible degree-five terminal tuple is not reconsidered.
