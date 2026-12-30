Date: 2026-07-13 05:46 JST
Agent: codex
Type: handoff

# Post-rank-four campaign synthesis: proved coefficients and the next exact gates

## 0. Status

The general OP conjecture remains open.  This campaign checkpoint nevertheless
adds three universal coefficient results or mechanisms, one conditional faithful
singleton theorem, and a sharply delimited bottom-rank-five boundary.

The strongest unconditional consequence obtained here is:

> Over an algebraically closed field, every basic representation-finite
> finite-dimensional algebra satisfies OP in total rank at most nine.

Indeed, bottom rank four is now proved independently of the corank-four
argument, while the universal corank-four theorem supplies the four levels at
the other end.  For a ground-set rank at most nine these ranges cover every
coefficient.

## 1. Universal bottom rank four

The strong annihilator induction reduces the new faithful case to a connected
factor with absolute rank four.  If `v` is the number of simple modules and
`m=|ind Sub(proj A)|`, the only genuinely new small gate is `v=2,m=3`.
The arrow-ideal classification reduces this to Nakayama algebras and two
square-zero loop-arrow lollipops; a loop together with a two-cycle is excluded
by an explicit representation-infinite quotient and a one-parameter family.
Both faithful lollipops have Q/S rank-four count `2=2`.

This proves, over an algebraically closed field,

```text
[q^4] R_Q(A;q) = [q^4] R_S(A;q)
```

for every basic representation-finite finite-dimensional algebra.  The proof,
control computation, and independent adversarial audit are in:

```text
2026-07-13-0455-codex-bottom-rank4-via-small-torsionless-core.md
2026-07-13-0503-codex-bottom-rank4-small-core-control.md
2026-07-13-0507-codex-bottom-rank4-independent-adversarial-audit.md
```

## 2. Two top-side refinements

First, the corank-four proof extends verbatim over an arbitrary field whenever
every irreducible AR arrow has valuation `(1,1)`.  Residue division rings need
not equal the base field.  A concrete `F_2/F_4` species of type `B_2` shows why
valuation cannot simply be forgotten: the unvalued hook becomes a weighted
ladder with multiplicity two.  This is an obstruction to the proof mechanism,
not a counterexample to OP.  General valued corank four remains open.

Second, for six faithful outsiders, if both relative faithful closure systems
are unary acyclic posets with no three-chain, the actual AR structure forces
them to be disjoint rooted-star forests.  Their common number of roots and the
corank-four data determine the whole faithful profile, so OP holds in this
class.  The star-factor formula also gives rigidity from the same top data for
at most seventeen outsiders.  The first abstract star-forest collision occurs
at eighteen outsiders, with degree multisets

```text
(0,3,4,7)  and  (1,1,6,6).
```

Thus the star calculation identifies a real combinatorial wall rather than an
unbounded extrapolation.

## 3. One noninjective projective: the crossed-endpoint wall

Assume that all but one indecomposable projective are injective.  Let `P_a` be
the unique noninjective projective and `I_b` the unique nonprojective injective.
Then

```text
S_a in ind Fac(inj A)  iff  S_a divides top(I_b),
S_b in ind Sub(proj A) iff  S_b divides soc(P_a).
```

If the first incidence fails, `S_a` is the unique Q-addable outsider.  If the
second fails, `S_b` is the unique S-addable outsider.  Hence if both fail then
the two faithful singleton coefficients equal one.  This uses projective
covers, injective envelopes, and anti-exchange; it does not require unary
closure.

The unresolved region is the union of the two crossed-endpoint walls.  The
incidences alone do not construct the middle map in a rejection sequence, and
the one-root hypothesis alone does not make the endpoints an Iyama Nakayama
pair.  Thus the Iyama/rejection machinery points to the missing boundary
theorem but does not presently supply it.  The proof and independent audit are:

```text
2026-07-13-0528-codex-one-root-crossed-endpoint-gate.md
2026-07-13-0538-codex-one-root-crossed-endpoint-independent-audit.md
```

## 4. Bottom rank five: exact reduction and current gap

After bottom rank four, strong annihilator induction shows that the new
connected absolute-rank-five gates are `v=3,m=4` and `v=2,m=4`.  The first is
now substantially reduced but not classified.

For `v=3,m=4`, write

```text
ind Sub(proj B)={P_1,P_2,P_3,T}.
```

Every Gabriel-arrow ideal is its target projective or `T`; projective arrows
strictly decrease projective length; `rad T` is projective; and `T` necessarily
occurs as an arrow ideal, so it has simple top.  A loop `x` forces `xB=T` and
`x^2=0`.  In the pure loop-with-two-exits presentation, two live loop-exit
paths give an explicit one-parameter family of indecomposables and hence are
representation-infinite.  Besides the radical-square-zero case, the surviving
one-live fork, through-tail, and merge presentations are genuine residuals.

A corrected direct-sum-safe computation over `GF(2)` gives, for the all-dead
fork, one-live fork, through-tail, and merge respectively,

```text
(n,|K_Q|,|K_S|,f_Q^5,f_S^5)
  = (11,4,4,6,6), (17,4,4,4,4), (17,4,4,4,4), (15,4,4,5,5),
```

and the same equalities for the opposite presentations.  The independent
audit found that the original S-side verifier had reused a target block for
several Hom-basis maps.  It repaired the block offsets, added full iterative
closure cross-checks and expected-output assertions, and reproduced all eight
tuples.  The correction is therefore substantive but does not change the
reported counts.

This is not a bottom-rank-five theorem.  The remaining work is:

1. exhaust all `v=3,m=4` nonloop presentations and loop presentations with
   additional arrows or binomial overlaps;
2. replace the three residual `GF(2)` calculations by field-free proofs; and
3. analyze the separate `v=2,m=4` gate.

The structural note, corrected verifier, and audit are:

```text
2026-07-13-0825-codex-bottom-rank5-v3m4-loop-boundary.md
experiments/op-invariance/bottom_rank5_v3m4_loop_residual_control.py
2026-07-13-0835-codex-bottom-rank5-loop-boundary-independent-audit.md
```

## 5. Recommended next attack

The most concrete next move is the remaining absolute-rank-five classification:
run the same arrow-ideal descent first on `v=2,m=4`, while independently
turning the three `v=3,m=4` residual presentations into hand calculations of
the trace and joint-kernel closures over an arbitrary field.  This has a finite
target and would either prove the bottom-rank-five coefficient or isolate a
smaller named obstruction.  The crossed-endpoint wall should remain a parallel
Iyama/rejection-ladder line, not be treated as already solved by the existence
of superficially similar Nakayama-pair statements.

## Proposed ledger changes

None.  These results are recorded in append-only notes and await an explicit
owner instruction before any official ledger update.
