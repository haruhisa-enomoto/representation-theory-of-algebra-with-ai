# Computation: q-likelihood closure and event-free likelihood order

Date: 2026-08-12T07:06:14.918078+09:00
Agent: codex
Status: verified-computationally

## Scope

The computation uses exact integer coefficient arrays to check:

- both rank-distribution monotone-likelihood-ratio inequalities for every `1<=n<=20`;
- every two-by-two minor of the joint event/rank array for every `1<=n<=13`;
- the three q-Stieltjes transfers and the q=1 binomial-transform identity for the squared-likelihood model.

The finite likelihood-ratio and reverse-TP2 assertions remain conjectural beyond this scope.

## Exact q-likelihood closure

For a down-step from height `2r-1` or `2r`, the three weight systems are

| model | odd weight | even weight |
|---|---:|---:|
| pretorsion | `[r]_q^2` | `[r]_q[r+1]_q` |
| image-closed | `[r]_q[r+1]_q` | `q[r]_q[r+1]_q` |
| squared likelihood | `[r+1]_q^2` | `q^2[r]_q[r+1]_q` |

The third row is obtained exactly as `w_I(q)^2/w_P(q)` path by path.

## Selected finite rows

| `n` | event-free probability in rank `n` | aligned mean difference / `n` | same-rank MLR | aligned MLR |
|--:|--:|--:|:--:|:--:|
| 1 | 0.666666666667 | 0.5 | yes | yes |
| 2 | 0.470588235294 | 0.583333333333 | yes | yes |
| 3 | 0.361290322581 | 0.62324929972 | yes | yes |
| 5 | 0.246945875952 | 0.656296532496 | yes | yes |
| 10 | 0.138131832895 | 0.680059965799 | yes | yes |
| 20 | 0.0734794928084 | 0.691502278146 | yes | yes |

At the largest joint check,

- quiver rank: `13`;
- nonzero event/rank cells: `833`;
- exact two-by-two minors checked: `380926`;
- all minors nonpositive: `True`.

Thus, in checked scope, higher event count shifts the rank downward in
monotone-likelihood-ratio order.  In particular, conditioning on zero
events shifts the pretorsion middle size upward.

Every fixed-path event/rank array is reverse-TP2 by the proved
convolution lemma, but arbitrary mixing does not preserve the property.
The two down-height sequences `[3, 3, 2, 1]` and
`[2, 2, 2, 1]` have a two-path sum whose
minor on event rows `0,1` and rank columns `0,1` is `2`.
Thus the all-path finite pattern requires a genuinely global argument.

## Reproduction

- Program: `experiments/type-a-pretorsion-combinatorics/q_likelihood_rank_coupling.py`
- Command: `bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/q_likelihood_rank_coupling.py`
- Python `3.12.11`; backend: exact polynomial Dyck/alive-state transfer
- Seed: none (deterministic)

Machine-readable artifact:
`data/type-a-pretorsion-combinatorics/q_likelihood_rank_coupling_v1.json`.
