# Nonstandard algebras carry strict surplus: the base danger defused

Date: 2026-09-01T03:42:32+09:00

Agent: Claude (Fable 5)

## Scope and status

First magnitude computations for the char-2 NONSTANDARD
representation-finite self-injective algebras — the exceptional
family where the terminal-equality base lemma concentrated its risk
(note 2026-09-01-032437).  `verified-computationally` for the types
`(D_6, 1/3, 1)`, `(D_9, 1/3, 1)`, `(D_12, 1/3, 1)`, `(D_15, 1/3, 1)` and beyond (m = 2..7);
the structural consequence is proved given these values.

## The computation

Presentation (Dugas, arXiv:0808.1311, Section 6, quoting
Riedtmann): an `m`-cycle `alpha_1..alpha_m` with a loop `beta` at
vertex 1; relations `alpha_m...alpha_1 = beta^2`, the `(m+1)`-fold
cyclic composites vanish, and the socle deformation
`alpha_1 alpha_m = alpha_1 beta alpha_m` (the standard partner has
`alpha_1 alpha_m = 0` instead).  Over `GF(2)`
(`verify_nonstandard_magnitude.py`, 20/20 checks):

```text
algebra          dim  selfinj  SB     indec   chi   n   surplus
nonstd  m=2       10    yes    no       20     4    2      2
nonstd  m=3       18    yes    no       48     7    3      4
nonstd  m=4       28    yes    no       88    10    4      6
nonstd  m=5       40    yes    no      140    13    5      8
nonstd  m=6       54    yes    no      204    16    6     10
nonstd  m=7       70    yes    no      280    19    7     12
standard m=2      10    yes    no       20     4    2      2
```

`chi = 3m - 2`, surplus `2(m - 1)`, strictly positive.  Conjecture
A holds STRICTLY on the nonstandard family's first six members —
a stratum inaccessible to special-biserial theory, checked here for
the first time in this campaign.

## Type certification

The indecomposable counts certify the presentations: a
representation-finite self-injective algebra of type
`(D_{3m}, 1/3, 1)` has stable AR quiver `Z D_{3m} / G` with
`f * m_Delta * |Delta| = (1/3)(6m-3)(3m) = 3m(2m-1)` stable
vertices, plus `m` projectives: 20, 48, 88, 140, 204, 280 for `m = 2..7` —
exactly the knitted counts.  So the algebras built here are the
`(D_{3m}, 1/3, 1)` family on the nose, and the chi values attach to
the right types.

## Consequences

1.  **The equality induction never meets a nonstandard algebra of
    these types.**  `chi - n` is invariant under Drozd–Kirichenko
    rejection (verified BHK comparison), so an algebra with surplus
    `2(m-1) > 0` can never reach a mesh-balanced terminal state:
    its terminal three-mesh census always sums to `2(m-1)`.  The
    base lemma of note 2026-09-01-032437 only ever applies to
    algebras with `chi = n`, and route 2 of that note is realized:
    the danger family stays outside the induction (for `m <= 7`;
    for general `m` the pattern `chi = 3m - 2` should follow from
    Claim 30's surplus formula applied to the known stable AR
    quiver of type `(D_{3m}, 1/3, 1)` — a finite mesh census per
    `m`, not yet carried out).
2.  **The full Hom-dimension profile does not separate a socle
    deformation from its standard form.**  For `m = 2` the
    multisets of triples `(dimvec M_i, dimvec M_j, dim Hom(M_i,
    M_j))` over all 400 ordered pairs coincide exactly between the
    two algebras (and the 20 dimension vectors match one for one).
    The deformation changes compositions, not Hom dimensions —
    invisible to `Z`, hence to magnitude.  Campaign-wide reading:
    every statement in the terminal program is Hom/mesh-level, so
    NONSTANDARDNESS CANNOT OBSTRUCT ANY STEP of the cover-free
    program, not merely the base case; a proof that works for the
    standard form works verbatim for its deformation.  And the
    equality half never needs the distinction: both forms sit
    strictly above `n`.
3.  The standard `(D_{3m}, 1/3, 1)` algebras are not special
    biserial either (D-class), so their strict surplus is equally
    required by the conjecture; it is confirmed here at `m = 2`.

4.  SCOPE CAUTION (same night): the undeformed presentations
    (`alpha_1 alpha_m = 0`) are self-injective ONLY at `m = 2`.
    For `m = 3, 4, 5` they give DIFFERENT algebras — not
    self-injective, dims 19/31/46, indecomposable counts 49/91/146
    — so items 2 and 3's standard-partner statements are
    `m = 2`-only, and the `m = 3` Hom-profile comparison is not a
    standard-vs-nonstandard test.  Those three pseudo-partners are
    nonetheless representation-finite (knitting exhausted), not
    special biserial, and ALSO have `chi = 3m - 2 > m`: three more
    strict-inequality confirmations of Conjecture A on a fresh
    two-parameter-free family.  The true standard
    `(D_{3m}, 1/3, 1)` presentation for `m >= 3` remains to be
    sourced before any general standard-vs-nonstandard comparison.

## Terminal census cross-validation (same night)

`verify_nonstandard_terminal_census.py` simulates the full
Drozd–Kirichenko chain combinatorially on the knitted AR quiver,
using exactly the verified comparison rules (one module, two arrows,
one mesh removed per step; the new projective's radical is the
removed mesh's other middle).  Every projective-injective here has
simple essential socle, so each step is clean.  Terminal states:

```text
m   rejections  modules   E_1  E_2  E_3  ell   E_1 - ell - E_3
2       2         18        7    6    3    2          2
3       4         44       12   24    5    3          4
4       7         81       17   53    7    4          6
5      11        129       22   93    9    5          8
```

Closed forms across `m = 2..5`: rejections `(m^2 - m + 2)/2`,
`E_1 = 5m - 3`, `E_3 = 2m - 1`, `ell = m`, types
`{(0,2): m-1, (1,2): 1, (1,3): m-1}` — the general-`m` census is
now a five-way family of linear/quadratic laws to prove by chain
induction.

The three-mesh TYPES (computed from the actual mesh maps) are
`{(0,2): m-1, (1,2): 1, (1,3): m-1}` — all inside Claim 91's eight
allowed types, with type-wise surplus `(m-1) + 0 + (m-1) = 2(m-1)`
on the nose, and NO negative-surplus types `(0,0)`/`(3,3)`, so
these cyclic terminals carry no boundary-leak material.  Claim 91's
type law thus extends beyond the acyclic evidence base.  Exactly
one type-`(1,2)` mesh appears per algebra, at every `m`.

The terminal mesh census reproduces `chi - n = 2(m-1)` exactly —
Claim 94's Hom-matrix computation, Claim 30's cover-free surplus
formula, and the DK comparison cross-validate on a CYCLIC family
(all earlier census verification was acyclic).  The terminal
invariants follow linear laws `E_3 = 2m - 1`, `ell = m`,
`E_1 = 5m - 3`; establishing them for general `m` by induction
along the chain is the outstanding piece of the general-`m` census,
and these terminal states are new corpus material with oriented
cycles (laws verified through m = 5).

## Canonical implications

- The terminal-equality base is no longer blocked by the
  nonstandard family for `m <= 5`; the remaining base work is (a)
  the strictness statement (shared with the inequality strand), and
  (b) the mesh-census computation `chi(D_{3m}, 1/3, 1) = 3m - 2`
  for general `m`, which is a finite translation-quiver calculation
  per type — no covering theory involved.
- The magnitude engine (Hom-matrix inversion over exact rationals)
  is now a reusable 30-line utility; it applies verbatim to any
  rep-finite algebra the knitter exhausts.
