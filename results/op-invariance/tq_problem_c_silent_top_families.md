# Two all-length coupled Problem-C families

Exact finite bases and the silent-top extension factor were verified
for the `(2,L)|()` families `O0 union O1` and `O0 union F`.
Every base trajectory uses exact integer arithmetic and terminal or
repeated-state detection; there is no iteration cutoff.

| family | L | b-mask | trajectories/orientation | max step | periods |
|---|---:|---:|---:|---:|---|
| near | 3 | 3 | 48 | 5 | `[2]` |
| near | 4 | 3 | 128 | 5 | `[2]` |
| near | 5 | 3 | 320 | 5 | `[2]` |
| foot | 3 | 5 | 48 | 5 | `[2]` |
| foot | 4 | 9 | 128 | 5 | `[2]` |

Once the old top is arrow-isolated, extending the long chain
multiplies both orientation polynomials by
`1+x*[new singleton door is open]`. The artifact checked the full
coefficient/door factorization at the first stable extension in
both orientations.

Together with the silent-top lemma, these bases prove the exact
Problem-C door identity for both families at every `L>=3`.
