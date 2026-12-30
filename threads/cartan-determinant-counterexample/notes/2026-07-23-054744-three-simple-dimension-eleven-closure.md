# Field-independent closure of the dimension-11 three-simple frontier

Date: 2026-07-23T05:47:44+09:00
Agent: codex
Status: proved/agent

## Statement

Let `A` be a split basic finite-dimensional algebra over an arbitrary field,
with exactly three simple modules.  If `dim_k A=11` and its Cartan matrix has
determinant `-1`, then `A` cannot have finite global dimension.

More precisely, every one of the thirteen necessary `(C,R)` pair orbits in
claim 22 is excluded field-independently.  Here `R_st` is the number of arrows
`s -> t`.  Therefore, subject only to the already established exactness of the
claim-22 necessary frontier, an exactly-three-simple split-basic
counterexample has dimension at least `12`.

The claim-22 representatives are taken up to simultaneous vertex relabeling
and opposite algebra.  Each obstruction below is preserved by relabeling;
passing to the opposite either swaps the two syzygy formulas or transports the
same radical-support/grading argument.  It is therefore enough to treat the
displayed representatives.

## Two elementary lemmas

### Exact second-syzygy vectors

Write `P_i` for the indecomposable projective whose composition vector is
column `i` of `C`, and let `e_i` also denote the `i`th standard basis vector.
Since `R_ij` is the multiplicity of `S_j` in the top of `rad P_i`, the start of
the minimal resolution gives

```text
0 -> Omega^2(S_i) -> direct_sum_j P_j^(R_ij) -> P_i -> S_i -> 0.
```

Consequently

```text
dim Omega_A^2(S_i)
  = e_i - C_col(i) + sum_j R_ij C_col(j).                 (1)
```

Applying the same formula to `A^op` gives

```text
dim Omega_(A^op)^2(S_i)
  = e_i - C_row(i) + sum_j R_ji C_row(j).                 (2)
```

These formulas use only `(C,R)`, not the relations or the field.  If either
vector is `m e_i`, with `m>0`, then the syzygy is supported at only vertex `i`.
It is therefore the semisimple module `S_i^m`.  The quivers in question are
strongly connected, so `S_i` is not projective.  Thus
`Omega^2(S_i) = S_i^m` forces infinite projective dimension.

### Radical-corner support and a grading criterion

Let `J=rad A` and put

```text
H_ts = C_ts - delta_ts - R_st.
```

Then, exactly (not merely as a bound),

```text
H_ts = dim_k e_t J^2 e_s.                                (3)
```

Indeed, `C_ts=dim e_tAe_s`; the semisimple layer contributes `delta_ts`,
and `e_tJ e_s/e_tJ^2e_s` has dimension equal to the number `R_st` of arrows
`s -> t`.

If the image in `A` of a path is nonzero, every contiguous subpath is
nonzero.  Hence every contiguous subpath of length at least two, from `s` to
`t`, must have `H_ts>0`.  This remains true for inhomogeneous relations: it is
just factorization of that particular path product in `A`.  Also, if `J^n` is
nonzero, at least one length-`n` path has nonzero image (a longer nonzero path
has a nonzero length-`n` prefix).  Thus `(R,H)` gives a rigorous necessary
support test for nonzero radical powers.

We also use the following elementary grading criterion.  Suppose `J^4=0`.
Choose the vertex-idempotent subalgebra `A_0 = k^3`, an `A_0`-bimodule
complement `V` to `J^2` in `J`, and set `A_3=J^3`.  If

```text
V^2 intersect J^3 = 0,                                   (4)
```

choose an `A_0`-bimodule complement `A_2` to `J^3` in `J^2` that contains
`V^2`, and put `A_1=V`.  Then

```text
A = A_0 direct_sum A_1 direct_sum A_2 direct_sum A_3
```

is a positive grading: `A_1^2` lies in `A_2`,
`A_1A_2+A_2A_1` lies in `A_3`, and all products of total degree at least four
vanish.  Its positive-degree part is `J`.  Wilson's theorem therefore says
that finite global dimension would force `det C=1`.

## Row-by-row table

The first index is the zero-based `pair_index` in the JSON artifact; the
second is the human one-based row number.

| 0-based | 1-based | `C` | `R` (rows are sources) | Field-independent obstruction |
|---:|---:|---|---|---|
| 0 | 1 | `[[1,0,1],[0,2,1],[1,3,2]]` | `[[0,0,1],[0,0,2],[1,1,0]]` | `delta_2=2` forces `J^4!=0`, but `(R,H)` permits no nonzero length-4 path |
| 1 | 2 | `[[1,0,1],[1,1,1],[3,1,2]]` | `[[0,0,2],[0,0,1],[1,1,0]]` | over `A^op`, `Omega^2(S_2)=S_2^2` |
| 2 | 3 | `[[1,0,1],[1,1,1],[3,1,2]]` | `[[0,1,2],[0,0,1],[1,0,0]]` | over `A`, `Omega^2(S_2)=S_2^2` |
| 3 | 4 | `[[1,0,1],[1,1,2],[1,2,2]]` | `[[0,0,1],[0,0,2],[1,1,0]]` | over `A`, `Omega^2(S_2)=S_2^2` |
| 4 | 5 | `[[1,0,1],[1,1,2],[1,2,2]]` | `[[0,1,0],[0,0,2],[1,1,0]]` | over `A`, `Omega^2(S_2)=S_2^2` |
| 5 | 6 | `[[1,0,1],[1,1,2],[2,1,2]]` | `[[0,0,1],[0,0,1],[1,1,0]]` | over `A`, `Omega^2(S_2)=S_2^2` |
| 6 | 7 | `[[1,0,1],[1,1,2],[2,1,2]]` | `[[0,0,1],[0,0,1],[1,2,0]]` | over `A^op`, `Omega^2(S_2)=S_2^2` |
| 7 | 8 | `[[1,0,1],[1,1,2],[2,1,2]]` | `[[0,1,1],[0,0,1],[1,1,0]]` | over `A`, `Omega^2(S_2)=S_2^2` |
| 8 | 9 | `[[1,0,1],[2,2,1],[2,1,1]]` | `[[0,1,1],[0,0,1],[1,1,0]]` | an arrow transvection gives a positive radical grading |
| 9 | 10 | `[[1,1,1],[1,2,1],[2,1,1]]` | `[[0,0,2],[1,0,0],[0,1,0]]` | `delta_2=3` forces `J^5!=0`, but `(R,H)` permits no nonzero length-5 path |
| 10 | 11 | `[[1,1,1],[1,2,1],[2,1,1]]` | `[[0,0,2],[1,0,0],[1,1,0]]` | radical layers split multiplicatively, giving a positive grading |
| 11 | 12 | `[[1,1,1],[1,2,1],[2,1,1]]` | `[[0,1,1],[0,0,1],[1,0,0]]` | over `A`, `Omega^2(S_2)=S_2^2` |
| 12 | 13 | `[[1,1,1],[1,2,1],[2,1,1]]` | `[[0,1,2],[0,0,1],[1,0,0]]` | over `A`, `Omega^2(S_2)=S_2^2` |

For completeness, independent substitution in (1)--(2) gives pure self
syzygies on nine rows:

```text
row 2:  A^op, S2^2
row 3:  A and A^op, S2^2
row 4:  A, S2^2; A^op, S1^2
row 5:  A, S2^2
row 6:  A and A^op, S2^2
row 7:  A^op, S2^2
row 8:  A and A^op, S2^2
row 12: A, S2^2; A^op, S0^2
row 13: A, S2^2; A^op, S0^2.
```

In particular, row 6 (the pair with no monomial realization in the old
language census) needs no realization or Gröbner-language argument at all.
The same is true of row 5 and every other syzygy-excluded row.

## The two radical-power contradictions

For row 1,

```text
H = [[0,0,0],[0,1,0],[0,1,1]].
```

Its quiver is bipartite, with parts `{0,1}` and `{2}`.  It has parallel
vertex paths of lengths two and four and no parallel paths whose positive
length gap is one, so `delta_2=2`.  Claim 19 therefore forces `J^4!=0` for a
finite-global-dimension determinant-`-1` algebra.  But an exhaustive
vertex-walk check shows that every length-four walk has a contiguous
subpath of length at least two in an `H=0` corner.  Concretely, a walk
starting at `0` already has a forbidden length-two prefix; a walk starting
at `2` has a forbidden length-two or length-three subpath; and the only
remaining apparent walk `1->2->1->2->1` has the forbidden cubic suffix
`2->1->2->1` (`H_12=0`).  Thus `J^4=0`, a contradiction.

For row 10,

```text
H = [[0,0,1],[1,1,0],[0,1,0]].
```

The quiver is the unit-step three-layer cycle
`0->2->1->0` (with two parallel arrows on `0->2`).  Paths with the same
endpoints have lengths congruent modulo three, and lengths two and five do
occur, so `delta_2=3`.  Claim 19 forces `J^5!=0`.  There are only three
vertex walks of length five, according to their starting vertex:

```text
0->2->1->0->2->1,
1->0->2->1->0->2,
2->1->0->2->1->0.
```

The first has a forbidden length-three prefix in corner `(0,0)`, the second
has the forbidden length-three subpath `0->2->1->0`, again in `(0,0)`, and
the third has a forbidden length-three prefix in `(2,2)`.  Hence `J^5=0`, a
contradiction.

The support test is insensitive to coefficient cancellation or
inhomogeneous relations: a nonzero path product cannot have a zero factor.

## The two grading rows

For row 9,

```text
H = [[0,0,0],[1,1,0],[1,0,0]].
```

The arrows, one each, may be named

```text
a:0->1, b:0->2, c:1->2, d:2->0, q:2->1.
```

The support test permits exactly one cubic vertex word,

```text
0->1->2->1,
```

and no quartic word.  Since a determinant-`-1` finite-global-dimension
candidate has `J^3!=0`, it follows that `J^4=0`, `J^3` is one-dimensional,
and, for arbitrary chosen arrow lifts,

```text
z = a*c*q != 0
```

spans `J^3`, in corner `e_1J^3e_0`.  The entire corner
`e_1J^2e_0` is also one-dimensional by `H_10=1`.  Its only quadratic arrow
word is `b*q`, so for some scalar `lambda` one has

```text
b*q = lambda*z.
```

Replace the arrow lift `b` by

```text
b' = b - lambda*(a*c).
```

This is a legitimate change of section `J/J^2 -> J`, valid over every field,
and `(b')*q=0`.  The corner containing `J^3` has no other two-arrow word.
Thus, for the new arrow-lift space `V`, `V^2 intersect J^3=0`.  The grading
criterion above gives a positive grading with radical as its positive part,
so Wilson excludes determinant `-1` at finite global dimension.  This
argument concerns every algebra with row-9 `(C,R)`, not a selected
coefficient chart or Gröbner language.

For row 11,

```text
H = [[0,0,0],[1,1,0],[0,1,0]].
```

The support test permits exactly the cubic vertex word
`1->0->2->1` (with either of the two parallel arrows `0->2`) and no quartic
word.  Hence `J^4=0` and the nonzero `J^3` is one-dimensional in corner
`e_1J^3e_1`.  There is no two-arrow walk at all from vertex `1` back to
vertex `1`.  Therefore any arrow-lift space `V` already satisfies
`V^2 intersect J^3=0`, and the same grading criterion applies.

## Independent GF(2) presentation audit

A separate exhaustive Gröbner-cell computation supplies a presentation-level
cross-check.  Allowing both cubic-normal and pure-quadratic nontip languages
gives 29 fixed-label cells across 12 pair patterns, with coordinate
distribution

```text
c=0: 11,   c=1: 8,   c=2: 9,   c=3: 1.
```

This language list is exhaustive despite enumerating normal paths only through
length three.  Every row is loopless and has only three or four normal-path
slots above the arrows.  If a length-four word were normal, factoriality would
also make all its contiguous subwords normal; in a loopless quiver these give
at least five distinct words of length at least two.  This exceeds the entire
higher-path budget.  A longer normal word would contain a normal length-four
subword, so it is excluded as well.  The verifier asserts this finite closure
test for every composable length-four word in every row.

Their 71 `GF(2)` assignments contain 62 exact fixed-tip dimension-11 points.
Of these, 46 have path-length-homogeneous completely reduced bases and are
Wilson-excluded.  The other 16 have a unique nonzero cubic-to-quadratic
coefficient; QPA finds a reachable syzygy-summand two-cycle for both the
algebra and its opposite in every case.  The remaining nine ambient
assignments acquire an additional tip and have dimension 10.

This computation is not needed for the field-independent theorem above.  Its
purpose is to certify the full binary presentation frontier and to audit the
important distinction between `J^3(A) != 0` and the existence of a cubic
nontip: an inhomogeneous cubic relation can reduce to a quadratic nontip.

## Durable audit trail

The finite table in the proof is regenerated by
[three-simple-dimension11-structural-exclusion.py](../../../experiments/cartan-determinant-counterexample/three-simple-dimension11-structural-exclusion.py),
with machine-readable output
three-simple-dimension11-structural-exclusion.json.
It independently recomputes both second-syzygy formulas, every radical-square
corner matrix, the two parallel-path gaps, every required path-support
failure, and the two grading-row support patterns.

The binary cell audit is
[three-simple-dimension11-complete-gf2-python-qpa.py](../../../experiments/cartan-determinant-counterexample/three-simple-dimension11-complete-gf2-python-qpa.py),
with its exact certificates in
three-simple-dimension11-complete-gf2.json.
It uses the `qpa-rust` Python binding 0.1.0, left-to-right paths, QPA's default
length-left-lexicographic order, and right modules for `A` and `A^op`.
QPA preflight passed, and the promoted verifier reproduced all recorded counts.

The theoretical dependencies are claims 2, 10, 19, and 22.  Wilson's exact
grading hypothesis and determinant theorem are source-checked in claim 10;
the short-parallel-path theorem is proved in claim 19.

## Canonical implications

- Every split basic exactly-three-simple counterexample has dimension at least
  12 over an arbitrary field.
- The former dimension-11 nonmonomial opportunity is closed; dimension 12 is
  now the lowest exactly-three-simple split-basic frontier.
- Over `GF(2)`, the complete dimension-11 presentation frontier consists of
  the 62 exact points above, all excluded.
