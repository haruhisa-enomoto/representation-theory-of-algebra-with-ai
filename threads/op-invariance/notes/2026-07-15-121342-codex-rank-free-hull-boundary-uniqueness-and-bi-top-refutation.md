Date: 2026-07-15T12:13:42+09:00
Agent: codex
Type: counterexample
Campaign: universal-op-algebraically-closed
Strand: active-defect-exchange
Related strands: weak-op, full-hull-contraction, relative-exact-structures

# Rank-free hull boundaries are unique, but rank span does not make the top bi-boundary

## Outcome

For a realized full hull `H=(F,S)`, forget coordinate rank and put

```text
U_Q(H)=F intersect (ind B-Inj B),
U_S(H)=tau(S-Proj B),
U_H=U_Q(H) intersect U_S(H).                              (0.1)
```

The full-hull Boolean-interval theorem makes `U_H` the unrestricted largest
generator of `H`.  There is a complete rank-free boundary uniqueness law:

```text
H has a Q-boundary generator  iff U_Q subset U_S;
H has an S-boundary generator  iff U_S subset U_Q.         (0.2)
```

Each such generator is unique.  Consequently both boundary types occur in
the same rank-free hull exactly when

```text
U_Q=U_S=U_H,                                               (0.3)
```

and then they are the same bi-boundary top state.

The tempting weak-OP shortcut

> if the hereditary generators of `H` span more than one rank, then `U_H` is
> hereditary and bi-boundary

is false.  In the actual crossing algebra over `GF(2)`, one hull has
hereditary generators at ranks five and six and has a hereditary top, but its
two allowed grounds are incomparable.  The top is neither Q-boundary nor
S-boundary, and the rank-free hull has no boundary state of either kind.

The top-heredity half remains striking but unproved: the canonical `U_H` was
hereditary and realized the same hull in every one of the `780` rank-free
hull records in the exact fixed battery below.  These are twelve source
records representing nine algebra configurations, with three intentional
cross-pipeline duplicates.  This is verified control evidence, not a theorem.

## 1. Boundary uniqueness without rank

Fix a realized hull `H=(F,S)`.  Its unrestricted generators form the Boolean
interval `[M_H,U_H]`, where (0.1) is the upper endpoint.

### Proposition 1.1 (rank-free boundary uniqueness)

Among all coordinate generators of `H`:

1. there is at most one Q-boundary generator; it exists exactly when
   `U_Q subset U_S`, and then it is `U_Q`;
2. there is at most one S-boundary generator; it exists exactly when
   `U_S subset U_Q`, and then it is `U_S`;
3. both exist exactly when `U_Q=U_S`; in that case their common value is
   `U_H` and is simultaneously Q- and S-boundary.

### Proof

Suppose `R` realizes `H` and is Q-boundary.  Then

```text
F=Fac(Inj B union R)=Inj B union R.
```

Coordinates are noninjective, so deleting the fixed injective wall gives

```text
R=F-Inj B=U_Q.                                             (1.1)
```

Every generator of `H` lies in `U_H=U_Q intersect U_S`.
Therefore a Q-boundary generator can exist only if `U_Q subset U_S`, and it
is unique.  Conversely, under that inclusion one has `U_H=U_Q`; the upper
endpoint of the Boolean generator interval realizes `H`, and
`Inj B union U_Q=F`, so it is Q-boundary.

The S-side proof is dual but can also be read directly.  If `R` is
S-boundary, then

```text
S=Sub(Proj B union tau^-R)=Proj B union tau^-R.
```

Removing ambient projectives and applying the AR bijection gives

```text
R=tau(S-Proj B)=U_S.                                      (1.2)
```

Thus it exists exactly when `U_S subset U_Q`, and is unique.  Both inclusion
conditions hold exactly when the grounds agree; then both candidates are the
same upper endpoint.  QED

This proposition is purely rank-free and set-theoretic after the Boolean
interval theorem.  It does not assert legal relay connectivity among
hereditary generators.  In particular, a rank-spanning fiber can be one-sided
or boundary-free.

## 2. Certified crossing refutation

Take the five-vertex crossing algebra over `GF(2)`

```text
1 -a-> 0 <-b- 2,          0 -c-> 3,       0 -d-> 4,
ad=0,                     bc=0.                           (2.1)
```

It has `13` indecomposables in the canonical QPA order.  The exact hull

```text
(F,S)=(8183,8127)                                         (2.2)
```

has precisely the following hereditary generators:

```text
R_5=2833={0,4,8,9,11},
R_6=3857={0,4,8,9,10,11}.                                 (2.3)
```

Thus the hereditary fiber spans ranks five and six.  Its allowed grounds are

```text
U_Q=7953={0,4,8,9,10,11,12},
U_S=3865={0,3,4,8,9,10,11},                               (2.4)
```

so

```text
U_H=U_Q intersect U_S=3857=R_6.                           (2.5)
```

The top is therefore hereditary and has the same full hull.  Nevertheless
`12 in U_Q-U_S` and `3 in U_S-U_Q`, so the grounds are incomparable.
Proposition 1.1 gives no Q boundary and no S boundary in this rank-free hull.
Direct closure checks agree: `U_H` is neither boundary type.

This is an actual algebra/module-category counterexample to bi-boundary-top
neutrality, not an abstract convex-geometry witness.  It does not refute OP
or weak OP; it refutes only this proposed rank-forgetting proof mechanism.

## 3. Exact surviving top-heredity scope

The paired certificate is

```text
experiments/op-invariance/full_hull_top_boundary_discriminator.py
data/op-invariance/full_hull_top_boundary_discriminator.json
results/op-invariance/full_hull_top_boundary_discriminator.md.
```

It groups hereditary states by full hull without rank, constructs (0.1), and
checks both that `U_H` is hereditary and that it realizes the same hull.  Its
scope is exactly:

1. the five long-approximation records: asymmetric Nakayama, commutative
   diamond, A3 line, inward A3 fork, and lollipop;
2. the seven active-defect records: inward A3, hereditary D4, lollipop,
   commutative square, crossing, loop with two exits, and star-tail.

The A3 fork, lollipop, and diamond/square occur in both pipelines, leaving
nine algebra configurations.  Across the twelve records there are `780`
rank-free hereditary hull rows and no top-heredity failure.  The exact
rank-spanning discriminator is:

| record | rank-spanning hulls | non-bi-boundary tops |
|---|---:|---:|
| asymmetric Nakayama | 1 | 0 |
| commutative diamond | 1 | 0 |
| A3 line | 0 | 0 |
| inward A3 fork | 0 | 0 |
| lollipop | 2 | 0 |
| hereditary D4 | 0 | 0 |
| crossing | 7 | 6 |
| loop with two exits | 30 | 21 |
| star-tail | 26 | 21 |

The duplicated lollipop/fork/diamond records reproduce the same verdicts and
are counted only once in this displayed algebra-level table.  Among the
crossing, loop, and star-tail failures the top can be Q-only, S-only, or
neither; rank span has no boundary-neutrality force.

The exact command is

```bash
uv run python experiments/op-invariance/full_hull_top_boundary_discriminator.py
```

and compilation plus regeneration passed.  The artifact records the source
hashes and the per-record boundary-type counts.

## 4. Correct next question

The only surviving statement from the proposed shortcut is:

> If a full hull has at least one hereditary coordinate generator, is its
> unrestricted top `U_H` always hereditary?

This is stronger than the rank-spanning version and survives the entire fixed
battery, but no proof is supplied here.  Even a positive answer would not
make `U_H` a boundary state; Proposition 1.1 shows that boundary neutrality
requires the separate equality `U_Q=U_S`.

Thus top heredity could provide a canonical hereditary representative or a
Gate A tool, while it cannot by itself prove weak OP through one neutral
boundary pair per rank-free hull.  Legal fixed-rank relays and rank-free
boundary divergence remain separate problems.

## Proposed ledger changes

- Add Proposition 1.1 at `proved/agent`: a rank-free full hull has unique
  Q/S boundary candidates `U_Q/U_S`; both exist exactly when the allowed
  grounds agree, in which case the common top is bi-boundary.
- Record `rank-spanning hereditary fiber => bi-boundary top` as `refuted` by
  the exact crossing hull `(8183,8127)` with states `2833,3857`.
- Record top heredity only at `verified-computationally` in the exact twelve
  records/nine configurations/`780` pipeline-counted hull rows.  Keep the
  universal top-heredity statement open.
- Do not use rank-free grouping to bypass legal relay or weak OP merely from
  rank span.  OP and weak OP remain open.
