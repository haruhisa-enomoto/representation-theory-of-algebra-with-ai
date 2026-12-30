# Exact small checks for the three-arrow construction and two-arrow field obstruction

Date: 2026-10-02T17:47:14+09:00
Agent: Codex (Astra, high)
Status: verified-computationally in the stated finite scope

Run from the repository root:

```bash
uv run python experiments/grothendieck-monoid-cancellation/kronecker_ray_witness.py
```

Backend: Python 3.12.11; source-faithful QPA Rust binding qpa-rust 0.1.0. Required QPA preflight
passed in this session. Right modules, row actions, all arrows 1 -> 2, no
relations other than those of the path algebra. All coefficients are exact.

Scope: three-arrow M_2 and M_3 over GF(2), GF(3), with arrows identity, cyclic
permutation, E_11. Four endomorphism checks give dimension one; four source-simple
Hom checks vanish; 70 dimension-(1,1) presentations have Hom dimension zero
except the zero-arrow presentations, whose Hom dimension is n and whose maps
kill the source component. This excludes monomorphisms of dimension (1,1).
The two-arrow GF(2) witness has arrows identity and [[0,1],[1,1]]; all four
dimension-(1,1) presentations were checked, with the analogous Hom pattern,
and its endomorphism dimension is two.

The certificate includes every arrow matrix and every Hom output. The verifier
is a small closed check, not a search. It does not compute an infinite torsion-free
closure. The general closure and all-field assertions are proved in the note.

Local untracked output: `data/grothendieck-monoid-cancellation/kronecker_ray_witness.json`.
Output SHA-256 for this run: `fce6d82f6c8da50ae415e37985ebe3834c4d3cce716c9d76686978e6ba1ad21d`.
The midpoint output includes runtime, so its hash can change on rerun.

Interpretation and proof: [question dossier](../../threads/grothendieck-monoid-cancellation/notes/2026-10-02-174714-dimension-monoid-holes-and-tame-boundary.md).
