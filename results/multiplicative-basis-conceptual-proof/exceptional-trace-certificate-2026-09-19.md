Date: 2026-09-19T16:56:52+09:00
Agent: Codex (GPT-6)

# Integral certificates for exceptional return traces

Status: verified-computationally, for the three integral presentations,
one reflected trace, and two graph recurrences specified below.

The calculation provides a finite alternative to the exceptional word
reductions in the multiplicative-basis manuscript. The
[mathematical note](../../threads/multiplicative-basis-conceptual-proof/notes/2026-09-19-165652-direct-homogeneous-transfer-and-exceptional-certificates.md)
explains the verification proof and the retained human reductions from
periodic mesh components. These computed trace groups are upper presentations
for the actual correction spaces; their nonzero entries do not assert
nonzero corrections in every model.

## Exact scope and conventions

For m=3,4,5 compute the homogeneous integral algebra

    R_m = Z⟨x,y⟩/(x^m, y^3, (x+y)^2)

and its additive quotient T_m by ordinary commutators and the positive powers
of x, y and x+y. The words x,y represent arm returns, so their word degree
is one and their path degree is two. Products are read from left to right.
No left/right module operation is used. QPA's discovery presentation has
one vertex and two loops, x and y, over the exact rational field.

For R_3 also compute T_θ, where θ exchanges x,y, using the additive relations
uv−vθ(u) and the positive powers of the fixed arm x+y. All calculations
reported here are over Z, verified independently of the rational discovery.

| Algebra | Integral rank | Top word degree | Monic rules | Intersecting-occurrence checks |
|---|---:|---:|---:|---:|
| R_3 | 12 | 5 | 4 | 26 |
| R_4 | 24 | 8 | 5 | 43 |
| R_5 | 60 | 14 | 6 | 64 |

The occurrence counts include trivial and repeated overlap checks. The
finite normal-word closure check proves that all higher degrees vanish.

| Quotient | Nonzero positive word degrees and additive groups |
|---|---|
| T_3 | 2: Z/2; 3: Z/3 |
| T_4 | 2: Z/2; 3: Z/3; 4: Z/2; 8: Z/2 |
| T_5 | 2: Z/2; 3: Z/3; 4: Z/2; 5: Z/5; 8: Z/2; 9: Z/3; 14: Z/2 |
| T_θ | 1: Z/2; 2: Z/4; 5: Z/2 |

Every omitted positive degree is zero. An explicit word generator for
every displayed summand is included in the certificate and verifier output.
Tensoring these integral presentations gives the corresponding quotient
over any commutative coefficient ring.

For the stars D4 and E7, with arm lengths (1,1,1) and (1,2,3), respectively,
let M be the adjacency matrix and define U_0=I, U_1=M,
U_(d+1)=M U_d−U_(d−1). The certificate verifies that all matrices through
degree four for D4, and through degree sixteen for E7, are nonnegative,
with terminal matrix I. The central vertex is numbered zero, and the
remaining vertices are numbered successively along the listed arms.

## Generation and verification

The one-off [program](../../experiments/multiplicative-basis-conceptual-proof/exceptional_trace_certificate/check.py)
uses QPA to discover monic relations. Certificate verification checks their
membership in the original integral ideal using unit pivots, the reverse
ideal inclusion, all intersecting word ambiguities, and closure of the
irreducible word list. It constructs exhaustive cyclic-word trace
presentations and replays integral unit eliminations to diagonal columns.
It also verifies the reflected generator cuts and the two adjacency
recurrences. The verification path imports only the Python standard library.

Run from the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/multiplicative-basis-conceptual-proof/exceptional_trace_certificate/check.py generate data/multiplicative-basis-conceptual-proof/exceptional-trace-certificate/certificate.json --self-test
uv run python -S experiments/multiplicative-basis-conceptual-proof/exceptional_trace_certificate/check.py verify data/multiplicative-basis-conceptual-proof/exceptional-trace-certificate/certificate.json --self-test
```

The `-S` verification invocation excludes site packages, including QPA.
Discovery uses qpa-rust 0.1.0 through `import qpa`; the recorded run used
Python 3.12.11. Inputs and traversal orders are deterministic, with no random
seed. Discovery ordering may change with a future engine version without
changing the verified groups.

All complete checks passed. Five damaged certificates were rejected:
an altered rule coefficient, an omitted normal word, an incorrect torsion
order, missing degree-ten ideal-membership pivots, and a corrupted return
matrix. These target the actual proof interfaces. They are not independent
mathematical audits of the retained mesh reductions.

## Local data manifest

The machine-readable certificate is deliberately untracked:

    data/multiplicative-basis-conceptual-proof/exceptional-trace-certificate/certificate.json

Size: 108715 bytes.

SHA256:

    9f3fd27f82fda84523f396856384e5a7e014705eb7550dae06a1560e3ffbcb6d

The generation command reconstructs it from the tracked program. The JSON
stores the monic rules, unit-pivot instructions, normal words, trace results
with word generators, and graph recurrence matrices. The tables above state
the expected mathematical invariants even when the local data is unavailable.

## Limits and use in the proof

The certificate does not classify representation-finite algebras, prove the
periodic tree model, or prove the trace-surjection and deletion-quotient
arguments. With those human reductions it covers all exceptional periods:
all possible nonzero degrees occur in the finite table, and the sheet
condition restricts periods to divisors of one less than the word degree.
After the deletion exclusions, each possible component has at most one
residual group and that group is a quotient of Z/2.

The unbounded A and D families and the local ray configurations retain their
symbolic proofs. No finite sample has been substituted for those families,
and no live manuscript modification is part of this computation record.
