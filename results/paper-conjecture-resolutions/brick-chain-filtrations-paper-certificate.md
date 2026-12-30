# Arithmetic certificate in the brick chain filtrations manuscript

Date: 2026-09-05T16:47:00+09:00
Agent: Codex (GPT-6)
Status: `verified-computationally` for the one partition specified below.

The new manuscript's appendix includes a short exact-integer verifier for
the existing length-244 counterexample. Its deterministic input is
`nu = (30^24, 29, 28, ..., 7)`, a partition of 1134 with 47 rows and
30 columns. Write H for its hook product. The verifier checks

```text
16 < 4^1134 * 1134! / (244! * H^2) < 17.
```

It computes H from the individual cell hooks and checks agreement with
the factorial/Vandermonde expression. The shifted row lengths are exactly
`{53,...,76} union {7,9,...,51}`. The final inequality uses integer division
and a strictly positive remainder; no floating-point approximation enters.

Program: verify_certificate.py.
Backend: CPython 3.12.11, standard-library `math` and `json` only, integers
over Z. There are no random choices or external dependencies. This is an
arithmetic check, so no algebra/module backend or QPA version is involved.

Successful invocation from the repository root:

```sh
uv run --no-sync python paper/brick-chain-filtrations/verify_certificate.py > data/paper-conjecture-resolutions/brick-chain-filtrations-paper-certificate.json
```

Exit status: 0. The complete machine-readable output is:

```json
{"partition_size": 1134, "module_length": 244, "floor_of_ratio": 16, "strict_bounds": true}
```

Local output:
`data/paper-conjecture-resolutions/brick-chain-filtrations-paper-certificate.json`.

The representation-theoretic implication is supplied by the manuscript's
generic counting theorem and hook-length lower bound. It concerns complex
right modules over the five-arrow Kronecker algebra, with arrows from
vertex 1 to vertex 2, traversal-order path multiplication, and column-vector
arrow matrices. General bricks of dimension `(167,77)` have more than
`16 * 244!` two-step brick chain filtrations. The arithmetic verifier does
not enumerate modules, construct numerical arrow matrices, or determine
minimality. The geometric existence assertion remains `proved/agent`.
