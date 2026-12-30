# Two-term expansion of the Newton right edge

Date: 2026-08-12T03:00:51+09:00
Agent: codex
Type: closed deterministic verification

## Question and scope

For the stable Newton coefficient `a_(k,k-h)=2^k R_h(k)`, verify the proposed
universal leading and subleading coefficients of the degree-`h` polynomial
`R_h`.  The closed scope is every codiagonal depth `0<=h<=8`, using exact
defects through `k=16` and quiver ranks through `n=31`.

## Method and conventions

The program implements the exact reversed q-degree/x-state recurrence from
Claim 7, computes the Newton rows by forward differences at their proved
stability boundary, and interpolates `R_h` from the mathematically sufficient
`h+1` values `k=h,...,2h`.  Arithmetic is integral or rational throughout;
there is no random input.  As a regression check, every stored Newton row
through defect twelve is reproduced exactly, and every additional value of
each interpolated codiagonal through defect sixteen is checked.

Writing `S_h(k)=4^h h!R_h(k)`, the run verifies

```text
[k^h]S_h(k)=7^h,
[k^(h-1)]S_h(k)=-7^(h-1) h(27h+71)/14
```

at every depth in the stated scope.  The full scaled coefficient lists are in
the machine-readable output.  This finite verification audits the formulas;
their unrestricted status comes from the reduced-history proof.

## Reproduction

From repository root:

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/pretorsion_newton_edge_expansion.py --max-h 8
```

The recorded run used Python 3.12.11 on
Linux 6.18.33.2-microsoft-standard-WSL2 with glibc 2.35 and completed in
0.034 seconds.

Machine-readable output:
`data/type-a-pretorsion-combinatorics/pretorsion_newton_edge_expansion_v1.json`.
