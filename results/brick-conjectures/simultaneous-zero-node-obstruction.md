# Certificate for incompatible zero-node decompositions

Date: 2026-09-11T18:32:12.785032+09:00
Agent: /root
Status: verified-computationally over Q, F2 and F5; all-field proof is proved/agent

The seven-dimensional algebra A=k(1 ⇄ 0 ⇄ 2)/J² has nine indecomposables
and a 20-element wide lattice, with rank counts (1,9,9,1). It has a symmetric
Boolean decomposition, and each leaf split can be respected separately.
No decomposition respects both leaf splits. The negative certificate is a
unique atom and unique rank-two element in one membership region which
are not comparable. It does not rely on a solver declaring unsatisfiability.

The [proof](../../threads/brick-conjectures/notes/2026-09-11-182930-simultaneous-zero-node-compatibility-can-fail.md) supplies completeness over every field and extends
the obstruction to A times k^r. The complete Hom table is field-independent
because all Hom equations between the thin modules are scalar equalities
or zero equations.

The computation uses the Python bindings of qpa-rust 0.1.0, Python 3.12.11,
right modules with row-vector arrow actions, and path multiplication in
traversal order. Every length-two path is zero. The session's QPA preflight
passed. Module operations and Hom dimensions are computed by QPA; the
maintained finite torsion and wide reconstruction libraries recover the
poset. The positive partitions and the missing comparability are checked
without any SAT solver.

From the repository root:

```bash
PYTHONPATH=. uv run python experiments/brick-conjectures/verify_simultaneous_zero_node_obstruction.py --generate
PYTHONPATH=. uv run python experiments/brick-conjectures/verify_simultaneous_zero_node_obstruction.py
```

Generation and verification completed successfully. No coverage cap or
random choice is used. The complete nine-module list comes from the
all-field proof, not a bounded module search.

The local data outputs are:

- `data/brick-conjectures/simultaneous-zero-node-obstruction.json`: module
  presentations, complete Hom table, all wide subcategories and membership
  signatures, the incomparable witness pair, and three positive partitions.
- `data/brick-conjectures/simultaneous-zero-node-obstruction.verification.json`:
  the exact fields, version, scope and verification results.

The positive partitions each consist of one B3 and six B1 blocks. Their
indices refer to wide subcategories sorted by `(rank, mask)`. Signatures
0,1,2 mean common, incoming-arrow quotient only, and outgoing-arrow quotient
only, respectively, in the order of leaves 1 and 2. The impossible pair
has signature (2,2).

This is an obstruction to an auxiliary induction requirement, not a
counterexample to Enomoto's Boolean-decomposition conjecture.
