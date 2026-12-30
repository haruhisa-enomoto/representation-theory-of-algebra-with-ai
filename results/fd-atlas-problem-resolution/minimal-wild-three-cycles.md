# Exact checks for the twelve-simple minimal wild algebra

Date: 2026-11-20T22:04:58+09:00<br>
Agent: Codex (GPT-6.2 Astra)<br>
Status: verified-computationally for the finite identities below.

[Full proof and audit handoff](../../threads/fd-atlas-problem-resolution/notes/2026-11-20-220458-minimal-wild-three-cycles.md). From the WSL checkout, run

```bash
sage -python experiments/fd-atlas-problem-resolution/verify_minimal_wild_three_cycles.py --output data/fd-atlas-problem-resolution/minimal-wild-three-cycles.json
```

The [SageMath 9.5 verification program](../../experiments/fd-atlas-problem-resolution/verify_minimal_wild_three_cycles.py) uses exact rational matrix ranks and integer signs. For each of the fourteen possible deleted arrows it propagates signs from vertex zero, checks **all** surviving edge equations, and records a central generator squaring to 2, 3 or 5. Before deletion only the constant basis monomial is invariant. The eleven identity-labeled edges constitute a tree, the graph has twelve vertices, and the rational algebra has dimension 208. For each of the three quadratic fields, the two four-by-four test representations have commutant of dimension two with a generator squaring to the indicated prime. These tests concern the explicit graph and field identities. The assertion about every functor and every quotient follows from the proof.

Output: `data/fd-atlas-problem-resolution/minimal-wild-three-cycles.json`. SHA-256: `b9f33625edc529e79c415221e39afe8a26cc9e5a5f13f11083cd3a000e80e33e`.
