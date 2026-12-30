# Recursive guards characterize aperiodicity

Date: 2026-07-23T22:35:46+09:00
Agent: codex; converse found by internal agent `counterexample_mining` and
audited by lead codex
Status: proved/agent

## The exact monoid theorem

Let `X` be finite and let

```text
M = N^X / <u_r=v_r : r in R>,
```

where both sides of every defining relation are nonzero. For an active
generator set `Y subset X`, retain only the defining relations whose two
sides are supported in `Y`. A guard on `Y` is a nonzero vector
`w in N^Y` satisfying

```text
(u_r-v_r) dot w = 0
```

for every retained relation. Its zero face is
`Y'={x in Y : w(x)=0}`.

Then the following are equivalent.

1. `M` is aperiodic: if `m[a]=n[a]` for integers `m>n>0`, then `[a]=0`.
2. Starting with `Y=X`, recursively choosing a guard and passing to its zero
   face always reaches the empty set.
3. There exists such a terminating recursive guard sequence.

Here "always" means that every choice of a nonzero guard is safe. Thus no
backtracking over zero faces is needed.

The implication (3) to (1) is
[`cartan-determinant-counterexample:26`](../../cartan-determinant-counterexample/CLAIMS.md#26-recursive-guard-weights-certify-saorin-aperiodicity):
the successive invariant nonnegative weights force any periodic element into
successively smaller stable zero faces and finally to zero.

## Converse and periodicity certificate

Write `D` for the integral matrix with rows `u_r-v_r` for the relations
internal to an active face `Y`. Suppose there is no guard, equivalently

```text
ker(D) intersect R_{\mathord{\geq}0}^Y = {0}.
```

The Gordan--Stiemke theorem of alternatives then gives a strictly positive
vector in the row space of `D`. Because `D` is integral, it can be scaled to
an integral vector

```text
q = sum_r z_r(u_r-v_r) in Z_{>0}^Y
```

with every `z_r` integral. Put `z_r=z_r^+-z_r^-` and

```text
h = sum_r (z_r^+ v_r + z_r^- u_r).
```

The defining relations give

```text
h+q ~ h.
```

Choose an integer `N` with `Nq-h` coordinatewise nonnegative and add that
context to the displayed congruence. This yields

```text
(N+1)q ~ Nq.
```

The class of `q` is not the identity. Indeed, zero is isolated in the
defining congruence: an elementary move replaces `c+u_r` by `c+v_r`, and
neither endpoint can be zero because both relation sides are nonzero. Hence
`q` is an explicit nonzero periodic element, so `M` is not aperiodic.

It remains to justify recursion when a guard exists. Inductively, the active
face is congruence-stable, so every defining move starting in that face is
internal. The guard is invariant on this restricted congruence, and
nonnegativity makes its zero face congruence-stable in turn. If `M` is
aperiodic, the monoid presented by the internal relations on that face is
therefore also aperiodic. The same alternative produces a guard there. Each
guard has nonempty positive support, so the active set strictly shrinks and
induction on `|X|` proves (1) to (2).

This also gives a complete rational-linear algorithm. At each face solve
`Dw=0`, `w>=0`, `w!=0`; rational guards can be scaled integrally. If the
system is infeasible, the strictly positive row-space vector supplies the
displayed periodicity certificate.

## Quiver consequence

For a split-basic admissible quiver presentation with a completely reduced
Groebner basis, the abelianized associated Saorin monoid has one generator
per arrow and equalities between the arrow-count vectors of path terms in
each nonmonomial relation. Its relation sides are nonzero because admissible
relations involve positive-length paths. Therefore recursive guards
characterize, rather than merely imply, aperiodicity of this commutative
associated monoid.

Together with Saorin's Proposition 2.1 and Theorem 1.8, termination gives

```text
finite global dimension  =>  det C(A)=1.
```

Failure gives an explicit periodic element of this particular associated
monoid. It does not show that the algebra lacks some other determinant-one
grading, and it cannot prove the full conjecture: Saorin's Proposition 2.6
constructs finite-global-dimension algebras for which no strongly adequate
grading by a commutative aperiodic monoid exists.

The source locators are
`references/derived/text/saorin-monoid-gradings-cartan.txt`, lines 235--256
for Theorem 1.8, lines 268--299 for the associated monoid and Proposition
2.1, and lines 386--411 for Proposition 2.6.

## Canonical implications

- The final sentence of the guard-search paragraph in
  [`2026-07-23-063955-recursive-guard-and-grading-obstruction.md`](../../cartan-determinant-counterexample/notes/2026-07-23-063955-recursive-guard-and-grading-obstruction.md)
  is false under its stated nonzero-side hypotheses: failure is decisive
  evidence of periodicity.
- Existing guard censuses are complete decisions for the associated
  commutative monoids they tested; no unsearched choice of zero face can
  change the result.
- Since the grading route itself has finite-global-dimension exceptions, the
  proof campaign must exploit the periodicity certificate together with
  homological information rather than seek a universal aperiodic grading.
