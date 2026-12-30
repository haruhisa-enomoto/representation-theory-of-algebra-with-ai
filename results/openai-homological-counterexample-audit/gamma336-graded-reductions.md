# Graded checks of reductions below dimension 336

Date: 2026-10-19T12:36:54+09:00
Agent: /root (Codex)
Status: verified-computationally over Q; all-family conclusions use the
[graded Euler proof](../../threads/openai-homological-counterexample-audit/notes/2026-10-19-123654-graded-obstructions-to-smaller-fdc-quotients.md).

The complete finite check passes for 256 single canonical return-path
quotients, 30 proper nonempty vertex corners, the eight possible nonzero
dimensions of a subspace of the degree-six socle, and five consecutive
vertex quotients of sizes three and four. Every case has a non-Laurent
graded Euler coordinate for the stated module Hilbert vector.

## Reproduction

From the repository root, with the original presentation certificate present:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/openai-homological-counterexample-audit/check_gamma336_graded_reductions.py \
  --output data/openai-homological-counterexample-audit/gamma336-graded-reductions.json
```

If the input is absent, first regenerate it with the command in
[gamma336-verification.md](gamma336-verification.md). The new verifier reads
that JSON presentation; it does not import an experiment as a library.

Backend: qpa-rust 0.2.1 through Python, exact rational coefficients. SymPy 1.14.0
computes polynomial Cartan inverses over Q(z). The output records the runtime
versions and hashes of the verifier and input certificate. Preflight passed.
There is no random sampling or candidate cap.

Conventions: right modules over A=A_l^op, QPA traversal products, rows of
the Cartan matrix indexed by indecomposable right projectives, and all
arrows of degree one. For quotients by an arrow, that arrow is removed from
the quiver and its terms are set to zero in the relations. Longer path
quotients add the indicated homogeneous relation. QPA computes each
quotient and its canonical basis. Counting basis endpoints and lengths
gives the graded Cartan matrix; its value at z=1 is checked against QPA's
ordinary Cartan matrix and its total dimension against QPA's dimension.

## Certificate and expected results

Local output:
`data/openai-homological-counterexample-audit/gamma336-graded-reductions.json`.
It contains every tested path or vertex set, each graded Cartan matrix and
Hilbert vector, all reduced Euler coordinates, and an explicit coordinate
with a denominator having at least two terms. Data remains untracked.

- The original algebra has dimension 336, graded Cartan determinant 1,
  and N_0 Euler coordinates `(z^4,-z^3,z^2,-z,1)`.
- All 256 distinct canonical basis paths containing a return are tested.
  Six quotients have integral ungraded N_0 Euler coordinates; their
  dimensions are 273, 273, 309, 309, 323, 323. All six fail the graded test.
- All 30 proper corners fail the graded test on the restricted family.
- For a socle subspace of dimension r=1,...,8, the last coordinate is
  `1/(1-16r z^10)`. This depends only on r, so the calculation covers every
  subspace, not just coordinate subspaces.
- The two four-vertex interval quotients have dimension 183 and the three
  three-vertex interval quotients have dimension 67. The truncated exterior
  families fail the graded test on all five.

Multiplying a Hilbert vector by m+1 cannot cancel a nonmonomial denominator.
Thus the proof excludes finite projective dimension for every m in the
specified families. It does not establish finite finitistic dimension of
any of these algebras or exclude different witness families.
