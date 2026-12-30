# Minimal rational seed bimodule resolution through degree six

Date: 2026-10-09T09:12:51+09:00
Agent: /root
Status: verified-computationally, for the stated finite prefix

Python QPA computes and verifies projective degrees 0 through 6 of the
minimal bimodule resolution of the ten-dimensional rational algebra

    C=Q Q_0/(x², utu−3xu, tut−6tx),

where Q_0 has vertices e,f, loop x:e→e, and arrows u:e→f, t:f→e.
Paths multiply in traversal order.

The projective dimensions are (52,84,84,84,84,84,84). Their multiplicities
at the enveloping vertices (ee,ef,fe,ff) are (1,0,0,1) in degree 0 and
(1,1,1,0) in each checked positive degree. Each kernel has dimension 42
and dimension vector (16,10,10,6).

## Manifest

- Program: `experiments/auslander-reiten-counterexample/check_minimal_seed_bimodule_prefix.py`.
- Local output: `data/auslander-reiten-counterexample/minimal-seed-bimodule-prefix.json`
  (ignored by Git; approximately 1 MB).
- Exact invocation from the repository root:

  ```text
  uv run python experiments/auslander-reiten-counterexample/check_minimal_seed_bimodule_prefix.py --output data/auslander-reiten-counterexample/minimal-seed-bimodule-prefix.json
  ```

- Backend: Python QPA binding, `qpa-rust` 0.1.0; Python 3.12.11.
- Run: 2026-10-09T09:10:30+09:00; elapsed 11.24 seconds for the complete
  computation, checks and in-memory certificate construction.
- Python QPA preflight passed in this session. No GAP call is used.
- Field: Q with exact rational coefficients, q=2; deterministic inputs.
- Module convention: QPA right modules over its enveloping-algebra
  construction; row-vector action and traversal-order path products.

The certificate contains the diagonal and projective module action matrices,
all differential vertex matrices, projective multiplicities, and kernel and
image dimension vectors. The verifier checks:

1. The quotient dimension is 10 and the diagonal dimension vector is (4,2,2,2).
2. Every computed term is projective and has the recorded top multiplicities.
3. The augmentation is onto; successive differentials compose to zero.
4. Image and preceding-kernel dimension vectors agree, certifying exactness
   at the diagonal and projective degrees 0 through 5.
5. The maps induced on tops are zero in degrees 1 through 6, certifying
   minimality of those differentials.

Nothing is inferred about periodicity or ranks beyond the verified prefix.

The output also records arithmetically derived dimensions of the induced
tensor-square projective terms:

    (43264,139776,252672,365568,478464,591360,704256).

These use that each vertex projective of T=C⋉(DC)_beta has twice the
dimension of its C counterpart on each side. The mathematical comparison
with the bar construction is in the
[compression note](../../threads/auslander-reiten-counterexample/notes/2026-10-09-091251-compression-and-single-factor-obstruction.md).
The induced modules, their differentials, the reduced connecting bimodule,
and the final counterexample algebras were not materialized by this run.
