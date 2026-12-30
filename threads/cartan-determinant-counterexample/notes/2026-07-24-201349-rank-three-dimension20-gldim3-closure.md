# Exactly-three-simple dimension-20 global-dimension-three closure

Date: 2026-07-24T20:13:49+09:00
Agent: codex, with independent arithmetic, terminal-tail, grading, symmetry,
implementation, and theorem-scope audits by `rank3_d20_audit`,
`rank3_d20_maintained_audit`, and `rank3_d20_theory_scope_audit`
Status: proved/agent (structural reductions);
verified-computationally (exact dimension-20 census)

## Conclusion

Every finite-dimensional split basic algebra `A` over an arbitrary field with
exactly three simple modules,

```text
dim_k A<=20,       det C(A)=-1,
```

satisfies `gldim(A)>3`.

## Completeness reductions

Claim 104 handles dimensions below 20. In dimension 20, Claim 2 gives
looplessness under finite global dimension. If the quiver is reducible, its
strongly connected components make the Cartan matrix block triangular.
Singleton components have Cartan block `[1]`, so determinant `-1` forces a
convex two-vertex component of determinant `-1`. Global dimension at most
three descends to that component and contradicts Claim 94. The
strongly-connected loopless enumeration is therefore complete.

The Claim-96 arithmetic screen is field-independent: it combines exact Cartan
and arrow capacities, two-sided second-syzygy nonnegativity, nonzero `J^3`
capacity, all radical-layer product bounds, filtered relation-capacity upper
bounds, Euler, and maximal-Loewy terminal constraints.

## Exact computation

The maintained dimension-20 run gives

```text
Cartan compositions                         1,081,575
determinant-minus-one labeled Cartans            9,456
strongly connected labeled pairs            1,324,692
nonnegative two-sided second syzygies          370,926
J^3-capable labeled pairs                       294,540
pair orbits                                      24,657
profile orbits                                  117,855.
```

There are 119,365 fixed-pair profile occurrences, of which 184 pass the old
two-sided screen. Pair stabilizers identify these as 173 actual profile
orbits on 69 pair orbits.

The terminal injection `JQ_3 -> J^2Q_2` excludes 163 profiles by evaluating
the coordinatewise maximal composition slack at the least possible second
Betti row. The unique failed simple is simple zero in 129 cases and simple
one in 34. Ten profile orbits on seven pair orbits remain.

## Forced positive edge grading

The ten residuals share

```text
C=[[1,2,2],[2,3,2],[2,3,3]].
```

Three pair orbits admit weight one on every supported edge type. The other
four admit weight

```text
(1,2,2,1,1,2)
```

in edge order `(01,02,10,12,20,21)`.

The support certificate is sufficient for every filtered realization, not
only the numerical radical profiles. If

```text
h(t,s)=C(t,s)-delta_(t,s)-R(s,t),
```

then any potentially nonzero path has every contiguous subpath of length at
least two in a corner with `h>0`; every other path already lies individually
in the ideal. Since `dim J=17`, also `J^18=0`. The certificate equalizes the
weight of all remaining parallel paths through length 17, so each corner
component of the ideal is weight-homogeneous. Positive arrow weights give
degree-zero part `k^3` and positive part `rad A`. Claim 10 therefore rules
out finite global dimension at determinant `-1`.

This closes all ten residuals over every field.

## Maintained implementation and audits

The recurring rank-three pair and profile enumeration now lives in
[`rank_three_frontier.py`](../../../lib/cartan_search/rank_three_frontier.py).
The support-to-grading boundary lives in the rank-generic
[`path_gradings.py`](../../../lib/cartan_search/path_gradings.py), backed by
the common exact solver in
[`weights.py`](../../../lib/cartan_search/weights.py). The prior rank-two
grading API reuses the same solver.

- Human-readable computation:
  [`rank-three-dimension20-gldim3-frontier.md`](../../../results/cartan-determinant-counterexample/rank-three-dimension20-gldim3-frontier.md)
- Machine-readable computation:
  `rank-three-dimension20-gldim3-frontier.json`
- Verification program:
  [`rank-three-dimension20-gldim3-frontier.py`](../../../experiments/cartan-determinant-counterexample/rank-three-dimension20-gldim3-frontier.py)

The exact 173-profile and ten-profile sets agree with an independent
enumerator. Separate audits checked every terminal-tail row, all seven grading
certificates through path length 17, the symmetry conventions, and the full
theorem scope.

## Canonical implications

- Add Claim 107.
- Extend the arbitrary-field exactly-three-simple `gldim>3` boundary through
  dimension 20.
- Move the next rank-three `G=3` target to dimension 21.
