# Cyclotomic balance of pretorsion middle size

Date: 2026-08-12T03:13:59+09:00
Agent: codex
Type: closed deterministic verification

## Question and scope

Audit the parity identity and cubic residue-class balance predicted by the
Han--Zeng Dyck-fiber proof.  The exact stored pretorsion polynomials cover all
linear `A_n` with `1<=n<=12`.  The terrain-side survivor is checked for all
right-covered terrain graphs on at most six vertices.

## Assertions

For every stored polynomial `H_n(q)`, the verifier checks

```text
H_n(-1)=1,
H_n(q)=(1-nq)(1+q)^n mod (q^2+q+1).
```

Thus the even-middle count exceeds the odd-middle count by exactly one.  If
the counts in the three middle-size residue classes modulo three are
`C_(n,0),C_(n,1),C_(n,2)`, their maximum minus minimum is exactly `n+1` in
every row of the closed scope.  At `n=12`, the total count is
`14,655,626,154,768,697`, while the three residue counts differ across a
range of only thirteen.

On the terrain side, the signed excess-edge sum is one in every closed rank,
and the sole zigzag-path survivor is the ordinary path graph.

## Method and reproduction

All coefficient reductions are exact integer calculations.  The terrain
check uses the existing exact Froese--Renken and Han--Zeng path maps; there is
no random input.

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/pretorsion_cyclotomic_balance.py --max-r 6
```

The recorded run used Python 3.12.11 on
Linux 6.18.33.2-microsoft-standard-WSL2 with glibc 2.35 and completed in
0.080 seconds.  Machine-readable output is in
`data/type-a-pretorsion-combinatorics/pretorsion_cyclotomic_balance_v1.json`.

The computation audits finite instances.  The unrestricted identities and
terrain involution are established by the accompanying Dyck-fiber proof.
