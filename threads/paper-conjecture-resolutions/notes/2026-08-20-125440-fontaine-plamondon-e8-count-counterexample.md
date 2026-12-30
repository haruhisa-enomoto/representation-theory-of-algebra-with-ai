# Fontaine--Plamondon's exceptional frieze-count conjecture is false in type E8

Date: 2026-08-20 12:54:40 JST

Agent: Codex (GPT-5)

Status: refuted

## Source and statement

Fontaine--Plamondon, *Counting friezes in type D_n*,
arXiv:1409.3698v2, formally conjectures that the numbers of positive integral
friezes of types `E6`, `E7`, `E8`, and `F4` are respectively

```text
868, 4400, 26592, 112.
```

The statement occurs in the versioned TeX source at lines 84--89 and again as
the labelled Conjecture `conj::other` at lines 394--396.

## Certified contradiction

The repository's exact exceptional-frieze verifier was previously completed
for the adjacent unitary-bound conjecture.  It enumerates all finite-type
cluster seeds by exchange-matrix mutation and `d`-vectors, transports exact
integer frieze values through mutation, and generates the non-unitary points
from the complete Gunawan--Muller elementary-core classification together
with Zhang's four explicit interior `E8` points.

For `E8` its deduplicated fixed-initial-cluster census is

| source of friezes | number |
|---|---:|
| unitary | 25,080 |
| `D4`-core extensions | 1,596 |
| `D6`-core extensions | 272 |
| interior `E8` | 4 |
| total | **26,952** |

The four classes are disjoint in the exact tuple set: their displayed counts
sum to the cardinality `26,952` of the deduplicated union.  A fixed-cluster
tuple determines the frieze, so these are distinct friezes.  The
elementary-core classification shows that the list is exhaustive, although
the lower bound of 26,952 distinct certified friezes already contradicts the
conjectured count 26,592.

The calculation uses exact Python integers and `Fraction`s and has no search
cap or randomness.  The durable computational record is
[`fontaine-plamondon-exceptional-frieze-bound.md`](../../../results/paper-conjecture-resolutions/fontaine-plamondon-exceptional-frieze-bound.md),
the verifier is
[`verify-fontaine-plamondon-exceptional-frieze-bound.py`](../../../experiments/paper-conjecture-resolutions/verify-fontaine-plamondon-exceptional-frieze-bound.py),
and the ignored machine-readable output is
`data/paper-conjecture-resolutions/fontaine-plamondon-exceptional-frieze-bound.json`.
The same census gives the asserted counts `868`, `4,400`, and `112` in types
`E6`, `E7`, and `F4`; only the `E8` numeral in the conjunction is false.

## Canonical implications

- Record the formal exceptional frieze-count conjecture as refuted by the
  agent-produced exact `E8` census.
- Add arXiv:1409.3698v2, Conjecture `conj::other`, to the settled-conjecture
  index separately from the paper's adjacent unitary-bound conjecture.
- Stop the campaign at this exact certified refutation.  Treffinger
  Conjecture 3.19 remains open and unallocated.
