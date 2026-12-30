# Dimension-19 exclusion at global dimension at most three

Date: 2026-07-24T10:44:07+09:00
Agent: codex, with independent audits by `direct42_p6_anchor_audit` and
`next_profile_selection`
Status: proved/agent, with exact profile arithmetic verified computationally

## Outcome

Let `A` be a split basic finite-dimensional algebra over an arbitrary field
with repository Cartan matrix

```text
C=[[4,3],[7,5]].
```

Then

```text
gldim(A)>3.
```

Thus the complete 100-profile dimension-19 rank-two frontier is empty at the
bounded search level `gldim<=3`. This is a lower bound on global dimension,
not a proof that any of these algebras has infinite global dimension.

The proof uses left simple modules. Cartan rows index terminal simples and
columns index projective sources. If the direct arrow counts are

```text
m arrows 0->1,       n arrows 1->0,
```

then all radical-layer dimensions below are indexed by path source.

## Euler lower bounds on minimal relations

Let `B_r(i,j)` be the multiplicity of the left indecomposable projective
`P_j` in degree `r` of the minimal resolution of the left simple `S_i`.
The projective-source-row, simple-target-column composition matrix is

```text
C^T=[[4,7],[3,5]].
```

Consequently

```text
(sum_r (-1)^r B_r) C^T=I.
```

For a loopless bipartite quiver,

```text
B_0=I,       B_1=[[0,m],[n,0]],
C^(-T)=[[-5,7],[3,-4]].
```

If `gldim(A)<=3`, then

```text
B_3=I-B_1+B_2-C^(-T)
   =[[B2_00+6,       B2_01-(m+7)],
     [B2_10-(n+3),   B2_11+5]].
```

The entries of `B_3` are nonnegative, so necessarily

```text
B2_01>=m+7,       B2_10>=n+3.                 (1)
```

Here `B2_ij` is the number of minimal relations starting at `i` and ending
at `j`.

## Radical-layer upper bounds

Write `A=T/I`, where `T=kQ`, `I` is admissible, and `R` is the arrow ideal.
Let

```text
h_(d,i)=dim_k e_i J^d / e_i J^(d+1)
```

in the source-indexed path convention, and put `I*=gr(I)`. Filtering the
actual minimal-relation space

```text
M=I/(RI+IR)
```

by initial path degree gives

```text
RI*+I*R <= gr(RI+IR)
```

and therefore an endpoint-preserving surjection

```text
I*/(RI*+I*R) -> gr(M).                         (2)
```

Filtered tails can therefore decrease, but cannot increase, the number of
minimal relations relative to the associated graded algebra.

For an odd degree `d`, let `W_(d,i)` be the intersection of the two
quotient-dual spaces allowed by deleting the first or last arrow. The exact
homogeneous minimal-relation count is

```text
rho_(d,i)=dim W_(d,i)-h_(d,i).
```

For `d=e+1` and even `e`,

```text
rho_(d,0) <= m min(h_(e,0),h_(e,1))-h_(d,0),
rho_(d,1) <= n min(h_(e,0),h_(e,1))-h_(d,1).   (3)
```

For the displayed Cartan matrix, the positive even-layer budgets are
`(3,4)` and the higher odd-layer budgets are `(7-m,3-n)`. Summing (3) gives

```text
B2_01<=4m-7,       B2_10<=4n-3.                (4)
```

Combining (1) and (4) forces `m>=5` and `n>=2`. The exact 100-profile audit
therefore removes 88 profiles immediately. Only the seven direct-`(5,2)`
profiles and five direct-`(6,2)` profiles reach the layer-specific test.
That test removes

```text
(5,2): P5,P6;       (6,2): P3,P4.
```

Its eight numerical non-exclusions are

```text
(5,2): P1,P2,P3,P4,P7;
(6,2): P1,P2,P5.
```

For every one of these eight, a hypothetical `gldim<=3` realization would
have

```text
B2_10=5,       B3_10=0.
```

Equality holds throughout the chain from (1), through (2), to the sum of
the layerwise bounds (3). Hence every source-1 odd-degree capacity,
especially the cubic one, must be attained. This is a conditional
consequence of `gldim<=3`, not an unconditional assertion about every
algebra having one of these profiles.

## Saturated cubic tensor obstruction

Put

```text
U=(arrows 0->1)*,       dim U=m,
V=(arrows 1->0)*,       dim V=2,
E=H_(2,0)<=U tensor V,
F=H_(2,1)<=V tensor U.
```

These are quotient-dual surviving radical layers, not primal relation
spaces. The universal source-1 cubic quotient-dual space is

```text
W_1=(V tensor E) intersect (F tensor V).
```

Cubic saturation gives

```text
dim W_1=2 min(dim E,dim F).                     (5)
```

For `(5,2)` P7 and `(6,2)` P5, both `E` and `F` have dimension three.
Equation (5) would make the two six-dimensional tensor spaces equal.
Let `L(E)<=U` be the left contraction support of `E`. Contracting the last
`V` factor gives

```text
V tensor L(E) <= F.
```

But `dim E=3` and `dim V=2` force `dim L(E)>=2`, hence `dim F>=4`, a
contradiction.

In each of the other six profiles, `dim E=2` and `dim F` is two or three.
Equation (5) forces `V tensor E <= F tensor V`. The same contraction
argument now forces a line `ku<=U` with

```text
E=ku tensor V,       V tensor ku <= F.          (6)
```

The source-0 cubic deletion intersection consequently becomes exactly

```text
(U tensor F) intersect (E tensor U)=ku tensor F.
```

Thus its cubic minimal-relation count is only

```text
rho_(3,0)=dim F-h_(3,0).
```

Keeping the former, potentially generous, bound in degree five gives:

| Profile | Cubic bound | Degree-5 bound | Total `B2_01` bound | Required by (1) |
|---|---:|---:|---:|---:|
| `(5,2)` P1 | `1` | `4` | `5` | `12` |
| `(5,2)` P2 | `0` | `5` | `5` | `12` |
| `(5,2)` P3 | `2` | `4` | `6` | `12` |
| `(5,2)` P4 | `1` | `5` | `6` | `12` |
| `(6,2)` P1 | `1` | `6` | `7` | `13` |
| `(6,2)` P2 | `2` | `6` | `8` | `13` |

Every row contradicts (1). Together with the two impossible
three-by-three tensor saturations, this removes all eight final profiles.

## Exact arithmetic record

The exact command was

```text
uv run python experiments/cartan-determinant-counterexample/rank-two-dimension19-gldim3-betti-filter.py > data/cartan-determinant-counterexample/rank-two-dimension19-gldim3-betti-filter.json
```

The run used Python `3.12.11` and exact integer arithmetic. It checked all
100 stored profiles, including the terminal degree-nine relation capacity,
and returned

```text
88 coarse Betti-capacity exclusions,
 4 layer-specific Betti-capacity exclusions,
 2 impossible saturated cubic tensor dimensions,
 6 saturated-factor refined capacity exclusions,
 0 profiles not excluded at gldim<=3.
```

The reusable arithmetic is in `lib/cartan_rank_two/betti.py`; its targeted
tests and the bounded QPA-resolution helper tests pass.

The 100-profile input is exhaustive for a hypothetical `gldim<=3` algebra,
not a sampled presentation list. Claim 14 supplies looplessness,
`J^4!=0`, and the normalized arrow ranges. If a degree-nine radical layer
were nonzero, first/last deletion would force both source components to be
positive in every even degree `2,4,6,8`, contradicting the source-zero even
budget `C_00-1=3`; hence `J^9=0`. The complete budget/product enumeration is
recorded in:

- `rank-two-dimension19-profile-audit.json`
- [`rank-two-dimension19-profile-audit.py`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension19-profile-audit.py)

## Canonical implications

- The split-basic dimension-19 target `[[4,3],[7,5]]` has no algebra of
  global dimension at most three over any field.
- The former 15-profile binary frontier need not be classified further for
  the `G=3` discovery box. Its algebras may be deferred with the conclusion
  `gldim>3`; no infinite-global-dimension proof is needed.
- The bounded campaign should next compare a dimension-20 `G=3` arithmetic
  pilot with later reuse of stored dimension-19 presentations at `G=4`.
