# Fixed-defect top coefficients of the pretorsion q-Gandhi row

Date: 2026-08-12T01:45:18+09:00
Agent: codex
Type: closed deterministic verification

For `A_n=k(1->...->n)`, let

```text
H_n(q)=sum_((T,F) in PT(A_n)) q^|T intersect F|,
N=binom(n+1,2).
```

The verifier enumerates complements of at most three edges in the
right-covered terrain model and checks

```text
[q^N]     H_n(q) = 1,
[q^(N-1)] H_n(q) = 2n,
[q^(N-2)] H_n(q) = (n-1)(2n+3),
[q^(N-3)] H_n(q) = (2n+1)(2n^2+2n-9)/3.
```

Only the closed band of edges of length at most `k+1` is enumerated for
deficiency `k`; the missing-edge span lemma proves that this is exhaustive.
The direct terrain count checks every `1<=n<=24`.  The results independently
agree with the stored first-kind q-Gandhi rows through `n=12`.

The computation is deterministic and has no random seed.  It uses Python
`3.12.11` on Linux/WSL2; the exact platform string and elapsed time are stored
in the machine-readable output.

Exact command:

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/pretorsion_top_defects.py --max-n 24
```

Machine-readable output:
`data/type-a-pretorsion-combinatorics/pretorsion_top_defects_v1.json`.
