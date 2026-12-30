# Extension Conjecture allocation

Date: 2026-09-01T14:26:00+09:00
Agent: codex
Type: campaign allocation and literature audit

## Exact target

The first target of this campaign is the Extension Conjecture.  We seek a
finite-dimensional algebra `A` over a field `k` and a simple right `A`-module
`S` such that

```text
Ext_A^1(S,S) != 0,
Ext_A^n(S,S) = 0 for every sufficiently large n.              (1)
```

Passing to `A^op` converts a right-module witness into the conventional
left-module statement.  Thus a witness to (1) refutes the universal Artin
algebra conjecture.

For a split basic algebra, let `P_x` be the projective cover of `S`.  Minimality
of the projective resolution gives

```text
dim_k Ext_A^n(S,S)
    = multiplicity of P_x in the degree-n projective term.     (2)
```

The construction certificate is therefore exact: `P_x` must occur in degree
one but disappear from every sufficiently late term.  An especially short
certificate would exhibit two isomorphic late syzygies whose intervening
projective covers are all supported away from `x`.

## Source and status audit

Igusa--Liu--Paquette, *A proof of the strong no loop conjecture*,
arXiv:1103.5361v1, TeX lines 634--647, states the conjecture for a simple
module over an Artin algebra: a nonzero first self-extension should force
nonzero self-extensions in infinitely many degrees.  The same passage calls
it the Extreme No Loop Conjecture and records the monomial and special
biserial cases then known.  The canonical repository node is
[`homological-implications:36`](../../homological-implications/CLAIMS.md#36-extension-and-no-loop-branch),
which records the later Very Strong No Loop alias and the implications to the
Strong No Loop and No Loop conjectures.

The repository source audit and a fresh forward-citation check on 2026-09-01
found no full proof or counterexample.  The check used

```text
uv run python tools/reference_citations.py arxiv:1103.5361v1 --json
```

and inspected 33 deduplicated citing records returned by OpenAlex and Semantic
Scholar, together with exact-title and conjecture-name searches in arXiv.
Han's arXiv:1309.0304v4 is withdrawn because its load-bearing assertion that
an idempotent-derived-quotient dga is cohomologically finite is false.  It is
not a resolution.  Bouhada--Huang--Lin--Liu, arXiv:2411.15449v1, proves a
special case for finite-dimensional Koszul algebras with noetherian Koszul
dual, not the universal statement.  Accordingly the target remains open in
the audited scope.  This is a search audit, not a claim that unindexed
literature cannot exist.

## Why this is the first target

Among the eligible open nodes, (1) has the most concrete construction
certificate.  It asks for eventual loss of one marked projective, which can be
checked directly from a minimal resolution and can terminate in a certified
away-supported syzygy cycle.  The existing
[`extension-conjecture-proof`](../../extension-conjecture-proof/LEDGER.md)
thread has also located the first real boundary: a 12-dimensional two-vertex
algebra has marked self-Ext pattern

```text
1, 1, 1, 0, 1, 1, 1, 0, ...
```

and `Omega^4(S)~=S`.  It proves that the loop relation can hand its third
syzygy entirely to the other vertex, while exposing the remaining problem as
preventing the compensating degree-four return.

The first stratum will therefore audit and extend the existing deformation and
splice searches around this packet.  Positive characteristic is available
because the target has no characteristic restriction and because some
characteristic-zero Euler constraints weaken modulo `p`; it is an opportunity,
not a method requirement.

## Evidence status

The exact conjecture statement and the named known cases are
`proved/literature`.  Its continued open status is the result of the bounded
literature audit above.  The target allocation is owner-authorized campaign
state.  No counterexample candidate or new mathematical claim is asserted at
this checkpoint.
