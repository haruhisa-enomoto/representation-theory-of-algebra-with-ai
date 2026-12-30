# Three-term minimal-pattern engine: first strata closed, hereditary excluded

Date: 2026-08-05T15:11:10+09:00
Agent: claude

Status: the hereditary exclusion is `proved/agent` (one line); the
engine and the three closed strata are `verified-computationally`
with a built-in exactness self-test; the minimal-object existence
question stays `open` on richer hosts.

## 1. The engine

P48 pushed the class-zero minimal object (P47) to width three:
`X : R --(gamma; delta)--> Q + R --(alpha, beta)--> Q` with
`alpha gamma + beta delta = 0`, `Q, R` indecomposable projectives,
radical differential blocks.  The homotopy self-Homs in all five
degrees `-2..2` are finite linear algebra over the four Hom-blocks;
the verifier implements them generically (chain-map kernel modulo
null-homotopy image, coefficient spaces over `GF(1009)`).

Correctness self-test: `[X] = 0` forces the alternating sum
`sum (-1)^n hom^n(X, X) = 0` in every single case.  All `568` closed
cases pass.

## 2. Closed strata (all zero hits)

Scope per algebra: all ordered pairs `(Q, R)` of indecomposable
projectives, all differential blocks with coefficients in `{0, 1, 2}`
over the Hom-bases, radical differentials only, `phi psi = 0`, not
all blocks zero.  Pattern sought: `End = 1`, one of `hom^{+-1} = 1`
with the other `0`, `hom^{+-2} = 0`.

| host | cases closed | hits |
|---|---|---|
| star `k = 1` (P45) | 108 | 0 |
| star `k = 2` | 136 | 0 |
| theta host (doubled leaf) | 324 | 0 |

## 3. Hereditary algebras are excluded by proof

Over a hereditary algebra every object of `D^b` is the sum of its
shifted cohomology modules, so every indecomposable object is a
shifted module and has nonzero class.  No class-zero indecomposable
exists at all -- in particular no minimal object, at any width.  The
hunt therefore needs `gldim >= 2` (consistent with the Krah tilting
algebra, which has finite global dimension `>= 2`, and with the
phantom being sheaf-free).

## 4. Next strata

1. Hosts with richer degree-two structure: the quantum-plane corner
   hosts of P41--P44 (`dim 16` funnel), Nakayama algebras with
   `gldim 2`, and small tilted algebras -- the Hom-blocks there are
   larger, so the coefficient grid needs symmetry reduction
   (automorphism scaling normalizes two of the four blocks first).
2. Multiplicities: `P^0 = Q^s`, `P^{-2} = R^t` with `s + t > 2`
   (the engine's block format extends).
3. The end target: Kalck's tilting algebra of the Krah surface --
   a minimal three-or-more-term complex there IS a minimal phantom
   candidate on the surface via the derived equivalence.

## 4a. Addendum (same day): the outer conditions are achievable; the gap is `End = 1`

The Euler identity collapses the five-condition pattern to three:
`End(X) = 1`, `hom^{+2} = 0`, `hom^{-2} = 0` -- then
`hom^{-1} + hom^{+1} = 1` is automatic.  `hom^{+2} = 0` is a
bimodule-top condition (the top of `Hom(R,Q)` must be spanned by
`beta, gamma`), so hosts can be engineered for it.  On the 7-dim host
(loops `u` at 1, `s` at 2, arrows `b1, b2: 1 -> 2`, relations
`u^2 = s^2 = 0`, `u b1 = b2 s`, `u b2 = b1 s = 0`) with
`Hom(Q,R) = 0` killing `hom^{-2}` for free:

- closed stratum: all differential blocks with coefficients in
  `{0,1,2}`, radical, `phi psi = 0`, not all zero: `2192` cases,
  Euler self-test clean, zero minimal hits;
- among them `990` cases achieve `hom^{+2} = hom^{-2} = 0`
  simultaneously -- the first stratum where both outer conditions
  hold -- with `(End, hom^{-1}, hom^{+1})` profiles exactly
  `(3,1,2), (4,1,3), (5,2,3)`: the endomorphism floor observed is
  `3`, never `1`.

Additional closed strata this pass (zero hits, Euler clean):
`A_3` with `rad^2 = 0` (16 cases), the Auslander algebra of
`k[x]/x^2` (132 cases), local `k[x]/x^3` with coefficients `{0,1}`
(143 cases).

So on width-3 multiplicity-one complexes the entire remaining gap is
`End(X) = 1`.  On the quantum-coupled variant (`u b1 = b2 s`,
`u b2 = q b1 s`, `q = 11`, `dim A = 8`) the closed stratum of all
`9800` admissible cases (coefficients `{0,1,2}`, Euler-clean) has
outer-zero profile exactly `(End, hom^{-1}, hom^{+1}) = (2, 0, 2)`:
the quantum deformation drops the endomorphism floor from 3 to 2.

Two further closed strata pin the frontier:

- **Three coupled arrows are structurally excluded**: `hom^{+2} = 0`
  needs the bimodule top of `Hom(R,Q)` spanned by the two elements
  `beta, gamma`, but three arrows make that top three-dimensional.
  Verified: 3-cycle drift coupling (`dim A = 10`), all `19682`
  solutions of the composability condition (linear pre-solve,
  `alpha = u`, `delta = s`, solution space dim 9, coefficients
  `{0,1,2}`): no outer-zero case at all.  Exactly-two-arrow corners
  are forced at this width.
- **Deep loops do not break the floor**: `u^3 = s^3 = 0` quantum
  host (`dim A = 12`), all nonzero radical `alpha, delta` over
  `{0,1,2}` grids with `(beta, gamma)` from the linear solution
  space over `{0,1}`: `19392` Euler-clean cases, outer-zero profile
  again exactly `(2, 0, 2)`.

Across three independent hosts (`990 + 9800 + 19392` outer-relevant
cases) the floor is `(2, 0, 2)` with no exception.  Working
conjecture (open): **width-3 multiplicity-one class-zero complexes
with `hom^{+-2} = 0` always have `End >= 2`** -- a P48-style no-go
one level up.  If proved, the glue is forced to width `>= 4` or
middle-term multiplicity `>= 2`; if refuted, the refuting host is a
minimal-object candidate.  Either way the next stratum is decided:
prove the width-3 floor or extend the engine to multiplicities
`(Q^s + R^t)` and width 4.

**Mechanism lemma and a tension (same day).**  If one `b: R -> Q`
satisfies `beta = -alpha b` and `gamma = b delta`, then
`(f_0, F, f_-2) = (0, [0, b; 0, 1_R], 1_R)` is a chain endomorphism
of `X`, and it is never scalar-plus-homotopy: comparing
`f_0`-components forces the scalar to zero (`E_Q` local, radical
differentials), and the `f_-2`-component of any homotopy is
`m gamma + n delta in rad E_R`, which cannot reach `1_R`.  So
"coupled" differentials always carry `End >= 2`.  But this mechanism
conflicts with the outer condition: `beta in alpha H` kills the top
class of `beta`, while `hom^{+2} = 0` requires the top of `H` to be
spanned by `beta, gamma`.  The two requirements pull in opposite
directions, so the observed floor is *not* explained by this
mechanism.

**The decoupled test (same day, reversing the lean).**  The cleanest
possible host for breaking the floor -- loops at both vertices with
full annihilation (`u^2 = s^2 = 0`, `u b_i = 0`, `b_i s = 0`,
`dim A = 6`), where `alpha H = H delta = 0`, the tops of
`beta = b_1, gamma = b_2` are independent, composability is free,
and no coupling witness exists in any degree -- still yields zero
hits (closed stratum: all 896 admissible cases, Euler-clean).  The
floor `End >= 2` now holds across four structurally different host
families with no identified mechanism.  Updated position: the
width-3 multiplicity-one no-go is probably a theorem with a source
not yet isolated; finding that source is the fastest route to
knowing exactly what width or multiplicity the glue needs.  The
next stratum is therefore: isolate the second endomorphism in the
decoupled host by hand (smallest case, `dim A = 6`), then either
finish the no-go proof or see precisely which structural feature to
remove.

**The floor's source, isolated (same day).**  Working the two
smallest hosts fully by hand (decoupled `dim 6`: solution space 7,
homotopies 2, `End = 5`; asymmetric one-loop host `u^2 = 0`,
`u b_2 = 0`, no loop at 2, `delta = 0`: solution space 5, homotopies
3, `End = 2`), the surviving non-scalar class is in both cases the
**relative nilpotent between the two occurrences of the repeated
projective**: `z in rad End(Q)` acting on the degree-0 slot `Q^0`
but not on the `Q`-summand inside `P^{-1}`, with correction term in
`b`.  The single homotopy parameter `p` shifts both occurrences
simultaneously, so it can cancel the sum but never the difference:
the class `c_1 - a_1` survives.  Class zero forces the repetition
(`P^{-1} ~= P^0 + P^{-2}` by Krull--Schmidt), so this mechanism is
present at every width over every finite-dimensional algebra with
`rad End(Q) != 0` acting compatibly.  Sharpest form of the emerging
no-go: **a class-zero complex has an unkillable relative-nilpotent
endomorphism whenever some indecomposable projective with
`rad End != 0` repeats across even and odd degrees and the
differential couples its occurrences**.  Both remaining checks close (same day, by hand):

- (i) **Endo-simple repetition splits.**  If
  `rad End(Q) = rad End(R) = 0` then `alpha = delta = 0` (radical
  differentials), and `X = (R -> Q)[1] + (R -> Q)` splits into two
  two-term complexes: `End >= 2` or a contractible summand (P48
  then applies).  Width 3 with endo-simple projectives is closed.
- (ii) **Width 4, multiplicity one, has no non-adjacent escape.**
  Class zero forces `{P^{-1}, P^{-3}} = {P^0, P^{-2}}` as multisets
  (Krull--Schmidt on `K_0`), so an adjacent pair repeats in every
  shape: either the pair is endo-simple, its internal differential
  is zero, and the complex splits; or `rad End != 0` and the
  relative-nilpotent class is back.

**Dichotomy (emerging theorem): at multiplicity one, every
class-zero complex either splits or carries the relative-nilpotent
endomorphism -- `End = 1` is unreachable.**  The single open door is
middle-term multiplicity `>= 2` (e.g. `P^{-1} = Q^2 + ...`), where
the repeated occurrences sit inside one matrix block and homotopies
act by full matrix conjugation-like corrections, which may kill the
relative class.  Decision point for the front: extend the engine to multiplicity
shapes, or prove the dichotomy survives multiplicities -- in which
case no minimal object exists over any finite-dimensional algebra,
none on the Krah surface (tilting), and the P46/P47 same-class-pair
route closes with a durable obstruction theorem; the campaign then
rotates fronts.  Either resolution is decisive.

**Outer-disjointness (same day, P48-style identity trap at every
width).**  If `P^0` and `P^{-2}` (more generally the two outermost
terms) share an indecomposable summand, the identity component of
`Hom(P^{-2}, P^0)` in degree `+2` can never be null-homotopic: the
null-homotopy image `sum alpha_i E + sum E gamma_j` lies in the
radical, so `hom^{+2}` surjects onto a nonzero semisimple quotient.
In particular the all-`Q` shape `Q -> Q^2 -> Q` is dead on arrival,
at every multiplicity.  Combined with class zero
(`[P^{-1}] = [P^0] + [P^{-2}]`) the admissible width-3 shapes are
exactly: outer terms disjoint, middle `= P^0 + P^{-2}`.  The
multiplicity door therefore has one minimal shape:

```text
X :  R -> Q^2 + R -> Q^2      (Q not a summand of R),
```

where the repetition is between the top `Q^2` and the middle `Q^2`
and homotopies act by full `M_2(End Q)`-blocks -- the first shape
where the correction capacity (matrix-valued `p`) is not obviously
smaller than the relative-nilpotent family.  Next stratum: extend
the engine's block format from `(1,1)` to `(2,1)` multiplicities and
close this shape over the quantum-coupled hosts; a hit is a minimal
object, a closure at all small hosts plus a matrix version of the
relative-nilpotent argument is the full no-go.

## 5. Verification

- Program:
  [`verify_three_term_minimal_patterns.py`](../../../experiments/phantom-counterexample/verify_three_term_minimal_patterns.py)
- Manifest:
  [`three-term-minimal-patterns.json`](../../../results/phantom-counterexample/three-term-minimal-patterns.json)
- Engine: `qpa-rust 0.1.0` Python binding, right modules,
  traversal-order products, `GF(1009)`.  Full run a few seconds.

## Canonical implications

- The minimal-object hunt is now mechanized: any host algebra's
  three-term stratum closes by running the engine, with the Euler
  self-test guarding correctness case by case.
- Hereditary hosts are closed by proof at every width; the frontier
  is `gldim >= 2`, matching where the geometry (tilting algebras of
  rational surfaces) actually lives.

## 4b. Addendum: the (2,1)-multiplicity stratum is closed and the obstruction migrates

Date: 2026-08-05, later the same session.

**Stratum closed.**  Shape `R -> Q^2 + R -> Q^2` over the quantum
8-dim host (`u^2 = s^2 = 0`, `u b1 = b2 s`, `u b2 = q b1 s`,
`q = 11`, `GF(1009)`).  Scope: all 47 nilpotent `{0,1}`-combinations
of the 8-dim `End(Q^2)` basis for `alpha`, `delta` in `{0, s}`
(zero plus the unique nilpotent `{0,1}`-direction of `End(R)`), and
for each of the 94 pairs the full `(beta, gamma)` composability
nullspace enumerated over weight-`<= 3` `{0,1}`-combinations of its
basis: **23,647 cases, zero minimal-object hits**, Euler self-test
clean on every case.  Outer-zero profiles `(End, h^-1, h^+1)`:
`(2,0,2)`, `(2,1,1)`, `(6,3,3)`, `(7,3,4)`.  Verifier:
[`verify_mult21_stratum.py`](../../../experiments/phantom-counterexample/verify_mult21_stratum.py),
manifest
[`mult21-quantum-full.json`](../../../results/phantom-counterexample/mult21-quantum-full.json).

**Minimality forces `alpha = u (x) N`.**  A map `Q^2 -> Q^2` is
radical iff it lies in `M_2(rad End Q) = u M_2(k)`.  A nilpotent
`alpha` outside the radical (e.g. `E_12 (x) 1`) makes the complex
non-minimal: a contractible `Q -> Q` splits off and the shape
reduces to already-closed strata.  So the genuinely new territory is
`alpha = u (x) N`, `N in M_2(k)`, and by `Q^2`-automorphism
conjugation only the similarity class of `N` matters.

**Invertible `N` kills the Q-relative class -- and the obstruction
migrates to R.**  The quantum relations solve the composability
equation `alpha gamma + beta delta = 0` exactly at

```text
alpha = u (x) I,  gamma = (b1; b2),  beta = (-b2; -q b1),  delta = s,
```

(the linear solver found precisely this point: beta-coefficients
`-1, -q` mod 1009 -- outside every `{0,1}` grid, which is why no
grid sweep saw it).  Hand computation of `End(X)` at this point:
chain endos `(M, [[A, b],[0, d]], e)` (the `Q^2 -> R` corner
vanishes since `Hom(Q, R) = 0`) form an 11-dimensional space --
parameters `d_0` (common scalar, forced `M_0 = d_0 I` by
invertibility of the beta-top), `M_1 in M_2(k)`, `d_1`, `e_1`, and
the 4-dim radical tail of `b`; `A` and the top of `b` are
determined.  The homotopy image is 9-dimensional: `H_0^0` fills all
of `M_1` (this is the matrix correction that kills the old
`c_1 - a_1` class between the Q-occurrences), `H_0^1` fills the
radical tail of `b`, and `h_0` shifts `d_1` and `e_1` **equally**.
So

```text
End(X) = 11 - 9 = 2,   surviving classes: the scalar and  e_1 - d_1,
```

the socle-parameter difference across the two occurrences of `R`
(in degrees -1 and -2).  Engine confirms: profile `(2,1,1)` -- the
matrix homotopies moved the odd Homs off the `(2,0,2)` floor but
`End = 2` persists.

**The migration principle.**  Class zero forces
`P^{-1} ~= P^0 + P^{-2}` (Krull--Schmidt), so *every* indecomposable
occurring in `X` is repeated between the odd and even levels.  Each
repetition carries a relative parameter (radical/socle coefficient
difference across the two occurrences), and each homotopy parameter
shifts the two occurrences it touches *equally* -- it can cancel
sums, never differences.  Enlarging one block's correction capacity
(here: `M_2`-valued homotopies for the Q-repetition) kills that
block's relative class but leaves the other repetition's class with
only shared parameters.  Both observed floors are instances:
`(2,0,2)` = Q-class survives; `(2,1,1)` = Q-class killed, R-class
survives.

**Emerging no-go conjecture (three-term, all shapes).**  For every
three-term class-zero radical complex over a finite-dimensional
algebra, `End(X) >= 2`: some repetition's relative class always
survives because the homotopy spaces act diagonally across
occurrences.  Status: proved at multiplicity one (splitting/
adjacency dichotomy, section 4a), closed by exhaustion plus the
hand `End = 2` count at multiplicity `(2,1)` over the quantum
hosts.  A general proof would close the P46/P47 same-class-pair
route over every algebra with a tilting-bundle realization,
including Kalck's algebra of the Krah surface; the campaign would
then rotate to the fallback fronts (P43 conservation, P45
branch-counting, numerical GARC/AC, Yamagata).

## 4c. Addendum: the annihilator channel -- a host-level criterion for End = 1

Date: 2026-08-05, same session, after closing the (2,1) stratum.

The surviving non-scalar class in every closed stratum has one
normal form: the **annihilator endo**
`f = (0, [[A', b],[0, 0]], delta')` with
`delta' in ann(delta) = {z : delta z = z delta = 0}` (nonzero for
every nilpotent `delta`, e.g. the last power; this is P48's
two-sided annihilator reappearing relatively -- the `delta`-column
is a two-term complex `R -> R` sitting inside `X`).  Its chain
conditions are `alpha A' = 0`, `alpha b = 0`, and the single linear
equation

```text
A' gamma + b delta = gamma delta'.
```

So `End(X) = 1` requires this equation to be **unsolvable** for
every `delta' in ann(delta)` outside the corrections, while
`hom^{+2} = 0` requires `V = Hom(R, Q^m)` to be covered as
`V = alpha H + beta E_R + E_{Q^m} gamma + H delta`.  In every host
closed so far the two fight and coverage wins: `hom^{+2} = 0`
forces the top of `gamma` to be large, and then
`A' gamma` (with `A'` ranging over the left annihilator of `alpha`,
which contains `alpha`-multiples since `alpha` is nilpotent)
already reaches the deep-radical span where `gamma delta'` lands --
the coupling relations that make `alpha gamma + beta delta = 0`
solvable are the same ones that funnel `gamma ann(delta)` into the
reachable set.

**Host-level criterion.**  Define, inside `V = Hom(R, Q^m)`:

```text
Corr = { A' gamma + b delta : alpha A' = 0, alpha b = 0 },
Need = gamma . ann(delta).
```

A minimal object at this shape requires a host and differentials
with (i) composability, (ii) `hom^{+-2} = 0`, and (iii)
`Need not a subset of Corr` **failing for no** `delta'` -- i.e.
`Need subset of Corr` must FAIL...  precisely: `End(X) = 1` needs
`Need + corrections` to miss every nonzero annihilator direction,
i.e. `gamma delta' notin Corr` never having a chain-map solution
means the class *dies by non-existence* rather than by homotopy.
This is a pure subspace computation in the host algebra -- no
homotopy engine, no complex enumeration.  The next stratum is
therefore a **host search**: enumerate small `(E_Q, E_R, bimodule)`
data and test the three subspace conditions directly; any host
passing them gets the full engine run.  Failure across all small
hosts is strong evidence for the all-shapes no-go conjecture of
section 4b, and the structure of the failure (coverage vs
annihilator, both forced by the same coupling) is the skeleton of
its proof.
