# Gendo-quantum strata record and the directed wall

Date: 2026-07-22T01:01:44+09:00
Agent: claude

Host throughout: `A = End_Λ(Λ ⊕ S)` for `Λ = k<x,y>/(x^2, y^2, xy + q yx)`
over `GF(13)` with `q = 3` of multiplicative order 3 (chosen so that
`±q^Z` has index 2 in the unit group: two cosets, hence potential
"parallel" transfer families).  `A` is 7-dimensional with two simples and
one indecomposable projective-injective, so by claim 8 a self-orthogonal
pair of non-projective modules over `A` refutes the boundedness
conjecture.  Program:
`experiments/boundedness-counterexample-claude/gendo-dimvec-strata-python-qpa.py`
(structured normal-form solving; validated against the engine enumeration
on the `(2,1)` stratum and on `D <= 3`).

## Closed scopes (exact counts)

- Engine enumeration, all modules of total dimension `<= 3`: 48
  indecomposables; certified self-orthogonal: the `(1,1)` non-projective,
  the projective `(1,1)`, and two `(3,0)` non-projectives (the inflations
  of `rad Λ` and `Λ/soc`); no compatible pair of any kind beyond the
  projectives.  Identical structure at `GF(7), q = 2` (order 3, but
  `±q^Z` covers all units there); the `GF(7)` host is engine-closed
  through total dimension 4 (85 indecomposables, certified set unchanged
  from dimension 3, no witness pair).
- Stratum `(2,1)`: 28 indecomposable isomorphism classes, 0 certified.
  This refutes the second-coset hypothesis at this host: no `(2,1)`
  module whatsoever is all-degree self-orthogonal, regardless of coset.
- Stratum `(3,1)`: 30 classes, 0 certified.
- Stratum `(2,2)`: 14 classes, 0 certified.
- Stratum `(1,2)`: no indecomposables.

## Partial scopes (honest accounting)

- Stratum `(4,1)`: the cells with the first loop acting as zero are
  closed (0 indecomposable classes there); the loop-rank-1 and
  loop-rank-2 cells were skipped (kernel spans `13^11`, `13^8` exceed the
  cap) and contain at least `P_1`.  Not closed.
- Stratum `(3,2)`: the both-loops-zero cell is closed by theory (such
  modules live over the radical-square-zero two-cycle quotient, whose
  indecomposables have total dimension `<= 2`); the remaining cells were
  stopped at an hours-scale estimate.  Not closed.
- The right architecture for closing them, recorded for continuation: a
  `(M_1, M_2)`-pair is exactly a `Λ_q`-module structure on the `v1`-space,
  so strata should iterate over the (tame) `Λ_q`-module classification
  and solve only the coupling linearly; this needs a verified list of
  `Λ_q`-indecomposables per dimension (engine enumeration at base 13 is
  too slow; the hand list is error-prone at dimension 4 — strings beyond
  bands exist), or stabilizer-normalized cell enumeration.

## The directed wall

Across every host probed (both orders of `q`, four generators, three
primes), the certified self-orthogonal non-projectives form a strictly
one-directional `Ext^1`-pattern — identical matrices at `GF(13)` and
`GF(7)`:

```text
            W(1,1)  P(1,1)  W(3,0)a  W(3,0)b
W(1,1)        -       2       3        1
P(1,1)        0       -       0        0
W(3,0)a       0       1       -        0
W(3,0)b       0       3       4        -
```

Every failure of a witness pair is a one-way `Ext^1`; every zero has a
nonzero mirror.  This is exceptional-sequence directedness.  The open
theory question, now the campaign's pivot: is there a structural theorem
forcing self-orthogonal non-projectives over gendo-symmetric (dominant
dimension 2) algebras into a directed order — for instance through the
double-centralizer property and the fully faithful embedding into
`mod Λ`, where mutual orthogonality would contradict a linkage in the
stable category?  A proof would close the claim-8 route for all
gendo-symmetric hosts and redirect the hunt; a failed proof will expose
exactly which configuration evades directedness.

## Addendum (2026-07-22T01:06): the wall mechanism, machine-verified

The tau-structure of the certified modules resolves the wall completely at
this host.  The two certified `(3,0)`-modules are exactly `tau(S_2)` and
`tau^{-1}(S_2)` — one Auslander-Reiten step on either side of the simple
at the non-dominant vertex — and the numerical Auslander-Reiten formula
`Ext^1(X,Y) = dim stab-Hom(Y, tau X)` reproduces every entry of the
Ext-matrix.  Certification along the tau-orbit stops immediately after
distance 1: `tau^{+-2}(S_2)` (dimension vectors `(9,5)`) are not rigid,
and the single distance-2 pair `(tau^{-1}S_2, tau S_2)` is blocked by the
recorded `Ext^1 = 4`.  So the certified supply is precisely
`{tau S_2, tau^{-1} S_2, W(1,1)}` plus projectives, all in one
AR-neighborhood where mutual orthogonality is AR-forbidden; this host is
closed for the claim-8 route in the recorded scopes plus the tau-orbit
probe.  Host-design consequence: evasion needs a base `Λ` and generator
whose gendo keeps deeper tau-translates of the non-dominant simple rigid
(a longer rigid stretch of the orbit), or certified modules in a
different AR-component altogether.

## Second addendum (2026-07-22T01:12): tau-orbit probes across hosts

Over the rank-1-generator hosts `End(Λ ⊕ M_1)` (dimension 10) at both
`GF(13), q = 3` (order 3) and `GF(31), q = 2` (order 5), the tau-orbit of
the non-dominant simple is periodic of period 2, with the single translate
`tau S_2` (dimension vector `(2,0)`) certified and `S_2` itself rejected;
all deeper translates are isomorphic repeats, so the certified supply in
the orbit is one isomorphism class and no pair exists.  The tau-period
does not follow the parameter order; it is intrinsic to the generator
shape.  Combined with the first addendum, every probed gendo host fails
the claim-8 route in one of exactly two ways: an aperiodic orbit whose
rigid stretch stops at distance 1 (simple generator), or a period-2 orbit
with a single certified class (rank-1 generator).  The sharpened design
criterion for the next cycle: a host whose non-dominant simple has
tau-period at least 4 with two distinct certified translates at distance
at least 2, or certified modules in different AR-components.

## Third addendum (2026-07-22T01:23): post-wall cycle data

- **Parameter independence of the wall.**  The simple-generator host at
  `GF(101), q = 2` (multiplicative order 100 — the non-root-of-unity
  regime where quantum complete intersections have finite Hochschild
  cohomology and no Fg protection) shows the identical pattern: rigid
  stretch 1, `tau^{+-2}` rejected, the distance-2 pair blocked.  The wall
  is structural, not a support-variety artifact.
- **Dominant-simple orbits are barren.**  At the rank-1-generator host
  (`GF(13), q = 3`), the entire `tau`-orbit of the dominant simple `S_1`
  (`S_1`, `tau S_1`, `tau^2 S_1`, `tau^- S_1`) is rejected; the host's
  certified supply is exactly the single `tau S_2` class.
- **Three-generator base.**  Over `Λ_3 = k<x,y,z>` (quantum exterior,
  `GF(101)`, parameters `2,3,5`), the gendo host `End(Λ_3 ⊕ S)` is
  11-dimensional with the projective-injective present; the orbit of
  `S_2` is aperiodic with `tau^{-1} S_2` of dimension vector `(7,0)`
  **certified**; the `tau^{+1}`-side closure is a long bounded walk still
  running at record time, and partner probes over this host are in
  flight.  First host with a certified module whose closure landed while
  its mirror is slow — the asymmetry itself is new.
- **Projective-injective host sweep** (program
  `projinj-host-sweep-python-qpa.py`): among all 32 monomial masks on the
  loop-one quiver, exactly 4 algebras carry an indecomposable
  projective-injective without being self-injective; all are dry through
  module dimension 6 (certified non-projectives exist, no pairs).  Among
  all 256 masks on the two-loop quiver, **zero** algebras qualify.  The
  claim-8 host property is rare in monomial-mask-land, which
  retroactively explains why no previously searched family carried it.

## Fourth addendum (2026-07-22T01:41): the rad-generator host and total order

The host `End(Λ ⊕ rad Λ)` at `GF(13), q = 3` (dimension 13) has certified
supply `{S_1, tau^{-1}(S_2)}` with `tau(S_2) ≅ S_1` — the dominant simple
is itself the tau-neighbor of the non-dominant simple here, and the new
certified class has dimension vector `(5,3)`.  Both pairs are blocked,
and the diagnosis is fully one-sided: for `W = tau^{-1}(S_2)`,

```text
Ext^{1,2,3}(W, S_1) = 0,     Ext^{1,2,3}(S_1, W) = 4, 9, 18.
```

Across all five probed host shapes the certified self-orthogonal
non-projectives form a totally ordered set under Ext-flow (2-3 elements,
always tau-adjacent to the non-dominant simple).  A witness pair requires
two incomparable certified modules; every probe reduces the campaign to
producing incomparability — different AR-components, or a host breaking
the total order.  Conjecture-shaped statement worth attacking next: over
`End_Λ(Λ ⊕ M)` with `Λ` local self-injective, the certified set is always
totally ordered.  A proof closes all local-base gendo hosts; the natural
escape hatches it would leave are non-local bases and non-gendo
dominant-dimension hosts (where the projective-injective sweep found the
host property itself rare).

## Fifth addendum (2026-07-22T02:23): the local-base gendo survey is complete

Tight-cap rerun of the `Λ_3`-host zoo (syzygy type bound 60, dimension
bound 60, 38 seconds): `tau^{-1}(S_2)` certified; its mirror
`tau^{+1}(S_2)` **unresolved at the recorded bounds** (a genuinely long
syzygy walk, the certification-side analogue of the one-sided Ext
explosion at the rad-generator host); `S_1`, `rad P_1`, `cosoc P_1`,
`cosoc P_2` all rejected; the only other certified zoo member is
projective.  The `Λ_3`-host therefore has a single certified
non-projective class within bounds, like every other host.

Survey conclusion: across six host shapes — generators `S`, `M_1`,
`rad Λ`, `Λ/soc` over the two-generator base, the simple generator over
the three-generator base, at parameters of order 3, 5, and 100, in both
Fg and non-Fg regimes — the certified self-orthogonal non-projectives
are always the tau-neighbors of the non-dominant simple, always totally
ordered, never a pair.  The local-base gendo family is exhausted at
probe depth; the total-order conjecture of the fourth addendum is the
inherited frontier, with non-local bases and non-gendo
dominant-dimension hosts as the recorded escape hatches.

## Sixth addendum (2026-07-22T02:26): the chain-free loophole closes

Attempted loophole: drop the `Λ`-summand from the generator so that no
canonical `rad Λ`/`Λ/soc` chain exists, keeping a projective-injective
via a Nakayama-stable summand (`ν(M_a) = M_{q^2 a}` on rank-1 parameters,
so `M_0` and `M_infty` are ν-stable).  Machine answer: `End(M_0 ⊕ M_2)`
(6-dimensional, both cosets represented, full stable separation on the
base) has **no** projective-injective — the naive criterion
`X ∈ add(νG) ⟹ Hom(G,X) injective` fails without the generator
property.  This matches Morita-Tachikawa: over a self-injective base,
dominant dimension `>= 2` for `End(G)` forces `G` to be a generator,
i.e. the gendo situation, i.e. the chain.  Consequence: the claim-8 host
property and the total-order wall converge for endomorphism algebras of
modules over local self-injective bases; claim-8 hosts evading the chain
must come from outside this construction entirely (non-monomial
two-vertex algebras with projective-injectives, non-local bases at
higher simple counts with correspondingly larger families, or entirely
different sources of dominant dimension).

## Seventh addendum (2026-07-22T02:28): Morita-Tachikawa host over a
non-self-injective base

The general 2-simple dominant-dimension host is `End_Γ(Γ ⊕ DΓ)` for a
local non-self-injective `Γ` (Morita-Tachikawa).  First instance:
`Γ = Λ_q/soc` (3-dimensional, `GF(13), q = 3`), host of dimension 13
with the projective-injective present.  Certified non-projectives:
`tau(S_1)` of dimension vector `(3,2)` and `tau^{-1}(S_2)` of `(2,3)` —
for the first time neighbors of *different* simples, and each a
dimension-vector twin of a rejected module (`cosoc P_1` and `rad P_1`
respectively).  The pair is blocked.  The wall now spans seven host
shapes including a non-self-injective base; in every case the certified
supply is two-to-three tau-neighbor classes forming a chain.  The
non-self-injective-base family is wide open beyond this smallest
instance (every local non-self-injective `Γ` gives a host; the sibling
thread's local algebras are all candidate bases), and the blocked-pair
diagnosis per host — which direction, which degrees — is the cheap next
discriminator.

## Eighth addendum (2026-07-22T02:31): the universal blocked profile and
the certified Omega-tower

Sweep of Morita-Tachikawa hosts over nine small local bases (program
`morita-tachikawa-host-sweep-python-qpa.py`, data
`morita-tachikawa-base-sweep-gf13.json`): five bases produce hosts with
certified pairs `{tau(S_1), tau^{-1}(S_2)}`, and the blocked-pair
diagnosis is **identical in all five**:

```text
Ext^{1,2,3}(tau S_1, tau^{-1} S_2) = (6, 0, 25),
Ext^{1,2}  (tau^{-1} S_2, tau S_1) = (0, 0)  with pd(tau^{-1} S_2) = 2,
```

so one direction is fully orthogonal and the obstruction is
one-directional, base-independent, and concentrated in odd degrees with
a gap at degree 2.  Moreover the syzygy and cosyzygy shifts of
`tau(S_1)` remain certified (five certified non-projective classes on
the `Λ_q/soc`-host — the richest certified set of the campaign), but all
pairs along the Omega-tower are blocked: the (6,0,25)-profile shifts
along the tower and its degree-2 gap never covers all positive degrees.

The inherited question, now very sharp: what invariant of the
`End_Γ(Γ ⊕ DΓ)`-construction the numbers 6 and 25 compute, and whether
any base deforms the profile to zero.  Since the profile is identical
across bases of dimensions 3-5 with distinct relation types, the numbers
are structural constants of the construction, not accidents — which cuts
both ways: a proof that they are always nonzero closes the entire
two-simple dominant-dimension route (with claim 8 this would be a
substantial positive theorem toward BC on these hosts); a base breaking
the pattern wins immediately.

## Ninth addendum (2026-07-22T02:33): the Q+P+W shape

A witness over a 2-simple host with projective-injective `Q` need not be
`Q` plus a non-projective pair: `U = Q ⊕ P ⊕ W` with `P` the non-injective
projective requires only the one-directional condition
`Ext^{>0}(W, P) = 0` for a certified `W`.  This shape was untested in all
earlier sweeps.  Machine answer at three Morita-Tachikawa hosts: every
certified `W` (tau-neighbors and the certified syzygy shift) has
`Ext^{>0}(W, P) != 0`; the shape is blocked here.  All future host
sweeps must test both shapes; with this, witness-shape coverage over
2-simple hosts with one projective-injective is complete: pairs of
non-projectives, and `W` against the non-injective projective.

## Tenth addendum (2026-07-22T02:35): the profile law across characteristics

The widened base catalog (twelve-plus bases including commutative
non-Gorenstein rings — merging the `m^4` axis into this family — and
chain-type bases `x^4`-truncations, `x^3,y^3`) was swept at `GF(2)` and
`GF(13)`.  Every base whose host certifies the tau-neighbor pair gives
the identical blocked profile

```text
Ext^{1,2,3}(tau S_1, tau^{-1} S_2) = (6, 0, 25),
Ext^{1,2}  (tau^{-1} S_2, tau S_1) = (0, 0),  pd = 2,
```

across characteristics, base dimensions 3-5, and commutative, monomial,
quantum, and deformed relation types (data:
`morita-tachikawa-base-sweep-gf2.json`, `-sweep2-gf13.json`).  Bases with
asymmetric relation patterns certify nothing at all.  The numbers 6 and
25 are characteristic-free combinatorial constants of the
`End_Γ(Γ ⊕ DΓ)` construction.  Next cycle: derive them symbolically from
one host presentation (universality means one instance suffices); a
proof that they never vanish closes the two-simple dominant-dimension
route as a theorem — and the count analysis shows 2-simple is the best
case of the whole dominant-dimension family (`ℓ`-simple bases need
`(ℓ+1)`-families), so the closure would be comprehensive — while any
construction deforming them to zero is an immediate witness.

## Eleventh addendum (2026-07-22T02:38): derivation progress on the constants

At the `Λ_q/soc`-host (presentation extracted: six arrows `a1..a6`, twelve
quadratic and four cubic relations):

- `Y = tau^{-1}(S_2)` has **projective dimension 1**, with
  `0 -> P_2 -> P_1^2 -> Y -> 0`: the certified module is the cokernel of a
  canonical embedding `P_2 -> P_1^2`.  Its full orthogonality into `X` is
  the exactness of a two-step complex — explaining the clean `(0,0)` side.
- `X = tau(S_1)` has infinite projective dimension with cover
  multiplicities `P_1^3, P_2^4, P_1^10, P_2^15, P_1^40, ...` (alternating
  vertices, exponential growth of complexity 2, syzygy dimension vectors
  `(6,7), (10,5), (20,25), (40,20), (80,100)`), yet certifies because the
  syzygy **types** stay in a finite set while multiplicities grow.
- The blocking groups are the cohomology of `Hom(P_bullet(X), Y)` with
  dimension sequence `[6, 12, 20, 45, 80]`; `Ext^1 = 6` and `Ext^3 = 25`
  are rank defects of its differentials.  The observed base-independence
  of both the multiplicity sequence and the defects means the resolution
  combinatorics of `tau(S_1)` is a constant of the construction.
- Since Morita-Tachikawa is an equivalence, there is **no free parameter
  inside** the class of 2-simple algebras of dominant dimension `>= 2`:
  the law cannot be deformed away within the class.  What remains open
  for the class is only richer certified sets at bases of dimension
  `>= 6` (the swept dim-6 bases certified nothing, but the base family
  is infinite) and shifted-profile pairs along Omega-towers.  The
  standing mathematical task: a symbolic proof of the multiplicity
  recursion and rank defects for general `Γ`, which would close the
  two-simple dominant-dimension class as a theorem.

## Twelfth addendum (2026-07-22T02:40): the monomial base family is closed

The generated catalog — all sixteen quadratic monomial masks with cubic
cutoff on two generators over `GF(2)` — was swept completely (data:
`morita-tachikawa-monomial-catalog-gf2.json`).  Exact result: seven
qualifying bases certify the tau-neighbor pair, every one blocked with
the universal profile `(6, 0, 25)` against `(0, 0)`; the remaining
bases certify nothing; the `Q+P+W` shape was additionally tested at the
certifying hosts and fails everywhere (`Ext^{>0}(W, P) != 0` for every
certified `W` against the non-injective projective).  Together with the
hand catalogs at `GF(2)` and `GF(13)`, the two-generator monomial and
small-deformation Morita-Tachikawa base family is closed at cubic
cutoff: no witness of either shape exists over any of its hosts, and
the obstruction is one universal, characteristic-free profile whose
symbolic derivation is the campaign's standing task.

## Thirteenth addendum (2026-07-22T04:00): the constants as Hom-dimensions

Derivation dossier at the smallest base (`Γ` the three-dimensional
radical-square-zero two-generator local algebra):

- Resolutions in cover multiplicities: `X = tau(S_1)` has covers
  `P_1^3, P_2^4, P_1^10, P_2^15, ...`; `Y = tau^{-1}(S_2)` has
  `0 -> P_2 -> P_1^2 -> Y -> 0`.
- `Hom(X, Y) = 0`, `Hom(Y, X) = 4`.
- **Key identification**: by the Auslander-Reiten formula,
  `Ext^1(X, Y) ≅ D Hom-bar(tau^{-} Y, X)`, and the machine gives
  `dim Hom(tau^{-2} S_2, tau S_1) = 6` with **zero** maps factoring
  through projectives.  So the first constant is a plain Hom-space
  dimension between two canonical tau-translates:

  ```text
  6 = dim Hom_A(tau^{-2} S_2, tau S_1).
  ```

  The `Ext^3`-constant reduces similarly through the syzygy shift
  (`Ext^3(X,Y) = Ext^1(Omega^2 X, Y)` with `Omega^2 X` again of
  tau-neighbor type).

The dichotomy of the tenth addendum is thereby posed as one lemma:
**over which 2-simple Morita-Tachikawa hosts, if any, does
`Hom(tau^{-2} S_2, tau S_1)` vanish?**  Nonvanishing at all hosts closes
the two-simple dominant-dimension class positively; a vanishing host
reopens it toward a witness.  This is the recorded entry point of the
next arc.

## Fourteenth addendum (2026-07-22T04:02): the lemma scan

Scanning `dim Hom(tau^{-2} S_2, tau S_1)` across bases:

```text
two-generator bases (dims 3, 4, 4, 4, 5, 5, 5):
    total Hom = 2 * dim Γ,  projective-factoring = 2 * (dim Γ - 3),
    stable part = 6 in every case;
three-generator radical-square-zero base (dim 4, host dim 21):
    stable part = 144, no projective factoring.
```

The two-generator constancy of the profile is a low-complexity feature
of `g = 2`; the invariant content is **nonvanishing**, which held in
every instance probed all session (values 6 and 144, never 0).  The
next arc's proof target is structural nonvanishing: exhibit a canonical
nonzero map `tau^{-2} S_2 -> tau S_1` from the `End(Γ ⊕ DΓ)`
construction itself, which would close the two-simple
dominant-dimension class positively; the refutation direction requires
a base making this canonical Hom-space vanish, which no probe supports.

## Canonical implications

- The `GF(13)/GF(7)` order-3 gendo hosts carry no witness pair through
  the recorded scopes; the second-coset separation hypothesis is dead at
  small dimensions.
- Next moves recorded in the ledger: the directedness question above;
  closing `(4,1)/(3,2)` via the `Λ_q`-classification architecture; the
  five-coset `GF(31)` host once cells can be closed by normalization
  rather than raw spans.
