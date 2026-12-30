# Small-valued species length certificate

Date: 2026-10-12T21:04:44+09:00
Agent: OpenAI assistant in pi
Status: verified-computationally at the finite scope below; the unbounded species consequence is proved/agent in the linked mathematical note, not independently audited.

## Question and mathematical interface

For the three-vertex Cartan matrix

```text
C = ((2,-a,0), (-b,2,-c), (0,-d,2)),
```
with `(ab,cd)=(3,2)` or `(3,3)`, supply a vector of every positive total height
which is realized by an indecomposable over any infinite coefficient field.
There are exactly eight labelled choices of the positive integer pairs.

The [mathematical proof](../../threads/no-gap-indecomposable-lengths/notes/2026-10-12-210444-hereditary-species-and-radical-square-zero-no-gap.md),
Sections 1–5, supplies the two interfaces not checked by this program:

- `B(beta,alpha-beta)<0` for all nontrivial integral splits of alpha implies
  a nonempty rational open set of bricks over every infinite field;
- every non-Dynkin symmetrizable valued graph has an affine, high-edge, or
  one of these three-vertex subgraphs.

Actual vertex division-ring dimensions are one common positive multiple of
the listed primitive symmetrizer. Multiplication by this scalar preserves
all strict signs. No coefficient field or algebra presentation is sampled.

## Exact closed scope

The verifier checks:

- all eight Cartan choices, without duplicates;
- the diagonal symmetrizer equations;
- in each row, a strictly positive vector p with `Cp<=0` and `q(p)<0`;
- one such vector v_r for each residue modulo `sum(p)`;
- every height below `max_r sum(v_r)`, using 76 explicit prefix vectors in
  total (the largest prefix height is 13);
- every nonzero proper coordinatewise subvector beta of those vectors:
  2,339 strict polar inequalities in total.

The eight thresholds are `10,14,14,14,7,10,8,7` in the program's row order.
For height n at least its row's threshold, choose the congruent v_r and use
`v_r+t*p` with `t=(n-sum(v_r))/sum(p)>=0`. Linearity of the fundamental-region
inequalities and positivity of the support cover all later heights. That
unbounded argument is human proof, not a finite search extrapolation.

All witness vectors and tail data are embedded as explicit constants in the
tracked checker; the ignored output is not needed to reconstruct them.

## Program, invocation, and environment

Program:
`experiments/no-gap-indecomposable-lengths/verify_small_valued_species_lengths.py`

Run from the repository root:

```bash
uv run python experiments/no-gap-indecomposable-lengths/verify_small_valued_species_lengths.py
```

Backend: Python 3.12.11, standard library only, exact arbitrary-precision
integers. No algebra/module operations, QPA, floating point, random seeds,
external dependencies, or search caps. The checker is one-off experiment
code, not an imported library.

Successful run: 2026-10-12, output `PASS`, eight rows, 76 prefix vectors,
2,339 split inequalities. In addition to every split, the checker validates
input coverage, each witness height, every residue, and every tail inequality.
No second implementation or independent mathematical audit was commissioned.

Machine-readable output:
`data/no-gap-indecomposable-lengths/small-valued-species-length-certificate.json`

SHA256 of this run's JSON:
`0943ba6e5550696ad6689e9a78973d22e76a144cc6c26752ce3a51dc3f94dbea`

The output records the Python version, all witness tables, maximum split
polar values, and row counts. Its hash can change with recorded environment
metadata; mathematical verification is performed from the explicit integers,
not gated on a hash.
