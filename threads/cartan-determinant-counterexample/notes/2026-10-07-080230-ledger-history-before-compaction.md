# Ledger history preserved during compaction

Date: 2026-10-07T08:02:30+09:00
Agent: claude (refactor helper)
Type: historical handoff; no new mathematical evidence

This note preserves, verbatim, the full ledger as it stood before the
2026-10-07 compaction (2,012 lines, last updated 2026-10-01T23:03:15+09:00).
It holds the per-claim route narrative, superseded frontiers, runner
benchmarks, schema history, and engineering records that the compacted
ledger no longer carries. It is not current authorization. Read
[LEDGER.md](../LEDGER.md) for current owner direction and
[CLAIMS.md](../CLAIMS.md) for current mathematical state.

Claim numbers below are the pre-curation numbers. The old-to-new crosswalk is
in [the claim catalog curation note](2026-10-07-080315-claim-catalog-curation.md). Relative links
below were written for the thread root; from this note, read `notes/X` as
`X` and `../../results/` as `../../../results/`.

## Former ledger, verbatim

# Thread: Cartan determinant counterexample

Status: parked
Active mode: none; the owner paused the full-resolution counterexample
campaign on 2026-08-24
Last updated: 2026-10-01T23:03:15+09:00 by /root (paper attribution only)
Claim catalog: [`CLAIMS.md`](CLAIMS.md)
Active state: [`combined resolution state`](../cartan-determinant-proof/ACTIVE.md)
Campaign contract: [`CAMPAIGN.md`](CAMPAIGN.md)
Theory program: [`THEORY-PROGRAM.md`](THEORY-PROGRAM.md)
Hunter guide: [`HUNT.md`](HUNT.md)

## Paper attribution — 1 October 2026

The representation-finite, algebraically closed case is covered by Enomoto’s arXiv:2608.23132v1. This does not settle the unrestricted counterexample target or change the owner’s parked status.

Statement and version comparisons: [cartan](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#cartan). Proofs were not audited in this update.

## Owner direction

The target is an explicit finite-dimensional algebra `A` over a field with

```text
gldim(A)<infinity,       det C(A)!=1.
```

The owner authorized a full-resolution counterexample campaign on 2026-07-23,
paused it on 2026-07-26, and explicitly resumed it on 2026-08-09.  The resumed
campaign is theory-first and is not restricted by rank: seek a structural or
categorical construction of a counterexample over any field.  Completion still
requires an explicit finite-dimensional algebra with finite global dimension
and Cartan determinant different from one, with checkable proof or certified
computation.  The rank-two runner is a supporting discovery and verification
tool, not the foreground strategy, and its interrupted `GF(2)`, bound-five
dimension sweep should not be restarted unchanged merely to extend a finite
box.

The owner explicitly paused this campaign again on 2026-08-24.  Do not
continue either the geometric bounded-unrolling search or the supporting
rank-two program until the owner resumes the thread.  Claim 110 and its
Krah--Chang--Tang computation are the last canonical checkpoint.

On 2026-07-26 the owner separately authorized a rank-two
theory-development program whose purpose is to make the autonomous hunt
faster. Work within that supporting strand seeks exact restrictions that remove numerical
profiles, presentations, or QPA resolutions. Routine finite-box progression
still belongs to the runner. Historical partial dimension-24 and dimension-25
profile notes are not pruning authority; the runner checks partial profiles
itself. Claim 18's completed binary dimension-35 box is canonical reusable
evidence. Prefer generic self-selecting exact screens over extending an
orbit-fingerprint registry; profile-specific work is discovery or regression
evidence. Record mathematical development normally and integrate proved useful
screens with tests and proportionate performance evidence.

The supporting program's territory, exclusions, method, and completion
conditions are in [`THEORY-PROGRAM.md`](THEORY-PROGRAM.md). The resumed exact
campaign is specified in [`CAMPAIGN.md`](CAMPAIGN.md).

## Conventions

- `A` is a finite-dimensional algebra over a field; modules are finitely
  generated left modules unless stated otherwise.
- `C(A)` has one row per simple and one column per indecomposable projective
  cover, using the same simple ordering.
- A counterexample has finite global dimension and `det C(A)!=1`.
- Computational claims state their coefficient field, module side,
  presentation conventions, exact finite scope, and engine.
- A bounded result `gldim(A)>G` is not an infinite-global-dimension result.

## Certified no-counterexample frontier

For split-basic algebras with `det C(A)=-1`, each row states that the indicated
box contains no algebra of global dimension at most the displayed bound.
Only maximal nonredundant closed boxes are shown.

| Rank | Field | Global dimension | Algebra dimension | Evidence |
|---:|---|---:|---:|---|
| 2 | any field | `<=3` | all | Claim 11 |
| 2 | any field | `<=4` | `<=30` | Claim 15 |
| 2 | any field | `<=5` | `<=23` | Claim 17 |
| 2 | `GF(2)` | `<=5` | `<=35` | Claim 18 |
| 3 | any field | `<=3` | `<=32` | Claim 20 |

The arbitrary-field rank-two bound-five frontiers at dimensions `24` and
`25` contain respectively two profiles and one profile; the
dimension-`33` rank-three bound-three search also remains partial. See
Claims 18, 19, and 21.

## Current theory map

### General boundary

The conjecture remains open. In the split elementary setting, a
counterexample has determinant `-1`, global dimension at least three, Loewy
length at least four, and a loopless ordinary quiver; it must evade the known
grading and associated-monomial exclusions (Claims 1–2).

The representation-finite case is now closed over every algebraically closed
field by
[`cartan-determinant-proof:52`](../cartan-determinant-proof/CLAIMS.md#52-representation-finite-algebras-have-cartan-determinant-one-over-algebraically-closed-fields).
Thus any algebraically closed-field counterexample is representation-infinite.
The stronger standard-host part of the same claim eliminates the
partial-Auslander compiler over every standard representation-finite host:
any basic module endomorphism algebra of finite global dimension inherits a
positive mesh grading and has determinant one.  Over an algebraically closed
field, only characteristic-two nonstandard penny-farthing hosts remain for
that compiler; in characteristic different from two there is no
representation-finite-host counterexample route.

An adjacent question of Marczinzik--Owens is now resolved negatively by Claim
62. For a bipartite `E8` quiver, the trivial extension `A=T(kQ)` is symmetric,
the regular module `M=A` is precluster tilting, and
`det C(End_A(M))=1`; nevertheless `M` is not cluster tilting. This exploits
the self-injective boundary allowed by the published statement and does not
advance or refute the original Cartan determinant conjecture, since
`End_A(M)` has infinite global dimension. The owner authorized attacks on
other conjectures on 2026-08-06; this sibling result does not resume the
parked exact counterexample campaign. A compact Python QPA verifier reproduces
the algebra invariants over `Q`, `GF(2)`, and `GF(5)`; see
[`e8-trivial-extension-precluster-qpa.md`](../../results/cartan-determinant-counterexample/e8-trivial-extension-precluster-qpa.md).

Claim 45 first tests the radical-cube-zero quotient. If the two arrow
directions have dimensions `p,q` and the degree-two quotient-dual layers
have dimensions `h_2(0),h_2(1)`, finite global dimension forces
`h_2(0)+h_2(1)<=pq`; this closes whole profiles before Route-1 solvers. For
each surviving binary degree-two flag, the exact rotated intersection of the
two quotient-dual subspaces must vanish. A positive intersection closes all
homogeneous completions before degree-three child enumeration. The formula,
proof, dimension-24 closure, D27/G7 comparison, and generated-P25 comparison
are recorded in
[`2026-07-27-150235-quadratic-truncation-hochschild-screen.md`](notes/2026-07-27-150235-quadratic-truncation-hochschild-screen.md).

### Theory-first CM-Auslander compiler

Claim 52 of the proof thread now supplies the decisive global gate for this
whole compiler.  If the representation-finite host is standard over an
algebraically closed field, every full endomorphism algebra of a basic module
inherits the positive grading of the ambient mesh category; finite global
dimension therefore forces Cartan determinant one.  Thus the standard RFS
and partial-Auslander calculations below are no longer foreground
counterexample targets in that field setting.  Their exact mesh and
termination statements remain reusable over nonclosed fields and for the
only algebraically closed residual hosts, the characteristic-two nonstandard
penny-farthing forms.

Claim 75 splits the compiler into a stable mesh orientation and a projective
Cartan orientation.  The full AR-relation matrix is block triangular, so its
determinant is the determinant of the stable mesh matrix `M`; projective
summands of AR middle terms do not change it.  Applied to a split CM-finite
Gorenstein host `R`, this gives

```text
det C(CM-Aus(R)) det(stable-mesh(R)) = det C(R),
```

while Beligiannis supplies finite global dimension of `CM-Aus(R)`.
Therefore an orientation reversal between the two right-hand determinants
would construct a counterexample at arbitrary rank.  The same theorem excludes every nontrivial host of Gorenstein dimension at most
two: its CM-Auslander algebra has global dimension two and hence determinant
one.  This removes the entire cluster-tilted route and forces a successful
host to have Gorenstein dimension at least three.

Claim 76 closes the literal monomial version of the triangulated-pathology
idea: Honma--Usui identify every monomial stable Gorenstein-projective
category with explicit type-`A` orbit categories, equivalently stable
self-injective Nakayama categories.  Monomial hosts could still fail through
their exact projective boundary, but their stable singular core is never
exotic.  The foreground search should therefore use the Claim-75 determinant
screen on nonselfinjective, nonmonomial, CM-finite Gorenstein constructions;
the rank-two hunter remains only a supporting verification lane.  See
[`2026-08-10-052820-cm-auslander-determinant-is-an-exact-boundary-orientation.md`](notes/2026-08-10-052820-cm-auslander-determinant-is-an-exact-boundary-orientation.md).
The correction separating stable mesh from projective corrections is in
[`2026-08-10-054300-stable-mesh-not-projective-corrections-controls-the-ar-relation-sign.md`](notes/2026-08-10-054300-stable-mesh-not-projective-corrections-controls-the-ar-relation-sign.md).

Claim 77 gives a sharper partial-generator compiler which does not require
selfinjectivity.  If `A` is split representation-finite and `N` is any basic
generator, then Jacobi's identity gives

```text
det C(End_A(N)^op)
 = det(complementary principal AR-relation block).
```

Over an arbitrary field this uses the integral Cartan matrix, not raw Hom
dimensions: row `i` is normalized by
`dim_k(End(X_i)/rad End(X_i))`.  The weights cancel from the AR columns and
Jacobi minor, so the determinant identity itself is unchanged.

For a selfinjective host this block is the complementary stable-mesh minor,
and the relative-kernel recursion is stably the shifted cone of a right
`add(T)`-approximation.  In general, finite `add(N)`-resolution dimension
still supplies finite global dimension.  Thus the compiler can use a
nonselfinjective projective boundary around a cyclic AR core; this extra
freedom is invisible in a purely stable triangulated model and does not
restrict the number of simples.

Claim 78 shows both sides of that target in the smallest non-type-`A` model.
For the standard `Z D4/<tau^4>` mesh category over `GF(2)`, 266 of the 1,820
four-subsets have negative complementary minor, including an explicit
minor-`-1` subset.  But all 50 cluster-tilting subsets have minor `+1`.
Bin--Han--Hu's derived-equivalence theorem freezes the determinant throughout
each higher-cluster-tilting class, so ordinary higher-cluster mutation cannot
reach the negative atoms.  The foreground target is now a negative
non-cluster-tilting subset with finite relative resolution dimension, possibly
obtained by a nonstandard triangulated cone structure, folding, or orbit
realization.  This `tau^4` calculation is an abstract mesh-category screen,
not the stable category of the first standard torsion-one RFS `D4` algebra.
See
[`2026-08-10-061306-complementary-mesh-minors-turn-pathology-into-relative-resolution.md`](notes/2026-08-10-061306-complementary-mesh-minors-turn-pathology-into-relative-resolution.md)
and the exact
[`D4 mesh-minor verifier`](../../results/cartan-determinant-counterexample/rfs-mesh-minor-d4-r4-gf2.md).

Claim 79 performs the corrected realization test.  Asashiba's standard
`(D4,1,1)` algebra has stable quiver `Z D4/<tau^5>`.  Its five negative
selected singletons, 65 negative selected pairs, and 170 negative selected
triples fall into thirteen total `C5 x S3` orbits.  Every orbit representative
has an exact direct-summand recurrence in a relative simple resolution, so
all 240 corresponding endomorphism algebras have infinite global dimension.
This includes the symmetric three-arm completion and seven asymmetric triple
orbits.  The closure points to a sign-versus-growth theorem for standard finite
triangulated categories, or to a nonstandard triangulated realization that
changes cone dynamics while preserving the negative mesh minor.  It does
not point back to an unbounded rank-two search.  See
[`2026-08-10-065259-the-first-realizable-d4-negative-atoms-force-relative-growth.md`](notes/2026-08-10-065259-the-first-realizable-d4-negative-atoms-force-relative-growth.md)
and
[`2026-08-10-071057-every-negative-d4-triple-also-forces-relative-growth.md`](notes/2026-08-10-071057-every-negative-d4-triple-also-forces-relative-growth.md)
and the exact
[`RFS D4 relative-minor verifier`](../../results/cartan-determinant-counterexample/rfs-d4-s1-relative-minor-screen-gf3.md).

Claim 80 tests the first genuinely nonstandard triangulated realization.
Asashiba's characteristic-two algebra of type `(D6,1/3,1)` has stable quiver
`Z D6/<tau^3>` but a nonstandard socle-deformed cone structure.  The exact
all-subset census now covers every one of its `2^18` basic partial generators
containing both projectives.  There are `5,256` determinant-`-1` selections,
and every labeled quotient-Hom transition has a self-loop or two-cycle.
Hence all have infinite global dimension.  The deformation mechanism is the
right kind of pathology-first compiler, but its smallest member cannot break
sign-growth anywhere in the generator regime.
The live theory question is now whether sign-growth is forced by positive
mesh combinatorics for all standard and nonstandard RFS categories, or
whether the family `(D_(3m),1/3,1)` breaks it at a larger `m`.  A successor
should attack that family uniformly or move beyond RFS cone structures, not
resume an unbounded rank-two presentation hunt.  See
[`2026-08-10-074350-the-smallest-nonstandard-rfs-deformation-still-obeys-sign-growth.md`](notes/2026-08-10-074350-the-smallest-nonstandard-rfs-deformation-still-obeys-sign-growth.md)
and
[`2026-08-19-061601-nonstandard-d6-all-partial-generators-obey-cartan-sign.md`](notes/2026-08-19-061601-nonstandard-d6-all-partial-generators-obey-cartan-sign.md)
and the exact
[`nonstandard D6 verifier`](../../results/cartan-determinant-counterexample/nonstandard-rfs-d6-relative-minor-screen-gf2.md).

Claim 81 removes the remaining procedural ambiguity from this compiler.  For
the indecomposables `X_i` omitted from a basic generator `N`, record in `F_N`
the omitted-summand multiplicities in the minimal right-`add(N)` kernels.
Relative syzygy iteration is exactly multiplication by the nonnegative matrix
`F_N`.
Thus the endomorphism algebra has finite global dimension exactly when
`F_N` is nilpotent, equivalently when its support graph is acyclic.  Together
with Claim 77, the exact counterexample target is now

```text
det R[J,J]=-1 and support(F_N) is acyclic.
```

Determinants of magnitude greater than one are automatically incompatible
with finite global dimension and should not be foreground targets.  The
theory-first problem is to prove that a negative AR minor forces a directed
cycle in `F_N`, or to construct a pathological realization that
keeps a determinant-`-1` minor while deleting all such cycles.  See
[`2026-08-10-075048-relative-resolution-is-a-nonnegative-transition-matrix.md`](notes/2026-08-10-075048-relative-resolution-is-a-nonnegative-transition-matrix.md).

Claim 82 identifies the categorical source of that cycle obstruction.  Let
`D` be the Hom matrix of the ideal quotient on the omitted objects,
equivalently the Cartan matrix (up to transpose) of
`End_(mod A/[add N])(direct_sum J)^op`.  The minimal relative
approximation sequences give the exact matrix identity

```text
I+F_N=R[J,J]D.
```

Here `D_ij` is the raw quotient-Hom `k`-dimension divided by
`dim_k(End(X_i)/rad)`, equivalently the corresponding Cartan composition
multiplicity, so this factorization is integral and field-safe.

Hence finite global dimension forces

```text
det C(End_A(N)^op) det D=1.
```

The theoretical pathology needed for a counterexample is therefore a
*singular orientation-reversing ideal quotient* (`det D=-1`) together with
an acyclic complementary approximation graph.  Requiring the quotient to
have finite global dimension, as in the standard Han--Chen certification,
is circular: a negative quotient would already be a smaller Cartan
counterexample.  This explains why phantom/folding constructions do not
transfer automatically, while giving a precise noncircular realization
target.  In the nonstandard `(D6,1/3,1)` host, the complete all-subset
screen has `5,256` determinant-`-1` labeled sets in `1,048` symmetry
orbits.  Their quotient-Hom determinants are positive (`1` except for three
labeled cases with value `2`), and every relative transition has a self-loop
or two-cycle, so every negative partial generator is excluded.  See
[`2026-08-10-082452-mesh-sign-factors-through-the-quotient-category.md`](notes/2026-08-10-082452-mesh-sign-factors-through-the-quotient-category.md)
and
[`2026-08-19-061601-nonstandard-d6-all-partial-generators-obey-cartan-sign.md`](notes/2026-08-19-061601-nonstandard-d6-all-partial-generators-obey-cartan-sign.md)
and the extended
[`nonstandard D6 verifier`](../../results/cartan-determinant-counterexample/nonstandard-rfs-d6-relative-minor-screen-gf2.md).

The generalization and its first local realizability screen are proved in
[`2026-08-10-100528-partial-generator-compiler-does-not-require-selfinjectivity.md`](notes/2026-08-10-100528-partial-generator-compiler-does-not-require-selfinjectivity.md).
If an AR-relation column on the omitted set is the pure positive column
`e_j+e_i`, then the AR middle term is already selected and the transition
must satisfy `F_N e_j=e_i`; a column `2e_j` forces a loop.  This rejects the
first numerical rank-three boundary atom, whose factorization had an
incorrect zero transition column.  Matrix synthesis is therefore only a
discovery step: the foreground target is now a genuine nonselfinjective
representation-finite host, tested against this AR-kernel compatibility
before any quotient atom is promoted.

Claim 83 supplies the first concrete nonselfinjective host where the negative
AR orientation survives.  The Jacobian algebra

```text
kQ/(bf,fa,ef,fd,ab+de),
Q=(c->x->z->c, c->y->z->c, z->t),
```

is cluster-tilted of type `D5`, has 20 indecomposable modules, and has 34
determinant-`-1` complementary AR blocks among all `2^15-1` nonempty omitted
sets.  Exact `GF(3)` QPA approximations nevertheless give a directed
transition cycle and quotient determinant `+1` for every one of the 34.
Thus the projective boundary can preserve negative AR orientation, but in
this 1-Gorenstein model the sign still comes entirely from `det(I+F)=-1` and
forces nontermination.  The next construction should deform this cyclic-core
geometry until one negative subset has quotient determinant `-1`; merely
shortening the present approximations cannot succeed.  Higher-Gorenstein or
nonstandard deformations are preferable to larger serial or type-`A` boxes.
See
[`2026-08-10-105602-the-first-nonselfinjective-negative-host-still-has-positive-quotient-orientation.md`](notes/2026-08-10-105602-the-first-nonselfinjective-negative-host-still-has-positive-quotient-orientation.md)
and the exact
[`cluster-tilted D5 verifier`](../../results/cartan-determinant-counterexample/cluster-tilted-d5-relative-minor-screen-gf3.md).

Claim 84 closes the most immediate two-stage use of these 34 negative rings.
For every one, an indecomposable injective in the endomorphism algebra has an
exact four-step doubling recurrence

```text
Omega^(r+4)(I) isomorphic_to Omega^r(I)^2 != 0,
r in {2,3,4}.
```

Hence none is Iwanaga--Gorenstein, so none can be fed directly into the
CM-Auslander compiler.  The obstruction is stronger than the original
relative cycle: its branching persists in injective resolutions.  A
higher-Gorenstein successor must replace that doubling branch by a finite
Gorenstein tail while preserving negative quotient or projective-boundary
orientation.  Replicated minimal Auslander--Gorenstein algebras give a
structured source of such tails, but their CM-finite sign mismatch remains
to be constructed.  See
[`2026-08-10-113019-the-negative-d5-rings-are-not-higher-gorenstein-inputs.md`](notes/2026-08-10-113019-the-negative-d5-rings-are-not-higher-gorenstein-inputs.md)
and the exact
[`negative D5 Gorenstein verifier`](../../results/cartan-determinant-counterexample/cluster-tilted-d5-negative-gorenstein-screen-gf3.md).

Claim 85 closes the canonical mixed-cluster trivial-extension construction as
a determinant-lowering compiler.  If `A` is `d`-representation-finite with
basic cluster tilting module `M=A direct_sum N`, then the two finite-global-
dimension endomorphism algebras satisfy

```text
det C(End_(T(A))(T(A) direct_sum N))
  = det C(End_A(M)).
```

The mechanism is exact: if `G` is the Hom matrix of `M` and `D` selects its
projective `A`-summands, the mixed Cartan matrix is `G+G^T D`; the remaining
determinant factor is `I` plus the partial Nakayama permutation
`P -> nu_A(P)`.  Unimodularity forces this partial permutation to have no
cycle, so its determinant is one.  Thus a negative canonical mixed algebra
would only repackage an already-negative higher Auslander algebra.  In
particular every canonical higher type-`A` example has determinant one.  The
foreground route must now use a noncanonical partial generator, a genuinely
different higher-Gorenstein boundary, or construct a negative higher
Auslander algebra directly.  See
[`2026-08-10-122259-canonical-mixed-trivial-extension-preserves-higher-auslander-determinant.md`](notes/2026-08-10-122259-canonical-mixed-trivial-extension-preserves-higher-auslander-determinant.md).

Claim 86 closes the first all-rank higher-Gorenstein tail family.  If `A_t`
is the radical-square-zero selfinjective Nakayama algebra on a `t`-cycle and
`B_L` is the radical-square-zero line on `L` vertices, then

```text
R_(t,L)=A_t tensor B_L
```

is CM-finite and `(L-1)`-Iwanaga--Gorenstein, but its CM-Auslander algebra
always has Cartan determinant one.  The Gorenstein-projectives are exact
strings, with `tL(L+3)/2` indecomposables.  Adding a line layer has a Hom-
matrix Schur complement `I_t tensor A + P_t tensor E` with `det A=1` and
`(A^(-1)E)^2=0`, so the determinant stays one for every rank, field, and
tail length.  Thus Gorenstein dimension at least three is not by itself
enough: the stable core must have nontrivial morphisms between distinct
nonprojective indecomposables.  The next CM-Auslander input should be a
CM-finite non-semisimple stable core whose Frobenius boundary can reverse its
mesh orientation; further radical-square-zero Nakayama replication is
closed.  See
[`2026-08-10-130153-radical-square-zero-nakayama-tensor-tails-have-positive-cm-auslander-orientation.md`](notes/2026-08-10-130153-radical-square-zero-nakayama-tensor-tails-have-positive-cm-auslander-orientation.md).

Claim 87 strengthens this from a semisimple-core calculation to a
derived-equivalence obstruction.  The CM-Auslander Cartan determinant is
invariant for split CM-finite Gorenstein hosts in one derived class: the host
Cartan determinant and the stable mesh determinant are separately derived
invariants.  The radical-square-zero line `B_L` has the explicit tilting
complex `direct_sum_i S_i[-i]` with hereditary line endomorphism algebra
`H_L`, and tensoring preserves this equivalence.  Consequently every
CM-finite `A tensor B_L` with `A` split selfinjective has CM-Auslander
determinant one, regardless of the stable morphisms in `A`.  In particular,
the proposed 3-Gorenstein host `k[x]/(x^3) tensor B_4` is CM-finite but
positive.  The next higher-Gorenstein construction must change the derived
class of the Frobenius boundary, not merely inflate its numerical
Gorenstein dimension with a radical-square-zero line.  See
[`2026-08-10-133040-derived-trivial-gorenstein-tails-preserve-cm-auslander-orientation.md`](notes/2026-08-10-133040-derived-trivial-gorenstein-tails-preserve-cm-auslander-orientation.md).

Claim 88 tests the first replicated construction here whose input already has
infinite global dimension and whose output genuinely crosses the numerical
boundary: the four-layer replicate of
`k(u --y--> v, x:u->u)/(x^2)` is minimal Auslander--Gorenstein of
selfinjective dimension five.  Its ten nonprojective Gorenstein-projectives
are the interval objects `[i,j]`, `0<=i<=j<=3`; together with the eight
projectives they give a CM-Auslander algebra of global dimension five and
Cartan determinant one over `GF(3)`.  Thus higher Gorenstein dimension and a
nontrivial singularity category do not suffice: this directed recollement
again repairs orientation by adjoining a standard one-periodic type-`A`
interval boundary.  The next construction should use cyclic/non-recollement
gluing or a nonstandard stable mesh with negative determinant, rather than
another directed replicate of a single periodic atom.  See
[`2026-08-10-141147-replicated-higher-gorenstein-boundary-repairs-orientation.md`](notes/2026-08-10-141147-replicated-higher-gorenstein-boundary-repairs-orientation.md)
and
[`replicated-onehalf-cm-auslander-gf3.md`](../../results/cartan-determinant-counterexample/replicated-onehalf-cm-auslander-gf3.md).

Claim 89 moves to the next nonstandard RFS family member without launching a
broad presentation hunt.  Asashiba's type `(D9,1/3,1)` algebra has 45 stable
indecomposables and stable quiver `Z D9/<tau^5>`.  Its mesh has eighty
selected pairs with the only viable negative value, determinant `-1`, in
eight symmetry orbits.  Exact computation of all eighty rank-five
endomorphism algebras finds a direct-summand recurrence in a simple relative
resolution no later than `K_5`; every one therefore has infinite global
dimension.  This closes the complete minimal unit-atom regime, not all larger
subsets.  The next efficient RFS test is the dual one suggested by Claim 82:
find the smallest connected omitted set with negative principal mesh
determinant and test its quotient orientation and transition acyclicity.  See
[`2026-08-10-145834-nonstandard-d9-minimal-unit-atoms-force-relative-growth.md`](notes/2026-08-10-145834-nonstandard-d9-minimal-unit-atoms-force-relative-growth.md)
and
[`nonstandard-rfs-d9-negative-pair-screen-gf2.md`](../../results/cartan-determinant-counterexample/nonstandard-rfs-d9-negative-pair-screen-gf2.md).

Claim 90 tests the structurally opposite `D9` regime, where the generator
contains almost the whole stable category.  Connected-support enumeration
shows that negative principal mesh blocks first occur for omitted sets of
size eight: exactly 45 blocks in eight orbits, all with determinant `-1`.
For every orbit, the exact eight-object ideal quotient has Cartan determinant
`+1`; Claim 82 therefore forces `det(I+F)=-1` and a nonnilpotent transition.
All 45 rank-40 endomorphism algebras have infinite global dimension.  The
smallest viable selected sets (Claim 89) and the smallest viable omitted sets
now both fail.  Further RFS work should seek a family-level quotient-
orientation theorem rather than enumerate intermediate subsets; the live
construction alternative is a non-RFS or cyclic higher-Gorenstein category
whose ideal quotient already has negative orientation.  See
[`2026-08-10-153131-nonstandard-d9-minimal-negative-quotients-still-repair-orientation.md`](notes/2026-08-10-153131-nonstandard-d9-minimal-negative-quotients-still-repair-orientation.md).

Claim 91 closes the immediate two-stage reuse of Claim 89's eighty negative
rank-five rings.  Every explicitly constructed endomorphism algebra has an
indecomposable injective with a nonzero syzygy recurring as a direct summand
by degree eight.  Thus every ring has infinite one-sided self-injective
dimension and is not Iwanaga--Gorenstein; none can be passed to the
CM-Auslander compiler after failing at the first stage.  Together with the
analogous `D5` obstruction in Claim 84, this changes the order of a credible
higher-Gorenstein construction: start in a class where Gorensteinness and
CM-finiteness are guaranteed theoretically, then tune the stable mesh or
projective boundary.  Do not first manufacture a negative RFS endomorphism
ring and hope its relative growth becomes a finite Gorenstein tail.  See
[`2026-08-10-160719-negative-d9-unit-atoms-are-not-gorenstein-hosts.md`](notes/2026-08-10-160719-negative-d9-unit-atoms-are-not-gorenstein-hosts.md).

Claim 92 reverses that failed order and exhausts the structurally Gorenstein
precluster compiler in the same host.  The stable syzygy has order ten, and
the only nontrivial higher-precluster generators are five mutually
incompatible `4`-precluster singletons in one translation orbit.  Their
minimal Auslander--Gorenstein endomorphism rings have Cartan determinant zero.
Iyama--Solberg's duality identifies each Cohen--Macaulay category with a
twelve-object `Z(C)` subcategory of the original module category; all five
Hom determinants, hence all five CM-Auslander Cartan determinants, are one.
Period ten excludes every nonprojective summand for `n>=11`, so this is a
complete precluster classification rather than another bounded subset
census.  The compiler remains live in principle, but its successor must use a
non-RFS finite exact category or a mixed-precluster construction with a less
positive `Z(C)` category.  See
[`2026-08-10-162221-nonstandard-d9-precluster-compiler-repairs-orientation.md`](notes/2026-08-10-162221-nonstandard-d9-precluster-compiler-repairs-orientation.md).

Claim 93 closes the most direct geometric attempt to manufacture the missing
equivariant atom.  For every involution of a smooth projective surface, the
anti-invariant numerical `K_0` lies in the divisor lattice and its Euler form
is minus intersection.  Averaging an ample class and applying Hodge index
makes that form positive definite.  Therefore a free-pair invariant tilting
generator has `det(P-Q)>0`, whereas quadratic descent requires
`det(P-Q)=-1`.  Equivariant tilting bundles for honest surface involutions
cannot compile Claim 68 into a counterexample.  A geometric successor must
use a genuinely non-geometric derived involution that mixes numerical
degrees, or leave surfaces.  See
[`2026-08-10-163800-surface-involutions-have-positive-anti-euler-sector.md`](notes/2026-08-10-163800-surface-involutions-have-positive-anti-euler-sector.md).

Claim 94 tests the smallest non-RFS precluster successor exactly.  For
`Gamma=Pi_5((A_2^2)^op tensor A_2^2)` over `GF(2)`, the minimal
`2`-precluster closure has fifteen indecomposables and its 48-dimensional
endomorphism ring is `2`-minimal Auslander--Gorenstein.  Third syzygies of
all simples generate exactly six nonprojective CM atoms; their stable Hom
matrix is `I_6` and syzygy is one 6-cycle.  This proves, without a bounded
module census, that the full CM generator has 21 summands.  Its explicit
111-dimensional endomorphism algebra has global dimension three and Cartan
determinant one.  Thus the canonical smallest tensor higher-preprojective
compiler again produces positive orientation.  The next non-RFS move should
alter the projective boundary by a boundary idempotent or derive a sign
criterion before scaling to larger tensor factors; repeating the same
ambient census has no value.  See
[`2026-08-10-182310-smallest-tensor-precluster-compiler-is-positive.md`](notes/2026-08-10-182310-smallest-tensor-precluster-compiler-is-positive.md)
and
[`higher-preprojective-precluster-boundary-gf2.md`](../../results/cartan-determinant-counterexample/higher-preprojective-precluster-boundary-gf2.md).

Claim 95 applies McMahon's boundary-idempotent mechanism in the downward
direction to every vertex quotient of the Claim-94 algebra.  Direct checking
of all three precluster axioms on all 511 inherited intersection categories
leaves only the unchanged algebra and three semisimple quotients supported at
the two extreme vertices.  Their Hom determinants are zero and one,
respectively.  Thus deleting vertices cannot produce a nontrivial boundary
variation in the smallest tensor example.  The live boundary route is now
the converse construction: add projective-injective vertices satisfying
McMahon's two `Ext^2` matching conditions, and derive the Schur complement of
the enlarged Hom matrix before computing a full CM category.  See
[`2026-08-10-184128-downward-boundary-idempotents-collapse-to-semisimple.md`](notes/2026-08-10-184128-downward-boundary-idempotents-collapse-to-semisimple.md)
and
[`higher-preprojective-boundary-quotients-gf2.md`](../../results/cartan-determinant-counterexample/higher-preprojective-boundary-quotients-gf2.md).

Claim 96 closes the determinant-neutral subclass of that upward route.  For
every finite-dimensional simple gluing, a path-space block calculation gives
`det C(A star B)=det C(A) det C(B)`.  Lu proves that the CM-Auslander algebra
of a CM-finite simple gluing is the corresponding simple gluing of the two
CM-Auslander algebras.  Thus, for Gorenstein factors, a nonunit determinant
after gluing would already occur in one factor, whose CM-Auslander algebra
already has finite global dimension.  Repeated one-vertex attachments without
mixed relations cannot create the first counterexample.  The live upward
boundary route must therefore use genuinely mixed old/new relations or a
non-simple cyclic cell, and its first exact screen is the integral Schur
complement of the old unimodular Hom block.  See
[`2026-08-10-185208-simple-gluing-cannot-create-first-cm-counterexample.md`](notes/2026-08-10-185208-simple-gluing-cannot-create-first-cm-counterexample.md).

Claim 97 tests the resulting mixed/precluster direction across complete
finite singular categories rather than isolated presentations.  Over
`GF(2)`, the full classifications in 27 untwisted and folded RFS hosts contain
exactly 7,501 nontrivial precluster generators.  The scope includes
`Pi(A3)`, `Pi(A4)`, small `A`, `D`, and exceptional trivial extensions,
nonstandard `(D6,1/3,1)`, canonical Möbius types `(A_(2p+1),1,2)`, the
torsion-two `D4` through `D8` types, `(D4,1,3)`, and `(E6,1,2)`.  Every
associated CM-Auslander algebra has Cartan determinant one.  Stable syzygy
periodicity proves exhaustion beyond the tested `n`, so this is not a
bounded module census.  Standard Dynkin folding is therefore not the missing
pathology in this range.  The live theory-first successors are non-RFS finite
exact categories and mixed-boundary cells with a provably negative Schur
complement.  See
[`2026-08-10-191702-dynkin-precluster-compilers-repair-orientation.md`](notes/2026-08-10-191702-dynkin-precluster-compilers-repair-orientation.md),
[`2026-08-10-193014-folded-rfs-precluster-compilers-also-repair-orientation.md`](notes/2026-08-10-193014-folded-rfs-precluster-compilers-also-repair-orientation.md)
and
[`dynkin-precluster-compiler-gf2.md`](../../results/cartan-determinant-counterexample/dynkin-precluster-compiler-gf2.md).

Claim 98 closes another tempting Han-style ordinary realization theorem.
For a radical embedding `A->B` with `B` representation-finite,
Erdmann--Holm--Iyama--Schroer construct
`C_f=A direct_sum D(A) direct_sum N` and prove that `End_A(C_f)` is
quasi-hereditary of global dimension at most three.  Its two unitriangular
standard-filtration matrices force Cartan determinant one.  Thus this
compiler does turn a pathological algebra into a finite-global-dimension
ordinary algebra, but its highest-weight structure necessarily repairs the
orientation.  Standard complete-slice/AR-knitting realizations have the same
determinant-neutral limitation.  See
[`2026-08-10-201821-theory-compilers-and-asymmetric-descent-target.md`](notes/2026-08-10-201821-theory-compilers-and-asymmetric-descent-target.md).

Claim 99 removes an unnecessary obstruction from the quadratic-descent lane.
The earlier dimension-34 Green target was symmetric and indefinite, so an
ordinary realization would also have had to cross the separate symmetric
Cartan positivity frontier.  The new nonsymmetric target has dimension `30`,
both descent-sector determinants `-1`, and Euler diagonal identically one.
It factors as `C=U Pi V^T`, with different equivariant positive modifiers on
the two sides and a duplicated odd permutation core; expansion gives a
22-factor generalized Green dg algebra with four negative cells.  Its
Coxeter polynomial is `(lambda+1)^6` but the Coxeter matrix is not `-I`.
This is now the preferred dg descent lattice.  It is still not a
counterexample.  Claim 100 below closes this exact ordered-path realization,
so the foreground is now to realize the same asymmetric sector data through a
different dg model or a nonstandard relative-resolution compiler.
See
[`asymmetric-rank-three-descent-target.md`](../../results/cartan-determinant-counterexample/asymmetric-rank-three-descent-target.md).

Claim 100 closes the exact ordered-path realization behind Claim 99.  Its
first, ninth, tenth, and last factors form a nonzero degree-minus-one central
socle cycle, so `HH^(-1)` is nonzero.  Derived Morita invariance then forbids
every ordinary tilting generator, not only shifts of the six projectives.  The
same obstruction survives all 768 natural signed-swap and paired-arrow
reorderings.  The asymmetric Euler lattice remains the foreground numerical
target, but its next compiler must use a genuinely different dg factorization,
an enlarged differential model, or a non-Green category.  See
[`2026-08-10-204643-negative-hochschild-center-closes-the-asymmetric-green-word.md`](notes/2026-08-10-204643-negative-hochschild-center-closes-the-asymmetric-green-word.md).

Claim 101 supplies a different, genuinely Han-shaped compiler.  Seek a
`q`-equivariant `Z/2`-graded ordinary algebra `B` of finite global dimension
whose unsigned Cartan `H` has sector determinants `+1,+1`, but whose super
Cartan `C` has sector determinants `-1,-1`.  The parity cover then has Cartan
`[E O;O E]`; its two `q`-sectors both have determinant `-1`, so quadratic
descent gives the counterexample.  An explicit preferred input has unsigned
dimension 46, super dimension 30, Euler diagonal one in both matrices, and
only eight prescribed odd path spaces.  That input is now closed: its local
even/odd corner dimensions force ordinary Gabriel loops at vertices `1,4`,
and hence infinite global dimension.  The same screen closes 10 of the 135
smallest `0/1`-orbit lifts, including both with Euler diagonal one; all 135
also fail simultaneous elementary Green factorization.  The parity-cover
theorem remains valid for different sector data, but it is now tertiary to
the common-map proof and partial-Auslander routes.  See
[`2026-08-10-211307-parity-cover-turns-a-super-cartan-defect-into-descent.md`](notes/2026-08-10-211307-parity-cover-turns-a-super-cartan-defect-into-descent.md)
and
[`2026-08-18-111145-parity-inputs-meet-forced-loop-obstructions.md`](notes/2026-08-18-111145-parity-inputs-meet-forced-loop-obstructions.md)
and
[`parity-cover-compiler.md`](../../results/cartan-determinant-counterexample/parity-cover-compiler.md).

Claim 102 gives the exact verdict on transferring the recently successful
Han-counterexample architecture. For any one-periodic fold partial resolution
`A=End_(Gamma tensor k[epsilon]/(epsilon^2))(Lambda direct_sum N)`, with `r`
input vertices and `s` folded summands,

```text
det C(A)=2^(r-s) det C(Gamma) det C(stable-End(N)).
```

If the input, stable quotient, and output all have finite global dimension,
unit determinants force `r=s`; a negative output therefore requires a
negative input already. In the Kong--Liu--Shen Han counterexample both input
factors have determinant one and `r=s=13`, so its previously unknown Cartan
sign is exactly `+1`. The universal phantom creates singularity but no Cartan
orientation defect. A useful Han-style successor must replace the positive
fold relation block `2I` by a genuinely oriented middle-term matrix. See
[`2026-08-10-213402-one-periodic-han-folding-is-determinant-one.md`](notes/2026-08-10-213402-one-periodic-han-folding-is-determinant-one.md).

Claim 103 gives the first general sign-versus-termination theorem for the
partial-Auslander compiler.  Nilpotent `F` forces positive orientation when
`R` is a Z-matrix and whenever at most three objects are omitted.  In the last
rank-three shape, with `Y=tau X!=X` and `tau Z=Z`, valued mesh symmetry gives

```text
R=[[1,a,-u],[1,1,-v],[-t,-t,2]],
det R=(1-a)(2-tv).
```

Negative orientation would force `a=0,tv=3`, but every column of `R^(-1)`
then has a negative entry.  A zero column of nilpotent `F` contradicts
`D=R^(-1)(I+F)>=0`.  Claim 104 extends this boundary through omission rank
four.  See
[`2026-08-18-111050-partial-auslander-sign-termination-boundaries.md`](notes/2026-08-18-111050-partial-auslander-sign-termination-boundaries.md)
and
[`2026-08-18-114218-arbitrary-field-normalization-and-valued-rank-three-closure.md`](notes/2026-08-18-114218-arbitrary-field-normalization-and-valued-rank-three-closure.md).

Claim 104 now gives a cap-free rank-four theorem.  The exact valued orbit
screen first reduces the fifteen restricted-`tau` patterns to the five sharp
single-column survivors

```text
L3+L1,       L2+L2,       C2+L1+L1,
L2+C1+L1,   L2+L1+L1,
```

where `C_m` is a closed omitted translation cycle and `L_m` a chain whose
last translate leaves the omitted set.  Nonpositive inverse rows close every
non-isolated case; the isolated terminal columns in `L3+L1` and
`L2+L1+L1` categorically delete to Claim 103's rank-three case.  The proof
uses exact valued parameterizations and has no multiplicity bound.
Consequently a terminating determinant-negative partial-Auslander complement
must omit at least five indecomposables.  Omission rank five is the current
formal compiler gate; a representation-finite host census remains premature
until a complete nonnegative factor survives there.  See
[`2026-08-18-121704-rank-four-valued-patterns-reduce-to-five-terminal-forests.md`](notes/2026-08-18-121704-rank-four-valued-patterns-reduce-to-five-terminal-forests.md)
and
[`2026-08-18-132638-partial-auslander-rank-four-exact-closure.md`](notes/2026-08-18-132638-partial-auslander-rank-four-exact-closure.md).

Claim 105 performs the first cap-free omission-rank-five gate.  There are
exactly thirty restricted-`tau` component patterns containing a distinct
internal translate.  Valued determinant factorizations and exact inverse-
column signs exclude sixteen:

```text
C5, C4+C1, C3+C2, C3+C1+C1, C2+C2+C1,
C2+C1+C1+C1, C4+L1, L3+C2,
C2+C2+L1, C2+C1+C1+L1, L3+C1+C1,
L5, L3+L2, L4+C1, C3+L2, L4+L1.
```

The remaining fourteen are an exact analytic frontier, not realizations.
The topological-column formula is an exact normalized cone problem, while a
categorical factor must also lie in the valuation lattice.  Complete cap-one
and selected cap-two diagnostics found no full rational cone but do not
remove a universal family.  The single chain `L5` is closed by an exact
determinant factorization and finite divisor classification.  The full
`L3+L2` first-column partition is closed by exact row/cofactor inequalities,
coordinate Farkas certificates, nonpositive inverse rows, and categorical
terminal deletion.  No module or host census is justified before a family
passes the cap-free cone gate.  See
[`2026-08-18-144134-rank-five-partial-auslander-eleven-pattern-gate.md`](notes/2026-08-18-144134-rank-five-partial-auslander-eleven-pattern-gate.md)
and
[`2026-08-18-160908-rank-five-l5-cap-free-closure.md`](notes/2026-08-18-160908-rank-five-l5-cap-free-closure.md)
and
[`2026-08-18-160928-rank-five-l3-l2-cap-free-closure.md`](notes/2026-08-18-160928-rank-five-l3-l2-cap-free-closure.md).
The `L4+C1` pattern is closed independently by an integral two-factor
determinant formula and ten adjugate signs which obstruct every possible
first topological column; see
[`2026-08-18-171449-rank-five-l4-c1-cap-free-closure.md`](notes/2026-08-18-171449-rank-five-l4-c1-cap-free-closure.md).
The `C3+L2` pattern is likewise closed cap-free.  Its valued determinant
splits into two integral norm factors; the unit equation has exactly four
branches up to cycle rotation, and every inverse column is sign-obstructed.
See
[`2026-08-18-180331-rank-five-c3-l2-cap-free-closure.md`](notes/2026-08-18-180331-rank-five-c3-l2-cap-free-closure.md).
The `L4+L1` block is now also closed cap-free.  Its exact first-column cone
has only terminal identity deletions, seven families with a global
nonpositive inverse row, and one internal family whose sole first column
cannot be followed by a second.  See
[`2026-08-18-195213-rank-five-l4-l1-cap-free-closure.md`](notes/2026-08-18-195213-rank-five-l4-l1-cap-free-closure.md).

Claim 106 replaces every fully closed restricted-translation calculation by
one arbitrary-rank maximum principle.  For any union `K` of closed
translation components inside an omitted set, the factorization `RD=I+F`
with `D>=0`, positive diagonal, and `F>=0` forces

```text
det R[K,K]>=0,
```

strictly when the principal block is nonsingular.  After residue-weight
normalization, the closed mesh identity makes `R[K,K]` commute with the
translation permutation.  Its fixed-space restriction is a positive-definite
symmetric Z-matrix; the `-1` restriction contributes a Pfaffian square and
all nonreal translation eigenspaces contribute absolute squares.  Thus every
negative terminating complement at every rank contains a terminal
translation chain.  This subsumes the six fully closed Claim-105 patterns,
but deliberately leaves the several-column terminal-chain problem.  See
[`2026-08-18-184301-closed-translation-components-have-nonnegative-orientation.md`](notes/2026-08-18-184301-closed-translation-components-have-nonnegative-orientation.md).

Claim 107 compresses the surviving terminal-chain problem.  After residue
symmetrization, all inverse columns at initial chain endpoints are linear
combinations of terminal inverse rows through a boundary matrix `H` with
`det H=+-1`.  For one even chain its initial endpoint cannot be a source of
the terminating transition.  In a selfinjective host, applying the compiler
to the opposite algebra also gives

```text
DR=I+G,             DF=GD,
```

with `G>=0` nilpotent.  A pure `L_n` block further splits integrally into two
adjacent reciprocal/antireciprocal Hankel forms, both unimodular when
`det R=-1`.  These results do not yet orient odd or multiple chains, but they
replace full arbitrary-rank block classification by a small boundary-lattice
and two-filtration problem.  See
[`2026-08-18-195005-terminal-chains-compress-to-a-boundary-green-matrix.md`](notes/2026-08-18-195005-terminal-chains-compress-to-a-boundary-green-matrix.md).

Claim 46 propagates this transversality one degree further for arbitrary
positive quadratic dimensions and arrow dimensions. Its strongest form uses
the full opposite universal-cubic dimension, not merely its nonvanishing, and
combines two-sided contraction with an outer-wedge injection. A sharp
characteristic-free `(2,3,2)` case gives one further cap. Claim 10 and
Claim 14 supply positive cubic layers in the determinant-minus-one
finite-global-dimension setting. In particular, quadratic dimensions `(1,1)`
are impossible, `(1,2)` forces cubic dimensions `(1,1)`, and `(2,2)` bounds
both cubics by two. Transverse four-planes in a `3 by 3` quadratic path
space now give the additional universal cubic cap seven. Claim 14 gives the
uniform cap
`h_3(i)<=h_2(0)h_2(1)-min(h_2(0),h_2(1))`, while the finer Claim-46
contraction bounds remain stronger in many strata. The strongest statements
and proofs are recorded in
[`2026-07-28-025324-full-dimensional-cubic-overlap-bounds.md`](notes/2026-07-28-025324-full-dimensional-cubic-overlap-bounds.md)
and
[`2026-07-28-210730-tensor-overlap-saturation-gaps.md`](notes/2026-07-28-210730-tensor-overlap-saturation-gaps.md).
Before Claim 51, it left a four-profile arbitrary-field D24 frontier and the
sole D25 profile `S15/P79`.

Claim 51 gives the complete two-by-two quartic transition. For a transverse
quadratic pair, mixed cubic dimensions `(1,2)` or `(2,1)` force the two
quartic components to have equal dimension, and every proper cubic case has
no nonzero rotation-fixed quartic trace. If both cubic spaces have dimension
two, the quadratic pair is a quadratic-etale grading after scalar extension.
Its two universal quartic spaces have dimension two and share a
rotation-fixed trace, excluding the full `(2,2)` quartic child. Every proper
quartic child then terminates by degree seven, with sharper oriented quintic
and sextic caps. More generally, if one arrow space is two-dimensional, the
opposite quadratic boundary has dimension at most three, and both cubic and
quartic children attain `(2,2)`, simultaneous ceiling equality forces the
same two-state cyclic core even when the other arrow space is larger. Every
later full child reproduces that core, so the complete proper-child table
applies at the first later drop. This constant-time screen closes three more
exact D29/G6 profiles and changes the current residual from `92` to `89`.
The saturation classification, complete transition extension, and
tensor-ceiling generalization are recorded in
[`2026-07-28-033201-two-by-two-quartic-saturation.md`](notes/2026-07-28-033201-two-by-two-quartic-saturation.md)
and
[`2026-07-28-041042-complete-two-by-two-quartic-transitions.md`](notes/2026-07-28-041042-complete-two-by-two-quartic-transitions.md),
then
[`2026-07-30-002313-tensor-ceiling-cyclic-core.md`](notes/2026-07-30-002313-tensor-ceiling-cyclic-core.md)
with its
[`exact replay`](../../results/cartan-determinant-counterexample/rank-two-tensor-ceiling-cyclic-core.md).
This removes D24/P30 and D24/P22 and leaves exactly the two arbitrary-field
D24 profiles `S04/P1` and `S05/P93`.

Claim 52 continues the contraction method from cubic to quartic layers. A
zero cubic child kills both quartic layers. If one cubic child is a line, or
if its arrow space and the child are both
two-dimensional, an injective tensor slice embeds each universal quartic
overlap into the opposite cubic child. The only singular two-dimensional
pencil is rectangular, and quadratic transversality excludes it over every
field. Complementarily, if a `p`-arrow source faces an opposite cubic line,
both universal quartic components have dimension at most `p-1`, without
restricting the source cubic child. The first screen removes 100 of 258
former D28/G6 survivors; the complementary line screen then removes 36 of
the remaining 158 and avoids a further 674 prescreens, 504 solver calls,
and 204 exact audits. In the remaining `(2,3,2)` cubic hyperplane case,
both quartic overlaps have dimension at most three; equality forces opposite
arrow dimension at least five and the corresponding quadratic layer to have
dimension at least eight. These thresholds are sharp over every field. The
result removes 15 more D28/G6 survivors and avoids 273 prescreens, 207 solver
calls, and 87 exact audits. The arbitrary-field D24 and D25 profile frontiers
are unchanged.

The same claim now has a universal coupled product form:

```text
dim W0+dim W1<=dim(E)dim(F)
```

for every compatible cubic-child pair over every field. The terminal
support--rank--defect estimate
`dim H<=b+d` for a two-dimensional fixed-image target yields the sharp
descent threshold `N>=b+ceil(3D/2)`. Combining that threshold with the
defect-sum and asymmetric cases removes every remaining pair of boundary
ranks and defects; there is no later dimension-only residual. Thus every
finite-global-dimension rank-two radical profile satisfies
`h4(0)+h4(1)<=h3(0)h3(1)`. See
[`2026-07-29-120027-universal-coupled-product-bound.md`](notes/2026-07-29-120027-universal-coupled-product-bound.md);
the finite descents it supersedes are recorded in
[`2026-07-29-113238-coupled-product-through-dimension-eighteen.md`](notes/2026-07-29-113238-coupled-product-through-dimension-eighteen.md).
The constant-time total is integrated in the cubic-to-quartic profile
certificate. Its exact D32--D36 replay first closes 64,951 profiles at that
stage, but only 953 had survived all later cheap structural screens, so the
live stable hunt was not interrupted; see
[`2026-07-29-122553-universal-product-runner-impact.md`](notes/2026-07-29-122553-universal-product-runner-impact.md).

The same tensor theorem now has the sharp nontransverse form

```text
dim W0+dim W1
 <=dim(E)dim(F)+min(1,dim(A intersect tau(C))).
```

Its terminal support--rank--defect estimate also allows an arbitrary final
factor, not only dimension two. Thus any nonzero defect costs at most one
dimension, and the one-dimensional periodic example shows that unit is
sharp. The proof is specific to the cubic overlapping window and does not
authorize an all-even-degree runner screen; ordinary product equality alone
does not force a higher cyclic defect. Claim 61 later supplies the
all-degree screen for the line case `dim F=1`. See
[`2026-07-29-133400-nontransverse-coupled-product.md`](notes/2026-07-29-133400-nontransverse-coupled-product.md)
and
[`2026-07-29-220525-sharp-nontransverse-cubic-defect.md`](notes/2026-07-29-220525-sharp-nontransverse-cubic-defect.md).

Claim 54 marks the limit of this tensor-only route. The profile
`D32-S026-(3,3)-P3109` has a transverse coordinate monomial realization over
every field with layers
`((3,3),(4,4),(3,3),(2,2),(2,2),(0,2))` and exact universal capacities
`(5,5),(2,2),(2,2),(2,2),(0,0)` from degrees three through seven. Its
Cartan determinant is `-1`, but its global dimension is infinite by Claim 5.
Thus a closure of P3109 must use finite-global-dimension information absent
from homogeneous subproduct dimensions and capacities. Claim 55 now supplies
exactly that information: for the only possible bound-five terminal pattern,
radical-filtration packing forces an off-diagonal second Betti block of at
least five, while the transverse-four-plane cap, backward saturation, and
degree-seven termination bound the same block by four. Hence P3109 has
global dimension greater than five over every field, and Route 1 closes it
before constructing any homogeneous flag. See
[`2026-07-29-082450-p3109-coordinate-subproduct-obstruction.md`](notes/2026-07-29-082450-p3109-coordinate-subproduct-obstruction.md)
and
[`2026-07-29-093043-p3109-global-dimension-five-exclusion.md`](notes/2026-07-29-093043-p3109-global-dimension-five-exclusion.md),
with the reusable tensor lemma in
[`2026-07-29-094631-transverse-four-plane-cubic-overlap.md`](notes/2026-07-29-094631-transverse-four-plane-cubic-overlap.md).

Claims 52 and 53 now split the opposite-line theorem cleanly. Claim 52 gives
the independent arrow cap `p-1`; Claim 53 gives the component cap `r`, the
coupled total, and the next two universal capacities. Thus a cubic child of
dimension `r` facing a line has both quartic components at most
`min(p-1,r)` and total at most `r`.

More generally, Claim 53 applies after every line parent. Both next
components are at most `r`, their total is at most `r+1`, the following
nonline universal overlap is the full `uv`-plane, and the line-side overlap
has dimension at most one. On both transitions adjacent to an even layer,
the line-parent equality case couples to Claim 45's cyclic-trace budget:

```text
u+v<=r+min(1,B_(m-1)).
```

Equality in the former `r+1` bound forces a periodic tensor in the common
rotation-fixed even layer; Claim 45 permits it only when the accumulated
budget is positive. This is characteristic-free. The odd-line form closes
five profiles in the exact D29/G6 residual, and the even-line form closes
four more, reducing `101` to `92`. The odd-line form also shows that every
algebra with the P3208 radical profile has infinite global dimension,
subsuming the former bound-five-only P3208 claim. See
[`2026-07-29-203321-odd-line-cyclic-defect.md`](notes/2026-07-29-203321-odd-line-cyclic-defect.md)
and
[`2026-07-29-230149-even-line-cyclic-defect.md`](notes/2026-07-29-230149-even-line-cyclic-defect.md),
with the exact D29/G6 replays
[`odd-line`](../../results/cartan-determinant-counterexample/rank-two-odd-line-cyclic-defect.md)
and
[`even-line`](../../results/cartan-determinant-counterexample/rank-two-even-line-cyclic-defect.md).

Claim 61 now collapses every line transition. If the degree-two pair is
transverse, then for every `n>=3` a nonzero window line `F=k f` and an
arbitrary subspace `E` of the opposite degree-`n` word space satisfy
`dim W0+dim W1<=dim E`: a violator would satisfy an overlap equation
with a common middle line, forcing full periodicity of `f`, whose
adjacent slices contradict transversality. Since `c_1=dim(A intersect
tau(C))` and Claims 45 and 53 give `c_1<=B_0=0`, transversality is
automatic under finite global dimension, so `h_n(s)=r, h_n(1-s)=1`
force `h_(n+1)(0)+h_(n+1)(1)<=r` for every `n>=2`, unconditionally.
This supersedes the `r+1` total and both cyclic-defect line refinements
above, and closes 32 of the 89 exact D29/G6 residual profiles, leaving
57. The general product bound `dim W0+dim W1<=dim(E)dim(F)` for
`dim F>=2` at degrees five and up remains open: a palindromic
five-letter window over a general-position transverse pair blocks the
cubic terminal argument. See
[`2026-08-01-093450-all-degree-transverse-line-collapse.md`](notes/2026-08-01-093450-all-degree-transverse-line-collapse.md)
with the exact D29/G6 replay
[`rank-two-all-degree-transverse-line-collapse.md`](../../results/cartan-determinant-counterexample/rank-two-all-degree-transverse-line-collapse.md).

Claim 14 now supplies the complementary arbitrary-rank theorem. For
consecutive positive layer dimensions `r,t`, each universal child has
dimension at most `rt-min(r,t)` unless it is the full `rt`-plane. Full
saturation has a unique aligned rectangular form and forces the opposite
child to have dimension at most one from degree three onward. If one actual
child saturates and the opposite child has dimension `d`, the two following
universal capacities are exactly `(rd,td)`, already from degree two. This
two-step relay reduces the complete D29/G6 one/two-arrow residual from 208
to 185 profiles and avoids 255 prescreens, 251 solver calls, and 70 exact
audits. Claim 53 remains separately useful because its coupled total bound
and source-oriented exact universal product remain sharper when a
nonsaturated parent is a line. See
[`2026-07-28-210730-tensor-overlap-saturation-gaps.md`](notes/2026-07-28-210730-tensor-overlap-saturation-gaps.md)
and
[`2026-07-28-223534-tensor-saturation-relay.md`](notes/2026-07-28-223534-tensor-saturation-relay.md).

The same saturation normal form also runs backward. For positive children of
dimensions `u,v`, an actual following component above
`uv-min(u,v)` forces its universal overlap to saturate at `uv`; the
corresponding parent has dimension at least `u+v-1`. At a transverse cubic
parent the bound is the strict `u+v`, and both children are at most one less
than the source arrow dimension. The original exact-equality screen reduced
the D29/G6 residual from 150 to 129 profiles and avoided 367 prescreens, 349
solver calls, and 131 exact audits. Applying the sharp gap trigger to the
later 110-profile residual closes nine more and leaves 101; Claim 53's
two cyclic-defect refinements then leave 92, and Claim 51's tensor-ceiling
cyclic-core transition leaves 89. See
[`2026-07-29-013546-backward-tensor-saturation.md`](notes/2026-07-29-013546-backward-tensor-saturation.md),
[`2026-07-29-075923-gap-forced-backward-saturation.md`](notes/2026-07-29-075923-gap-forced-backward-saturation.md),
and the
[`exact 110-to-101 replay`](../../results/cartan-determinant-counterexample/rank-two-gap-forced-backward-saturation.md).

The former dimension-two branch closed four of the ten old D26/G6 numerical
survivors. Over `GF(2)`, the degree-two cover constructs only transverse
ordered subspaces through exact primary, quotient, and graph stabilizer
fibers rather than first materializing their Cartesian product. The special
theorem, proof, exact orbit counts, and schema-v9 validation are recorded in
[`2026-07-27-202608-quadratic-cubic-transversality-and-orbits.md`](notes/2026-07-27-202608-quadratic-cubic-transversality-and-orbits.md).

Inside those binary graph fibers, production tests the prescribed cubic
dimensions before graph orbiting. It reduces each variable tensor-extension
space modulo the fixed extension space, so cubic intersection dimensions
become exact small binary-rank bounds. Primary and quotient Grassmannians,
graph tests, compatible graphs, and output orbits have separate monotone work
guards for deliberately bounded diagnostics, but ordinary exact hunts leave
all four unbounded. An explicitly configured hit parks rather than closes.
On P452 this replaces a 3,183,575,040-pair transverse cover by
557,056 rank tests, 43,080 compatible graphs, and 530 quadratic orbits; the
homogeneous cover then becomes empty at degree five. The production runner
certifies all 4,708 D28 profiles closed and advances the binary bound-five
frontier to dimension 28. The construction, cache contract, exact census, and
commands are recorded in
[`2026-07-28-010830-target-aware-quotient-ranks-and-d28-closure.md`](notes/2026-07-28-010830-target-aware-quotient-ranks-and-d28-closure.md).

After that quadratic gate, Claim 45 now uses a compatible degree-three flag
to minimize the common fixed quartic trace space over every prescribed
quartic child. The kernel dimension of the quadratic trace map bounds how
many such classes filtered quadratic tails can kill. A strict residual closes
all filtered completions before quartic child enumeration. On the complete
`D24/P30` cover this closes the two parents left by the quadratic gate,
avoids 20 raw quartic children and all 512 downstream flat tails, and leaves
no terminal presentation. The proof, exact fixtures, schema-v8 validation,
and completed comparison are recorded in
[`2026-07-27-180640-tail-aware-quartic-hochschild-prefix.md`](notes/2026-07-27-180640-tail-aware-quartic-hochschild-prefix.md).

The same filtered cyclic-trace argument extends to every even degree: the
homogeneous degree-`2m` trace defect is at most the cumulative kernel budget
from lower even degrees. An exact dimension budget also shows that, in the
determinant-minus-one branch, the resulting cumulative cyclic-trace screen in
its universal-child Grassmann form cannot close anything at sextic or higher
degree through algebra dimension `33`; its first possible sextic onset is
dimension `34` for arrow dimensions `(2,2)`. Stronger low-dimensional
higher-degree cyclic-trace screens must use additional multiplicative tail
information. See
[`2026-07-28-210649-higher-even-hochschild-budgets.md`](notes/2026-07-28-210649-higher-even-hochschild-budgets.md).

Claim 45 now propagates the same transversality through a unique arrow. If
one arrow direction has dimension one, the corresponding cubic
quotient-dual layer vanishes; Claim 14 then kills both quartic layers, so
`J^4=0`. Claim 10 therefore shows that every rank-two
determinant-minus-one finite-global-dimension algebra has at least two arrows
in each direction. The proof, sharp determinant-one boundary, runner
integration, and D27/G8 audit are recorded in
[`2026-07-27-163448-unique-arrow-hochschild-propagation.md`](notes/2026-07-27-163448-unique-arrow-hochschild-propagation.md).

The autonomous rank-two runner next applies the general filtered-rank
second-syzygy splits and degree-two Betti floors of Claim 42. The older
unique-arrow top-window certificate remains valid for determinant-free use
and historical artifact validation, but is preempted in the current
determinant-minus-one production path. The floors combine with Claim 14 to
reject profiles and strengthen the remaining finite-projective-dimension
systems. Claim 42 also gives
filtered outgoing-arrow capacities `kappa(s,j)`. Claim 43 now shows that
every nonzero minimal syzygy in degree at least two is simple-summand-free.
Therefore all four `kappa` bounds apply unconditionally on each module side,
with no cross selector. The same theorem combines with the fact that every
arrow image lands in the opposite radical. With `K_s=Omega^2(S_s)`,
`D_(s,j)=dim K_s e_j`, and `a_j` arrows leaving `j`, absence of
`S_j | K_s` forces

```text
beta_(s,j)+a_j beta_(s,1-j)<=a_j D_(s,1-j).
```

Finite global dimension imposes all four instances on both sides. This
removes the selector variables and enables substantially earlier
presentation closure. The original radical-landing stage closed five former
D29/G6 residual profiles. The correct Ext-transpose convention sends
right-module strict-kernel data to Route-1 `left` systems and conversely. The theorem,
side correction, and complete D27/G7 comparison are recorded in
[`2026-07-27-134533-rank-two-kappa-capacity-and-flag-fibers.md`](notes/2026-07-27-134533-rank-two-kappa-capacity-and-flag-fibers.md)
and
[`2026-07-29-000020-arrow-family-radical-landing.md`](notes/2026-07-29-000020-arrow-family-radical-landing.md),
and the simple-free strengthening is in
[`2026-07-29-013640-simple-free-higher-syzygies.md`](notes/2026-07-29-013640-simple-free-higher-syzygies.md).
The same simple-free theorem bounds every later Betti row by filtered
arrow-map ranks on the radical of its preceding projective cover. Claim 42's
resulting profile matrix gives `beta_(n+1)<=rho beta_n` for every `n>=1` on
both module sides. It closes the additional profile
`D29-S016-(3,2)-P152`, reducing the exact D29/G6 residual from 120 to 119.
See
[`2026-07-29-030706-higher-syzygy-transition.md`](notes/2026-07-29-030706-higher-syzygy-transition.md).
Claim 42 now gives a characteristic-free interval for every submodule
`K subseteq direct-sum_i P_i^(b_i)`. With
`x_l(j)=dim(rad^l K)e_j`, it bounds

```text
x_l(j)-a_j x_(l+1)(1-j)
 <=dim(soc K)e_j
 <=sum_i sigma_(j,i)b_i,
```

where `sigma` is computed from outgoing-arrow ranks on the radical layers of
the indecomposable projectives. Applied to `Omega^n(S)`, the upper row uses
the preceding Betti vector `beta_(n-1)` for every `n>=1` and on both module
sides. It implies the earlier simple-summand-free filtered-arrow top
inequality. The exact complete D29/G6 audit closes one of 145 production
Route-1 survivors; the saved 146-row D36/G5 subset has ten closures. Eager
use slows the current 6,004-profile benchmark from `14.083` to `19.099`
seconds, so the stage remains opt-in rather than entering the production hot
path. See
[`2026-07-29-182325-all-degree-syzygy-socle-incidence.md`](notes/2026-07-29-182325-all-degree-syzygy-socle-incidence.md)
and its
[`computation record`](../../results/cartan-determinant-counterexample/rank-two-syzygy-socle-incidence.md).
Claim 43 further forces the deepest layer of every longer-projective
predecessor into the socle of the terminal shorter projective. A filtered
arrow-map bound makes this a profile-only Betti inequality. It closes nine
more profiles, reducing the exact residual from 119 to 110; see
[`2026-07-29-061204-terminal-top-layer-socle-capacity.md`](notes/2026-07-29-061204-terminal-top-layer-socle-capacity.md)
and the
[`D29/G6 computation record`](../../results/cartan-determinant-counterexample/rank-two-terminal-socle-d29-g6.md).
The sharp backward saturation-gap trigger then closes nine of those 110,
leaving 101; Claim 53's two cyclic-defect screens close nine more and
Claim 51's tensor-ceiling cyclic-core screen closes three more, leaving the
current production Route-1 residual at 89. See
[`2026-07-29-075923-gap-forced-backward-saturation.md`](notes/2026-07-29-075923-gap-forced-backward-saturation.md).
The rowwise form also lower-bounds each forced simple summand. For the
maximal-pd simple it splits off a certified number `d` of copies of the
other simple and gives an all-degree recurrence after subtracting their
Betti contribution. This is a strict characteristic-free theorem, but
`d=0` on both module sides of all 119 profiles before the terminal-socle
screen, and hence on every current survivor, so it is
recorded without adding a runner stage; see
[`2026-07-29-053047-forced-simple-splitting.md`](notes/2026-07-29-053047-forced-simple-splitting.md).
Claim 13 also gives projective-cover bounds between every pair of radical
layers of any module. They are recorded but not added to the hot solver path
until a durable end-to-end pruning measurement justifies their additional
rows; see
[`2026-07-29-013725-radical-tail-projective-cover.md`](notes/2026-07-29-013725-radical-tail-projective-cover.md).
An exact interval/gcd prescreen now removes certified-infeasible systems
before GLPK. Every closure-producing GLPK infeasibility is first checked by
exact rational LP; a rational miss or operational failure continues to a
persistent in-process exact Z3 solver. The mathematical prescreen is recorded in
[`2026-07-26-224822-rank-two-betti-floors-and-exact-prescreen.md`](notes/2026-07-26-224822-rank-two-betti-floors-and-exact-prescreen.md).
The original persistent-Z3 audit is recorded in
[`2026-07-26-233059-persistent-exact-route1-audit.md`](notes/2026-07-26-233059-persistent-exact-route1-audit.md).
The exact-rational production policy, migration audit, schema-v4 validation,
and current benchmark are recorded in
[`2026-07-27-172124-exact-rational-route1-audit.md`](notes/2026-07-27-172124-exact-rational-route1-audit.md).
Claim 43 now gives the full terminal Ext diamond. If `g` is finite global
dimension, then the two simple projective dimensions on each side are exactly
`{g,g-1}`; the top entry and both penultimate arms are positive, as is the
opposite degree-`g-2` corner when `g>=2`, in shorter-projective coordinates.
The maximal-pd simple cannot split from any positive syzygy, while the other
simple cannot split from a syzygy of degree at least two. At degree one this
gives two constant-time profile inequalities, oriented by the shorter
projective on the opposite module side. They preempt 67 downstream D29/G6
closures and reduce prescreens, solver calls, and exact audits from
`2,440/2,305/993` to `2,407/2,278/976`, without changing the 119 survivors.
If `L=LL(A)`, the two projective Loewy lengths on each side are likewise
exactly `{L,L-1}`. The unique top radical block is diagonal exactly when
`L` is odd. In the determinant-minus-one opposite-peak case, the Cartan
corner opposite that block is at least
`#arrows+(L-4)/2>=L/2>=3`. Consequently every quotient by a nonzero
subspace of the top radical layer has nonunit Cartan determinant and
infinite global dimension; the former partial top-line exception is empty.
The resulting terminal Euler-prefix inequalities are already
implied by Route 1 and do not remove the present residual; a formal
determinant-`-1` package shows that terminal Euler and relay alone cannot
close rank two.
Route 1
therefore uses one terminal tuple per
possible `g`, rather than independently ranging the two nonmaximal degrees,
and still zeros every longer-projective terminal Betti coordinate. See
[`2026-07-28-210601-rank-two-terminal-ext-diamond.md`](notes/2026-07-28-210601-rank-two-terminal-ext-diamond.md).
The degree-sensitive summand exclusion and profile screen are recorded in
[`2026-07-29-031759-degree-sensitive-simple-summand-exclusion.md`](notes/2026-07-29-031759-degree-sensitive-simple-summand-exclusion.md).
The Loewy strengthening, radical-truncation boundary, and terminal-Euler
obstruction are recorded in
[`2026-07-28-223703-rank-two-radical-truncation-boundary.md`](notes/2026-07-28-223703-rank-two-radical-truncation-boundary.md)
and
[`2026-07-28-223759-terminal-euler-prefix-boundary.md`](notes/2026-07-28-223759-terminal-euler-prefix-boundary.md).
The completed top-layer descent is recorded in
[`2026-07-29-000109-rank-two-top-layer-quotients.md`](notes/2026-07-29-000109-rank-two-top-layer-quotients.md).
During homogeneous-cover construction, the strengthened Claim 42 first
combines each exact partial minimal-relation prefix with the relation
dimensions already forced at the next child degree. Zero-padding unknown
later relation counts gives a completion-monotone lower bound. Any positive
block forces a simple summand in a second syzygy, so it closes the parent
before enumerating its child subspaces; no cycle is required. The exact
terminal-zero form then closes every terminal-flat tail before tail
coordinates are constructed; a miss at either stage has no closing force.
Component-subspace orbits are assembled by exact stabilizer fibers, and
rank-only next-space formulas avoid unnecessary intersection construction.

Claim 47 removes the first assignment-wise filtered-tail rank stage. At the
least degree supporting a tail, every tail is a graph over an independent
minimal leading relation and therefore preserves the homogeneous prefix
rank. The newly exposed D26/P7 cover has two terminal orbits with 18 tail
bits each; the automatic degree-four stage retains all `262,144`
assignments, the exact degree-five stage leaves `4,096`, and degree six
retains all of those. The proof and cost map are recorded in
[`2026-07-27-202815-first-tail-degree-flatness-and-p7-cost.md`](notes/2026-07-27-202815-first-tail-degree-flatness-and-p7-cost.md).

Claim 48 quotients affine ideal rows by their common fixed span, both for rank
and for exact ideal equality. On the complete binary D26/P7 cover this
reduces the two later rank censuses from `42.946+39.992` to about
`2.00+2.18` seconds and ideal equality from `83.844` to `12.527` seconds.
The full exact pipeline falls from `125.300` to `54.067` seconds with
unchanged counts: two terminal homogeneous orbits, 8,192 flat and distinct
ideals, two filtered classes, two positive-grading closures, and no QPA
residual. This established P7 as the next Presentation/QPA benchmark. The proof,
exhaustive signature audit, and benchmark are recorded in
[`2026-07-27-205542-fixed-span-tail-reduction-and-p7-benchmark.md`](notes/2026-07-27-205542-fixed-span-tail-reduction-and-p7-benchmark.md).

Claim 49 identifies every isolated two-block filtered rank defect with
`rank(L T N)` over an arbitrary field. The binary implementation keeps source
dependencies separate, reduces their effects modulo the target homogeneous
span, and propagates the resulting linear kernel lazily. On both P7 terminal
orbits the degree-five system has rank six and exactly 4,096 solutions; the
degree-six `2->4->6` chain correctly falls back to exact fixed-span ranks.
The full two-orbit tail stage falls from `4.364` to `0.512` seconds, while
both complete 18-bit cubes, all P2 stages, and randomized component families
agree with the old exact evaluator. The theorem, proof, audit, and benchmark
are recorded in
[`2026-07-27-212314-isolated-two-block-tail-obstruction.md`](notes/2026-07-27-212314-isolated-two-block-tail-obstruction.md).

Claim 50 proves that a complete single-jump tail chart below the first
possible nonlinear substitution degree is translated exactly by
same-endpoint arrow lifts. If an exact necessary linear obstruction and the
arrow-lift image have complementary ranks, the flat family is precisely one
gauge orbit. On both binary D26/P7 terminal orbits the 18-dimensional tail
space has obstruction rank six and gauge rank twelve, so every one of the
4,096 flat tails is isomorphic to the homogeneous quotient and is closed by
positive grading. The production screen takes `0.107` seconds and replaces
tail enumeration, 8,192 ideal constructions, per-tail HH0, and 434,176
action steps. The paired full-cover time falls from `54.824` to `31.690`
seconds. The theorem, normalization proof, nonlinear correction audit,
schema-v10 validation, and benchmark are recorded in
[`2026-07-27-223141-single-jump-gauge-transitivity-and-p7-closure.md`](notes/2026-07-27-223141-single-jump-gauge-transitivity-and-p7-closure.md).

The complete binary `D20-direct-(3,2)-P20` homogeneous cover is now a
completed downstream Presentation/QPA achievement. Its 680-orbit source is
validated against the canonical opposite `D20-S002-(2,3)-P19`, and all
missing stabilizers are reconstructed exactly. Claim 43's simple-free higher
syzygies strengthen Claim 42's relation screen from cycles to any positive
block. It now closes 150 homogeneous orbits and 246,784 raw tails before tail
enumeration; universal `HH_0` closes another 520 orbits and 846,848 raw
tails. The remaining ten orbits still give 832 flat ideals, 27 filtered
classes, and 10,496 action steps, but all now close before a final QPA
residual: 15 by grading, eight by quadratic top-socle, three by the exact
minimal-relation simple-summand test, and one by the reduced-basis Saorín
guard. The 59 partial-prefix closures avoid 177 representative and 49,329
raw child extensions. The current total including source validation is
17.857 seconds; the fixture is too short for the next timing study and should
be advanced naturally. See
[`2026-07-29-013640-simple-free-higher-syzygies.md`](notes/2026-07-29-013640-simple-free-higher-syzygies.md).

At the later filtered-tail boundary, Claim 45 projects affine ideal rows to
cyclic-word coordinates. Besides the total coefficient-span bound, exact
fixed-span reduction now leaves `N` residual affine rows over a universal
rank-`f` subspace, so every specialized projected rank is at most
`min(dim U,f+N)`. A strict deficit closes the full raw tail cube before
flatness enumeration. On the completed binary P1214 cover this newly closes
six orbits and bypasses `75,497,472` raw assignments that formerly led to
`180,224` explicitly checked flat tails.

The same claim now has an exact determinantal continuation. The maximal
cyclic minors need not merely have a universal rank deficit: if they lie in
the radical of the exact polynomial flatness ideal, every flat tail has
`HH_0` too large. Constant-unit triangularization reduces this to residual
flatness equations and a small cyclic determinant or maximal-minor
calculation. The criterion is characteristic-free when certified by integral
identities. It is not yet integrated because the current profiles close
before a later tail bottleneck. A miss continues to the exact tail-by-tail
formula before ideal equality and filtered action. See
[`2026-07-27-134533-zeroth-hochschild-cyclic-trace-screens.md`](notes/2026-07-27-134533-zeroth-hochschild-cyclic-trace-screens.md)
and
[`2026-07-29-084030-affine-hh0-fixed-span-row-bound.md`](notes/2026-07-29-084030-affine-hh0-fixed-span-row-bound.md),
with the determinantal theorem in
[`2026-07-29-103640-flatness-ideals-force-cyclic-rank-failure.md`](notes/2026-07-29-103640-flatness-ideals-force-cyclic-rank-failure.md).

Claim 41 now uses the same polynomial unit-pivot chart for relation-socle
families, but terminal ideal flatness alone is insufficient: the runner also
constructs `RI+IR` through the Loewy cutoff and proves that the proposed
relation remains nonzero modulo it. The corrected constant-rank certificate
closes binary P17835's `2^31` tails.

The production screen now also applies Claim 41's full four-rank formula on
every complete linear flat chart. It retains the final flat parameter basis,
uses unit pivots to reduce the defining relations modulo `RI+IR` and their
right and left arrow-channel maps, and enumerates only parameters occurring
in the residual matrices. On binary P14184 this closes all 47 terminal
homogeneous orbits before explicit tail enumeration or QPA, accounting for
`7,649,336,754,176` raw tails and `138,412,032` flat tails; no residual rank
calculation uses more than five active parameters. The exact audit and
generic screen are recorded in
[`2026-07-31-005759-complete-linear-relation-rank-screen.md`](notes/2026-07-31-005759-complete-linear-relation-rank-screen.md)
and
[`p14184-complete-linear-relation-rank.md`](../../results/cartan-determinant-counterexample/p14184-complete-linear-relation-rank.md).

An exact flat tail in the first P9666
orbit makes both relations used by the former shortcut decomposable, so that
old closure and its timing are withdrawn. Claim 56 now closes that same first
orbit by an independent exact route: among its `2^52` raw tails, exactly
`2^24` are flat, and a complete gauge-reduced QPA replay proves
`M | Omega^2(M)` on all of them. Orbit 2 has `2^22` flat points among
`2^52` raw tails and an exact symbolic positive second-syzygy pairing.
Orbits 13 and 14 each have `2^49` raw tails and respectively `2^21` and
`2^24` flat points; actual-presentation Boolean reductions prove
`M_x1 | Omega^2(M_x1)` on every one. Claim 56 also closes homogeneous
orbit 3, with `2^23` flat points among `2^49` raw tails. Its exact Boolean
cover uses `M_x1 | Omega^2(M_x1)` on `z8=0`, and, for
`f=z0+z9+z15*z19+z18*z22`, uses `M_x0 | Omega^2(M_x0)` on
`z8=1,f=0` and `M_x0 | Omega^3(M_x0)` on `z8=1,f=1`. Claim 56 also closes
orbit 4, with `2^21` flat points among `2^49` raw tails. Uniform actual
projective covers through depth four and the coordinate-block bound
`133-(58+4)-(67+2)=2` prove
`M_x0 | Omega^4(M_x0)` throughout the family. Claim 56 also closes
homogeneous orbits 5 and 6, each with `2^49` raw tails and respectively
`2^23` and `2^21` flat points. Their actual-presentation reductions give
block forms
`(I7,I8 direct_sum [z11],I17)` and
`(I8,I8 direct_sum [z3+z10],I18)`, so the recurrence multiplicity is one
or two everywhere. Orbits 7 and 8 have respectively `2^23` and `2^22` flat
points among `2^46` raw tails. Their actual second-syzygy blocks are
`(I7,I8 direct_sum S_D,I17)` and `(I8,I8 direct_sum S_D,I18)`, where
`S_D` has one column in each case, so both recurrence multiplicities are
at least one. Orbit 9 has `2^22` flat points among `2^43` raw tails. Two
coordinate modules close the strata `p=0` and `p=1,q=0`; on `p=q=1`, a
fixed `(2,2)` brick divides its second syzygy by an exact 136-pair constant
splitting atlas. Orbits 10--12 have respectively `2^21`, `2^22`, and
`2^21` flat points among `2^43` raw tails each. Their `M_x0`
second-syzygy coordinate blocks have a uniform residual-cap lower bound one.
Orbit 15 has `2^21` flat points among `2^46` raw tails and the analogous
uniform `M_x1` bound. Orbit 16 has `2^23` flat points among `2^46` raw tails:
two coordinate modules close three quarters, and a fixed `(2,2)` brick
divides its first syzygy on the last quarter. Orbit 25 has `2^21` flat
points among `2^43` raw tails and the uniform recurrence
`M_x1 | Omega^2(M_x1)`. Orbit 26 has `2^22` flat points among `2^43` raw
tails: two coordinate modules close three quarters, and a fixed `(2,2)`
brick divides its second syzygy on the final quarter by an exact 51-pair
splitting atlas. Orbits 27 and 28 have respectively `2^21` and `2^22` flat
points among `2^46` raw tails each. The coordinate module `M_x1` divides
its second syzygy throughout both families, with pairing-rank lower bounds
two and one. Orbits 29 and 30 each have `2^21` flat points among `2^43` raw
tails. On both, the line module `M_(x0+x1)` divides its second syzygy once;
the constant coordinate-block ranks are `(1,1,3)`. The same statement holds
on orbits 31 and 32, each with `2^21` flat points among `2^43` raw tails.
It also holds on orbits 33 and 34. The new generic line selector closes orbit
35 without a registered shortcut: it chooses `M_x1`, and its rank lower bound
is one on all `2^22` flat points among `2^46` raw tails. Consequently P9666
orbits 1 through 35 are consecutively closed.
Orbits 17 through 21 each have `2^46` raw tails and
respectively `2^21,2^23,2^21,2^23,2^21` flat points. Their coordinate-block
unit excess is three; residual rank caps leave recurrence multiplicity at
least two on the odd orbits and one on the even orbits. Orbit 22 has `2^23`
flat points among `2^46` raw tails. A fixed right brick of dimension vector
`(2,2)` divides its second syzygy throughout the family; a 288-pair constant
splitting atlas covers the 18 active Boolean parameters exactly. Orbit 23
has `2^21` flat points among `2^43` raw tails
and block form `(I6 direct_sum [p],I7,I16)`, so its recurrence multiplicity
is two or three everywhere. Orbit 24 has `2^22` flat points among `2^43`
raw tails. A fixed right brick of dimension vector `(2,2)` divides its first
syzygy throughout that family. Claim 56 also closes homogeneous
orbits 43 and 44, each with `2^43` raw tails and respectively `2^23` and
`2^21` flat points. On orbit 43 a different fixed `(2,2)` right brick divides
its first syzygy everywhere. On orbit 44 the coordinate-module block form is
`(I6 direct_sum [c],I8,I16)`, so its second-syzygy recurrence multiplicity
is one or two everywhere. Claim 56 also closes homogeneous
orbits 56, 69, 70, and 73, each with exactly `2^21` flat points among
`2^40` raw tails. Orbit 55 has `2^22` flat points among `2^40` raw tails and
is closed at syzygy depth two or three according to one Boolean coordinate.
The other 33 P9666 homogeneous orbits remain outside these certificates. See
[`2026-07-29-172959-filtered-minimality-correction.md`](notes/2026-07-29-172959-filtered-minimality-correction.md)
and
[`2026-07-30-011846-p9666-first-orbit-syzygy-recurrence.md`](notes/2026-07-30-011846-p9666-first-orbit-syzygy-recurrence.md),
with the later closures in
[`2026-07-30-030551-p9666-orbit56-syzygy-recurrence.md`](notes/2026-07-30-030551-p9666-orbit56-syzygy-recurrence.md),
[`2026-07-30-042546-p9666-orbit70-syzygy-recurrence.md`](notes/2026-07-30-042546-p9666-orbit70-syzygy-recurrence.md),
and
[`2026-07-30-044118-p9666-orbit55-mixed-recurrence.md`](notes/2026-07-30-044118-p9666-orbit55-mixed-recurrence.md),
with orbit 69 in
[`2026-07-30-052225-p9666-orbit69-syzygy-recurrence.md`](notes/2026-07-30-052225-p9666-orbit69-syzygy-recurrence.md)
and orbit 2 in
[`2026-07-30-062422-p9666-orbit2-symbolic-recurrence.md`](notes/2026-07-30-062422-p9666-orbit2-symbolic-recurrence.md), with orbits 13 and
14 in
[`2026-07-30-082210-p9666-orbits13-14-symbolic-recurrence.md`](notes/2026-07-30-082210-p9666-orbits13-14-symbolic-recurrence.md)
and orbit 73 in
[`2026-07-30-091947-p9666-orbit73-symbolic-recurrence.md`](notes/2026-07-30-091947-p9666-orbit73-symbolic-recurrence.md),
with orbits 5 and 6 in
[`2026-07-30-100412-p9666-orbits5-6-symbolic-recurrence.md`](notes/2026-07-30-100412-p9666-orbits5-6-symbolic-recurrence.md)
and orbit 23 in
[`2026-07-30-104710-p9666-orbit23-symbolic-recurrence.md`](notes/2026-07-30-104710-p9666-orbit23-symbolic-recurrence.md),
with orbit 3 in
[`2026-07-30-114704-p9666-orbit3-coordinate-recurrence.md`](notes/2026-07-30-114704-p9666-orbit3-coordinate-recurrence.md),
and orbit 24 in
[`2026-07-30-122931-p9666-orbit24-thin-recurrence.md`](notes/2026-07-30-122931-p9666-orbit24-thin-recurrence.md),
with orbits 43 and 44 in
[`2026-07-30-132344-p9666-orbits43-44-recurrence.md`](notes/2026-07-30-132344-p9666-orbits43-44-recurrence.md),
and orbits 17 and 18 in
[`2026-07-30-134907-p9666-orbits17-18-recurrence.md`](notes/2026-07-30-134907-p9666-orbits17-18-recurrence.md),
with orbits 19 through 21 in
[`2026-07-30-143511-p9666-orbits19-21-recurrence.md`](notes/2026-07-30-143511-p9666-orbits19-21-recurrence.md),
and orbit 22 in
[`2026-07-30-153151-p9666-orbit22-brick-recurrence.md`](notes/2026-07-30-153151-p9666-orbit22-brick-recurrence.md),
with orbit 4 in
[`2026-07-30-160816-p9666-orbit4-coordinate-omega4-recurrence.md`](notes/2026-07-30-160816-p9666-orbit4-coordinate-omega4-recurrence.md),
and orbit 7 in
[`2026-07-30-162143-p9666-orbit7-coordinate-omega2-recurrence.md`](notes/2026-07-30-162143-p9666-orbit7-coordinate-omega2-recurrence.md),
with orbit 8 in
[`2026-07-30-163636-p9666-orbit8-coordinate-omega2-recurrence.md`](notes/2026-07-30-163636-p9666-orbit8-coordinate-omega2-recurrence.md),
and orbit 9 in
[`2026-07-30-172701-p9666-orbit9-stratified-recurrence.md`](notes/2026-07-30-172701-p9666-orbit9-stratified-recurrence.md),
with orbits 10--12 in
[`2026-07-30-175748-p9666-orbits10-12-coordinate-recurrence.md`](notes/2026-07-30-175748-p9666-orbits10-12-coordinate-recurrence.md),
and orbits 15--16 in
[`2026-07-30-182907-p9666-orbits15-16-recurrence.md`](notes/2026-07-30-182907-p9666-orbits15-16-recurrence.md),
with orbits 25--26 in
[`2026-07-30-185941-p9666-orbits25-26-recurrence.md`](notes/2026-07-30-185941-p9666-orbits25-26-recurrence.md),
and orbits 27--28 in
[`2026-07-30-192126-p9666-orbits27-28-coordinate-recurrence.md`](notes/2026-07-30-192126-p9666-orbits27-28-coordinate-recurrence.md),
with orbits 29--30 in
[`2026-07-30-194328-p9666-orbits29-30-line-recurrence.md`](notes/2026-07-30-194328-p9666-orbits29-30-line-recurrence.md),
and orbits 31--32 in
[`2026-07-30-200535-p9666-orbits31-32-line-recurrence.md`](notes/2026-07-30-200535-p9666-orbits31-32-line-recurrence.md),
with the generic screen and orbits 33--35 in
[`2026-07-30-222952-automatic-line-recurrence-and-checkpointing.md`](notes/2026-07-30-222952-automatic-line-recurrence-and-checkpointing.md).

The four adjacent orbits 55, 56, 69, and 70 form an exact
quadratic-socle-switch by terminal-arm square. Corresponding quadratic
types have a common quotient by a one-dimensional socle ideal, but exact QPA
calculation refutes the naive assertion that a second-syzygy recurrence
must survive the switch or reappear at the third syzygy. This structure is
a guide for relative-rank work, not a transport shortcut; see
[`2026-07-30-052316-p9666-socle-square-transport-obstruction.md`](notes/2026-07-30-052316-p9666-socle-square-transport-obstruction.md).

Claim 57 gives an exact arbitrary-field rank detector for the coordinate
modules used by this recurrence route: three block ranks recover both the
composition-pairing rank and the coordinate module's Krull--Schmidt
multiplicity without a decomposition. Claim 58 gives two exact
filtered-family bridges. Its unit-pivot form computes the exact residual
budget
`(t-c-d)+rank(S_T)-rank(S_C)-rank(S_D)` and preserves a positive
homogeneous excess when the hostile residual ranks are small enough. Its
controlled-depth form instead recomputes the actual syzygy top on an exact
Boolean stratum, certifies the actual projective cover and kernel by constant
unit pivots, and then reapplies Claim 57. Every missing certificate falls
through to QPA.
Claim 60 supplies Claim 58's common-presentation hypothesis for
coordinate modules by a degree-two top calculation, over any field and
without a rank-one assumption; see
[`2026-07-30-092850-coordinate-module-quadratic-presentations.md`](notes/2026-07-30-092850-coordinate-module-quadratic-presentations.md).
Claims 57--58 now drive a generic binary production screen: one exact Boolean
flat-family quotient is shared across both source vertices, every affordable
nonzero arrow functional is tested, and a positive three-block lower bound
closes the family. Every unsupported chart, work-limit exit, missing unit
pivot, or nonpositive bound falls through to the ordinary exact census.
The exact residual budget and its first two additional complete families are
recorded in
[`2026-07-30-100412-p9666-orbits5-6-symbolic-recurrence.md`](notes/2026-07-30-100412-p9666-orbits5-6-symbolic-recurrence.md).
The filtered Schur residual also admits a sharp support-incidence matching
bound over every field. Its exact grading and stronger formal raw-tail forms
close none of the 43 positive-budget records in the current P9666 checkpoint
residual, so support alone is exhausted there; the next gain must use
coefficient/flatness coupling, another module, or controlled depth. See
[`2026-07-30-113214-p9666-support-incidence-boundary.md`](notes/2026-07-30-113214-p9666-support-incidence-boundary.md).
Controlled depth is not automatic: on one `2^21`-tail half of orbit 24, all
three binary coordinate modules have zero pairing at both `Omega^2` and
`Omega^3`. This is only a coordinate-detector failure. A different
four-dimensional brick divides its first syzygy on both halves and closes the
orbit; see
[`2026-07-30-113256-p9666-orbit24-controlled-depth-boundary.md`](notes/2026-07-30-113256-p9666-orbit24-controlled-depth-boundary.md)
and
[`2026-07-30-122931-p9666-orbit24-thin-recurrence.md`](notes/2026-07-30-122931-p9666-orbit24-thin-recurrence.md).

Orbit 2 realizes the first route on all `2^22` flat tails. Orbit 55 realizes
both routes and shows why the second is needed: on `z7=0` the depth-two
pairing rank is two, while on `z7=1` it is zero and the actual
`Omega^2(M_x0)` top changes from the homogeneous `(4,1)` to `(2,1)`.
The actual minimal cover has dimension `(25,28)`, and its kernel has
depth-three block ranks `(12,13,26)`, hence pairing rank one throughout that
half-family. Claim 59 gives the complementary structural transport theorem:
a common liftable syzygy core and factorization of maps back to the
coordinate module preserve recurrence multiplicity. A common algebra
quotient alone does not.

See
[`2026-07-30-015100-coordinate-arrow-rank-recurrence.md`](notes/2026-07-30-015100-coordinate-arrow-rank-recurrence.md)
and
[`2026-07-30-021907-ambient-kernel-recurrence-ranks.md`](notes/2026-07-30-021907-ambient-kernel-recurrence-ranks.md),
[`2026-07-30-035446-filtered-ambient-rank-defects.md`](notes/2026-07-30-035446-filtered-ambient-rank-defects.md)
and
[`2026-07-30-062422-p9666-orbit2-symbolic-recurrence.md`](notes/2026-07-30-062422-p9666-orbit2-symbolic-recurrence.md),
the controlled-depth realization in
[`2026-07-30-073437-p9666-orbit55-controlled-depth.md`](notes/2026-07-30-073437-p9666-orbit55-controlled-depth.md),
and terminal transport in
[`2026-07-30-073437-terminal-core-recurrence-transport.md`](notes/2026-07-30-073437-terminal-core-recurrence-transport.md).

A graded coordinate summand does not automatically lift through a filtered
deformation. The exact general criterion is membership of its projector in
the symbol image of the filtered endomorphism algebra; an explicit
two-copy Jordan self-extension has split associated graded but is
indecomposable. It rules out using homogeneous recurrence alone. Claim 58
sidesteps that false inference for the P9666 presentation by bounding the
actual filtered pairing rank; it does not assert a general summand-lifting
theorem. See
[`2026-07-30-023042-filtered-recurrence-symbol-obstruction.md`](notes/2026-07-30-023042-filtered-recurrence-symbol-obstruction.md).

Claim 41's variable-rank and finite-family forms allow a fixed dual, an
affine defining relation, or a tail-dependent adjustment by `RI+IR` to
certify a nonzero relation-socle block throughout a flat family. The
completed binary P1214 cover uses these mechanisms and universal `HH_0` to
close all 30 homogeneous orbits and `364,904,448` raw tails before tail
enumeration or QPA. This closes one profile, not the whole dimension-31 box.
The exact complete cover is recorded in
[`2026-07-29-214835-p1214-complete-profile-closure.md`](notes/2026-07-29-214835-p1214-complete-profile-closure.md)
and
[`p1214-complete-profile-closure.md`](../../results/cartan-determinant-counterexample/p1214-complete-profile-closure.md).

A profile-only attempt to replace these exact family calculations by a
terminal universal-overlap defect is false. A defect at the last nonzero
degree controls associated-graded minimal relations only; filtered
`RI+IR` cancellation can remove them, and a genuine terminal relation can
still have an injective degree-preserving arrow channel. The `KK_2`
presentation is a sharp positive control over infinite fields, and
computationally over `GF(2)`: it has two arrows each way, global dimension
five, terminal layer `(2,0)` properly contained in exact universal overlap
`(2,1)`, and determinant one. The safe shifted
statement is `R^L subseteq RI+IR` at the first zero degree for finite-global-
dimension rank two. The exact boundary and examples are recorded in
[`2026-07-29-215255-terminal-overlap-boundary.md`](notes/2026-07-29-215255-terminal-overlap-boundary.md),
with the two binary controls in
[`terminal-overlap-controls-gf2.md`](../../results/cartan-determinant-counterexample/terminal-overlap-controls-gf2.md).

The runner next applies the Wilson positive-weight exclusion and Claim 41's
exact minimal-relation simple-summand criterion. In rank two, any one forced
simple summand in a second syzygy contradicts finite global dimension, so the
implementation no longer waits for a recurrence cycle. It first takes the
inexpensive pure-quadratic special case and then tests the defining-relation
section. Section misses enter the bounded Claim-45 module-template scheduler;
only template misses search the full truncated ideal, and only the residual
reaches the former QPA fallback. A negative partial phase is never treated as
nonclosure evidence.
On the completed `D20/P17` achievement fixture the complete criterion reduced
the QPA-entry set from `36` to `5`; the proof, cutoff disjunction, QPA audit,
and benchmark are recorded in
[`2026-07-27-003040-minimal-relation-socle-cycles.md`](notes/2026-07-27-003040-minimal-relation-socle-cycles.md).

Between the two relation-socle phases, the runner uses Claim 44 before the
former per-presentation sequence. On at most four deterministic seeds in each
homogeneous-orbit group, a bounded syzygy-summand graph exports every cycle
rotation as an exact `GF(2)` right-module template. The matrices carry the
ordered vertices and named arrow endpoints/order; they have no
presentation-invariance force. Every target is reconstructed and
structure-checked independently, and only a positive direct test
`M | Omega^d(M)` closes it. Every invalid module, failed recurrence, search
bound, or cap falls through. Learning is orbit-local; a size-four promoted
bank requires two successful target transfers and is used only on later
production batches. The deterministic residual-amortization gate replays that
bank first, admits a new graph only with at least three unresolved rows, and
stops a group after a harvest transfers to no target. Every skipped row still
uses the exact fallback.

The fallback computes a completely reduced Gröbner basis and reruns the
grading test and Saorín exclusion, then computes both right-simple chains
through depth three and only the smaller frontier at depth four. On residual
`(3,2)` presentations it replays the fixed `(1,4)` module and, if needed,
only the simple branch skipped at depth four before bounded GSZ. The
reduced-basis correctness boundary is recorded in
[`2026-07-26-200501-reduced-groebner-saorin-runner-screen.md`](notes/2026-07-26-200501-reduced-groebner-saorin-runner-screen.md).
The theorem and first exact recurrence integration are recorded in
[`2026-07-27-013818-shallow-syzygy-recurrence-screen.md`](notes/2026-07-27-013818-shallow-syzygy-recurrence-screen.md).
The production-faithful orbit-`589` correction, adaptive policy, completed
achievement, and former `D23/P25` orbit-`1183` benchmark are recorded in
[`2026-07-27-024542-adaptive-depth-four-and-benchmark-correction.md`](notes/2026-07-27-024542-adaptive-depth-four-and-benchmark-correction.md).
The coordinate module, selected residual completion, and completed
orbit-`1183` achievement are recorded in
[`2026-07-27-034752-coordinate-module-and-residual-depth-four.md`](notes/2026-07-27-034752-coordinate-module-and-residual-depth-four.md).
The automatic template schema, cycle compression, resource caps, scheduler,
complete P25 benchmark, and independent P78 validation are recorded in
[`2026-07-27-052042-automatic-cycle-module-template-harvesting.md`](notes/2026-07-27-052042-automatic-cycle-module-template-harvesting.md).
The exact phase split, rejected whole-delay order, production scheduler, and
complete P25 stage-order comparison are recorded in
[`2026-07-27-060137-staged-relation-socle-scheduling.md`](notes/2026-07-27-060137-staged-relation-socle-scheduling.md).

Every split-basic finite-global-dimension algebra over an arbitrary field
specializes to one over a finite field while preserving its dimension, Cartan
matrix, exact global dimension, and left/right simple Betti tables. Thus
finite fields are a complete split-basic discovery universe, although Claim 3
supplies neither a preferred field nor an effective field-size bound.

Rank two is completely excluded at global dimension at most three over every
field (Claim 11). Dimension `16` is stronger: every determinant-`-1`
split-basic rank-two algebra there has infinite global dimension (Claim 16).

### Minimal-counterexample structure

A split-basic counterexample minimal in its number of simples is
vertex-deletion and recollement critical: its quiver is strongly connected,
every one-vertex corner has infinite global dimension, no simple is
exceptional, and no nontrivial stratifying idempotent reduction exists
(Claim 22).

At global dimension at most three, every left or right projective Loewy peak
forces a negative complementary Cartan minor. In a rank-minimal
counterexample the left and right peak sets are disjoint and all peak minors
are at most `-2`; the same disjointness holds automatically with exactly
three simples (Claim 23). A common left/right peak can be deleted without
changing the determinant or the bound, so any algebra dismantling by such
deletions has determinant one (Claim 24).

Every proper radical truncation `A/J^m` of a loopless rank-two algebra with
`J^m!=0` is uniform-Loewy and has infinite global dimension (Claim 8).
Thus minimal algebra dimension gains no descent from the canonical radical
tower. Claim 43 now settles every nonzero quotient by a subspace of the top
radical layer as well: in the off-diagonal case the opposite Cartan corner is
at least three, so even a line quotient is nonunimodular. Radical truncation
and top-layer quotient descent are therefore fully exhausted.

### Rank-three top-socle quotient and repair

Deleting a one-sided peak produces an exact singular self-replication
controlled by the diagonal `Ext^2` dimension; the corner Cartan cokernel is
cyclic and its Hom-finite singular branch occurs only at determinant `-2`
(Claim 25).

For three simples, every right peak has an arrow to every left peak. Removing
the top radical gives a quotient `B` with

```text
det C(B)=-(d+1)
```

and an exact third-syzygy replication on its right-peak simples. Its
singularity category is Hom-finite only in the singleton/singleton,
period-three case `d=1` (Claim 26).

Restoring the top socle is a square-zero repair. Its terminal maps
are linear determinants on endpoint spaces of minimal relations; repair is
equivalent to a Grassmannian transversality problem and, intrinsically, to
selected `Ext^2` subspaces multiplying with return-arrow `Ext^1` classes to
fill the required `Ext^3` blocks (Claims 27–29).

Peak pairs obey an all-depth relation-growth inequality and force a two-way
even-`Ext` surplus (Claims 30–31). Top-socle repair preserves the determinant
sign and removes exactly its selected minimal-relation subspace while leaving
the other peak and third-vertex `Ext^2` blocks unchanged (Claims 32–33).
Yoneda Taylor reconstruction and the strict top-relation filtration identify
the full higher-arity relation data that ordinary-algebra realizability must
supply (Claims 34–35).

### Present higher-Loewy boundary

The exact radical-layer grading obstruction at Loewy length four is Claim 36.
The entire genuine rank-three negative-peak branch at Loewy length four is
closed, so every surviving candidate in that branch has Loewy length at least
five (Claim 37).

For higher Loewy length, Claim 38 gives the defect-corrected filtered
resolution identity and terminal convolution bounds. Claim 39 gives the
top-first quadratic column and capacity inequalities in the two-plus-one
peak shape. Claim 40 gives the penultimate-layer, relation-capacity, and
valuation alternatives in the singleton shape. These are the latest durable
constraints; neither shape is closed.

## Parked campaign handoff

When resumed, the foreground is the unrestricted theory-first construction campaign.
Quadratic Galois descent supplies its sharpest target, while the current
construction strand tests whether the Chang--Tang bounded-complex transfer can
turn a derived orientation pathology into ordinary modules without retaining
the singular recurrence.  Claim 65 gives the exact descent compiler: for a
split equivariant cover with `C=[P Q;Q P]`, the fixed algebra has Cartan matrix
`P+Q`, the split determinant factors as
`det(P+Q)det(P-Q)`, and global dimension is preserved.  Thus
`det(P+Q)=det(P-Q)=-1` is the target.  Positive graded and left monomial
realizations are impossible by the cited literature theorems.  Claim 66
constructs the first genuinely filtered dimension-40 three-parameter family
with exactly those two negative sectors, but proves a universal summand cycle
`S_1 -> [12]A -> S_3 -> [30]A -> S_1`; the whole family and all its descents
have infinite global dimension.

Claim 67 now makes higher rank the preferred descent lane.  In fixed rank two,
the two negative sector determinants force the split Euler diagonal to be
`(-p_22,-p_11)` on both conjugate blocks, so every simple carries negative
self-Euler pressure.  At fixed rank three there is instead a six-simple,
dimension-34 target with both sector determinants `-1` and Euler diagonal
identically `+1`.  It factors as `C=U Pi U^T`, where `U` is a
`q`-equivariant positive unimodular product with determinant one in both
sectors, while the permutation `Pi` has determinant `-1` in both sectors.
The exact next task is to realize this duplicated odd permutation as a
terminal syzygy or Nakayama permutation inside a genuinely non-gradable
finite-global-dimension compiler, then implement the three paired elementary
modifications encoded by `U`.  The rank-two runner and the dimension-40
filtered family are now supporting obstruction data, not the foreground
construction space.

Claim 68 supplies the corresponding categorical pathology rather than merely
its matrix.  The factorization `C=U Pi U^T` expands into a 24-factor signed
elementary word, so Orlov's generalized Green construction gives an explicit
finite-dimensional smooth proper dg algebra whose standard-projective Euler
matrix is exactly `C`.  Thus both negative descent sectors already occur in a
smooth proper category.  This is not yet an ordinary algebra or a
counterexample: `q` is presently only an Euler-lattice involution, and the
standard generator has odd self-extension data.  The foreground problem is
now to lift `q` to an order-two dg autoequivalence and construct a
`q`-invariant ordinary tilting generator.  If that succeeds, its endomorphism
algebra is the required split finite-global-dimension cover and Claim 65
performs the final quadratic descent.

Claim 69 prevents a tempting but ineffective symmetrization.  A free
`q`-orbit of elementary signed Green cells restricts to an elementary
transvection on each sector, so every product of conjugate cell pairs has
sector determinants `(+1,+1)`.  It cannot produce the required `(-1,-1)`.
The missing input must therefore be a genuinely orientation-reversing
equivariant atom, or a non-cellular derived autoequivalence lifting `q` on the
existing dg category.  Abstractly, a smooth proper dg category with negative
Euler determinant, doubled with the copy-exchange involution, would supply
such an atom; the unresolved task would then be an equivariant ordinary
tilting completion.

Claim 70 closes the three naive compilers on the particular Claim-68 model.
Its ordered-path algebra has graded dimensions `66,128,160,64` in degrees
`0,-1,-2,-3`.  The degree-`-1` arrow quotient is not `q`-stable, every
standard projective has a negative-degree self-map, and the essential odd
arrow `3->2` survives the cohomology of every differential on the same
graded presentation.  Thus `q` cannot be strict, vertex shifts cannot be
tilting, and merely adding a differential cannot make this model ordinary.
The live routes are a genuinely non-cellular derived symmetry with cone
mutation, or a different/larger orientation atom in which the odd primitive
bridges belong to an acyclic relation--syzygy system.

Claim 71 audits the direct Han-style alternative.  For
`Lambda=Gamma tensor k[epsilon]/(epsilon^2)` and `m` folded perfect objects,
column operations from the fold exact sequences give

```text
det C(End_Lambda(Lambda direct_sum N))
 =2^(n-m) det C(Gamma) det T,
```

where `T` is the total orbit-Hom matrix and the Cartan matrix of
`stableEnd_Lambda(N)`.  In the equal-rank Han setup the determinant is
exactly `det T`.  Chen's certification assumes this stable endomorphism
algebra has finite global dimension, so a negative `T` would already be the
desired smaller counterexample.  The explicit `A_4` generator
`(I_02,I_11,I_13,I_22)` realizes `det T=-1`, but its orbit algebra is
radical-square-zero on oriented cycles and has infinite global dimension.
Thus one-periodic folding does not separate the Cartan orientation pathology
from the finite-global-dimension gate; a successor needs a genuinely new
partial-resolution theorem or a different compiler.

Claim 108 gives the corresponding exact gate for bounded Chang--Tang
unrolling.  If `M` is a full-rank self-orthogonal collection of perfect
`B`-modules and `G` is its projective-class matrix, then

```text
C(End_B(M)^op)=G^T C(B)G.
```

Thus its determinant is `det C(B)(det G)^2`; in the ambiently equivariant
case each descent-sector determinant is likewise the old sector determinant
times a square.  This argument does not assume that `M` generates or has a
tilting completion, so it applies precisely to the new full-rank pathology
of Chang--Tang.  Their direct quasi-hereditary output therefore cannot have
determinant `-1`.  Moreover, the exact six-simple Green target of Claims
67--68 fails all twenty possible disk-block placements, so no standard
rank-six bounded unrolling realizes that Cartan matrix.

The proper-boundary escape is numerically real but homologically unresolved.
For the radical-square-zero rank-two atom with Cartan matrix
`[[1,2],[1,1]]`, an exact `GF(2)` three-layer screen finds `136` negative Hom
minors among `275` self-orthogonal basic selections.  Every corresponding
endomorphism algebra has an exact nonprojective syzygy-summand cycle and hence
infinite global dimension.  The bidirected-`A3` two-term atom instead has
twenty full presilting triples, all of determinant `+1`.  The next credible
bounded-unrolling input should therefore be a non-radical-square-zero
singular atom whose higher relations can destroy the quotient transition
cycle, or a construction whose needed involution emerges only on the
endomorphism algebra.  Repeating another radical-square-zero line atom is not
the default.  See
[`2026-08-24-211359-bounded-unrolling-preserves-orientation-or-periodicity.md`](notes/2026-08-24-211359-bounded-unrolling-preserves-orientation-or-periodicity.md)
and the exact
[`bounded-unrolling computation record`](../../results/cartan-determinant-counterexample/bounded-unrolling-singular-atoms-gf2.md).

Claim 109 tests the next three structured inputs and closes one infinite
family.  The complete two-term cluster-tilted `D5` boundary has 182 full
clusters, none negative; all 444 negative proper faces have exact
simple-syzygy cycles.  Liu--Zhou's directed noncompletable complex has 120
nontrivial minimal boundaries, all of determinant `+1`.  The
Rickard--Schofield complex over a nine-dimensional finite-global-dimension
host does create negative proper boundaries, but all 216 cases in the
universal four-layer interior window have infinite global dimension.
Exterior disk layers are triangular attachments with principal Cartan factor
zero or one, so this local screen proves the same verdict at every line
length and placement.

Claim 110 now closes the literal Krah geometric input behind Chang--Tang.
Relative to the explicit full strong collection

```text
O, O(E_1),...,O(E_10), O(H), O(2H),
```

the right-dual collection gives the exact minimal Betti table of Krah's
thirteen shifted line bundles.  Chang--Tang's canonical presentation then
gives an exact `91 x 91` Hom matrix for those thirteen modules and the 78 disk
projectives.  Its diagonal is one and its 932-edge Hom graph is acyclic.
Consequently the matrix is unitriangular after a topological permutation, and
every principal minor is one.  Thus no deletion of disk projectives or Krah
summands from the natural output can produce negative Cartan determinant.
See
[`2026-08-24-220227-structured-bounded-unrolling-closes-by-orientation-or-local-recurrence.md`](notes/2026-08-24-220227-structured-bounded-unrolling-closes-by-orientation-or-local-recurrence.md)
and the sharper
[`2026-08-24-223943-krah-bounded-unrolling-is-hereditarily-unitriangular.md`](notes/2026-08-24-223943-krah-bounded-unrolling-is-hereditarily-unitriangular.md),
with exact
[`Krah bounded-unrolling record`](../../results/cartan-determinant-counterexample/krah-bounded-unrolling-orientation.md).

The active geometric escape changes the derived-equivalence data rather than
the subset.  Tensoring the whole Krah object by `O(tH)` already shows that
the acyclic orientation can break, although a discovery scan through
`-5<=t<=45` found no negative strongly-connected-block minor.  The next
controlled search uses asymmetric twists in the full Picard lattice
`ZH plus sum_i ZE_i`; if those remain positive, mutate the tilting generator.
These operations preserve Krah's presilting noncompletion while changing the
minimal term table on which proper Chang--Tang boundaries depend.  The wide
twist scan is not yet canonical evidence because its interpolation ranks
have not been audited individually.

Claim 72 opens the sharper singular-host version of that idea.  The trivial
extension `T_r` of the `r`-arrow Kronecker algebra has Cartan determinant
`4-r^2`, and the relative generator
`T_r direct_sum P_2 direct_sum X direct_sum Omega(X)` has an exact
five-by-five Hom determinant `2-r`.  Thus `r=3` produces a natural
31-dimensional determinant-`-1` endomorphism algebra over `GF(5)`.  It is not
a counterexample: one simple satisfies
`Omega^4(S) isomorphic_to Omega^2(S)^2`, with nonzero
`dimvec Omega^2(S)=(6,2,2,2,4)`.  Unlike one-periodic folding, however, the
negative sign is already carried by the singular host rather than a smaller
orbit algebra.  A nonstandard relative-Auslander completion that absorbs
this doubling core without changing the sign is therefore the current
concrete singular-host target.

A direct Heller-style lower-term deformation of this atom is now closed.
Over `GF(2)`, independently retaining or deleting the second term in each of
the seven closing binomial relations gives 128 flat 31-dimensional cells,
all with the same determinant-`-1` Cartan matrix.  Every cell nevertheless
retains the exact doubling isomorphism
`Omega^4(S)~=Omega^2(S)^2`.  Thus changing those coefficients never changes
the leading relative-kernel dynamics; a successful deformation must modify
the approximation cone or its support graph, not merely the displayed lower
terms.  See the
[`computation record`](../../results/cartan-determinant-counterexample/three-kronecker-atom-relation-deformations-gf2.md).

Claim 73 identifies both the promise and the exact boundary of that target.
Coelho--Platzeck's generator
`G_r=T_r direct_sum H_r direct_sum D(H_r) direct_sum hat(H_r)` has
endomorphism algebra of global dimension `3` for every `r>=2`, so the
negative singular host really does admit finite-global-dimension relative
resolutions.  But a uniform direct Hom calculation gives an explicit
`Z[r]` inverse for the eight-by-eight Cartan matrix and determinant `1`;
adjoining the `(1,1)` brick has Schur complement `1` as well.  Hence the
canonical compiler repairs orientation for every Kronecker multiplicity,
not merely in the earlier two-arrow census.  Ordinary derived-equivalent
Auslander-generator mutation cannot change that determinant.  The live
construction is now a nonstandard generator-cogenerator of `T_3` that keeps
the Claim-72 determinant `-1` while absorbing its syzygy-doubling core.

Claim 74 executes that first nonstandard move.  The uniform module
`N_r=T_r direct_sum I_2 direct_sum X direct_sum Omega(I_1) direct_sum
Omega(X)` again has determinant `2-r`.  At `r=3`, four of its six
endomorphism simples have projective dimension `2`, so it genuinely absorbs
the earlier periodic core.  The remaining two have exact alternating
relative kernels `U,V^2,U^2,V^4,...` and `V,U,V^2,U^2,...`.  Adjoining `U`,
`V`, or both changes the determinant from `-1` to `+1`.  Hence direct kernel
closure encounters the orientation repair at the first missing modules.  A
successor must change their approximation sequences indirectly with total
Schur factor `+1`, or move to a different negative singular atom.  The first
such indirect candidate, `Omega^2(X)`, does preserve determinant `-1`, but
exact QPA isomorphisms show that the same `U,V` alternating doubling
recurrence survives.  It passes the determinant gate and fails the quotient-
dynamics gate.  A further candidate should therefore be tested first for both
a Schur factor `+1` and a nonfactoring quotient map into `U` or `V`, before
any deeper AR enumeration.  See
[`2026-08-18-111050-partial-auslander-sign-termination-boundaries.md`](notes/2026-08-18-111050-partial-auslander-sign-termination-boundaries.md).

Earlier categorical and endomorphism-algebra attempts supply constraints on
this now-foreground compiler.  A smooth proper category with negative integral
Euler determinant still needs an ordinary tilting realization.  Claim 63 closes determinant-neutral
Auslander--Reiten knitting, and Claim 64 shows on the trivial-Kronecker host
that the negative pathology occurs before completion but the standard
finite-global-dimension completion repairs its orientation.  A successor on
that route must therefore use a nonstandard resolution compiler with a
theoretically controlled determinant effect.
Universal phantoms alone are numerically invisible, shift-periodic folding
forces a singular rather than finite-global-dimension realization, and
semiorthogonal gluing of determinant-one and `K_0`-zero pieces cannot change
the sign.  These are route constraints, not a prohibition on using phantom
objects or categorical pathologies as auxiliary deformation data.

Rank-two theory remains a supporting strand. For that strand begin from Claims
5, 8, 10–18 and 41–61 and the maintained runner. Measure each proposed theorem
by the runner stage it can safely remove.  Do not treat the parked
higher-Loewy rank-three route as the default construction path.
Claim 18's complete binary D35 box is a reusable pruning input; its partial
arbitrary-field profile list and Claim 19's sole D25 profile are not
dimension-wide closures. Preserve the exact distinction among
arbitrary-field theorems, finite-field censuses, bounded projective-dimension
exclusions, and infinite-global-dimension certificates.

Detailed proofs, calculations, route history, and superseded frontiers remain
in `notes/`, `results/`, and Git history rather than in this ledger.

The relation-valuation theorem is valid for an independently certified
filtration-adapted minimal section. Only degree two transfers automatically
to filtered lifts; production terminal and partial capacity screens therefore
use the quadratic section alone. The former P25 `901/1,387` terminal and
`7/493` prefix pruning counts are withdrawn. Per-representative relation
screening instead computes the exact `I/(RI+IR)` quotient, and current
presentation schema `v19` rejects every older affected artifact. The
correction and
frontier audit are recorded in
[`2026-07-29-172959-filtered-minimality-correction.md`](notes/2026-07-29-172959-filtered-minimality-correction.md).
The current Profile/Route-1 fixture is the complete D29/G6 one/two-arrow
cover. The strict opposite-line total and higher-syzygy transition reduce
the 129-profile backward-saturation residual to 119; the terminal
projective-socle capacity reduces it to 110, and the sharp backward
saturation-gap trigger leaves 101. The odd line-parent cyclic-defect theorem
leaves 96, its even-line companion leaves 92, and Claim 51's
tensor-ceiling cyclic core leaves 89. The all-degree transverse line
collapse (Claim 61) closes 32 more profiles at the one-step stage and
leaves 57. The degree-one
simple-free screen moves
67 closures ahead of the structural and numerical stages without changing
the residual. The last full measured schema-v13 baseline used 1,197
prescreens, 1,129 solver calls, and 265 exact audits over all 6,004 profiles,
with a `14.083` second Route-1 screen under concurrent load; schemas v14
through v17 add the two constant-time cyclic-defect screens, the
tensor-ceiling cyclic-core screen, and the all-degree transverse line
collapse, and have not been
retimed while the autonomous production hunt is active. The all-degree
syzygy-socle theorem closes the disjoint profile P757, leaving a joint
experimental residual of 56, but remains disabled because its eager
schema-v13 comparison raised the
screen from `14.083` to `19.099` seconds. The current baseline and latest
achievements are
recorded in
[`cartan-route1-benchmark-frontier.md`](../../results/cartan-determinant-counterexample/cartan-route1-benchmark-frontier.md)
and
[`2026-07-29-013546-backward-tensor-saturation.md`](notes/2026-07-29-013546-backward-tensor-saturation.md),
[`2026-07-29-030607-strict-opposite-cubic-line-total.md`](notes/2026-07-29-030607-strict-opposite-cubic-line-total.md),
[`2026-07-29-030706-higher-syzygy-transition.md`](notes/2026-07-29-030706-higher-syzygy-transition.md),
[`2026-07-29-031759-degree-sensitive-simple-summand-exclusion.md`](notes/2026-07-29-031759-degree-sensitive-simple-summand-exclusion.md),
and
[`2026-07-29-061204-terminal-top-layer-socle-capacity.md`](notes/2026-07-29-061204-terminal-top-layer-socle-capacity.md),
and
[`2026-07-29-075923-gap-forced-backward-saturation.md`](notes/2026-07-29-075923-gap-forced-backward-saturation.md).
The current cyclic-defect refinements and exact residual are recorded in
[`2026-07-29-203321-odd-line-cyclic-defect.md`](notes/2026-07-29-203321-odd-line-cyclic-defect.md)
and
[`rank-two-odd-line-cyclic-defect.md`](../../results/cartan-determinant-counterexample/rank-two-odd-line-cyclic-defect.md),
then
[`2026-07-29-230149-even-line-cyclic-defect.md`](notes/2026-07-29-230149-even-line-cyclic-defect.md)
and
[`rank-two-even-line-cyclic-defect.md`](../../results/cartan-determinant-counterexample/rank-two-even-line-cyclic-defect.md).
The succeeding cyclic-core theorem and exact residual are recorded in
[`2026-07-30-002313-tensor-ceiling-cyclic-core.md`](notes/2026-07-30-002313-tensor-ceiling-cyclic-core.md)
and
[`rank-two-tensor-ceiling-cyclic-core.md`](../../results/cartan-determinant-counterexample/rank-two-tensor-ceiling-cyclic-core.md).
The all-degree transverse line collapse and its exact residual are
recorded in
[`2026-08-01-093450-all-degree-transverse-line-collapse.md`](notes/2026-08-01-093450-all-degree-transverse-line-collapse.md)
and
[`rank-two-all-degree-transverse-line-collapse.md`](../../results/cartan-determinant-counterexample/rank-two-all-degree-transverse-line-collapse.md).
Two `tests/test_cartan_campaign_cache.py` failures
(`test_v14_prefix_stage_chain_may_end_at_empty_stage`,
`test_v14_hh0_closure_rejects_tampering`) predate Route-1 schema `v17`;
both already fail at commit `c5ed799` in a pristine worktree.
Resolved 2026-08-02: both were broken by the lookahead recording of
commit `3219492` and pass again after the stage-auditor fix in commit
`964eab9`; the full battery is green at commit `1332a69`.
The 2026-08-02 production-hunt engineering pass (prune, audit memos,
auditor fix, extension work cap; P9666 closed exactly, P5844 parked at
cap 50,000,000 pending mega-tier theory) is recorded in
[`2026-08-02-095120-flag-prune-audit-memos-and-work-cap.md`](notes/2026-08-02-095120-flag-prune-audit-memos-and-work-cap.md).
The follow-up census work cap (commit `f8990eb`, production cap
20,000,000 explicit evaluations per orbit; P5465/P6557/P7188 parked
honestly in the chart-hostile D36 (3,3) stratum, P5465's stalled orbit
needed 2^40 evaluations) is recorded in
[`2026-08-02-122823-census-work-cap.md`](notes/2026-08-02-122823-census-work-cap.md).
The relation-socle certificate memo for the compact audit (commit
`d14508d`; P13119's 1,536-orbit audit fell from a projected ~4.9 h to
2 m 34 s and the profile closed in ~4 h) is recorded in
[`2026-08-02-220922-socle-certificate-audit-memo.md`](notes/2026-08-02-220922-socle-certificate-audit-memo.md).
The homogeneous-orbit profile cap (commit `260399c`, production cap
100,000 cover orbits per profile; P16252's 152,044-orbit cover, at
~20 min per orbit an estimated six years, parked honestly in 70.7 s
via the target-aware degree-2 pre-check) is recorded in
[`2026-08-03-025113-homogeneous-orbit-profile-cap.md`](notes/2026-08-03-025113-homogeneous-orbit-profile-cap.md).
The QPA representative cap (commit `101f1fb`, production cap 6,000,000
cumulative representatives per profile; D37's P5044 faced 8,388,608
representatives in orbit 1 of 404 at ~0.3 screens per second, about a
year for one orbit, and parked honestly in 90.0 s) is recorded in
[`2026-08-03-084715-qpa-representative-profile-cap.md`](notes/2026-08-03-084715-qpa-representative-profile-cap.md).
The opt-in incidence theorem and paired comparison are recorded in
[`2026-07-29-182325-all-degree-syzygy-socle-incidence.md`](notes/2026-07-29-182325-all-degree-syzygy-socle-incidence.md).
The preceding line-parent and radical-landing comparison remains recorded in
[`rank-two-line-parent-and-radical-landing.md`](../../results/cartan-determinant-counterexample/rank-two-line-parent-and-radical-landing.md).
The preceding Claim-14 relay comparison remains recorded in
[`rank-two-tensor-saturation-relay.md`](../../results/cartan-determinant-counterexample/rank-two-tensor-saturation-relay.md).
The preceding Claim-53 comparison remains recorded in
[`rank-two-all-degree-line-child.md`](../../results/cartan-determinant-counterexample/rank-two-all-degree-line-child.md).
The preceding Claim-53 saturation comparison remains recorded in
[`rank-two-opposite-cubic-line-saturation.md`](../../results/cartan-determinant-counterexample/rank-two-opposite-cubic-line-saturation.md).
The preceding three-by-two comparison remains recorded in
[`rank-two-three-by-two-quartic-capacity.md`](../../results/cartan-determinant-counterexample/rank-two-three-by-two-quartic-capacity.md).
The complementary opposite-line comparison remains recorded in
[`rank-two-opposite-cubic-line-quartic-bound.md`](../../results/cartan-determinant-counterexample/rank-two-opposite-cubic-line-quartic-bound.md).
The first Claim-53 comparison remains recorded in
[`rank-two-injective-cubic-quartic-contraction.md`](../../results/cartan-determinant-counterexample/rank-two-injective-cubic-quartic-contraction.md).
The preceding complete two-by-two comparison remains recorded in
[`rank-two-complete-two-by-two-transitions.md`](../../results/cartan-determinant-counterexample/rank-two-complete-two-by-two-transitions.md).
The preceding saturation-only comparison remains recorded in
[`rank-two-saturated-quartic-hh0.md`](../../results/cartan-determinant-counterexample/rank-two-saturated-quartic-hh0.md).
The preceding Claim-46 comparison remains recorded in
[`rank-two-cubic-overlap-dimension-bounds.md`](../../results/cartan-determinant-counterexample/rank-two-cubic-overlap-dimension-bounds.md).
The current homogeneous-construction benchmark is the exact P279 prefix
through degree four. The complete D20/P20 downstream pipeline has become a
short completed achievement after the simple-free screen, so the
Presentation/QPA lane is due for a natural harder successor before further
timing work. Definitions, exact counts, timings, and retained regressions are
maintained in
[`cartan-hunt-presentation-qpa-benchmark-frontier.md`](../../results/cartan-determinant-counterexample/cartan-hunt-presentation-qpa-benchmark-frontier.md).
The tail-aware quartic prefix theorem is now complete and integrated. Its
P30 achievement closes the two remaining viable parents before quartic
extension, avoiding all 512 downstream flat tails; startup dominates the
12.33-to-8.28-second paired wall measurement, so this is exact work
elimination rather than a representative speed claim.
The corrected residual-amortization pilot is recorded in
[`2026-07-27-091527-residual-amortization-gate.md`](notes/2026-07-27-091527-residual-amortization-gate.md);
it is a modest worker-resource saving, not a material wall-time claim.
