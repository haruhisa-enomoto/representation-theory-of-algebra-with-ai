# Exact Cartan matrices for nonsplit evaluation constructions

Date: 2026-10-25T03:23:59+09:00
Agent: /root
Status: verified-computationally for two exact scalar matrices and their
symbolic Schur identities. The modules, map counts, basicness, and infinite-
global-dimension proofs are proved/agent, unaudited and not owner-checked.

Both constructions use right modules over Q and source-row Hom matrices.
The fixed coefficient data are d=318351 and s=297. Their multiplicities
come from exact determinant equations, with no parameter search.

| Construction | m | Simples | Dimension | Determinant |
|---|---:|---:|---:|---:|
| Nonsplit projective extension of the cut target | 318347 | 6 | 32265249238037102 | −1 |
| Opposite-corner first pushout, identity second quotient | 318350 | 6 | 32264945379014905 | −1 |

Both algebras have infinite global dimension by the separate map proofs.
Neither is a CDC counterexample. All matrices have full rank.

The [first construction](../../threads/cartan-determinant-counterexample/notes/2026-10-25-032359-a-nonsplit-projective-extension-of-the-cut-target-retains-the-return.md)
replaces T_w by (P2+P2)/k(w,−z), a split indecomposable nonsplit
extension of T_w by P2. Its complete matrix is obtained from the prior
retained-S2 matrix by adding column P2 to column E. That identity is
proved by actual lifting maps. Its full relative kernel still returns.

The [opposite-corner pushout](../../threads/cartan-determinant-counterexample/notes/2026-10-25-032359-an-opposite-corner-pushout-reverses-the-incoming-hom-defect.md)
has exact 0→B_b→U_r→W_m→0 and incoming Hom defect delta(U_r)=−1.
Taking the second quotient to be the identity A_C→A_C removes its
second kernel entirely. The [complete Hom proof](../../threads/cartan-determinant-counterexample/notes/2026-10-25-032359-the-identity-second-quotient-has-a-complete-negative-unit-cartan-matrix.md)
gives a split-basic loopless algebra. In order (P0,P1,P2,Z,E,S2),
its source-row Hom matrix at m=d−1 is

```text
318352 318351 318350      0       101347041148      0
318353 318352 318351      1       101347359500      0
318355 318354 318352      1       101347359505      1
     1      1      1      1             318351      0
101349269305 101348950955 101348314254 318354 32264235938903798 318354
318351 318351 318351      1       101347041149      1
```

The symbolic old-projective Schur block is

```text
[[0,          −1,                  0],
 [m+5−4d,     −4d−4m+4s+3,        3],
 [1−d,        s−m+1−d,            1]].
```

The actual Cartan determinant is d−m−2. Its dimension is
d m²+12dm+32d−m²+ms+6m+8s+47.

This source is excluded by [a different argument](../../threads/cartan-determinant-counterexample/notes/2026-10-25-032359-the-identity-domain-construction-has-incompatible-projective-dimension-bounds.md):
the attached-row approximation has a nonsplit kernel extension that
is exact under the current Hom functor. Under finite projective
dimensions, the full approximations imply u≥r+2 and u≤r+1, where
u=pd H(U_r) and r=pd H(rad P0). No splitting of the coupled radical
kernel is assumed. The earlier fixed-second-kernel return does not
apply to this source, because its second kernel is zero.

The [general determinant formula](../../threads/cartan-determinant-counterexample/notes/2026-10-25-032359-full-evaluation-has-an-exact-two-quotient-determinant-formula.md)
also supplies a reusable scalar identity for arbitrary two epimorphisms,
under its explicit split-localness condition. The program checks that
Schur identity but makes no additional module-theoretic inference.

Regenerate from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/nonsplit_evaluation_cartan.py
```

The [program](../../experiments/cartan-determinant-counterexample/nonsplit_evaluation_cartan.py)
embeds the scalar formulas and writes
`data/cartan-determinant-counterexample/2026-10-25-nonsplit-evaluation-cartan.json`.
It checks the symbolic Schur identities, exact determinants, ranks,
nonnegative entries, and total dimensions. It performs no algebra/module
operations or projective-resolution computations; the homological
statuses in the JSON point to the external constructing proofs.

Backend: Python 3.12.11, SymPy 1.14.0, exact integer arithmetic.
Program SHA256: `e8969e8d95eb088d635980041468c5723d727950b09d259fa0ab150386d8d5a2`.
Output SHA256: `1291798542bc7744b459c4aac6ac60925c039fdd857c3b4cc3dfb1e4d0aff90f`.
