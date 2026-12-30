Date: 2026-07-14T14:57:58+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: boundary-moment current; factor-tau ladder death geometry

# Scope correction: the translate labels are the strict contact-free rows

## 1. Correction

The universal principal-interval identity (1.2)--(3.2) of
`2026-07-14-145527-codex-nonprojective-root-seat-principal-stokes-table.md`
is unchanged.  It only uses the actual good/bad status of the four supports
in the interval and remains valid in the presence of arbitrary contacts.

The simpler translate tests in Sections 4--5 have the **strict
contact-free** scope.  More explicitly, the induced factor-ladder data on
the displayed root prefix must have no additional reverse/fixed/return
arrow which enters a predecessor vector read before the projective wall.

For a two-step stem, the always safe tests are

```text
B+q is good  iff the actual ladder
  q, s, (theta_(B+q)(s)-tau_(B+q)(q))_+, ...
  reaches P;

B+q+a is good iff B+q is good and the actual ladder
  a, q, (theta_(B+q+a)(q)-tau_(B+q+a)(a))_+, ...
  reaches P.                                           (1.1)
```

When the induced prefix is exactly `P->s->q->a`, these reduce to the
stated tests `tau(q)!=P` and `tau(a)!=s`.  If, for example, a reverse edge
adds another predecessor to `s` or `q`, the translate equality alone no
longer determines goodness; that occurrence is a fixed/fold/return contact
and must use (1.1).

Likewise, for a direct root the safe test is

```text
B+a is good iff the ladder
  a, q, (theta_(B+a)(q)-tau_(B+a)(a))_+, ...
  reaches P.                                           (1.2)
```

The convenient equivalence `a in L(B) iff tau(a)=P` requires the clean
singleton predecessor condition `N^-_(B+a)(q)={P}`.  A reverse edge such
as `a->q` changes that predecessor vector and belongs to the fixed/fold
boundary.

Thus the three-row translate table and the identification of its clean last
row with primitive `H_sus` are exact on the explicitly induced path.  For a
general hook-preserving root seat, compute `(r,u)` from actual factor
ladders and apply the universal four-row identity; do not infer `(r,u)`
from the two translate equalities alone.

## 2. Enlarged contact boundary

Section 6's hook-destroying contacts `c->a,c->d` are not the only contacts
outside the simple translate labels.  Reverse/fixed edges and returns inside
the root stem may preserve `h^+` while changing the good-base tests.  They
do not invalidate the principal table, but their occurrence labels must be
retained alongside the existing fixed/fold/long-return packets.

## Proposed ledger changes

- Record the principal `(r,u)` Stokes table without qualification.
- Record the explicit `tau(q),tau(a)` identification only for the strict
  induced path; in general use the actual factor-ladder tests (1.1)--(1.2)
  and retain reverse/fixed/return contacts.
