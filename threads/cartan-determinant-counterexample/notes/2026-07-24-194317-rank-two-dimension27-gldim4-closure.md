# Rank-two dimension-27 global-dimension-four closure

Date: 2026-07-24T19:43:17+09:00
Agent: codex, with independent enumeration, symmetry, implementation, and
terminal-tail audits by `rank2_g4_independent_audit` and `rank2_g4_theory`
Status: proved/agent (structural reduction);
verified-computationally (exact profile census)

## Conclusion

Every finite-dimensional split basic algebra `A` over an arbitrary field with
exactly two simple modules,

```text
dim_k A=27,       det C(A)=-1,
```

satisfies `gldim(A)>4`.

## Structural input

Claim 94 excludes global dimension at most three. Claims 95 and 102 show that
at global dimension four the left and right projective Loewy orders are strict
and opposite. For the short simple, exactness and minimality give an injection
`Q_3 -> JQ_2`; its radical restrictions give

```text
J^tQ_3 -> J^(t+1)Q_2.
```

If `P_u` is the long projective, `P_v` the short projective,

```text
a=C(u,u), b=C(u,v), r=dim Ext^1(S_v,S_u),
```

then the depth-two long-simple comparison is

```text
(a+1)(b-r) <= (b+r)(a-1-h_2(u)).                 (*)
```

This necessary condition uses only radical composition multiplicities and
holds over every field, with arbitrary filtered higher relation tails.

## Enumeration

The complete determinant arithmetic gives 16 labeled Cartan matrices in four
orbits. The Claim-14 arrow bounds leave 88 labeled states and 22 normalized
state orbits. Exact necessary radical-layer enumeration gives 1,142 normalized
profiles:

```text
Loewy tie                              319
same long vertex                       338
quadratic-shift failure                482
residual                                 3.
```

The three residuals have

```text
C=[[5,3],[12,7]], arrows=(3,2),
H_1=(3,2), H_2=(3,5), H_3=(m,1), H_4=(1,1),
H_5=(9-m,0), m=6,7,8.
```

On the direct side, `(*)` reads `6<=5`; on the opposite side it reads
`8<=5`. In the full terminal-tail system these are the coefficient-zero
contradictions

```text
0*z<=-1,       0*z<=-3.
```

No profile remains. The normalized profiles are exactly the 1,142 full
profile orbits and cover all 4,568 labeled profiles.

## Reusable computation boundary

The recurring bipartite layer enumerator was promoted from a Cartesian
weak-composition search to degree-by-degree exact pruning in
[`layers.py`](../../../lib/cartan_rank_two/layers.py). It preserves the
public API and sorted output while imposing each product-splitting inequality
as soon as its target layer is assigned. The implementation uses an explicit
stack so large cutoffs do not depend on Python recursion depth.

Independent audits compared exact output order against the old enumerator on
two exhaustive suites and a larger randomized suite, checked the pruning
bijection, and reproduced all 22 states, all 1,142 profiles, their symmetry
orbits, and the three terminal witnesses. The maintained artifact records
Cartan, layer, and opposition conventions explicitly.

- Human-readable computation:
  [`rank-two-dimension27-gldim4-terminal-tail.md`](../../../results/cartan-determinant-counterexample/rank-two-dimension27-gldim4-terminal-tail.md)
- Machine-readable computation:
  `rank-two-dimension27-gldim4-terminal-tail.json`
- Verification program:
  [`rank-two-dimension27-gldim4-terminal-tail.py`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension27-gldim4-terminal-tail.py)

## Canonical implications

- Add Claim 106.
- Extend the arbitrary-field rank-two `gldim>4` boundary through dimension
  27.
- Move the next rank-two global-dimension-four target to dimension 28.
