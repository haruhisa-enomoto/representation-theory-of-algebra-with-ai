Date: 2026-07-12 10:40 JST
Agent: codex
Type: computation

# Graded relative OP for every Dynkin type-A torsion(-free) class through A4

## Result

Use the definitions and present-object grading fixed in
`2026-07-12-1030-codex-relative-op-formalities.md`.  The following finite-family
statement is **verified computationally**.

> Let `Q` be any orientation of the Dynkin diagram `A_n`, where `2 <= n <= 4`,
> and let `E` be any torsion class or torsion-free class in `mod kQ`, equipped
> with its induced exact structure.  Then
> 
> ```
> R_def(E;q) = R_inf(E;q).
> ```
> 
> Thus graded relative OP, and hence weak relative OP, holds in this complete
> scope.

The calculation was made over GF(2), but the result is field-independent for
the split type-A path algebra.  Indecomposables are interval modules, and both
`Hom` and `Ext^1` between indecomposables have dimension at most one.  Every
nonzero scalar component of a joint map can therefore be normalized by an
automorphism of its summand; repeated isomorphic summands reduce to one nonzero
copy plus zero summands.  The GF(2) support calculation consequently represents
the calculation over an arbitrary field.

Six orientation representatives suffice under graph reflection and vector-space
duality:

| type | representative | covered orbit | torsion classes | torsion-free classes |
|---|---|---|---:|---:|
| A2 | R | R, L | 5 | 5 |
| A3 | RR | RR, LL | 14 | 14 |
| A3 | RL | RL, LR | 14 | 14 |
| A4 | RRR | RRR, LLL | 42 | 42 |
| A4 | RRL | RRL, LRR, LLR, RLL | 42 | 42 |
| A4 | RLR | RLR, LRL | 42 | 42 |

There are 318 computed `(representative orientation, class kind, class)`
instances.  They cover 804 such instances when all orientations are included.
All 318 have equal graded profiles; there are no weak failures either.

This stops the bounded type-A search at a complete small-family result.  No A5
extension was run merely to accumulate further positive evidence.

## The equality is not a relabelling

Already in the linear orientation `1 -> 2 -> 3`, take the torsion class

```
E = add{M[1,1], M[1,2], M[1,3], M[2,2], M[2,3]}.
```

The minimal computed deflation implications are

```
M[1,2]              => M[1,1],
M[1,3]              => M[1,1],
{M[1,3], M[2,2]}    => M[1,2],
```

whereas the minimal inflation implications are

```
M[1,2]              => M[2,2],
M[1,3]              => M[2,3].
```

Nevertheless both profiles are

```
1 + 3q + 5q^2 + 5q^3 + 3q^4 + q^5.
```

Exhausting all `5! = 120` permutations of `ind E` finds no isomorphism between
the two closure systems.  Thus even this first nontrivial equality needs a
profile-level mechanism; it is not induced by an object permutation or an
exact self-duality of this chosen category.

The zigzag torsion-free junction class from the older relative work,

```
F0 = add{M[1,2], M[1,3], M[2,2], M[2,3]},
```

has the nonpalindromic common profile

```
1 + 4q + 5q^2 + 3q^3 + q^4.
```

Its deflation side includes the genuine additive junction conflation
`0 -> M[2,2] -> M[1,2] direct-sum M[2,3] -> M[1,3] -> 0`; the computation did
not replace additive closure by one-indecomposable-at-a-time quotients.

## Certification method and adversarial audit

For each orientation representative the checker does the following.

1. It constructs all interval modules with right-module convention: `R` means
   `i -> i+1`, acting as `M_i -> M_{i+1}`.
2. It enumerates quotient-closed and submodule-closed subsets using all maps
   from additive generators.  It then imposes every nonsplit extension between
   indecomposable ends.  Catalan anchors give 5, 14, and 42 torsion classes and
   the same torsion-free counts.
3. For each induced exact category and each indecomposable root it enumerates
   every joint map from or to a direct sum of indecomposables.  It tests
   vertexwise epi/mono rank, explicitly constructs the kernel/cokernel quiver
   representation, Krull--Schmidt decomposes it, and retains the map exactly
   when every term lies in the chosen class.
4. The resulting Horn implications enumerate all deflation-closed and
   inflation-closed subsets, graded by the number of present indecomposable
   isoclasses.

The following independent anchors all pass.

- Ambient quotient- and submodule-closed counts are `(n+1)!`, with the expected
  Mahonian profiles.
- The 13 nonzero zigzag A3 torsion-free deflation totals reproduce the archived
  table exactly:
  `[2,2,2,4,4,4,6,6,8,14,18,18,24]`.
- On every torsion-free class, the computed deflation family equals the trace
  of the ambient quotient-closed family; on every torsion class, the inflation
  family equals the trace of the ambient submodule-closed family.  This checks
  the two non-starved sides against equations (15)--(16) of the formalities
  note.
- Complete joint-production tables swap under vector-space duality for every
  representative, and torsion classes pair exactly with opposite-orientation
  torsion-free classes.
- The script asserts that every indecomposable-pair `Ext^1` dimension in scope
  is at most one.

Across the same 318 instances, all common profiles are unimodal and satisfy
the explicitly recorded inequality `W_k >= W_{n-k}` for `k < n/2`.  There are
29 nonpalindromic profiles, so palindromicity already fails in this scope.
These are bounded associated-property verifications, not general claims.

## Artifacts and reproduction

- Reusable interval/exact-category engine:
  `lib/python/subcat/type_a_exact.py`
- Unit anchors: `lib/python/subcat/test_type_a_exact.py`
- Re-verification script:
  `experiments/relative-program/dynkin_type_a_relative_op.py`
- Full per-class certificate:
  `data/relative-program/dynkin_type_a_relative_op_a2_a4_v1.json`
- Paired summary:
  `results/relative-program/dynkin_type_a_relative_op_a2_a4_v1.md`

Exact main command:

```
bash tools/uv-run python experiments/relative-program/dynkin_type_a_relative_op.py
```

The command completed with all internal assertions passing and regenerated the
paired JSON/Markdown outputs.

## Proposed ledger changes

- Add as `verified-computationally`: graded relative OP (hence weak relative OP)
  holds for the induced exact category on every torsion class and every
  torsion-free class of every orientation of Dynkin `A_n`, `2 <= n <= 4`.
  Cite this note, the JSON certificate, the paired result, and the exact command.
- Add as `verified-computationally`: in this scope all common profiles are
  unimodal and satisfy `W_k >= W_{n-k}` below the middle rank, while
  palindromicity fails (29 representative instances are nonpalindromic).
- Record the linear-A3 torsion class above as evidence that graded equality is
  not explained by an isomorphism of the two closure systems: all 120
  ground-set permutations fail.
- Next structural target: explain the type-A equality (the nonisomorphic A3
  witness rules out a naive objectwise pairing), or make a targeted first-failure
  test in Dynkin D/E.  Do not extend the type-A census merely for more evidence.
