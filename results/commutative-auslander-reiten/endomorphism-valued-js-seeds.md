# Endomorphism-valued JS seeds: universal identities and a rational example

Date: 2026-10-28T06:21:08+09:00
Agent: /root
Status: verified-computationally in the stated finite algebras; the
bounded-degree argument and extension nontriviality are proved separately
in the [research note](../../threads/commutative-auslander-reiten/notes/2026-10-28-062108-endomorphism-valued-seeds-and-scalar-extensions.md).

The program uses qpa-rust 0.2.1 over Q and right row-vector modules.
All algebra, module, Hom, image and kernel operations use native QPA.
No experiment is imported as a library, and there is no random input.

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/commutative-auslander-reiten/endomorphism_valued_js_seeds.py --generate data/commutative-auslander-reiten/endomorphism-valued-js-seeds.json
```

The completed run checks two separate constructions:

| Calculation | Exact scope and result |
|---|---|
| Universal coefficient algebra | Q[e]⊗Q⟨C,J,K⟩ truncated in total degree four; dimension 58 |
| Universal action table | A 696-dimensional module over a 48-dimensional ring; all relations hold |
| Coefficient degree bound | Every tested fiber identity has degree at most three, below the truncation |
| Rational coefficient module | N(1/6859), dimension 20, top dimension 4 |
| Noncommuting parameters | C=1+g₁, J=H, K=g₂; commutator [C,J] has rank 7 |
| Coupled module | Dimension 240 over the 96-dimensional nonsplit ring; B-restriction N¹² |
| Three scalar translation extensions | Middle dimension 480; injection, surjection and kernel dimensions all 240; composite zero |

The universal calculation is an exact polynomial-identity certificate:
the free central-e algebra has no truncation relation in degrees at most
three, and its truncated regular representation is faithful. The note
supplies the resulting all-parameter argument. The three extension
checks establish actual exact sequences; their linear independence and
nontriviality come from the trace proof, not a numerical computation
of the entire Ext group. All-degree regular-target vanishing for the
rational instance uses the earlier positive-gap proof and the relative
Frobenius comparison.

The note also proves a quantitative bound using the split semisimple
quotient of the coefficient End algebra. Its odd-characteristic scope
comes from the universal coefficients lying in Z[1/2] and the separate
linear-algebra argument, not from native finite-field samples.

The ignored local artifact is
`data/commutative-auslander-reiten/endomorphism-valued-js-seeds.json`:
11,703 bytes, SHA256
`f7d24502b8cf1d6412e45db66045c0a2a2585f361ed5ec06e788575ab99e3029`.
It records the action table, degree bounds, native coefficient and
parameter matrices, dimensions and exact-sequence checks. All assertions
passed in the complete generation run.

Reconstruction is available with:

```bash
uv run python experiments/commutative-auslander-reiten/endomorphism_valued_js_seeds.py --verify data/commutative-auslander-reiten/endomorphism-valued-js-seeds.json
```

This compares every mathematical field, while treating the engine
version as provenance rather than a compatibility gate. No separate
replay or independent audit was undertaken; neither is presented as
additional evidence. No ARC counterexample is claimed.
