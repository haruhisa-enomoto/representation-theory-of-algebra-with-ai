# Computation: growth bounds for the remaining small monomial corners

Date: 2026-10-02T01:57:53+09:00
Agent: /root
Status: verified-computationally

## Question and exact scope

For every finite-dimensional monomial algebra N with one vertex and three
loops, suppose exactly three quadratic words are normal, its quadratic
continuation graph has both an outdegree at least two and an indegree at
least two, and 7<=dim N<=10. Verify

    gamma(N) < (1+sqrt(4 dim N+9))/2,

where gamma(N)=limsup_i (dim Tor_i^N(k,k))^(1/i).

Letter permutations and word reversal identify cases. There are exactly
71 normal-word sets in this scope: 5, 12, 20 and 34 in dimensions seven,
eight, nine and ten, respectively. All 71 pass.

This is a complete finite lemma about local monomial algebras. Its use for
an unrestricted ambient algebra, including the separate theorem that bounds
the corner dimension, is justified in
[the proof note](../../threads/cartan-determinant-proof/notes/2026-10-02-015752-corner-betti-growth-excludes-peak-excess-three.md).
No ambient three-simple algebra was enumerated or tested.

## Conventions and encoding

The quiver has one vertex v and loops x,y,z. Multiplication traverses paths
left to right. The field used for all QPA calculations is QQ, and modules
are right modules. A normal-word set includes the empty word and is closed
under contiguous factors. The defining relations are its minimal forbidden
contiguous words.

The transition states are the simple module, labelled `*`, and cyclic
right ideals wN for nonempty normal words w. Only states reachable from
the simple module are used in the growth matrix. Isomorphic path ideals
need not be identified: each state still denotes a cyclic module with
one-dimensional top.

For each state the output gives the exact syzygy as a direct sum of
labelled cyclic path ideals. QPA computes the quotient, multiplication,
regular module, multiplication maps, images and kernels. It checks that
the proposed direct sum embeds in the regular module, is killed by the
cover, and has the full kernel dimension. There are 651 such kernel
decomposition checks across the 71 algebras.

The resulting nonnegative integer matrix M determines every Betti number
by `(M^i 1)_*`. This is an infinite-resolution conclusion from a finite
exact recurrence, not a finite-depth sample.

## Implementation and reproduction

- Program: [verify-small-trace-corner-growth.py](../../experiments/cartan-determinant-proof/verify-small-trace-corner-growth.py).
- Backend: source-faithful Python QPA Rust engine, distribution `qpa-rust`
  version 0.1.0; the session's `qpa` preflight passed.
- Other versions: Python 3.12.11; SymPy 1.14.0.
- Coefficients: exact rational numbers. No floating-point eigenvalues,
  randomized decomposition, or random seed is used.
- Exact command from the repository root:

```text
uv run python experiments/cartan-determinant-proof/verify-small-trace-corner-growth.py --output data/cartan-determinant-proof/small-trace-corner-growth.json
```

The default command generates the complete list, performs every QPA kernel
check, and writes the certificates. A separate lightweight check of coverage
and rational matrix inequalities is:

```text
uv run python experiments/cartan-determinant-proof/verify-small-trace-corner-growth.py --check-certificate data/cartan-determinant-proof/small-trace-corner-growth.json
```

This second mode does not independently replay the QPA maps; rerun the default
command for that. The two modes are not independent implementations.

## Certificate and result

Machine-readable output:
`data/cartan-determinant-proof/small-trace-corner-growth.json`.

Recorded file SHA-256:
`1cba0271f469bc1a4e791303c09c49fe8069dc4b0348719552a61b5dadc0f54c`.
The output includes its run timestamp, so a fresh run need not have the same
file hash; the scope, ordered cases, transition matrices and rational
certificates are deterministic.

For every matrix the certificate supplies a positive rational vector v and
the following rational c, with `c v-Mv=1`:

| Dimension | Cases | c |
| --- | --- | --- |
| 7 | 5 | 177/50 |
| 8 | 12 | 37/10 |
| 9 | 20 | 3853/1000 |
| 10 | 34 | 3999/1000 |

The verifier checks `c>1` and `c^2-c<dim N+2`. Nonnegativity of M gives
gamma(N)<=c, proving the required strict bound. Every positivity and
kernel check passed. The final full run took about 0.69 seconds; the
subsequent certificate check passed as well.

The field-wide interpretation uses the proof note's path-basis argument:
normal-word multiplication and prefix-minimal annihilator decompositions
are unchanged over any field. The QQ computation alone is not being
treated as a field-independence certificate.

The output is local and untracked under repository policy. The program,
this complete manifest and the mathematical proof are tracked.

## Canonical implications

This lemma supplies the finite step of the proof excluding Cartan peak
excess three in proof Claim 65. It does not resolve either whole-cell target.
