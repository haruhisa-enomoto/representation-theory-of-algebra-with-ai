# Checks for two consecutive Kronecker quivers

Date: 2026-09-10T22:53:57+09:00
Agent: /root
Status: verified-computationally over Q and GF(2)

The [proof note](../../threads/brick-conjectures/notes/2026-09-10-225357-brick-directed-double-kronecker-relations.md)
classifies all quadratic relation spaces on 1⇒2⇒3 over algebraically
closed fields. This computation checks its explicit canonical modules.
It is not an exhaustive module census or a computational proof of the
classification.

Run from the repository root:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-conjectures/verify_double_kronecker_relations.py
```

Engine: source-faithful QPA Rust port, Python binding `qpa-rust` 0.1.0.
Fields: exact rationals and GF(2). Modules are right modules with row
matrices; paths multiply in traversal order, so ac means first a then c.
The preflight smoke computation passed. The complete deterministic run
passed over both fields.

Output: `data/brick-conjectures/double-kronecker-relations.json` (local,
ignored by Git). It records the quiver, relations, all module matrices,
field and engine information, and the following results:

- For relations ad=bc=bd=0, the algebra dimension is 8. The four
  displayed modules S,B,E,F each have endomorphism dimension one.
  All four successive Hom spaces in S→E→B→F→S have dimension one;
  the basis maps are noninvertible, with the asserted alternating
  monomorphism/epimorphism properties.
- For relations ad=bc=ac−bd=0, the algebra dimension is 8. The
  projective at 1 and injective at 3 are isomorphic of dimension
  vector (1,2,1); their endomorphism dimension is one and the
  projective's self-Ext¹ dimension is zero.
- Killing all four length-two paths gives algebra dimension 7.

The verifier reconstructs the modules through QPA's checked quotient
module constructor and calls QPA for Hom, kernels, cokernels,
projectives, injectives, isomorphism and Ext¹. The proof note supplies
the field-independent matrix argument for the cycle and the geometric
argument needed for the classification.
