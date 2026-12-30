# An eight-vertex counterexample to real-rootedness

Date: 2026-09-11T16:21:12+09:00
Agent: /root
Status: verified-computationally over Q, F2 and F5; extension to C proved/agent

For the algebra with arrows 0→1, 0→2, 0→3, 4→0, 4→5, 4→6 and 7→6,
and every path of length two zero, the wide-subcategory rank polynomial is

```text
1 + 31x + 231x² + 689x³ + 980x⁴ + 689x⁵ + 231x⁶ + 31x⁷ + x⁸.
```

It has four real roots and four nonreal roots. The algebra has dimension 15
and exactly 31 indecomposable modules, all bricks. This gives a negative
answer to Aoki–Higashitani–Iyama–Kase–Mizuno's real-rootedness question,
arXiv:2203.15213v4, `source/arxiv-source.tex`, lines 1609–1614(a).
The [proof](../../threads/brick-conjectures/notes/2026-09-11-162327-finite-wide-rank-polynomials-need-not-be-real-rooted.md)
explains completeness, scalar extension and the polynomial identity.

## Reproduction

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
PYTHONPATH=. uv run python experiments/brick-conjectures/verify_nonreal_wide_polynomial.py --generate
PYTHONPATH=. uv run python experiments/brick-conjectures/verify_nonreal_wide_polynomial.py
```

The preflight passed before the session's QPA computations. The generator
uses the source-faithful Rust QPA port through Python, distribution
`qpa-rust` 0.1.0, with SymPy 1.14.0. The coefficient fields are Q, F2 and F5.
Modules are right modules represented by row-vector arrow matrices in the
displayed arrow directions. The relation ideal is the square of the arrow
ideal; no reversed path convention is implicit.

The deterministic local outputs are:

- `data/brick-conjectures/nonreal-wide-polynomial.json`: presentation,
  31 explicit integral matrix modules constructed over Q, their full 31×31
  rational Hom-dimension table, and polynomial coefficients.
- `data/brick-conjectures/nonreal-wide-polynomial.verification.json`:
  reconstruction results over all three fields, finite-field knitting
  completeness, exact Dynkin subcategory counts and root checks.

These files are intentionally untracked. The commands regenerate them; no
search output or scratch file is needed as input.

## What is checked

The generator constructs the two hereditary Dynkin catalogs D4 and D5 by
inverse Auslander–Reiten translation from projectives. It checks the expected
12 and 20 distinct dimension vectors, inflates them into the displayed
algebra, and identifies the common simple at 0. The proof supplies the
direct-sum decomposition showing that these are all indecomposables.

The verifier reconstructs all certificate modules with QPA and checks all
961 Hom dimensions over Q, F2 and F5, including one-dimensional endomorphism
spaces. Over each finite field it independently closes the full AR-knitting
queue, obtains 31 indecomposables, and matches them to the certificate.
QPA's decomposition backend is finite-field-only, so rational completeness
uses the proof's Dynkin argument. This is an alternate enumeration using the
same QPA engine, not an independent implementation of module theory.

The maintained ordered-clique enumerator counts every semibrick directly.
This differs from the clique-polynomial recursion used during discovery.
It also verifies the D4, D5 and A4 subcategory coefficient lists
`[1,12,24,12,1]`, `[1,20,70,70,20,1]` and `[1,10,20,10,1]`, and checks their
gluing identity against the whole-category count.

For `q(y)=y⁴+31y³+227y²+596y+520`, exact symbolic arithmetic checks
`W(x)=x⁴q(x+x⁻¹)` and `discriminant(q)=-94385808`. Exact rational root
isolation gives one real root of W in each of `(-22,-21)`, `(-5,-4)`,
`(-1/4,-1/5)` and `(-1/5,0)`, and no others. The proof gives a second
explanation using the negative quartic discriminant and sign changes.

The result is a certified counterexample, not evidence that every algebra
in an explored family has been classified. No minimality or publication
priority is asserted. The authoring agent checked the proof; owner checking
remains pending.
