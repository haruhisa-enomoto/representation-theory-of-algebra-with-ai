# Computation: P1214 orbit-29 W-adjusted relation-family closure

Date: 2026-07-29T21:11:58+09:00

Agent: codex

Status: verified-computationally

## Question and exact scope

For homogeneous orbit 29 of the binary rank-two profile

```text
D31-S046-(4,2)-P1214
Cartan matrix       ((6,5),(11,9))
arrow counts        (4,2)
radical layers      (4,2);(2,6);(5,2);(2,2);(2,1);(1,0)
```

decide exactly whether every same-parity filtered-tail specialization either
fails the prescribed radical profile or has a nonzero minimal-relation
socle block.

The scope is the complete `2^22` tail cube for this homogeneous orbit. It
does not assert closure of the other P1214 orbits or of the whole profile.

## Conventions and engine

- Field: `GF(2)`.
- Module side: right.
- Path multiplication: left-to-right.
- Asserted Loewy length: seven.
- Exact algebra: Python integer linear algebra over `GF(2)`.
- Family nonmembership solver: Z3 `5.0.0`.
- QPA: not used.
- Python: `3.12.11`.
- Nondeterminism: none.

A nonflat tail is a radical-profile mismatch. At a flat tail, a positive
right `(1,1)` relation-socle block forces infinite global dimension by
Claims 41 and 43.

## Program and command

Verifier:

```text
experiments/cartan-determinant-counterexample/
  verify_p1214_adjusted_relation_family.py
```

Exact command from the repository root:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
verify_p1214_adjusted_relation_family.py
```

Ignored machine-readable output:

```text
data/cartan-determinant-counterexample/
  p1214-adjusted-relation-family.json
```

The homogeneous signature is embedded in the verifier. The program rebuilds
the minimal relations, all 22 tail slots, the ideal chart, `RI+IR`, the
symbolic channel incidence, and representative full ideals.

## Exact charts

```text
tail coordinates                              22
raw assignments                        4,194,304
flatness equations                             6
terminal-flat assignments                 65,536
ideal row templates / rank            3,669 / 1,577
RI+IR row templates / rank            13,162 / 4,638
right (1,1) endpoint RI+IR rows             1,280
distinct nonzero L(RI+IR) columns                8
channel quotient coordinates                    11
```

The exact flatness equations are

```text
x1=x5=x9=x10=x14=x15=0.
```

They are also exactly the residual equations of the `RI+IR` chart, so the
recorded `RI+IR` rank is constant throughout the flat locus.

## Source minimality

Let

```text
r=(1,4,128),       s=(1,4,64).
```

In the degree-four start-one 64-dimensional block, the 80 constant and
tail-coefficient projections of `RI+IR` span rank 59. The ranks after adding
`r`, `s`, or both are

```text
rank(W+r)          60
rank(W+s)          60
rank(W+r+s)        61.
```

Thus the classes of `r`, `s`, and `r+s` are all uniformly nonzero modulo the
full specialized `RI+IR`.

## Exact result

The generic adjusted-family certificate tests the source coefficient vectors

```text
4       relation r
8       relation s
12      relation r+s.
```

Its exact dual nonmembership formula is `UNSAT`. Direct enumeration of all
65,536 flat assignments from the serialized symbolic columns gives:

```text
first witness r            32,768
first witness s            16,384
first witness r+s          16,384
uncovered tails                 0

relation-socle rank 1      49,152
relation-socle rank 2      16,384
relation-socle rank 0           0.
```

Full defining-ideal reconstruction at tails
`0,81,4,20,68,69` independently recovers right self-endpoint witnesses

```text
r,s;       r+w;       s;       s+w;       r+s;       r+s+w,
```

where `w=(1,6,2^40)` lies in `RI+IR`. Their ranks are
`2,1,1,1,1,1`.

Therefore every one of the `2^22` raw tails is either a radical-profile
mismatch or defines an algebra of infinite global dimension. Orbit 29 closes
before representative enumeration.

## Verification boundary

The verifier performs three distinct checks:

1. exact unit-pivot reconstruction of the ideal and `RI+IR` charts;
2. exhaustive evaluation of the symbolic channel certificate on all 65,536
   flat tails; and
3. exact full-ideal relation-socle reconstruction at six representatives
   covering the direct and adjusted branches and both positive ranks.

Two independent theorem/concrete audits and two adversarial implementation
audits additionally checked the quantifiers, endpoint and module-side
separation, cutoff construction, source minimality, channel provenance,
symbolic deduplication, and safe fallthrough behavior.

The proof and completion boundary are in
[`2026-07-29-211158-w-adjusted-relation-family.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-29-211158-w-adjusted-relation-family.md).
