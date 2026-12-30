# Two gapped Ext-pattern counterexamples

Date: 2026-09-14T16:31:28+09:00
Agent: /root
Status: verified-computationally over GF(5); the linked symbolic proof is proved/agent

## Mathematical result

Let R=k(0→1→2→3→0)/rad⁴, M=R⊕S_0⊕S_1⊕S_2, and
A=End_R(M), with ordinary-composition multiplication. Write U_{i,l}
for the uniserial module with top S_i and length l. Set X=U_{2,3}
and Y=U_{0,3}.

The symmetric Ext-degree {1,4} operation on ref A gives add(M⊕X), with
eight indecomposables. Applying the operation again gives add(M⊕X⊕Y),
with nine. The dimensions of End_R(M) and End_R(M⊕X) are 25 and 34.

For the symmetric {1,3} rule, adjoining Y is allowed, although X was
originally forbidden by Ext³. Relative to M⊕Y, X has a periodic minimal
resolution whose three approximation kernels cycle through
X→U_{0,2}→U_{1,2}→X, with zero degree-one Ext defects at all steps.
The dual statement follows from reflection symmetry. This violates the
restriction condition; it does not refute bare idempotence of {1,3}.

The [proof note](../../threads/reflexive-categories/notes/2026-09-14-163128-gapped-ext-counterexamples-and-low-degree-classification.md)
provides explicit maps, all-field verification by the uniserial Hom rule,
and the resulting classification of coherent finite Ext patterns when
degree two is unrestricted on both sides.

## Exact computational scope

The verifier checks:

- the complete sixteen-object AR census of mod R over GF(5);
- both complete right approximation tables and their Ext¹ defects;
- right and dual Ext dimensions through degree four for every omitted object
  at both stages of the {1,4} counterexample;
- the exact first and second selected sets and the two algebra dimensions;
- the three minimal periodic approximation steps for the {1,3} example,
  and right and dual vanishing through degree six as a finite check.

All-degree vanishing is proved by the displayed cycle and dimension shifting,
not inferred from the six-degree check. Field independence is likewise the
symbolic proof's conclusion, not the finite-field computation's scope.

## Reproduction

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
PYTHONPATH=. uv run python experiments/reflexive-categories/verify_gapped_ext_counterexamples.py --write
PYTHONPATH=. uv run python experiments/reflexive-categories/verify_gapped_ext_counterexamples.py
uv run pytest -q tests/test_relative_generator_ext_qpa.py
```

Local certificate: `data/reflexive-categories/gapped-ext-counterexamples.json`.
The `--write` invocation regenerates it; the other invocation recomputes
the small witness and compares its invariant payload with the saved file.
No discovery search is required. Data outputs are ignored by Git.

Engine: qpa-rust 0.1.0 through its Python bindings, exact coefficient field
GF(5), finite-dimensional right modules. Paths are written in traversal
order. The proof's endomorphism algebra uses ordinary composition. The
opposite-side calculation uses D M,D X over Rop; vector-space duality D
must not be confused with the algebra dual denoted by *.

The reusable helper is `lib/relative_generator_ext_qpa.py`. Every module,
map, Hom space, kernel and cokernel is computed by QPA. The helper's tests
compare its regular-generator case against QPA's ordinary Ext and syzygy
operations over GF(2) and GF(5), and reject a nonsurjective approximation.
