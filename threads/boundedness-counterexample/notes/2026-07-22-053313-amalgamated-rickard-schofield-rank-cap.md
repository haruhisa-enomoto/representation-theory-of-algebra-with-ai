# The amalgamated Rickard--Schofield family stops at rank

Date: 2026-07-22T05:33:13+09:00
Agent: codex

## Question and construction

The Rickard--Schofield three-vertex example supplies a finite-projective-
dimension self-orthogonal simple which has no generalized-tilting complement.
To test whether several copies of its obstruction can share a small core and
create more compatible summands than vertices, take `n` leaf vertices
`u_0,...,u_{n-1}` and two central vertices `v,w`, with arrows

```text
a_i:u_i->v,       b,g:v->w,       d_i:w->u_i.
```

For every arm independently choose `L_i,R_i` from the three one-dimensional
subspaces represented over `GF(2)` by `b`, `g`, and `b+g`, and impose

```text
a_i L_i=0,       R_i d_i=0,       d_i a_i=0.
```

The algebra has rank `n+2`.  Arm permutations and simultaneous change of
basis in the Kronecker arrow space act on the parameters; over `GF(2)` the
latter action is the full permutation group on the three lines.  Multisets of
ordered line pairs therefore give 31 orbits for `n=3` and 90 for `n=4`.

## Exact computational scope

For each presentation, the source-faithful Rust QPA port through its Python
binding enumerated every indecomposable right module through the stated total
dimension.  All indecomposable projectives and injectives were added even when
they lay above that dimension and the resulting list was deduplicated.

A candidate was retained only when its indecomposable syzygies closed in a
finite set at type bound 256 and dimension bound 1,024 and QPA verified the
required `Ext^1` vanishings on every closure type.  This certifies all positive
self-Ext degrees.  Compatibility edges use the same closure mechanism in both
cross directions.  An exact clique decision tests size `rank+1` directly.

The complete results are:

| arms | rank | module bound | parameter scope | indecomposable occurrences | certified occurrences | edges | maximum clique |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 4 | 5 | all 81 assignments | 3,087 | 792 | 1,482 | 4 in all 81 |
| 3 | 5 | 5 | all 31 orbits | 2,066 | 478 | 1,422 | 5 in all 31 |
| 4 | 6 | 4 | all 90 orbits | 6,227 | 1,694 | 5,933 | 6 in all 90 |

No closure was unresolved.  Thus the construction repeatedly reaches the
algebra rank but never exceeds it in the recorded scope.

## Diagnostic audit

An early constrained-clique diagnostic briefly printed a size-six value in a
rank-five row.  The global maximum remained five.  The cause was that the
diagnostic assumed, without checking, that all required leaf simples were
mutually adjacent.  It was corrected to reject a non-clique required set.

The terminal `rank+1` gate is separate from that diagnostic.  Its original
combination search closed the two- and three-arm strata.  Before the four-arm
run it was replaced by an equivalent pruned exact decision procedure and
checked against brute-force combination search on 1,650 deterministic random
graph/target-size instances.  The promoted code contains the corrected helper
and the exact terminal gate.

## Parallel local-module correction

The module `M` in `boundedness-counterexample-claude:10`, over

```text
Gamma = GF(2)<x,y>/(x^2-y^2, xy, all words of length four),
```

was also reconstructed from its durable matrices while assessing alternative
routes.  QPA identifies `M` with the unique indecomposable injective
`D(Gamma)` and its reported canonical dual `M-dagger` with the regular
projective `Gamma`.  Hence their one-way obstruction is the ordinary group
`Ext^1_Gamma(D(Gamma),Gamma)`, of dimension two.  The full algebra-automorphism
orbits over `GF(2)` (16 automorphisms) and `GF(3)` (324 automorphisms) each give
only the original isomorphism type.  This does not contradict the parallel
claim, but it removes the interpretation of `M` as a new non-injective source
of rigidity and supplies no new partner mechanism.

## Reproducibility

The machine-readable record is
`rickard-schofield-amalgamated-gf2.json`.
The exact programs are under
[`experiments/boundedness-counterexample/rickard-schofield/`](../../../experiments/boundedness-counterexample/rickard-schofield/).
The local-module identification is recorded separately in
`local-injective-identification-prime-fields.json`
and checked by
[`local-injective-identification/probe.py`](../../../experiments/boundedness-counterexample/local-injective-identification/probe.py).
The QPA preflight passed at the beginning of the run.  The recorded engine is
`qpa-rust` 0.1.0 through the Python binding, with Python 3.12.11.

## Canonical implications

- The amalgamated Rickard--Schofield mechanism is closed in the exact finite
  scope of claim 15 and should not be enlarged by arm count alone.
- The parallel local module is the injective cogenerator; future local-pair
  work should not treat it as an exotic non-injective rigid module.
