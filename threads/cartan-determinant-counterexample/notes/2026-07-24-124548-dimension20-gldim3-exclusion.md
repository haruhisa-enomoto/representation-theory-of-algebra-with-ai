# Dimension-20 exclusion at global dimension at most three

Date: 2026-07-24T12:45:48+09:00
Agent: codex, with independent audits by `dim20_frontier`,
`dim20_betti`, `dim20_tensor_proof_audit`, `dim20_final_profile`, and
`dim20_independent_computation`
Status: proved/agent, with exact frontier arithmetic verified
computationally

## Outcome

There is no split basic finite-dimensional algebra over any field with two
simple modules, dimension `20`, Cartan determinant `-1`, and global
dimension at most three.

Equivalently, every split-basic rank-two determinant-`-1` algebra of
dimension `20` has

```text
gldim(A)>3.
```

This is a bounded-global-dimension exclusion. It does not say that these
algebras have infinite global dimension.

## Complete arithmetic frontier

Claim 14 supplies looplessness, `J^4!=0`, and the left/right
second-syzygy inequalities for a hypothetical finite-global-dimension
algebra. Write the repository Cartan matrix as

```text
C=[[a,b],[c,d]],
```

with simple-target rows and projective-source columns. The corner bounds

```text
min(a,d)>=2,       max(a,d)>=3,       b,c>=2
```

together with

```text
a+b+c+d=20,       bc=ad+1
```

leave, up to opposition and simultaneous vertex interchange, the unique
matrix

```text
C=[[4,5],[5,6]].
```

If `(m,n)` are the direct arrow counts `0->1` and `1->0`, the eight
left/right inequalities in claim 14 give `m,n in {2,3,4}`. Up to opposition
the six pairs are

```text
(2,2), (3,2), (4,2), (3,3), (4,3), (4,4).
```

The diagonal radical-layer budgets are `(3,5)` and both off-diagonal
budgets are five. If a degree-nine layer were nonzero, first/last deletion
would force both source components positive in even degrees `2,4,6,8`,
contradicting the first even budget three. Hence `J^9=0`.

The maintained layer enumerator and an independent weak-composition
enumerator agree on the following complete oriented profile counts:

| Direct arrows | Profiles | Sharp profile-level radical cap |
|---|---:|---:|
| `(2,2)` | `51` | `J^9=0` |
| `(3,2)` | `31` | `J^8=0` |
| `(4,2)` | `9` | `J^6=0` |
| `(3,3)` | `23` | `J^7=0` |
| `(4,3)` | `10` | `J^6=0` |
| `(4,4)` | `7` | `J^5=0` |
| **Total** | **`131`** | |

These are oriented Peirce profiles, following the earlier dimension-16
through dimension-19 convention. They are not counts of isomorphism
classes or claims of realizability.

## Betti and coarse relation capacities

Use left simple modules, and let `B_r(i,j)` be the multiplicity of the
left projective `P_j` in degree `r` of the minimal resolution of `S_i`.
For a general determinant-`-1` rank-two matrix,

```text
C^(-T)=[[-d,c],[b,-a]],
B_1=[[0,m],[n,0]].
```

If `gldim(A)<=3`, the Euler identity gives

```text
B_3=I-B_1+B_2-C^(-T),
```

and therefore

```text
B2_01>=m+c,       B2_10>=n+b.                  (1)
```

For the dimension-20 matrix, (1) becomes

```text
B2_01>=m+5,       B2_10>=n+5.
```

Let `h_(e,i)` be the source-indexed degree-`e` radical-layer dimension.
Filtering `I/(RI+IR)` by initial path degree gives an endpoint-preserving
surjection

```text
I*/(RI*+I*R) -> gr(I/(RI+IR)),
```

where `I*=gr(I)`, so filtered tails cannot increase `B_2`. First/last
deletion in odd degree `e+1` gives

```text
rho_(e+1,0)<=m min(h_(e,0),h_(e,1))-h_(e+1,0),
rho_(e+1,1)<=n min(h_(e,0),h_(e,1))-h_(e+1,1). (2)
```

The total positive even budgets are three and five, while the higher odd
budgets are `5-m` and `5-n`. Summing (2) gives

```text
B2_01<=4m-5,       B2_10<=4n-5.                (3)
```

Combining (1) and (3) forces `m=n=4`. This removes all `124` profiles in
the other five arrow pairs. Of the seven direct-`(4,4)` profiles,
layer-specific deletion capacities remove P4 and P5.

## Overlap-product lemma

The remaining relation capacities admit a general sharpening.

**Lemma.** For finite-dimensional vector spaces and subspaces

```text
E<=X tensor Y,       F<=Y tensor Z,
```

one has

```text
dim((E tensor Z) intersect (X tensor F))
    <= dim(E) dim(F).                             (4)
```

Choose covectors `alpha_1,...,alpha_r in X*`, with `r<=dim E`, whose
contractions jointly inject `E` into `Y^r`; a greedy choice reduces the
common kernel at every step. Contracting an element of the intersection by
these covectors gives an element of `F^r`. The resulting map is injective
because its restriction to `E tensor Z` is the tensor product of the
injective contraction map with `Z`. This proves (4) over every field.

Consequently (2) sharpens to

```text
rho_(e+1,i)
 <= min(q_i min(h_(e,0),h_(e,1)),
        h_(e,0)h_(e,1))-h_(e+1,i),               (5)
```

where `(q_0,q_1)=(m,n)`.

For the seven direct-`(4,4)` profiles, the ordinary and sharpened total
off-diagonal bounds are:

| Profile after `(4,4)` | Ordinary bound | Bound from (5) | Decision |
|---|---:|---:|---|
| P1 `(2,2)|(1,1)|(1,3)` | `(11,11)` | `(6,6)` | excluded |
| P2 `(2,3)|(1,1)|(1,2)` | `(11,11)` | `(7,7)` | excluded |
| P3 `(2,4)|(1,1)|(1,1)` | `(11,11)` | `(8,8)` | excluded |
| P4 `(2,5)|(1,1)|(1,0)` | `(7,7)` | `(7,7)` | excluded earlier |
| P5 `(3,2)|(1,1)|(0,3)` | `(7,7)` | `(5,5)` | excluded earlier |
| P6 `(3,3)|(1,1)|(0,2)` | `(11,11)` | `(8,8)` | excluded |
| P7 `(3,4)|(1,1)|(0,1)` | `(11,11)` | `(11,11)` | rigidity below |

Trailing layers are zero. Since (1) requires `(9,9)`, formula (5) removes
P1, P2, P3, and P6.

## Two-sided cubic rigidity for P7

Let the two quotient-dual arrow spaces be `U,V`, both of dimension four,
and put

```text
E=H_(2,0)<=U tensor V,       dim E=3,
F=H_(2,1)<=V tensor U,       dim F=4.
```

The cubic quotient-dual deletion intersections are

```text
K_0=(E tensor U) intersect (U tensor F),
K_1=(F tensor V) intersect (V tensor E).
```

P7 has cubic layer `(1,1)`, quartic layer `(0,1)`, and all later layers
zero. Both degree-five deletion intersections vanish because one quartic
component is zero. Thus (1), together with the filtered-to-graded
surjection, would force

```text
dim K_0>=10,       dim K_1>=10.                  (6)
```

The following rigidity is field-independent. Suppose generally that

```text
E<=X tensor Y, dim E=3,
F<=Y tensor Z, dim F=dim Z=4,
K=(E tensor Z) intersect (X tensor F),
dim K>=10.
```

Let `pi:Y tensor Z -> (Y tensor Z)/F`. The map

```text
D:E tensor Z -> X tensor ((Y tensor Z)/F),
D=(id_X tensor pi)|_(E tensor Z)
```

has kernel `K`, so `rank D<=2`. For `alpha in X*`, let
`c_alpha:E->Y` be contraction and put `r=rank c_alpha`. Contracting the
image of `D` gives

```text
pi(c_alpha(E) tensor Z).
```

Its dimension is at least `4r-4`, since `F` has dimension four. It is at
most two, hence every `c_alpha` has rank at most one.

A linear space of rank-at-most-one maps has either a common image line or
a common kernel hyperplane: the sum of two decomposable maps with both
factors independent has rank two. A common kernel here would contain a
nonzero `e in E` killed by every contraction, contradicting
`E<=X tensor Y`. Therefore all contraction images lie in one line `ky`,
and

```text
E=E_0 tensor ky,       dim E_0=3.
```

Now

```text
K=E_0 tensor (F intersect (ky tensor Z)).
```

Its dimension is three times the displayed intersection dimension.
The lower bound ten forces that dimension to be four, so

```text
F=ky tensor Z,       dim K=12.                   (7)
```

Apply (7) to `K_0`. It gives

```text
E=U_0 tensor kv,       F=kv tensor U.
```

But then the opposite intersection is exactly

```text
K_1=kv tensor U_0 tensor kv,
```

of dimension three, contradicting (6). Hence P7 is impossible at
`gldim<=3`.

## Exact arithmetic record

The exact command was

```text
uv run python experiments/cartan-determinant-counterexample/rank-two-dimension20-gldim3-profile-filter.py > data/cartan-determinant-counterexample/rank-two-dimension20-gldim3-profile-filter.json
```

The run used Python `3.12.11`, the maintained layer and Betti libraries,
and an independent in-program profile enumeration. Its exclusive partition
is

```text
124 coarse Betti-capacity exclusions,
  2 profile deletion-capacity exclusions,
  4 overlap-product-capacity exclusions,
  1 two-sided cubic-rigidity exclusion,
  0 profiles not excluded at gldim<=3.
```

Evidence:

- `rank-two-dimension20-gldim3-profile-filter.json`
- [`rank-two-dimension20-gldim3-profile-filter.py`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension20-gldim3-profile-filter.py)
- [`betti.py`](../../../lib/cartan_rank_two/betti.py)

## Canonical implications

- Close the complete split-basic rank-two dimension-20 frontier at
  `gldim<=3` over every field.
- The `G=3` rank-two search should advance beyond dimension 20 rather than
  classify these 131 profiles algebra-by-algebra.
- Reuse the overlap-product lemma as a cheap profile filter at later
  dimensions and higher ranks where its tensor orientations apply.
