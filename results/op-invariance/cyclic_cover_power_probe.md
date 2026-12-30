# Finite tests of multiplicativity under cyclic grading covers

Date: 2026-11-12
Agent: Codex /root
Status: verified-computationally over GF(2), with split scalar extension
proved/agent to its algebraic closure; universal OP remains open

The proposed identities R_Q(A_m;q)=R_Q(A_1;q)^m and
R_S(A_m;q)=R_S(A_1;q)^m **fail** for the preprojective algebra of type A4.
Its twofold cover has coefficient 21,238 at q^8, versus 21,240 in the square
of the base profile. Q and S agree coefficientwise in every case below.
The earlier nine positive tests remain valid; they do not establish a general
power law. These explicit gradings have not been identified with the
categorical grading of claim 34.

The generator checks that every computed indecomposable has one-dimensional
endomorphism residue field. The
[split scalar-extension lemma](../../threads/op-invariance/notes/2026-11-12-020510-split-scalar-extension-and-covering-power-counterexample.md)
therefore transports these finite closure profiles to an algebraic closure of
GF(2). This extension argument is proved/agent and has not been independently
audited or owner-checked.

| Presentation | Period | Algebra dimension | Indecomposables | Closed sets on either shore |
|---|---:|---:|---:|---:|
| preprojective_a4 | 1 | 20 | 40 | 46,968 |
| preprojective_a4 | 2 | 40 | 80 | 2,205,451,748 |
| preprojective_a4 | 3 | 60 | 120 | 103,572,946,464,696 |
| loop_through | 1 | 7 | 13 | 150 |
| loop_through | 2 | 14 | 26 | 22,500 |
| loop_through | 3 | 21 | 39 | 3,375,000 |
| barbell | 1 | 7 | 15 | 140 |
| barbell | 2 | 14 | 30 | 19,600 |
| cluster_d4 | 1 | 10 | 12 | 252 |
| cluster_d4 | 2 | 20 | 24 | 63,504 |
| auslander_truncated_cubic | 1 | 14 | 21 | 738 |
| auslander_truncated_cubic | 2 | 28 | 42 | 544,644 |

The presentations, homogeneous relations, arrow degrees and complete
coefficient arrays are encoded in the program and output. With constant
coefficient first, the earlier positive-control base profiles are:

```text
loop_through:
[1,3,6,10,15,19,21,21,19,15,10,6,3,1]

barbell:
[1,2,4,7,10,13,16,17,17,16,13,10,7,4,2,1]

cluster_d4:
[1,4,11,21,32,40,42,38,29,19,10,4,1]

auslander_truncated_cubic:
[1,3,7,14,22,33,45,56,66,73,75,72,67,58,47,36,26,17,10,6,3,1]
```

For the four earlier positive controls, the expected profile at each listed
period is the corresponding polynomial power. This fails for preprojective
A4 at periods two and three. Its base and twofold-cover coefficients through
rank eight are, respectively:

```text
[1,4,12,30,66,126,223,360,546]
[1,8,40,156,516,1500,3938,9488,21238]
```

The total predicted by squaring is 2,205,993,024, which differs from the
computed twofold-cover total in the table. The script computes every profile
from the cover's own module category before comparing it with the power.
The output includes complete coefficient arrays, Horn rules, split-residue
dimensions and the input presentations.

For the three A4 profiles, the Newton coefficients
`(P_1^2-P_2)/2` and `(P_1^3-3P_1P_2+2P_3)/6` first become nonzero at
degrees 8 and 26, respectively, both with coefficient one. These are
additional expected invariants checked by the verifier; a transfer matrix
fitting the three moments needs at least three nonzero eigenvalues counted
with multiplicity.

Reproduction from the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/op-invariance/cyclic_cover_power_probe.py
uv run python experiments/op-invariance/verify_cyclic_cover_power_counterexample.py
uv run pytest -q lib/python/subcat/test_horn_count.py lib/python/subcat/test_qpa_horn.py
```

Backend: qpa-rust 0.2.1 Python binding; exact GF(2) coefficients; right
modules with row action and paths multiplied in traversal order. For a
degree-d arrow, its lift at height s ends at height s+d modulo the period.
The constructor checks composability and equality of the integer degrees
of all terms of every relation before forming the quotient with QPA.

`lib/ar_knitting_qpa.py` exhausts irreducible predecessors and successors,
seeded by projectives, injectives and simples, without a cap. Every run
exhausted and matched its separately specified expected count. Thus each
GF(2) indecomposable list is complete by the finite-AR-component criterion;
no bounded-length stabilization test is used. QPA supplies the traces and
rejects, `subcat.qpa_horn` retains minimal collective-generation premises,
and `subcat.horn_count` counts their Boolean models with cardinality weights.
Its memoized conditioning algorithm propagates unit clauses and factors
independent components, avoiding enumeration of billions of closed sets.
No single-quotient substitute is used.

The separate coefficient verifier enumerates closed sets through rank eight,
starting at the bottom and adjoining generators followed by Horn closure.
It reproduces the discrepancy on both shores. The 17 tests pass, including
random truth tables and the existing QPA collective-generation fixtures.
The base A4 full profile also matches the existing Rust deletion counter.
These are checks of the combinatorial counter; all module operations still
use the same QPA engine. No independent module-engine audit is claimed.

Local output (ignored by Git):
`data/op-invariance/cyclic_cover_power_probe.json`.
The tracked regeneration program is
[`experiments/op-invariance/cyclic_cover_power_probe.py`](../../experiments/op-invariance/cyclic_cover_power_probe.py).
The theoretical role and remaining gap are in the
[boundary-comparison note](../../threads/op-invariance/notes/2026-11-12-014320-periodic-boundary-bounds-and-dominant-transfer-factor.md).
