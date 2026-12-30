# Stable Newton-positive top diagonals

Date: 2026-08-12T02:06:44+09:00
Agent: codex
Type: closed deterministic verification

For `N=binom(n+1,2)`, put

```text
c_(n,k)=[q^(N-k)] H_n(q).
```

The exact reversed-degree q-Gandhi recurrence verifies through `k<=12` and
`n<=30` that the stable polynomial begins at `n=k-1` and has the Newton form

```text
c_(n,k)=sum_(j=0)^k a_(k,j) binom(n-k+1,j),
a_(k,j)>=0,  a_(k,k)=2^k.
```

The first nontrivial new rows `(a_(k,0),...,a_(k,k))` are

```text
k=4: 45, 153, 169, 84, 16
k=5: 330, 853, 1012, 654, 224, 32
k=6: 2268, 5001, 6134, 4619, 2136, 560, 64.
```

The same recurrence gives

```text
c_(n,4)=n(2n+3)(2n^2+3n-17)/6,
c_(n,5)=(n+2)(2n+3)(2n^3+3n^2-29n+15)/15,
c_(n,6)=(n-1)(8n^5+68n^4+58n^3-617n^2-1515n-720)/90.
```

The run independently agrees with every stored full q-Gandhi row through
`n=12`.  It is deterministic, has no random seed, and uses Python `3.12.11`
on Linux/WSL2.

Exact command:

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/pretorsion_top_stability.py --max-n 30 --max-k 12
```

Machine-readable output:
`data/type-a-pretorsion-combinatorics/pretorsion_top_stability_v1.json`.
