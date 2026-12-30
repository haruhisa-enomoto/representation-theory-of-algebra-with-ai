# Rank-three global-dimension-three frontier and first binary boxes

Date: 2026-07-24T16:34:09+09:00
Agent: codex, with independent audits by `rank3_g3_independent_audit` and
`rank2_g4_independent_audit`
Status: proved/agent for the arbitrary-field dimension bound;
verified-computationally for the three `GF(2)` profile closures

## Conclusions

Let `A` be a split basic finite-dimensional algebra over a field with
exactly three simple modules and `det C(A)=-1`.

1. If `dim_k A<=18`, then `gldim(A)>3`.
2. Dimension 19 is the first surviving numerical `gldim<=3` frontier. Exact
   layer arithmetic leaves `182` profiles; Claim 19 and positive weights
   reduce these to `141`, and one further profile has no factorial normal
   language. Thus `140` profile orbits remain after field-independent
   screens.
3. Over `GF(2)`, three complete seven-arrow profile strata of sizes
   `468`, `4,200`, and `43,008` raw reduced-basis assignments all have
   `gldim>3`. Together with the unrealizable profile, this leaves `137`
   numerical profile orbits in the current binary dimension-19 frontier.

These are strict global-dimension lower bounds, not
infinite-global-dimension conclusions.

## Reduction to strongly connected quivers

Finite global dimension makes the ordinary quiver loopless. Suppose its
three vertices are not strongly connected and order the strongly connected
components topologically. The Cartan matrix becomes block triangular.

A singleton component contributes the diagonal Cartan block `[1]`. Indeed,
a nontrivial path leaving and returning to that vertex would place every
intermediate vertex in the same strongly connected component. Since the
full determinant is `-1`, a reducible three-vertex quiver must therefore
have a two-vertex diagonal block of determinant `-1`.

The full subquiver on a strongly connected component is convex: a path that
left and returned would again merge components. Extensions between modules
supported on that convex subalgebra agree with those in the full algebra.
Hence `gldim(A)<=3` would give a split-basic rank-two
determinant-minus-one convex algebra of global dimension at most three,
contradicting Claim 94. It is therefore complete to enumerate strongly
connected rank-three quivers.

## Complete numerical profile universe

Use repository Cartan conventions and write

```text
H_d(t,s)=dim e_t J^d/J^(d+1)e_s,
R(s,t)=dim Ext^1(S_s,S_t),
E=C^(-T).
```

The first layer is `H_1=R^T`, and the higher layers exhaust the corner
budgets in `C-I-H_1`. The radical-graded algebra is generated in degree one,
so multiplication gives, for every split `d=u+(d-u)`,

```text
H_d(t,s)
 <= sum_v H_u(v,s) H_(d-u)(t,v).                (1)
```

Conversely, the enumerator recursively allocates every nonzero next matrix
within all bounds (1) until the corner budgets are exhausted. Nonzero
radical powers cannot have a gap. Thus every actual algebra contributes one
of the enumerated numerical profiles.

## The bounded Betti screen

For the radical-graded algebra, a degree-`d` minimal relation in corner
`(s,t)` lies in both the first- and last-arrow deletion kernels. Therefore

```text
rho_d(s,t) <= min(
  sum_v R(s,v) H_(d-1)(t,v),
  sum_v H_(d-1)(v,s) R(v,t)
) - H_d(t,s).                                  (2)
```

The sum of (2), including the first zero radical layer, bounds every
homogeneous minimal relation. The radical-filtration spectral sequence
gives the entrywise filtered-to-graded inequality

```text
beta_2(A)<=beta_2(gr_J A).                      (3)
```

The composition vector of `Omega^2(S_s)` gives an independent upper bound
on row `s` of `beta_2`.

Under `gldim(A)<=3`, Euler gives

```text
beta_0-beta_1+beta_2-beta_3=E,
beta_3=beta_2+I-R-E.                            (4)
```

Entrywise nonnegativity of `beta_3` gives lower bounds on `beta_2`. A
projective `P_j` of globally maximal Loewy length cannot occur in the
terminal third term: minimality maps it into `JQ_2`, and the resulting map
kills its deepest nonzero radical layer. Thus the entire `j`-th projective
column of `beta_3` must vanish. The screen imposes this constraint for both
`A` and `A^op`. Finally, determinant `-1` rules out global dimension at
most two, so a hypothetical bounded resolution must have a nonzero third
term somewhere.

## Exact arithmetic and structural reduction

The pair/profile orbit counts are:

| Dimension | Pair orbits | Cartan orbits | Profile orbits | `G=3` survivors |
|---:|---:|---:|---:|---:|
| 14 | 337 | 40 | 449 | 0 |
| 15 | 900 | 72 | 1,415 | 0 |
| 16 | 1,790 | 93 | 3,411 | 0 |
| 17 | 5,248 | 209 | 12,039 | 0 |
| 18 | 6,801 | 177 | 20,040 | 0 |
| 19 | 19,797 | 420 | 70,945 | 182 |

The complete labeled pipeline and orbit checks are preserved in the
arithmetic result. The program also reproduces the dimension-13 canonical
checksum from Claim 30.

At dimension 19, the short-parallel-path obstruction in Claim 19 removes
five profiles. A positive integral weight on arrow types, compatible with
every support-possible parallel path, makes every defining relation
homogeneous and removes another `36` by Wilson's theorem. This leaves

```text
141 profiles on 44 pairs and three Cartan matrices,
```

distributed by total arrow count as `7:8, 8:38, 9:54, 10:33, 11:8`.

Exact fixed-order factorial-language enumeration of the eight seven-arrow
profiles gives raw binary costs

```text
0, 468, 4,200, 43,008, 68,160, 177,723, 224,448, 1,983,744.
```

The zero-language profile cannot occur over any field: the normal monomials
of the unique reduced Gröbner basis for any fixed admissible order would
necessarily form one of the enumerated factorial languages.

## Three exact binary presentation strata

For each of the first three nonempty boxes, the program enumerates every
factorial normal language and every completely reduced lower parallel tail
over `GF(2)`. Uniqueness of the reduced Gröbner basis makes these fixed-order
coefficient universes exhaustive at the ideal level.

The exact overlap and QPA partition is:

| Raw box | Languages | Overlap valid | Nonzero right `Omega^4` | Within bound |
|---:|---:|---:|---:|---:|
| 468 | 24 | 189 | 189 | 0 |
| 4,200 | 64 | 1,215 | 1,215 | 0 |
| 43,008 | 12 | 3,822 | 3,822 | 0 |

Every overlap-valid quotient is admissible, has dimension `19`, and has the
prescribed Cartan matrix. `R[source][target]` records arrow multiplicities,
whereas the radical layers are target-by-source. QPA uses right modules, and
its recorded fourth-syzygy vectors use vertex order `(v0,v1,v2)`. If left
`gldim(A)<=3`, then it is finite and equals the finite right global
dimension; the recorded nonzero right fourth syzygy is therefore a
contradiction.

The first two boxes were independently regenerated with a numerical overlap
reducer and direct QPA fourth-syzygy calls. For the third, an independent
implementation reproduced all `43,008` overlap decisions, audited a
stratified QPA sample, and completely checked the largest valid language.
The remaining third-box module computations use the same selected QPA
engine as the maintained exhaustive run, not an independent homology
implementation.

## Evidence and reproducibility

- Arithmetic:
  [`rank-three-gldim3-frontier-d14-d19.md`](../../../results/cartan-determinant-counterexample/rank-three-gldim3-frontier-d14-d19.md)
- Binary profiles:
  [`rank-three-dimension19-arrow7-gldim3-gf2.md`](../../../results/cartan-determinant-counterexample/rank-three-dimension19-arrow7-gldim3-gf2.md)
- Maintained generic API:
  [`lib/cartan_search`](../../../lib/cartan_search)

The computation records exact commands, conventions, versions, full profile
keys, per-language counts, and machine-readable outputs. The reusable
profile, presentation, and QPA boundaries have focused tests; dimension
enumeration, symmetry aggregation, and batching remain experiment logic.

## Canonical implications

- Close exactly-three-simple `gldim<=3` through dimension 18 over arbitrary
  fields.
- Retain `140` field-independent dimension-19 profile orbits after the first
  language-realizability test.
- Retain `137` dimension-19 profile orbits in the current `GF(2)` search
  after the three exact binary closures.
- Continue with the measured `68,160`-assignment seven-arrow box before
  broadening to the much larger remaining strata.
