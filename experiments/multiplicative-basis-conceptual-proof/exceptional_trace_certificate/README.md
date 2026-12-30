# Exceptional return-trace certificates

`check.py` discovers monic rules with QPA and verifies integral certificates
for Z⟨x,y⟩/(x^m,y^3,(x+y)^2), m=3,4,5. It checks complete normal-word bases,
ordinary traces modulo arm powers, the reflected m=3 trace, and the D4/E7
adjacency recurrences used for deletion exclusions.

The verification mode uses only Python integers and the standard library.
It checks ideal membership, termination, all intersecting word ambiguities,
normal-word closure and integral presentation reductions. It does not use
a finite-field proxy for rational or integral arithmetic.

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/multiplicative-basis-conceptual-proof/exceptional_trace_certificate/check.py generate data/multiplicative-basis-conceptual-proof/exceptional-trace-certificate/certificate.json --self-test
uv run python -S experiments/multiplicative-basis-conceptual-proof/exceptional_trace_certificate/check.py verify data/multiplicative-basis-conceptual-proof/exceptional-trace-certificate/certificate.json --self-test
```

See the [results and regeneration manifest](../../../results/multiplicative-basis-conceptual-proof/exceptional-trace-certificate-2026-09-19.md)
for exact scope, tables, versions and the local certificate hash. This is a
one-off research program, not a library API.
