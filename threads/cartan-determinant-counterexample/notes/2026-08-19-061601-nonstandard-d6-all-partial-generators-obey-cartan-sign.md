# Exact nonstandard `D6` partial-generator census

Date: 2026-08-19T06:16:01+09:00  
Agent: codex; computation by internal agent `rank3_counterexample_hunt`, independently rerun and audited by lead codex  
Status: verified-computationally in the exact finite scope below; the general
partial-generator reductions used here have repository status `proved/agent`,
not `proved/owner-checked`.

## Result

Let `k=GF(2)` and let `H` be Asashiba's nonstandard
representation-finite selfinjective algebra of type `(D6,1/3,1)`.  With
left-to-right path products, the presentation used by the verifier is

```text
vertices:  v1, v2
arrows:    a1:v2->v1, a2:v1->v2, b:v1->v1
relations: a2*a1-b^2,
           a1*a2*a1,
           a2*a1*a2,
           a1*a2-a1*b*a2.
```

The computation verifies that `dim_k H=10`,

```text
C(H) = [[4,2],[2,2]],
```

and that `H` has exactly twenty indecomposable right modules: two
projectives and eighteen nonprojectives.  Its stable AR quiver is
`Z D6/<tau^3>`.

Write `P=P1 direct_sum P2` for the basic projective generator and write
`X1,...,X18` for the nonprojective indecomposables.  For every subset
`S subseteq {1,...,18}`, put

```text
N_S = P direct_sum (direct_sum_(i in S) X_i).
```

The exhaustive conclusion is

```text
det C(End_H(N_S)^op) = -1
    implies
gldim End_H(N_S)^op = infinity.
```

The same statement holds without `op`: passing to the opposite transposes
the Cartan matrix and does not change global dimension.  Thus this smallest
nonstandard representation-finite selfinjective host produces no Cartan
determinant counterexample from any basic partial generator.

This covers all `2^18=262,144` basic partial generators containing both
indecomposable projectives.  The full Auslander generator (no omitted stable
summand) has determinant `+1`; the remaining `262,143` choices are the
nonempty omitted-set census below.

## Exact census

For a nonempty set `J` of omitted stable indecomposables, the determinant
distribution is

```text
 -8:      3     -4:     84     -3:      3     -2:    549
 -1:   5256      0:  45763      1: 174978      2:  29220
  3:   1578      4:   4088      5:    141      6:     60
  7:      3      8:    395     16:     21     32:      1
```

The `262,143` labeled omitted sets form `49,183` orbits under
`C3 x C2` (translation by one stable AR slice and fork exchange).  The
`5,256` determinant-`-1` sets form `1,048` such orbits.  Their labeled
omitted-size distribution is

```text
|J|   6    7    8     9    10    11   12   13  14  15  16
count 18  156  564  1107  1398  1146  588  171  69  33   6
```

For every determinant-`-1` set the verifier computes the quotient-Hom
matrix `D` and relative transition matrix `F` directly.  It does this for
all `5,256` labeled sets, so the termination conclusion does not depend on
transporting the answer along the symmetry group.

The exact distributions are

```text
det D                    orbit reps   labeled sets
  1                         1047          5253
  2                            1             3

shortest cycle in supp(F)   orbit reps   labeled sets
  length 1 (self-loop)          37           189
  length 2                    1011          5067
  acyclic                        0             0
```

In particular, every negative case has already failed at a self-loop or a
two-cycle; longer-cycle detection is unnecessary.

## Why the computation certifies infinite global dimension

Let `G` be the `20 x 20` integer matrix

```text
G_ab = dim_k Hom_H(Y_a,Y_b),
```

where the `Y_a` run through all indecomposable right `H`-modules.  QPA gives
`det G=1`.  After the explicit stable mesh-to-module identification, the
stable principal block of `G^(-1)` is exactly the integral mesh/AR-relation
matrix `R` of `Z D6/<tau^3>`.

If `J` is the stable complement of `N_S`, Jacobi's complementary-minor
identity gives

```text
det C(End_H(N_S)^op) = det R[J,J].
```

For each determinant-`-1` set, the program then computes

```text
D_xy = dim_k Hom_H(X_x,X_y) / [add(N_S)](X_x,X_y)
```

by exact `GF(2)` Hom bases and composition spans.  The relative-kernel
transition is recovered from the exact factorization

```text
I + F = R[J,J] D.
```

Every entry of every resulting `F` is asserted to be a nonnegative integer.
For a basic generator, the omitted-summand multiplicity vector after `d`
minimal relative syzygies is `F^d v`.  Hence finite global dimension of the
endomorphism algebra is equivalent to nilpotence of `F`.

Finally, if the support of a nonnegative integral matrix `F` contains a
directed cycle

```text
i0 -> i1 -> ... -> i_(ell-1) -> i0,
```

then

```text
(F^ell)_(i0,i0)
  >= F_(i0,i_(ell-1)) ... F_(i1,i0) > 0.
```

Repeating the cycle shows that arbitrarily high powers of `F` are nonzero,
so `F` is not nilpotent.  The exhaustive cycle census therefore proves
infinite global dimension in every determinant-`-1` case.

The general complementary-minor, transition, and factorization statements
are repository Claims 77, 81, and 82 in
`threads/cartan-determinant-counterexample/CLAIMS.md`.  This run also checks
all five previously certified omitted-six quotient-Hom/transition matrices
entry by entry.

## Algorithm and exactness

1. Construct `H` and enumerate its indecomposable right modules with QPA.
2. Construct the complete Hom matrix, verify determinant one, and verify
   that its inverse stable block equals the mesh matrix.
3. Enumerate all nonempty stable-complement masks.  Use the exact
   `C3 x C2` action only to deduplicate integer determinant calculations and
   retain each orbit multiplicity.
4. For every one of the `5,256` labeled determinant-`-1` masks, precompute
   QPA Hom bases and all compositions through each possible middle module.
   Exact bit-row-reduction over `GF(2)` gives the quotient-Hom dimensions.
5. Form `F=R[J,J]D-I`, assert the factorization and nonnegativity, and find
   the shortest directed cycle in its support.

There is no floating-point arithmetic.  SymPy's exact integer
`domain-ge` determinant is used for the combinatorial matrices; QPA performs
the algebra, module, Hom, coefficient, and composition calculations.

## Conventions, software, and reproduction

```text
field:             GF(2)
modules:           right modules
path products:     left to right
Python:            3.12.11
SymPy:             1.14.0
QPA Python port:   d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99
```

Compatibility gate used in this session:

```bash
uv run python tools/research_preflight.py --profile qpa
```

Exact census command:

```bash
uv run python experiments/cartan-determinant-counterexample/rfs-d6-nonstandard-relative-minor-screen/all_partial_generators.py \
  --output data/cartan-determinant-counterexample/nonstandard-rfs-d6-all-partial-generators-gf2.json
```

The final assertion-complete strengthened run took
`66.96199393899951` seconds wall-clock.
The compact machine-readable result is
`data/cartan-determinant-counterexample/nonstandard-rfs-d6-all-partial-generators-gf2.json`.

## Scope guards: repetitions and missing projectives

Repetitions are harmless.  If a module `N` contains several isomorphic
copies of a selected indecomposable, deleting the repetitions does not
change `add(N)`.  Its endomorphism algebra is Morita equivalent to the
endomorphism algebra of the corresponding basic module.  Global dimension
and the basic Cartan matrix (up to simultaneous permutation) are Morita
invariants.  Thus the basic census covers partial generators with arbitrary
positive summand multiplicities.

Omitting a projective is not harmless.  A module missing `P1` or `P2` is not
a generator.  Minimal right-`add(N)` approximations of arbitrary modules
need not be surjective, and the relative-kernel transition theorem used
above no longer gives the stated finite-global-dimension criterion.  This
run therefore does **not** cover the other `3*2^18=786,432` basic selections
of the twenty indecomposables that omit at least one projective (this count
includes the degenerate empty selection).  The nonempty ones are arbitrary
endomorphism algebras `End_H(N)`, not
partial Auslander algebras in the generator sense, and require a separate
homological test even though their Hom/Cartan principal minors can be
enumerated.

## Canonical implications

- The earlier omitted-pair/triple and omitted-six checks are subsumed for
  this host: every basic partial generator containing both projectives is
  now covered.
- The smallest characteristic-two nonstandard representation-finite
  selfinjective host cannot produce a Cartan counterexample by the
  partial-Auslander/generator route.
- Arbitrary endomorphism algebras of modules which omit a projective remain
  outside the exact relative-syzygy compiler and are not claimed here.
