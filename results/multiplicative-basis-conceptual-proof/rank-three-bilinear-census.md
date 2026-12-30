# Exact matrix census for local multiplication of rank three

Date: 2026-11-01T12:09:33+09:00
Agent: Codex
Status: verified-computationally for the finite scope below; no independent
audit. The all-characteristic theorem uses additional mathematical arguments
in the [research note](../../threads/multiplicative-basis-conceptual-proof/notes/2026-11-01-120933-rank-three-local-recognition.md).

## Scope and commands

The program enumerates all 512 matrices in {0,1}^(3×3) and all 65,536
matrices in {0,1}^(4×4), separately over Q, F₂, F₃ and F₅. There is
no sampling or search cap. It computes exact bilinear-form signatures,
not algebra quotients, modules or their homology. Accordingly it uses
integer determinants, rational fractions and prime-field elimination;
no QPA module operation is reimplemented.

Run from the repository root:

```text
uv run python experiments/multiplicative-basis-conceptual-proof/rank_three_bilinear_census.py --out data/multiplicative-basis-conceptual-proof/rank-three-bilinear-census.json
uv run python experiments/multiplicative-basis-conceptual-proof/rank_three_bilinear_census.py --verify data/multiplicative-basis-conceptual-proof/rank-three-bilinear-census.json
```

Python version: 3.12.11. Arithmetic uses only Python's standard library.
The second command checks every positive witness signature and the table
coverage metadata; it explicitly does not repeat or independently certify
the exhaustive negative part. Both commands completed successfully.

Program SHA-256:
`1b1852b0ed294fe0158f580481cd925481f43ee7b914080de2d66fb735b3e04c`.

Output SHA-256:
`63107678702d82e863f07d49474b524482b556ac7d15e7cb08ec21e483a414fa`.
The output contains a generation timestamp, so regeneration need not retain
this whole-file hash. Each table also contains a deterministic digest of all
mask/status/signature rows.

The data file is local and ignored by Git. The program and this manifest
are tracked. No other data file was produced for this checkpoint.

## Definitions and finite results

A mask represents a matrix by B_ij=(mask >> (n i+j)) & 1, with indices
starting at zero. Every mask from zero to 2^(n²)−1 is visited exactly
once. For nonsingular size-three matrices the signature is
(tr T, rank(T−1), rank(T+1)), T=B^(-1)B^t.

For size four the recorded parameter case consists of rank-three matrices
whose left and right radical vectors ℓ,r satisfy r^t Bℓ≠0. The
regular part is a nonsingular two-dimensional form D. Its signature is
(tr(D^(-1)D^t), symmetric, alternating). These invariants classify just
the forms needed by the proof, not arbitrary-dimensional forms.

| Matrix size | Characteristic | Matrices checked | Parameter cases | Signature classes |
|---|---:|---:|---:|---:|
| 3 | 0 | 512 | 174 | 8 |
| 3 | 2 | 512 | 168 | 3 |
| 3 | 3 | 512 | 174 | 5 |
| 3 | 5 | 512 | 174 | 6 |
| 4 | 0 | 65,536 | 23,988 | 17 |
| 4 | 2 | 65,536 | 20,160 | 3 |
| 4 | 3 | 65,536 | 22,404 | 4 |
| 4 | 5 | 65,536 | 23,940 | 6 |

Over Q the size-three classes have traces −2,−1,0,1,2,3,4. There are
two classes at trace three; at trace minus one only rank(T+1)=2 occurs.
The size-four regular traces are

```text
−5/2, −2, −1, 0, 2/3, 1, 3/2, 5/3,
7/4, 2, 9/4, 7/3, 5/2, 3, 4, 6.
```

Both alternating and nonalternating classes occur at trace minus two.
The exceptional-characteristic tables and every witness matrix are retained
in the JSON and summarized in the research note.

## Why the prime-divisor check matters

The Q census also records every possible bad prime for the exact transfer
operations in the proof. For size three these come from nonzero determinants
and the determinantal divisors of adj(B)B^t±det(B)1. For size four they
come from nonzero determinants, the selected nonzero adjugate entry, the
nonzero kernel pairing and the determinant of the selected regular
two-dimensional submatrix. In both sizes the resulting set is exactly
{2,3,5}. This was checked over the entire finite domain.

Outside those primes the same necessary trace formulas and positive witness
constructions survive reduction. Inside them the finite tables above supply
the missing cases. The mathematical proof also handles trace-root
coalescence, the two forms with asymmetry trace minus two, and the
characteristic-two symmetric forms. Those arguments are essential to the
all-characteristic conclusion; the finite-field census alone would not
establish it.
