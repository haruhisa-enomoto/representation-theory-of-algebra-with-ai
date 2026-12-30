# Residual core laws and absorption counterexamples

Date: 2026-07-10

## Exact status

For quotient-closed C and submodule-closed D, put

```text
P(C) = nabla(partial(C)),
Q(D) = partial(nabla(D)).
```

The length-three absorption identities are false:

```text
partial(P(C)) = partial(C),
nabla(Q(D)) = nabla(D).
```

The smallest explicit witness found is the five-indecomposable cyclic
Nakayama algebra

```text
A = k(1 -a-> 2 -b-> 1)/(ab).
```

For `C=add(S_1,S_2)`, exact QPA gives

```text
partial(C)       = add(S_1,S_2,M_b),
P(C)             = add(S_2),
partial(P(C))    = add(S_1,M_b).
```

The family proof is in
`agents/codex/2026-07-10-1036-residual-absorption-counterexample.md`.

## Surviving core conjecture

No counterexample is known to

```text
P(C) subset C,     P(P(C))=P(C),
Q(D) subset D,     Q(Q(D))=Q(D).
```

Thus P and Q appear to be contractive, idempotent, but nonmonotone core
maps.  Monotonicity already fails in hereditary A2.

For Nakayama algebras this is now a theorem, not only evidence.  Both
deflation laws and both idempotence laws hold for every finite-dimensional
Nakayama algebra; see
`agents/codex/2026-07-10-1320-nakayama-residual-core-theorem.md`.

## Generated full enumeration

`scripts/gap/residual_bridge_generated_small.g` fully enumerates 18 small
string algebras with 7--10 indecomposables, including loops, two-cycles,
oriented triangles, branch/cycle mixtures, and quadratic/cubic relations.
It checks 888 quotient-closed and 888 submodule-closed classes.

```text
q-deflation:       18/18 algebras
s-deflation:       18/18
q-idempotence:     18/18
s-idempotence:     18/18
q-absorption:       9/18
s-absorption:       9/18
at least one absorption failure: 12/18
```

Machine output: `data/residual_bridge_generated_small.txt`.

## Cyclic Nakayama exhaustive sweep

`scripts/python/nakayama_residual_dynamics.py` uses the exact uniserial Hom
criterion and checks all admissible cyclic Kupisch series in the bounds

```text
n=2, max c_i<=10; n=3, max c_i<=7;
n=4, max c_i<=5;  n=5, max c_i<=4,
```

subject to at most 10,000 quotient classes per algebra.  Results:

```text
algebras:                    278
quotient-closed classes: 181,104
submodule-closed classes:181,104
algebras failing absorption: 256
core-law failures:              0
```

The five-object QPA witness is built into the script as a calibration.

The two deflation laws are now theorems for all Nakayama algebras, not only
computational observations.  If `R(i)=i+a_i` is the reach function of a
quotient class and `p(i)=i+c_i` the nondecreasing projective endpoint, then
`partial(C)` consists of the strict record positions of R below the cap p.  A
reject boundary is the last such record.  Reach below the module endpoint
would force a later record and contradict maximality, so the reject lies in C.
Duality proves the submodule statement.  See
`agents/codex/2026-07-10-1213-nakayama-residual-deflation-theorem.md` and
`data/nakayama_residual_record_theorem.txt`.

Idempotence is also a theorem.  If S is the reach of P(C), then S(j) is the
larger of (i) the position immediately before the next value of R exceeding
R(j), and (ii) the largest earlier projective cap crossed by the record at j.
In the second case the cap jump forces every intervening S-reach below S(j),
producing a source whose last `partial(C)`-prefix and last
`partial(P(C))`-prefix coincide.  Hence every top-maximal P(C)-module survives
the second projection.  Together with deflation this gives `P^2=P`; duality
gives `Q^2=Q`.  The formula and common-witness construction pass all 181,104
classes in `data/nakayama_residual_idempotence.txt`.

The same formula gives a local classification of fixed Nakayama cores.  At
each top j, either no later reach exceeds R(j) before position R(j), or R(j)
must be an earlier projective endpoint crossed as a strict record.  The first
alternative, together with saturated projective rows, is exactly the usual
torsion bracket condition.  Thus the additional non-torsion cores are
precisely the classes whose local extension failures are all rescued by
projective caps.  The bounded sweep contains 22,012 torsion fixed classes and
18,201 genuinely non-torsion fixed classes.

The fixed Nakayama cores are closed under intersections, by taking the
smaller reach at each top and retaining its horizon or cap witness.  Hence
they form a closure system inside the quotient convex geometry.  They are not
generally join-closed or themselves a convex geometry: the cyclic Kupisch
series `(2,2)` is already a four-module counterexample to both join closure
and accessibility.

## Radical-square-zero reduction

Both deflation laws are now also theorems for every representation-finite
radical-square-zero algebra over an algebraically closed field.  If B is the
hereditary separated algebra, pair every two simple copies and write Sat for
pair-saturation.  The exact operator formula is

```text
hat(P_A(C)) = Sat nabla_B Sat partial_B(hat(C)).
```

The middle saturation adds only sink simples.  These receive no maps from
nonsimple separated indecomposables, so they can only delete simple reject
outputs.  Hereditary deflation then puts the unsaturated core inside the
paired lift of C, and final saturation stays there.  Duality proves the other
side.  See
`agents/codex/2026-07-10-1545-rad2-paired-separated-reduction.md`.

Idempotence is now also a theorem.  Write `F0=partial_B(hat C)`,
`F=Sat(F0)`, `T=nabla_B(F)`, and `U=Sat(T)`.  The torsion pair
`(nabla_B(F0),F0)` shows that `T intersect F` consists only of the sink
simples added by saturation, hence of projective objects.  For such a simple
S, reduce an arbitrary F-reject witness to an exact sequence
`0 -> S -> X -> L -> 0` with `L in F`.  The T-torsion part K of L belongs to
`T intersect F` and is projective, so `Ext^1(K,S)=0` lets the extension
descend to the torsion-free quotient `L/K`.  The descended middle term Z
satisfies

```text
r_F(Z) = S = t_T(Z) = t_U(Z).
```

All nonsimple members of T have zero Hom into F and witness themselves.
After folding, every indecomposable in the first A-core has a persistent
witness, proving `P^2=P`; duality proves `Q^2=Q`.  Thus both deflation and
both idempotence laws hold for every representation-finite radical-square-zero
algebra.  See
`agents/codex/2026-07-10-1600-rad2-residual-core-theorem.md`.

Ordinary absorption cannot replace this argument: the radical-square-zero
transitive triangle already fails both absorption identities while satisfying
both core laws.

For the linear family `kA_n/J^2`, the fixed cores also have an exact rank
polynomial.  If `H_n(q)` sums `q^|C|` over quotient-side fixed cores, then

```text
H_n=(1+q+q^2)H_(n-1)-q^3H_(n-2)+q^3H_(n-3).
```

The total numbers begin `2,5,13,36,100,277`.  Ordinary torsion classes have
the smaller recurrence `T_n=(1+q^2)T_(n-1)+qT_(n-2)` and totals
`2,5,12,29,70,169`.  The proof is the three-state forbidden-word form of the
Nakayama horizon-or-cap criterion.  See
`agents/codex/2026-07-10-1615-linear-rad2-core-enumerator.md`.

The fixed quotient cores are closed under arbitrary intersections for every
representation-finite radical-square-zero algebra; the dual statement holds
for fixed submodule cores.  The separated proof gives a sharp criterion.  If
`U=Sat(T)` for an admissible hereditary torsion class and
`F=Sat partial_B(U)`, then the only possible unstable objects are sink simples
in `T intersect F`, and such a sink S survives exactly when

```text
Ext^1_B(Y,S) != 0
```

for some `Y in F`.  Under intersection, an active source residual has a
torsion kernel lying in both canonical torsion representatives; one original
fixed core supplies a protecting extension, whose quotient remains in the
new residual class.  Thus every defect stays protected.  See
`agents/codex/2026-07-10-1908-rad2-core-closure-system.md`.

This stable skeleton is a closure system, not generally another convex
geometry: the radical-square-zero two-cycle already fails accessibility.

For linear `kA_n/J^2`, its copoints admit a complete classification.  In the
fixed cutoff-word model they are the unique simple avoiders together with the
right-horizon and left cap-rescue maximal projective avoiders.  They are
canonically indexed by intervals `[i,j]`, so their number is

```text
n(n+1)/2.
```

This equals the number of indecomposable modules of untruncated hereditary
`kA_n`, although `kA_n/J^2` has only `2n-1` indecomposables.  The unique cover
of a simple avoider can add both its simple and projective simultaneously,
which explicitly explains failure of accessibility.  See
`agents/codex/2026-07-10-1918-linear-rad2-core-copoints.md`.

## Larger QPA seed sweep

`scripts/gap/residual_bridge_core_large_cases.g` tests closure classes
generated by seeds of size one or two in six larger examples:

```text
D5 quotient:             14 indecomposables, 81 Q / 86 S classes
D6 first-arm quotient:   17 indecomposables, 18 / 18
D6 second-arm quotient:  22 indecomposables, 23 / 23
E6 two-arm quotient:     16 indecomposables, 17 / 17
loop with two exits:     11 indecomposables, 43 / 48
commutative square:      11 indecomposables, 54 / 54
```

All four core laws pass every tested class.  Machine output:
`data/residual_bridge_core_large_cases.txt`.

## Broader cached-presentation corpus

`scripts/python/build_residual_core_corpus.py` deduplicates and stratifies
QPA-certified monomial presentations already present in the repository.  The
completed singleton-seed run contains 80 algebras with 2--14 indecomposables
and 772 distinct classes on each side.  Every core law passes.  A separate
14-indecomposable seed-size-two pilot checks 79 classes on each side, also with
no failure.

```text
data/residual_core_corpus_seed1.txt
data/residual_core_corpus_seed2_pilot.txt
```

The non-string Auslander algebra of `k[x]/(x^3)` supplies a further test with
21 indecomposables and 22 singleton-generated classes on each side.  Its mesh
relation and non-thin Hom behavior do not produce a core failure.

```text
scripts/gap/residual_bridge_auslander_kx3.g
data/residual_bridge_auslander_kx3.txt
```

Both 11-indecomposable bowtie presentations were also fully checked.  Each has
126 quotient-closed and 126 submodule-closed classes; all four core laws pass.
These cases have the minimal non-palindromic quotient profiles in the current
census.

```text
scripts/gap/residual_bridge_bowtie_full.g
data/residual_bridge_bowtie_full.txt
```

## Rejective interpretation

Quotient-closed and submodule-closed subcategories are, respectively, right
and left rejective subcategories.  In this language `partial` records the
cokernels of the monic right-coreflection counits, while `nabla` records the
kernels of the epic left-reflection units.  Thus P and Q are alternating
right/left rejective normalizations.

For trace and reject preradicals `t` and `r`, the exact formulas are

```text
t_(P(C)) = e c(t_C),
r_(Q(D)) = c e(r_D),
```

where e and c are the classical preradical equalizer and co-equalizer.  The
core conjecture is `ec(t)<=t`, `(ec)^2(t)=ec(t)` and its dual.  This is not a
Galois connection or an ordinary monotone interior operation.

## OP refinement stress test

The residual stratification does not directly refine general OP.  Hereditary
A2 and A3 pass natural paired-fiber and size-marker refinements, but the
seven-indecomposable lollipop already refutes all of the following while OP
itself remains true:

```text
paired excess-fiber equality,
the multiset of core-marked excess polynomials,
the aggregate (core size, excess) bigrading,
the core-pair-size tensor with swapped core sizes,
every rank-preserving coordinate symmetry of the four-step residual square.
```

The first paired-fiber mismatch is `(1,1,1)` versus `(1,2,2,1)`.  See
`scripts/gap/residual_bridge_fiber_excess_test.g` and
`data/residual_bridge_fiber_excess_test.txt`.

## Interpretation

The false absorption laws would have made partial and nabla generalized
inverses.  The data instead support a weaker residual skeleton: P and Q
project the two convex geometries onto stable cores, and partial/nabla are
inverse only after restricting to those cores.  Proving the four core laws,
or finding a counterexample, is the correct general problem.  The lollipop
stress test shows that this problem is structurally independent from a general
OP proof, despite their clean coincidence in hereditary Dynkin type.
