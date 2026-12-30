# Exact finite boundary for the eight-object obstruction

Date: 2026-08-29T07:55:38+09:00
Agent: Codex

## Status and purpose

This note records a bounded proof-design investigation of the eight-object
source in Proposition 6.4 of the manuscript.  It does not change the status of
the multiplicative-basis theorem and it does not make the exploratory program
a public proof dependency.

The finite assertions below were checked exactly with standard Python 3.12.11.
They use typed word combinatorics and integer arithmetic only.  There is no
coefficient field, finite-field sampling, QPA calculation, or unspecified
linear algebra.

## The source occurrence

Products are read from left to right.  The eight occurrence objects and arrows
are

```text
y1 -b-> x1 -λ-> y0 -b-> x0
t0 -a-> y0
t0 -g-> z0 -d-> x0
z0 -m-> t1 -g-> z1,
```

with the single source relation `ab = gd`.  The two occurrences of each of
`x`, `y`, `z`, and `t` have the same target image.

The complete path enumeration has 24 raw paths, including identities.  The
relation identifies exactly one pair, so the source has 23 path classes.

## Derivation of the four residual cases

The maximal-branch criterion produces ten possible factorization tests.  They
split canonically as follows.

1. Four tests are witnessed already inside the source by `ab = gd`: the two
   sides of the square can be compared at either their common source or their
   common target.
2. Two tests have a source path of length one.  Any different target
   factorization would split the relative arrow `a` or `d`.
3. Exactly four tests remain:

```text
bλ  factors on the right through a,
bλb factors on the right through d,
mg  factors on the left through d,
gmg factors on the left through a.
```

Equivalently, with newly typed intermediate rays, these are

```text
q = ha,     qb = ed,     mg = dh,     gmg = ae.
```

This proves the completeness of the four-row table from the finite source
data.  The table need not be asserted after a prose claim that the central
square is used exactly once.

## Exhaustion of the four crown comparisons

Each residual equality produces a four-ray crown.  Every adjacent pair has two
possible comparison directions.  Thus there are `4 × 4 × 2 = 32` directed
comparisons.

A typed rewrite-and-cancellation search resolves all 32 comparisons:

- 22 immediately split a displayed relative arrow or reduce to an earlier
  residual exclusion;
- 10 require one or more derived rewrites;
- the longest derivation has five rewrite or cancellation steps.

Every terminal conclusion either splits one of `a,b,g,d,λ,m` or reduces to one
of the earlier residual exclusions `q = ha` or `mg = dh`.

The search also exposes a shorter argument in the first crown.  If endpoint
comparison gives `h = bv`, then `ha = bλ` gives `bva = bλ`; nonzero ray
cancellation gives `λ = va`, contradicting that `λ` is relative.  The current
manuscript instead passes through the additional equality involving the target
parameter.

## Dimension calculation

For the dimension vector

```text
(2,3,3,2,1,2,2,1)
```

in the order `(t0,y0,z0,x0,y1,x1,t1,z1)`, exact integer arithmetic gives

```text
dimension of the change-of-basis group       36
total dimension of the eight arrow matrices  40
relation equations, at most                   4
representation-variety dimension, at least   36
orbit dimension, at most                     35.
```

The finite source is therefore representation-infinite by the same orbit
dimension argument used in the manuscript.

## Soundness boundary

The finite checker may use only:

1. source/target-typed replacement by a displayed equality of nonzero rays;
2. cancellation of a common first or last nonzero ray;
3. addition of context when the resulting side is a displayed known-nonzero
   side of a source relation.

In particular, it may not multiply an equality by arbitrary context: in a ray
category that could turn a nonzero equality into a zero product and would not
justify the later cancellation.

The human proof must still establish that the displayed occurrence exists in
the arbitrary target, that its paths survive in the chosen quotient, that the
six arrows are relative, and that the named terminal factorizations are
forbidden.  The finite program supplies exhaustion, not those semantic facts.

## Reproducibility of the exploratory check

The investigation used two deterministic standard-library Python probes under
`.research-scratch/multiplicative-basis-away-from-two/expanded-certificate-20260829/`:

```text
uv run python local_obstruction_probe.py
uv run python crown_comparison_probe.py
```

The first asserts the counts `24`, `23`, `10 = 4+2+4` and the dimension
inequality.  The second type-checks all relations and comparison equations and
asserts coverage of all 32 directions.  Scratch is not permanent evidence;
these probes must be promoted to a maintained or one-off tracked program before
the calculation becomes a public certificate.

## Canonical implications

- Proposition 6.4 has a precise human/computer interface: the arbitrary-target
  reduction and semantic exclusions remain human, while the complete finite
  branch and crown exhaustion can be delegated.
- The same interface should now be tested, rather than merely conjectured, for
  the other bounded forcing diagrams in Sections 4 and 6.
- No theorem status changes until the larger checker is promoted and the paper
  states its human completeness lemma.
