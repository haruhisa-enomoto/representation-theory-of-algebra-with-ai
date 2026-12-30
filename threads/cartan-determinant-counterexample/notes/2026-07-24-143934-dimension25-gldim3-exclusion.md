# Dimension-25 exclusion at global dimension at most three

Date: 2026-07-24T14:39:34+09:00
Agent: codex, with independent audits by `dim21_arithmetic_pilot` and
`dim21_independent_math`
Status: proved/agent, with exact frontier and profile arithmetic verified
computationally

## Outcome

There is no split basic finite-dimensional algebra over any field with two
simple modules, dimension `25`, Cartan determinant `-1`, and global
dimension at most three. Equivalently, every such algebra has

```text
gldim(A)>3.
```

This does not assert infinite global dimension.

## Complete Cartan and arrow frontier

For a repository Cartan matrix

```text
C=[[a,b],[c,d]],       a+b+c+d=25,       ad-bc=-1,
```

the eighteen positive labeled solutions form five orbits under opposition
and simultaneous vertex interchange:

```text
[[1,1],[12,11]], [[2,1],[15,7]], [[3,1],[16,5]],
[[5,2],[13,5]],  [[5,4],[ 9,7]].
```

Claim 14 leaves no arrow pair in the first three orbits. In the fourth and
fifth, its ten and twenty-one pairs are reduced by the coarse
global-dimension-three Betti screen to

```text
[[5,2],[13,5]]: (7,1),(8,1),(9,1),(10,1),(11,1),(12,1);

[[5,4],[9,7]]:  (5,2),(5,3),(6,2),(6,3),
                 (7,2),(7,3),(8,2),(8,3).       (1)
```

The respective inverse transposes are

```text
[[-5,13],[2,-5]],       [[-7,9],[4,-5]].         (2)
```

## Exhaustive radical caps and profiles

Write `H_(r,i)` for the source-`i` degree-`r` quotient-dual radical layer.
Every multiplication map is surjective, so its dual embeds `H_(r,i)` into
the tensor products arising from every split of `r`.

If a degree-six layer is nonzero, the splits `1+5`, `3+3`, and `5+1`
force positive degree-three and degree-five layers at both sources. In
`[[5,2],[13,5]]`, the source-one higher-odd budget is only `2-1=1`;
in `[[5,4],[9,7]]` with second arrow count three, it is only `4-3=1`.
Thus `J^6=0` in those cases.

For the second Cartan matrix with second arrow count two, the source-one
higher-odd budget is two. A nonzero degree-eight layer would force positive
degree-three, degree-five, and degree-seven layers at both sources, exceeding
that budget. Hence `J^8=0`. Once the degree-six or degree-eight layer
vanishes at both sources, all later layers vanish by splitting through that
zero layer. These are exhaustive caps, not observed cutoffs.

The maintained layer enumerator gives:

| Cartan | Arrows | Profiles | Largest nonzero degree |
|---|---|---:|---:|
| `[[5,2],[13,5]]` | `(7,1)` | `24` | `5` |
| | `(8,1)` | `20` | `5` |
| | `(9,1)` | `17` | `5` |
| | `(10,1)` | `13` | `5` |
| | `(11,1)` | `9` | `5` |
| | `(12,1)` | `3` | `4` |
| `[[5,4],[9,7]]` | `(5,2)` | `105` | `7` |
| | `(5,3)` | `33` | `5` |
| | `(6,2)` | `75` | `7` |
| | `(6,3)` | `28` | `5` |
| | `(7,2)` | `38` | `6` |
| | `(7,3)` | `20` | `5` |
| | `(8,2)` | `12` | `5` |
| | `(8,3)` | `11` | `4` |
| **Total** | | **`408`** | |

These are necessary oriented Peirce-layer profiles, not isomorphism
classes or assertions of realizability.

## Euler and overlap screens

Use left simples, and let `B_r(i,j)` be the multiplicity of `P_j` in
degree `r` of the minimal resolution of `S_i`. From (2), a hypothetical
`gldim(A)<=3` requires

```text
[[5,2],[13,5]]: B2_01>=m+13, B2_10>=n+2;
[[5,4],[ 9,7]]: B2_01>=m+9,  B2_10>=n+4.        (3)
```

Initial-degree filtration maps graded minimal relations onto the associated
graded of actual minimal relations, so filtered tails cannot increase
`B_2`. For every odd relation degree, first/last deletion bounds the raw
tensor intersection, and the overlap-product lemma sharpens this to

```text
dim((E tensor C) intersect (A tensor F))<=dim(E)dim(F).  (4)
```

The ordinary graded deletion capacities exclude `141` profiles, and (4)
excludes another `256`. All `86` profiles in the first Cartan orbit are
already gone. Exactly eleven profiles remain in the second orbit.

Put

```text
U=(arrows 0->1)*,       dim U=m,
V=(arrows 1->0)*,       dim V=n,
E=H_(2,0)<=U tensor V,  dim E=a,
F=H_(2,1)<=V tensor U,  dim F=f,

K_0=(E tensor U) intersect (U tensor F),
K_1=(F tensor V) intersect (V tensor E).         (5)
```

All later odd-relation capacities vanish in the eleven residual profiles.
Their layer patterns are

```text
A: h_1=(m,n), h_2=(4,5), h_3=(9-m,4-n), h_4=(0,1)
   for all eight pairs in the second line of (1);

B: h_1=(m,3), h_2=(3,6), h_3=(9-m,1), h_4=(1,0)
   for m=6,7,8,
```

with all later layers zero. Subtracting later relation capacities from
(3), then restoring the cubic radical layer, forces

```text
dim K_0>=18,       dim K_1>=8                     (6)
```

in every case.

For later reuse, if `dim E=a`, `dim F=f`, the repeated arrow space has
dimension `q`, and the corresponding cubic intersection has dimension at
least `k`, quotienting by `F` shows that every contraction of `E` has rank
at most

```text
floor((a*q-k+f)/q).                               (7)
```

This arithmetic is now part of the maintained rank-two library.

## The four second-arrow-two profiles

In family A with `n=2`, (7) bounds both left and right contraction spaces
of the four-dimensional `E` by rank two. The two-sided upper-rank-two lemma
proved in Claim 91 therefore gives

```text
E=A tensor B,       dim A=dim B=2.
```

Consequently `dim K_0<=2 dim F=10`, contradicting (6). This removes four
profiles.

## The three full-product profiles

In family B, (4) and (6) give

```text
18<=dim K_0<=af=18.
```

For `m=6,7,8`, (7) bounds every left contraction of `E` by rank one. The
rank-one matrix-space dichotomy and the zero common kernel of the evaluation
space give

```text
E=U_0 tensor kv,       dim U_0=3.
```

Now

```text
K_0=U_0 tensor (F intersect (kv tensor U)).
```

Equality at dimension eighteen forces
`F=kv tensor F_0`, with `dim F_0=6`. The opposite overlap is then

```text
K_1=kv tensor (F_0 intersect U_0) tensor kv,
```

so `dim K_1<=3<8`, contradicting (6). This removes three profiles.

## The four asymmetric rank-two profiles

It remains to treat family A with `n=3`. Equation (7) bounds every left
contraction of `E` by rank two. Extend scalars to an algebraic closure,
base-changing `E`, `F`, and the intersections (5), then rederive (7) for
every covector over the extension. This is the same safe scalar-extension
step as in Claim 91; it does not assume that arbitrary upper rank is
automatically field-stable.

Let `B<=V` be the essential span of the images of the left evaluation
space. If its upper rank is one, reduced rank-one classification gives
`dim B<=1`. If its upper rank is exactly two, reduced upper-rank-two
classification gives one of:

1. `dim B<=2`;
2. the compression space `R(1,1)`;
3. the primitive three-dimensional alternating space.

The primitive case is impossible because the operator domain is the
four-dimensional space `E`, whereas the alternating model has
three-dimensional source.

In the first case put

```text
F_B=F intersect (B tensor U),       t=dim F_B.
```

Because `E<=U tensor B`, the first intersection in (5) is

```text
K_0=(E tensor U) intersect (U tensor F_B).
```

The overlap-product bound therefore gives `dim K_0<=4t`; (6) forces
`t=5`, hence `F<=B tensor U`. Because also `E<=U tensor B`, the second
intersection in (5) is now exactly

```text
K_1=(F tensor B) intersect (B tensor E),
dim K_1<=4 dim B.
```

Equation (6) forces `dim B=2` and `K_1=B tensor E`. Contracting the final
`B` factor shows `B tensor A<=F`, where `A<=U` is the left support of
`E`. Thus `2 dim A<=5`, while `dim E=4` forces `dim A=2` and
`E=A tensor B`. Therefore

```text
K_0=A tensor F,       dim K_0=10<18,
```

again contradicting (6).

In the `R(1,1)` case, a hyperplane `H<=E` is sent into a fixed line
`kv<=V` by every contraction. Hence

```text
H=A_0 tensor kv,       dim A_0=3.
```

The case `E<=U tensor kv` is already a support case. Otherwise
`H=E intersect (U tensor kv)`. Put
`t=dim(F intersect (kv tensor U))` and project the middle factor
`V` onto `V/kv`. The kernel contribution to `K_0` is at most `3t`;
the projected quadratic layers have dimensions one and `5-t`, so (4)
bounds the image by `5-t`. Consequently

```text
dim K_0<=3t+(5-t)=2t+5<=15<18.
```

This removes the final four profiles.

The bounded-rank reduction was checked against the same sources used in
Claim 91:

- M. D. Atkinson, *Primitive spaces of matrices of bounded rank. II*,
  J. Austral. Math. Soc. Ser. A **34** (1983), 306--315, especially
  Theorem B; Benson derivative
  `atkinson-primitive-spaces-bounded-rank-ii.txt`.
- C. de Seguins Pazzis, *Primitive spaces of matrices with upper rank two
  over the field with two elements*, arXiv:1405.1575v3, definitions and
  rank-two reduction at source lines
  `157--191`
  and
  `204--235`.

## Exact computation record

The exact command was

```text
uv run python experiments/cartan-determinant-counterexample/rank-two-dimension25-gldim3-profile-filter.py > data/cartan-determinant-counterexample/rank-two-dimension25-gldim3-profile-filter.json
```

The run used Python `3.12.11`, the maintained Cartan-frontier,
radical-layer, Betti-capacity, cubic-forcing, and contraction-rank APIs, and
no QPA backend. The machine artifact records all eighteen labeled Cartan
matrices, five symmetry orbits, every Claim-14 arrow pair, all `408`
profiles, their exact capacity data, and the eleven final structural
certificates.

One audit implemented a second layer-by-layer recursion and reproduced every
profile in order at the proved caps. A separate audit independently
reproduced the Cartan frontier, all fourteen pair counts, and the eleven
residual profiles, then checked each tensor argument above.

The exclusive final partition is

```text
141 graded deletion-capacity exclusions,
256 overlap-product-capacity exclusions,
  4 two-sided rank-two rectangle exclusions,
  3 full-product rank-one-factor exclusions,
  4 asymmetric rank-two-compression exclusions.
```

Evidence:

- `rank-two-dimension25-gldim3-profile-filter.json`
- [`rank-two-dimension25-gldim3-profile-filter.py`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension25-gldim3-profile-filter.py)
- [`rank-two-dimension25-gldim3-profile-filter.md`](../../../results/cartan-determinant-counterexample/rank-two-dimension25-gldim3-profile-filter.md)
- [`layers.py`](../../../lib/cartan_rank_two/layers.py)
- [`betti.py`](../../../lib/cartan_rank_two/betti.py)

## Canonical implications

- The complete split-basic rank-two dimension-25 frontier is empty at
  `gldim<=3` over every field.
- Over arbitrary fields, the bounded lane is now closed at dimension `16`
  and every dimension from `18` through `25`. Dimension `17` is fully
  closed only over `GF(2)`; its direct-`(3,2)` stratum remains open over a
  general field.
- At the next dimensions, apply the maintained coarse, overlap-product,
  cubic-forcing, and contraction-rank screens before any finite-field
  presentation enumeration.
