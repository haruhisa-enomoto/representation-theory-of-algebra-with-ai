# Dimension-20 global-dimension-five frontier and binary closure

Date: 2026-07-25T01:13:58+09:00
Agent: codex, with exact computations by `d20_g5_frontier`,
`d20_p4_p6_equality`, and `d20_p22_gf2`, and tensor-lemma audit by
`overlap_lemma_audit`
Status: proved/agent (tensor bounds, equality classification, and structural
implications); verified-computationally (the exact finite censuses below)

Subsequent update: Claim 168 closes all six profiles over an arbitrary field
at `gldim<=5` by coupling every left and right Betti degree. The
six-profile reduction and binary conclusions below retain their original
scope; see the
[`Ext-duality closure`](rank-two-dimension20-ext-duality-closure.md).

## Present result

Let `A` be a finite-dimensional split basic algebra over an arbitrary field
with two simple modules, dimension 20, determinant `-1`, and global dimension
at most five. Up to vertex exchange and opposition, its Cartan matrix is

```text
[[4,5],[5,6]].
```

Exact all-stage radical-filtration packing and tensor-overlap screens reduce
the 131 necessary radical-layer profiles to six. Claim 95 already gives
`gldim(A)>4`, so any realization surviving this box would have global
dimension exactly five.

Over `GF(2)`, complete filtered-presentation censuses close all six
profiles. Five—direct `(2,2)` P1, P49, the opposition pair P4/P6, and
direct `(3,2)` P20—have infinite global dimension. The last, P22, has
global dimension greater than five. Thus the complete binary
dimension-20 box is empty at `gldim<=5`. The arbitrary-field numerical
frontier remains all six profiles.

## Tensor-overlap inequalities

For finite-dimensional spaces `A_0,B_0,C_0` and subspaces
`E<=A_0 tensor B_0`, `F<=B_0 tensor C_0`, put

```text
U=(E tensor C_0) intersect (A_0 tensor F).
```

Then, over every field,

```text
dim U <= dim(E) dim(F).                                  (1)
```

Indeed, contractions `c_phi=(phi tensor id)|_E`, for `phi in A_0^*`, have
common kernel zero. Choose at most `dim E` contractions whose common kernel
is zero. Their direct sum, tensored with `C_0`, is injective on
`E tensor C_0`; on `U` every component lies in `F`. Thus `U` injects into
at most `dim E` copies of `F`, proving (1).

Let `H_d^s` be the source-`s` degree-`d` quotient-dual radical layer of the
associated graded algebra. Splitting a length `d=a+b+c` path into three
positive windows and using two-sided ideal closure gives

```text
dim H_d^s
  <= dim H_(a+b)^s * dim H_(b+c)^(s+a mod 2).             (2)
```

The adjacent case `a=c=1` gives, with `q_s=dim H_1^s`,

```text
dim H_d^s <= min(
  q_s dim H_(d-1)^(1-s),
  dim H_(d-1)^s q_(s+d-1 mod 2),
  dim H_(d-1)^0 dim H_(d-1)^1).                           (3)
```

Subtracting the prescribed `dim H_d^s` from the right side bounds new
minimal degree-`d` relations. The initial-ideal comparison makes the same
sum an upper bound for minimal relations in a filtered presentation, so it
can safely constrain the second Betti multiplicities.

## Exact arbitrary-field filtration frontier

The six normalized arrow pairs have respectively

```text
(2,2): 51,  (3,2): 31,  (4,2): 9,
(3,3): 23,  (4,3): 10,  (4,4): 7
```

necessary profiles, for 131 total. On both module sides, both simples, and
terminal degrees one through five, the maintained integral systems give

```text
systems                                             2,620
constant preinfeasible                                524
GLPK calls                                          2,096
GLPK infeasible                                     1,905
GLPK feasible                                         191
left profile survivors                                 29
right profile survivors                                23
two-sided profile survivors                             18.
```

Adding the odd-degree relation capacities from (3) removes five profiles.
Applying (3) at every adjacent degree makes six more radical profiles
impossible. The full window family (2) removes one further profile,
direct `(3,2)` P19. The final six profiles, written as successive
source-indexed layer pairs, are

```text
(2,2) P1:
  (2,2);(1,2);(1,1);(1,1);(1,1);(1,1);(1,1);(0,1)

(2,2) P4:
  (2,2);(1,2);(1,2);(1,2);(1,1);(1,1);(1,0)

(2,2) P6:
  (2,2);(1,2);(2,1);(1,2);(1,1);(1,1);(0,1)

(2,2) P22:
  (2,2);(2,2);(2,2);(1,2);(1,1);(0,1)

(2,2) P49:
  (2,2);(3,2);(3,3);(0,3)

(3,2) P20:
  (3,2);(2,3);(2,2);(1,2);(0,1).
```

Terminal zero layers are omitted in this display. The compact exact
certificate is
`rank-two-dimension20-gldim5-frontier.json`;
the decisive nonadjacent-window calculation is
`rank-two-dimension20-gldim5-window-overlap.json`.

## P4/P6 equality family

For P4, equality in the repeated tensor intersections forces one homogeneous
orbit over every field. With arrow bases `a,b:0->1` and `c,d:1->0`, its
leading tips are

```text
ad, bc, bd, cb, db, dacac, cacacac.
```

Twelve possible filtered coefficients satisfy the exact integral PBW
equations

```text
gamma=0,  r=0,  p=beta,  R=alpha(beta-s).
```

Thus the PBW-flat tail variety is an affine eight-space. Four explicit
unipotent arrow changes give a surjective four-parameter normal family

```text
ad=bc=0,
bd=c0 acacac,
cb=q daca + pi cacaca,
db=sigma daca,
dacac=cacacac=0.
```

This normal family is valid over an arbitrary field. It was subsequently
closed uniformly by integral/Laurent projective recurrences; see the
[`arbitrary-field P4/P6 closure`](rank-two-dimension20-p4-p6-arbitrary-field-closure.md).

Over `GF(2)`, the 256 PBW-flat assignments form 16 orbits of size 16 under
the certified arrow-lift subgroup. Ten orbits have an exact quadratic
top-socle witness and two have a positive grading. QPA checks the four
residual representatives as admissible dimension-20 algebras of Loewy
length eight with target Cartan matrix, and reverified indecomposable
syzygy-summand cycles of lengths 4, 6, 4, and 2 close them. P6 follows by
opposition.

The integral diamond certificate, binary structural census, and QPA cycle
certificates are

- `symbolic PBW`;
- `binary structural census`; and
- `binary QPA closure`.

## Complete binary P1 closure

The P1 quotient-dual flag source has 63 homogeneous flags in four
`GL(2,2)^2` arrow-space orbits. Their complete tail boxes have sizes
`2^14,2^14,2^12,2^12`, hence 40,960 raw assignments. Exact diamond equations
leave respectively

```text
128, 128, 0, 64
```

PBW-flat assignments, for 320 total. The empty third orbit has an unavoidable
normal `acb` remainder in the `ada` ambiguity.

Before arrow changes, 103 presentations have a top-socle witness, 33 have a
positive grading, and 184 remain. The complete homogeneous linear
stabilizers, together with twelve audited odd normal-path arrow lifts,
partition the 320 presentations into a sufficient nine-orbit cover:

```text
four size-32 orbits in homogeneous type 1,
four size-32 orbits in homogeneous type 2,
one size-64 orbit in homogeneous type 4.
```

Every cover orbit contains an exact quadratic top-socle witness, so every P1
algebra has infinite global dimension. QPA independently constructs all 320
target quotients and certifies a reverified direct syzygy-summand two-cycle
on one witness from each cover orbit.

The exact data are

- `input audit`;
- `PBW census`;
- `structural census`;
- `arrow-map cover`; and
- `QPA audit`.

## Complete binary P49 closure

The P49 source has 351 homogeneous flags in 21 `GL(2,2)^2` orbits. Every
representative has six quadratic-to-quartic tail bits, and all 1,344 tails
pass the exact filtered dimension-20 calculation. Cubic arrow lifts reduce
them to a sufficient cover of 298 gauge classes:

```text
path-length graded             21
positive integral weight      272
recursive Saorin guard only     3
QPA residual                    2.
```

The two residuals are homogeneous-orbit/tail pairs `(20,5)` and `(21,10)`.
QPA checks both quotients as admissible dimension-20 algebras of Loewy
length five with target Cartan matrix. Each has a reverified
indecomposable-syzygy-summand two-cycle; the bounded screen also finds
`Omega^1(S_0)` as a summand of `Omega^3(S_0)`. Hence every binary P49
algebra has infinite global dimension.

The complete cover and QPA certificates are
`census.json`
and
`qpa-audit.json`.

## Complete binary P22 bounded closure

The P22 source has 837 homogeneous flags in 41 `GL(2,2)^2` orbits. Because
its Loewy length is seven, quadratic relations may have both quartic and
sextic tails; retaining all same-parity tails gives a redundant exact cover
of 24,320 normalized presentations. Exact two-sided ideals through degree
seven give

```text
quotient dimension 17      2,144
quotient dimension 18     18,496
quotient dimension 19        384
quotient dimension 20      3,296.
```

The 3,296 flat presentations divide as

```text
quadratic top-socle          728
positive arrow weight        430
recursive Saorin guard       132
path-length graded             3
QPA residual               2,003.
```

Thus presentation-level structure closes 1,293 raw cover points and leaves
2,003 for QPA. Restartable per-homogeneous-orbit batches cover every
residual key. Two presentations, `(orbit,tail)=(31,14),(34,14)`, are
non-admissible. Each of the other 2,001 is an admissible dimension-20
quotient of Loewy length seven with Cartan matrix `[[4,5],[5,6]]`; for both
right simples QPA computes a nonzero sixth syzygy. Hence all 2,001 have
global dimension greater than five.

The exact merge contains 4,002 sixth-syzygy witnesses and no unresolved
presentation. Its key-by-key audit also reconciles the separate five-case
pilot. The evidence is
`qpa-merge.json`
and
`qpa-merge-audit.json`;
the exact presentation census and structural audit use the same filename
prefix.

## Complete binary P20 closure

The direct-`(3,2)` P20 source has 218,673 homogeneous flags in 680
`GL(3,2) x GL(2,2)` orbits. Its exact stabilizer-chain counts through
degrees two to five are

```text
degree reached       2        3        4        5
raw flags       908,145  200,361  264,285  218,673
orbits            1,147      673      810      680.
```

Every terminal flag has zero universal degree-six continuation. The 680
representatives have 1,103,872 raw filtered tails. Cubic arrow lifts reduce
these to a sufficient cover of 79,344 classes; exact two-sided filtered
ideals give

```text
quotient dimension 19     68,754
quotient dimension 20     10,590.
```

Thus 10,590 gauge classes are PBW-flat. Saturated structural screens divide
them as

```text
path-length graded              680
quadratic top-socle           6,976
positive arrow weight         2,253
recursive Saorin guard only     101
QPA residual                    580.
```

QPA constructs all 580 residuals as admissible dimension-20 quotients of
Loewy length six with Cartan matrix `[[4,5],[5,6]]`. Reverified
indecomposable syzygy-summand cycles close every residual; their lengths
have distribution

```text
1:5, 2:503, 3:32, 4:35, 5:1, 6:4.
```

Consequently every algebra in the complete P20 box over `GF(2)` has
infinite global dimension. The cross-artifact certificate is
`final-audit.json`;
the underlying homogeneous, capacity, PBW, structural, and QPA records use
the same filename prefix.

## Programs and software

The numerical frontier programs are in
[`rank-two-dimension20-gldim5`](../../experiments/cartan-determinant-counterexample/rank-two-dimension20-gldim5/).
A complete run from the repository root is

```text
uv run python <frontier-dir>/frontier.py \
  --skip-cbc --output <frontier-full.json>
uv run python <frontier-dir>/odd_overlap_capacity.py \
  --frontier <frontier-full.json> --output <odd.json>
uv run python <frontier-dir>/all_degree_overlap.py \
  --overlap-frontier <odd.json> --output <all-degree.json>
uv run python <frontier-dir>/window_overlap.py \
  --input <all-degree.json> --output <window.json>
uv run python <frontier-dir>/compact_frontier.py \
  --frontier <frontier-full.json> --odd-overlap <odd.json> \
  --all-degree-overlap <all-degree.json> --window-overlap <window.json> \
  --output <compact.json>
```

The complete P4/P6 and P1 programs are
[`rank-two-dimension20-p4-p6-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension20-p4-p6-gf2/)
and
[`rank-two-dimension20-p1-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension20-p1-gf2/).
Each program exposes explicit input and output paths.
The P49 programs are in
[`rank-two-dimension20-p49-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension20-p49-gf2/).
The complete P20 programs are in
[`rank-two-dimension20-p20-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension20-p20-gf2/).
The complete P22 presentation and restartable QPA programs are in
[`rank-two-dimension20-p22-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension20-p22-gf2/).
After running `census.py`, one QPA command is run for each orbit
`N=1,...,41`:

```text
uv run python <p22-dir>/qpa_orbit.py \
  --census <p22-census.json> --orbit N \
  --output <orbit-dir>/orbit-NN.json
uv run python <p22-dir>/merge_qpa_orbits.py \
  --census <p22-census.json> --orbit-dir <orbit-dir> --require-all \
  --output <p22-qpa-merge.json>
uv run python <p22-dir>/audit_qpa_merge.py \
  --census <p22-census.json> --merge <p22-qpa-merge.json> \
  --qpa-pilot <p22-qpa-pilot.json> --output <p22-qpa-merge-audit.json>
```

Their common measured homogeneous input is
`rank-two-dimension20-gldim5-gf2-homogeneous-flags.json`,
generated by
[`rank-two-gf2-homogeneous-flag-cost.py`](../../experiments/cartan-determinant-counterexample/rank-two-gf2-homogeneous-flag-cost.py).

The recorded environment is Python 3.12.11, SymPy 1.14.0, GLPK 5.0,
CBC 2.10.7, and `qpa-rust` 0.1.0. QPA computations are over `GF(2)` and
use right modules for syzygy cycles. Paths use repository left-to-right
multiplication. All finite enumerations are deterministic.

The complete 2-by-2-by-2 `GF(2)` subspace audit independently checked every
4,489 pair in (1), as part of 5,233 small tensor-space pairs, with no
violation. This is a sanity check; the field-independent proof above is the
evidence.

## Remaining scope

Claims 160 and 165 now remove P4/P6 and P49 from the arbitrary-field
dimension-20 `gldim<=5` frontier. The three remaining profiles are P1, P22,
and P20.
Over `GF(2)`, the complete dimension-20 box is closed.
