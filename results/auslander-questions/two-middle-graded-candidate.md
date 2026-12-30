# Finite checks for a two-middle quotient candidate

Date: 2026-09-10T00:19:25+09:00
Agent: /root

Status: local conditions and eleven designated sequences verified over F₅;
the global almost split middle-term bound remains open.

The algebra has vertices o,a,b and dimension 20. The new projective has
indecomposable radical of dimension vector (0,2,1), but its simple quotient
has two almost split middle summands. This is only a candidate for AUS-047:
α(A)≤2 has not been proved.

The engine is the source-faithful QPA Rust port through its Python binding,
`qpa-rust` version 0.1.0. Conventions are right modules, row action matrices,
and traversal-order path multiplication over F₅. The session's QPA preflight
passed. The file records the exact presentation through its generator,
canonical modules and middle summands through arrow matrices, and all
finite checks below.

Generate:

```bash
uv run python experiments/auslander-questions/verify_two_middle_graded_candidate.py --output data/auslander-questions/two-middle-graded-candidate/certificate.json
```

Verify the saved modules and recompute the designated sequences:

```bash
uv run python experiments/auslander-questions/verify_two_middle_graded_candidate.py --output data/auslander-questions/two-middle-graded-candidate/certificate.json --verify
```

The verifier compares middle modules up to isomorphism. The saved engine
version is provenance, not a compatibility gate.

| Sequence | Source dimension | Middle dimension | End dimension | Middle count |
|---|---|---|---|---|
| Starting at P_o | (1,2,1) | (2,10,7) | (1,8,6) | 1 |
| Starting at P_a | (0,4,4) | (2,6,6) | (2,2,2) | 1 |
| Starting at P_b | (0,4,4) | (1,5,4) | (1,1,0) | 1 |
| Ending at I_o=S_o | (2,8,8) | (3,8,8) | (1,0,0) | 2 |
| Ending at I_a | (4,14,15) | (6,18,19) | (2,4,4) | 2 |
| Ending at I_b | (2,8,7) | (3,12,11) | (1,4,4) | 2 |
| Starting at rad P_o | (0,2,1) | (2,12,8) | (2,10,7) | 2 |
| Starting at rad P_a | (0,3,4) | (2,9,10) | (2,6,6) | 2 |
| Starting at rad P_b | (0,4,3) | (1,9,7) | (1,5,4) | 2 |
| Ending at K_a⊂I_a/soc I_a | (4,10,11) | (5,13,15) | (1,3,4) | 2 |
| Ending at K_b⊂I_b/soc I_b | (1,4,3) | (1,8,6) | (0,4,3) | 2 |

The local quotient sequence is included in the injective list. The verifier
also checks that all three projective radicals are indecomposable and that
I_o/soc I_o=0, I_a/soc I_a=S_o⊕K_a, and I_b/soc I_b=S_o⊕K_b.
Thus the list covers every sequence containing a projective or injective
middle summand, as well as all sequences starting at projectives or ending
at injectives. The schema-2 certificate supersedes the earlier seven-sequence
scope.

These checks are not an exhaustive census. The
[completeness and translation argument](../../threads/auslander-questions/notes/2026-09-10-001925-complete-projective-and-injective-middle-checks.md)
shows that they control every τ-orbit reaching a projective or injective,
over F₅. Two-sided infinite τ-orbits remain. The independent
[graded-base proof](../../threads/auslander-questions/notes/2026-09-10-000913-two-middle-bound-for-the-graded-exterior-base.md)
has algebraically closed characteristic-not-two scope; those field scopes
are not silently combined.

[Construction and exact remaining gap](../../threads/auslander-questions/notes/2026-09-09-234340-twenty-dimensional-two-middle-candidate.md). Generation and isomorphism-based replay both passed.
