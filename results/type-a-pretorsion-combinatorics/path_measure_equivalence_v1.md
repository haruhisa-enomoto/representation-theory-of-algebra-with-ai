# Computation: asymptotic equivalence of the two latent path laws

Date: 2026-08-12T06:45:37.071964+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Compute exactly the partition functions for the pretorsion path
measure, the image-closed path measure, and the squared likelihood
model at semilengths `N=20,40,80,160,320,640`.  Check the exact
continuous-dual-Hahn contractions through level 100 and the independent
binomial-transform formula for every `0<=N<=640`.

## Conventions and encoding

For a Dyck path `D`, let

`R_N(D)=product ((r+1)/r)`

over down-steps from odd height `2r-1`.  If `P_N` is the normalized
pretorsion path law and `I_N` the normalized image-closed law, then
their density is `(Z_0/Z_1)R_N`.  Squaring `R_N` gives the third
Jacobi model `(a,b,c;d)=(1,1,1;-1)`.

## Implementation

- Program: `experiments/type-a-pretorsion-combinatorics/path_measure_equivalence.py`
- Backend: exact Python-integer Motzkin/Jacobi transfer
- Python `3.12.11`, mpmath `1.3.0`
- Command: `bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/path_measure_equivalence.py`
- Seed: none (deterministic)

## Output

| `N` | `Z_1/(N Z_0)` | `N` times ratio error | `N chi^2(I_N||P_N)` | `sqrt(N)` TV upper bound |
|--:|--:|--:|--:|--:|
| 20 | 0.704299760880 | 1.353599770 | 1.453114182 | 0.602725929 |
| 40 | 0.670385645986 | 1.350634945 | 1.586864010 | 0.629853953 |
| 80 | 0.653483987543 | 1.349137214 | 1.658543837 | 0.643922324 |
| 160 | 0.645047174524 | 1.348384345 | 1.695673924 | 0.651090225 |
| 320 | 0.640832293892 | 1.348006888 | 1.714573407 | 0.654708601 |
| 640 | 0.638725737837 | 1.347817901 | 1.724108297 | 0.656526522 |

Predicted limits:

- `Z_1/(N Z_0) -> 2/pi = 0.636619772368`;
- `N[Z_1/(N Z_0)-2/pi] -> 1.347628740`;
- `N chi^2 -> (pi^2+4)/8 = 1.733700550`;
- `sqrt(N)` times the total-variation upper bound tends to `0.658350315`.

Machine-readable artifact:
`data/type-a-pretorsion-combinatorics/path_measure_equivalence_v1.json`.

## Result

The exact data approach the spectral asymptotics monotonically at
the displayed scale.  In particular, the chi-square divergence is
of order `1/N`, so Cauchy--Schwarz gives total-variation distance
`O(N^(-1/2))` between the two complete latent path measures.
The computation verifies finite scope; the all-rank asymptotic is
proved separately from the three explicit spectral densities.
