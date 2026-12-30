# Common-core Pascal incidence current

Date: 2026-07-15T14:38:33+09:00
Command: `uv run python experiments/op-invariance/common_core_pascal_incidence_current.py`
Conventions: right B-modules; zero-based coordinate masks; Omega=ind B-Inj B; c(R)=Fac(Inj B union R) intersect Omega; d(R)=tau(Sub(Proj B union tau^-R)-Proj B); cell rank r is coordinate top rank and extreme rank e is the number of one-element deletions which remain fixed for the relevant closure.
Scope: a detailed fixed 12-record/181-core mechanism battery and an independent QPA recomputation on 24 algebras/684 exact cores, with `crossing` and `loop_two_exits` as primary controls; this is not a census or universal OP verification.

## Exact identity

For each common core `K`, the two closure-generator partitions of the same raw fiber `j^-1(K)` give

```text
sum_A z^ex_c(A) product_(x in A-ex_c(A))(1+z_x)
  = sum_(R: jR=K) z^R
  = sum_B z^ex_d(B) product_(x in B-ex_d(B))(1+z_x).
```

After recording only `(r,e)=(top rank, extreme rank)`, the kernel of `[r,e] -> q^e(1+q)^(r-e)` has the unique Pascal basis

```text
rho_(r,e)=[r,e]-[r-1,e]-[r,e+1].
```

Write the Q-minus-S type difference as `partial x_K`.  Its exact rank-`s` closed-cell defect is

```text
delta_s(K) = -sum_(e=0)^s x_K(s+1,e).
```

Thus ranked exact-core balance is equivalent to zero charge on every horizontal row of `x_K`; weak balance is equivalent to zero total charge.  Mobius inversion over common cores transports this equivalently to the cumulative interval counts `N_Q(K),N_S(K)`.
The current itself is obtained by the triangular recurrence

```text
x(r,e)=Delta(r,e)+x(r+1,e)+x(r,e-1),
```

with zero outside the Pascal triangle.  This is a genuine computable recurrence.  Its row-neutrality is not proved universally: that condition is exactly the ranked common-core target, and total neutrality is exactly its weak form.
Already on `X={0,1}`, take `c=id` and let `d` impose the anti-exchange implication `0=>1`.  These are commuting convex closures, but at `K=X` their type difference is

```text
[1,1]+[2,2]-[2,1] = -rho_(2,1),
```

so the current has row charge `-1` and the exact-cell counts are `2/1`.  Consequently commutation, convexity, and the conserved raw-fiber polynomial do not themselves prove Boundary OP.

## Fixed-battery result

All `181` exact cores have identical raw-fiber polynomials, zero diagonal residual, and row-neutral Pascal current in the fixed source scope. Exactly `3` cores have a nonzero current:

| case | core | Q/S exact cells | Pascal current | row charge |
|---|---:|---:|---|---|
| `D4_hereditary` | 3855 | 16/16 | `{'5,1': 1, '5,3': -1, '6,2': 3, '6,3': -1, '6,4': -2, '7,3': 2, '7,4': -1, '7,5': -1}` | `{}` |
| `loop_two_exits` | 1991 | 8/8 | `{'6,1': 1, '6,3': -1, '7,2': 2, '7,3': -1, '7,4': -1}` | `{}` |
| `star_tail` | 15901 | 16/16 | `{'6,1': 1, '6,3': -1, '7,2': 3, '7,3': -1, '7,4': -2, '8,3': 2, '8,4': -1, '8,5': -1}` | `{}` |

The same construction was then recomputed directly from the QPA oracle on the shared 23-algebra GF(2) battery plus the reversed lollipop. Across all `684` exact cores, every Boolean-cell partition identity and Pascal defect formula checked; `35` currents were nonzero, with zero row-charge and total-charge failures. This expanded scope is computational evidence only; it does not promote row-neutrality to a theorem.

Row-neutrality makes each current a horizontal difference of adjacent Pascal-strip potentials, which is the extra local structure exposed by this OP-equivalent formulation. It is not generally a positive transport: `10` of the nonzero exact-core currents have both positive and negative strip coefficients (already hereditary D5 at core `519186`). Thus even after reversing shore orientation, a universal monotone adjacent-strip matching is unavailable; a proof must explain signed local cancellation.

For the required controls, crossing has zero current at both cores.  The loop maximal exact fiber has the nontrivial identity

```text
x = {'6,1': 1, '6,3': -1, '7,2': 2, '7,3': -1, '7,4': -1}
```

whose rank-six and rank-seven row sums both vanish. Equivalently, it is a sum of adjacent paired Pascal splits; this directly certifies the loop exact-fiber rank profile `1,3,3,1` on both shores without identifying their interval posets.  The nonzero horizontal prefix potential is recorded in the JSON certificate.

## Natural signed-incidence candidates that fail

The loop maximal cumulative intervals do not have the same rank-bigraded internal Mobius transform.  The first discrepancy is

```text
{'lower_rank': 2, 'upper_rank': 5, 'Q_sum_mu': -19, 'S_sum_mu': -18}
```

and their Hasse counts remain `132` versus `127`.  Hence the Pascal current cannot be replaced by equality of the two ordinary incidence algebras.

Nor can cells be paired through a common raw generator.  On the loop maximal exact fiber the overlap graph has matching size `5` for `8/8` cells.  Its first Hall-deficient set is

```text
Q cells [1984, 1986] have only S neighbor [1991] (defect 1).
```

The alternating singleton-contact matrix is even identically zero (rank `0`): all loop top-cell intersections have positive Boolean dimension. Thus a surviving signed proof must move whole cubical split relations, not match closed cells, raw representatives, or ordinary Mobius intervals pointwise.

There is also a sharp limit to the genuinely conserved common raw-fiber transform.  After the explicit coordinate relabeling `{'0': 0, '1': 1, '2': 2, '6': 3, '7': 8, '8': 9, '9': 10, '10': 11}`, the loop and hereditary-D4 maximal raw fibers have the identical lower Boolean Mobius transform

```text
loop: {'1': 1, '1792': 1, '1793': -1}
D4:   {'1': 1, '3584': 1, '3585': -1}
```

namely the inclusion-exclusion formula `1[0 in R] + 1[T subset R] - 1[{0} union T subset R]`.  Nevertheless their exact Q/S cell counts are `[8, 8]` and `[16, 16]`.  Hence even the full labeled common-closure fiber (and its invertible Boolean Mobius transform) does not determine interval counts; one must retain the handed Q/S cell partitions, precisely the information carried by the Pascal current.

Ringel's torsionless duality does not remove this gap.  It pairs the stable nonprojective torsionless/co-torsionless sectors and separately counts projectives, but explicitly does not combine those bijections categorically.  Under relative Yoneda the upper wall consists of projectives and is killed in Ringel's stable quotient; no cited theorem preserves the finite image-closed support sector.  Thus it motivates interpreting Pascal splits as projective-boundary bookkeeping, but supplies no proof that their row charge vanishes.

Crossing is the neutral control: its maximal exact current is `{}` and its internal rank-bigraded Mobius profile agrees.  Its rank-preserving raw-cell overlap matching nevertheless fails, so even this neutral case does not justify a representative pairing.

## Source integrity

- `data/op-invariance/full_hull_rank_forgetting_divergence.json`: `0a2db2a30696bc6572cdc07ae048600265aaecbe46f3aa8d8c7837c1bf8e6e40`
- `data/op-invariance/common_core_tilting_interval_obstruction.json`: `61656d206b2e2b03666261702e48841db50bbc7e7e9fb79dacb3a026f356409e`
- `lib/python/subcat/faithful_closure.py`: `4aef643ab92615ed92c0a673bfb74313390ac2a2fe9a348814b62e2f927ed4d9`
- `lib/python/subcat/faithful_oracle.py`: `95972f182eb358872b50c44eaa37725b8df66638ee248513ed8c569d25e4d9c7`
- `lib/python/subcat/qpa_pipeline_lib.py`: `a8614ac3b72c3bd6cbbe22069feec96827afa96133bdc5fb59ade5ee51d820d0`
