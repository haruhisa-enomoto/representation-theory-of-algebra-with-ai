# Rank-two determinant-minus-one algebras through dimension 23 have global dimension greater than four

Date: 2026-07-24T16:11:08+09:00
Agent: codex, with independent proof and arithmetic audit by
`rank2_g4_independent_audit`
Status: proved/agent

## Theorem

Let `A` be a split basic finite-dimensional algebra over any field, with
exactly two simple modules and

```text
det C(A)=-1,       dim_k A<=23.
```

Then

```text
gldim(A)>4.
```

Equivalently, a split-basic rank-two determinant-minus-one algebra of global
dimension four has dimension at least 24.

## Terminal projectives at global dimension four

By Claim 94 it is enough to rule out `gldim(A)=4`. Write

```text
C=[[a,b],[c,d]],
E_n(i,j)=dim Ext_A^n(S_i,S_j),
P_j=Ae_j,       R_j=e_jA.
```

In a minimal projective resolution, the last differential is an injection

```text
Q_4 -> JQ_3.                                      (1)
```

If `P_j` has maximal left Loewy length `L`, every map
`P_j -> JQ_3` kills `J^(L-1)P_j`, since its image lies in `J^LQ_3=0`.
Thus no maximal-length left projective can occur in `Q_4`.

The two left Loewy lengths cannot be equal, since then (1) would force every
fourth projective term to vanish. Let `P_l` be the unique left-long
projective and `P_s` the left-short one. Claim 14 gives `pd(S_l)>=3`. If
`pd(S_l)=3`, the diagonal Euler coordinate forces `P_l` into its terminal
`Q_3`, and the same maximal-Loewy argument contradicts injectivity. Hence
`pd(S_l)=4`, while (1) forces its last projective term to be a nonzero sum of
copies of `P_s`.

Apply the same argument to `A^op`. Its two right projective Loewy lengths
are unequal, and its fourth Ext matrix can use only the right-short
projective. The duality

```text
D Ext_A^4(S_i,S_j)
  =Ext_(A^op)^4(DS_j,DS_i)                       (2)
```

transposes the two fourth Ext matrices. Since `E_4(l,s)>0`, (2) makes
`R_l` right-short and `R_s` right-long. Thus the left and right Loewy orders
are opposite. A fourth term in the resolution of `S_s` would then contradict
the right-side support restriction in (2), so

```text
pd(S_s)=3,       supp(E_4)={(l,s)}.              (3)
```

## The shifted terminal inequality

Relabel so that `l=1` and `s=2`; thus `P_1` is left-long and `R_2` is
right-long. Put

```text
q=E_1(2,1),       y=E_2(2,2).
```

Since the terminal term for `S_2` cannot contain `P_1`, Euler with

```text
C^(-T)=[[-d,c],[b,-a]]
```

and (3) gives the exact last two terms

```text
Q_2=P_1^(b+q) direct-sum P_2^y,
Q_3=P_2^(a+1+y).                                (4)
```

The terminal injection in (4) restricts to

```text
JQ_3 -> J^2Q_2.                                  (5)
```

Looplessness gives

```text
[J^2P_1:S_1]=a-1,       [J^2P_2:S_1]=b-q.
```

Comparing `S_1` composition multiplicities in (5) yields

```text
b(a+1+y) <= (b+q)(a-1)+y(b-q),
2b+qy <= q(a-1).                                 (6)
```

For the opposite algebra, with
`x=E_2(1,1)`, the same argument yields

```text
2b+qx <= q(d-1).                                 (7)
```

The appearances of the same `b,q` in (6)--(7) follow from the opposite
Loewy orders, not from a symmetry assumption on `C`.

## Quadratic relation floors

Let the two arrow counts be `p,q`, and let `h_(2,i)` be the dimension of
the second radical layer at source `i`. The quadratic loop space at either
source has dimension `pq`, so its initial quadratic relation space has
dimension

```text
kappa_i=pq-h_(2,i).                              (8)
```

For an admissible presentation, products of the relation ideal with the
arrow ideal begin in degree three. Therefore the endpoint-preserving
minimal-relation space `I/(JI+IJ)` maps onto the initial quadratic relation
space. The standard minimal-relation interpretation of second extensions
gives

```text
y>=kappa_2,       x>=kappa_1.                    (9)
```

Combining (6)--(9), every global-dimension-four profile with the chosen
orientation must satisfy

```text
kappa_2 <= a-1-ceil(2b/q),
kappa_1 <= d-1-ceil(2b/q).                      (10)
```

The other Loewy orientation is obtained by opposition and vertex
interchange. The argument uses initial quadratic relations, so arbitrary
higher-degree tails in filtered relations are retained.

## Coarse dimension floor

Claim 14 gives strict arrow/corner inequalities `q<b` and `p<c`. Dropping
the nonnegative terms involving `x,y` from (6)--(7) forces

```text
a>=4,       d>=4,       b,c>=2.                 (11)
```

The determinant equation is `bc=ad+1`. If `a=d=4`, it would require a
factorization `bc=17` with `b,c>=2`, which is impossible. Otherwise
`a+d>=9`, hence `ad>=20`, `bc>=21`, and `b+c>=10`. Thus

```text
dim_k A=a+b+c+d>=19.                             (12)
```

This already excludes dimensions at most 18.

## Exact profiles in dimensions 19--23

For each remaining Cartan-arrow state, the computation exhausts the four
Cartan corner budgets by radical-layer dimensions, requires
`J^4/J^5!=0`, and imposes every product-splitting inequality forced by
degree-one generation. States are normalized under opposition and
simultaneous vertex interchange.

The maintained screen first compares the two left and two right projective
Loewy lengths. A tie contradicts the terminal argument; equal left-long and
right-long vertices contradict (2). For the remaining opposite-order
profiles, it applies both inequalities in (10).

The exact partition is:

| Dimension | State orbits | Profiles | Loewy tie | Same order | Quadratic failure | Survivors |
|---:|---:|---:|---:|---:|---:|---:|
| 19 | 10 | 100 | 29 | 37 | 34 | 0 |
| 20 | 6 | 131 | 43 | 49 | 39 | 0 |
| 21 | 6 | 68 | 18 | 35 | 15 | 0 |
| 22 | 3 | 10 | 0 | 10 | 0 | 0 |
| 23 | 15 | 196 | 47 | 84 | 65 | 0 |

At dimension 21, the unnormalized symmetric-Cartan enumeration has `96`
profiles with partition `23+49+24`; opposition identifies the duplicated
ordered-arrow states and gives the `68` profiles in the table. The
independent audit reproduced both conventions and checked every relevant
opposition and vertex symmetry.

No profile survives. Together with (12), this proves the theorem.

The exact program, conventions, complete machine-readable profile list, and
independent-audit summary are recorded in
[`rank-two-gldim4-through-dimension23-profile-filter.md`](../../../results/cartan-determinant-counterexample/rank-two-gldim4-through-dimension23-profile-filter.md).

## Scope

The result is valid over arbitrary coefficient fields within the split-basic
two-simple scope. It proves only `gldim>4`, not infinite global dimension.
It does not establish a nonsplit analogue.

## Canonical implications

- Close every split-basic rank-two `gldim<=4` box through dimension 23.
- Raise the dimension floor for a rank-two global-dimension-four
  counterexample to 24.
- Prefer the audited rank-three `gldim<=3` frontier to renewed rank-two
  presentation enumeration until a dimension-24 rank-two pilot is
  competitive.
