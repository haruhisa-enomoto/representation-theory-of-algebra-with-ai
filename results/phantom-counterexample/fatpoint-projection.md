# Computation: modules for the finite-hull projection construction

Date: 2026-09-25T13:23:35+09:00
Agent: codex /root
Status: `verified-computationally` over Q in the stated finite scope.

## Scope and presentation

For each n in {2,3,4,5,6}, check the algebra with arrows
`a,b:1->2`, `c_0,...,c_(n-1),e:2->3` and relations

    a*c_(i+1)-b*c_i     (0<=i<n-1),
    b*c_(n-1),
    a*e-b*e.

Products are in traversal order. Modules are right representations with
row matrices. Both U and E have dimension vector (1,1,1): U has
`a=c_0=1` and all other arrows zero; E has `a=b=e=1` and all c_i zero.

## Reproduction

- Program: [verify_fatpoint_projection.py](../../experiments/phantom-counterexample/verify_fatpoint_projection.py).
- Backend: source-faithful `qpa-rust` 0.1.0 Python binding.
- Field: exact rationals. No random choices or search.
- Local output: `data/phantom-counterexample/fatpoint-projection.json`.

From the repository root:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/phantom-counterexample/verify_fatpoint_projection.py
```

## Decisive output

All five cases pass. The algebra dimensions are respectively
11,13,15,17,19. Every case has simple projective dimensions (2,1,0).
The twenty Hom/Ext triples, in degrees 0,1,2, are

| Pair | Triple, in every tested case |
|---|---|
| U,U | (1,1,1) |
| E,E | (1,0,0) |
| U,E | (0,0,1) |
| E,U | (0,0,1) |

The data's projected profile and deformation-hull fields are evaluations
of the formulas proved in the [construction note](../../threads/phantom-counterexample/notes/2026-09-25-132335-fatpoint-projection.md), not separate engine computations. The all-n theorem, higher products,
and formal deformation hull use that proof. The verifier checks only
the stated finite module inputs and does not certify an ordinary-simple
counterexample.
