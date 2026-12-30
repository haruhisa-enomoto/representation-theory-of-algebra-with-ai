# Cartan matrices for induced projectives and cyclic domain cuts

Date: 2026-10-25T03:55:42+09:00
Agent: /root
Status: verified-computationally for the exact polynomial identities below.
The module constructions, Hom entries, and basicness are proved/agent,
not independently audited or owner-checked.

For the fixed identity-domain source over Q, all seven nonempty induced-
projective adjunctions and all seven corresponding exchanges have nonunit
Cartan determinant for every integer m>=1. This is an exact operation
classification on that source, with no multiplicity or dimension bound.
No finite-global-dimension certificate is produced.

The input is the [complete basic Hom border](../../threads/cartan-determinant-counterexample/notes/2026-10-25-034400-the-induced-projectives-have-a-complete-basic-cartan-border.md)
for the right B-modules in order (P0,P1,P2,Z,E,S2,F0,F1,F2), where
F_i=e_iB and B=R semidirect Hom_Q(D,K). The fixed constants are
(d,s,b)=(318351,297,519); m is an integer indeterminate. Matrices use
source-row Hom dimensions, with determinant equal to the basic Cartan
determinant. The program implements no algebra or module operations.

The old determinant is d-m-2. The seven adjunction factors, in subset
order 0;1;2;01;02;12;012, are

```text
-88208, -87911, -87987, -88208, 240723, 328707, 329819.
```

The [proof and all seven exchange polynomials](../../threads/cartan-determinant-counterexample/notes/2026-10-25-034400-induced-projective-adjunctions-and-exchanges-have-nonunit-determinant.md)
explain why the exchanges are nonunit for every positive m: five have a
fixed divisor greater than one, one has positive coefficients after shifting
m by one and a constant greater than one, and the last has nonsquare
discriminants for both possible units. The program verifies the corresponding
exact certificates. It also checks the integral row identities and their
seven adjunction determinant consequences, including the singular old case.


The [three cyclic-domain quotients](../../threads/cartan-determinant-counterexample/notes/2026-10-25-035157-three-cyclic-domain-cuts-give-a-complete-nine-object-negative-unit-matrix.md)
have a separate complete nine-object matrix. With objects N(f_0),N(c),N(d)
adjoined, the Schur matrix is

```text
[[0,0,-1], [-1,1,-1], [-1,0,0]].
```

Its determinant is -1. The full determinant is m+2-d; at
m=d-3=318348 the actual nine-simple algebra has determinant -1 and
dimension 32265451967455559. The exact dimension polynomial is
(m²+21m+110)d-(m+11)a-m²+20m+179, where a=222.
The program checks the full matrix, determinant, dimension, nonnegative
entries, and rank nine at that multiplicity. This calculation does not
establish finite global dimension. The [new kernel presentations](../../threads/cartan-determinant-counterexample/notes/2026-10-25-035542-the-three-cyclic-source-reduces-to-two-explicit-coefficient-kernels.md)
were subsequently completed by the [full path-chain-kernel cover](../../threads/cartan-determinant-counterexample/notes/2026-10-25-040637-the-path-chain-kernel-has-a-full-cover-with-a-literal-split-kernel.md)
and its complementary coefficient-row cover. These prove that the nine-object
algebra has infinite global dimension for every positive m. Its negative unit
is therefore not a CDC counterexample.

Regenerate from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/induced_projective_cartan.py
```

The [program](../../experiments/cartan-determinant-counterexample/induced_projective_cartan.py)
embeds the full symbolic nine-object matrix and writes
`data/cartan-determinant-counterexample/2026-10-25-induced-projective-cartan.json`.
The output contains that matrix, the quotient Cartan and adjunction Schur
matrix, all fourteen determinant formulas, and the exact nonunit certificates. It also contains the full symbolic and
selected numeric matrices for the cyclic triple, with its dimension and rank.
It is local untracked data; the program and this manifest suffice to regenerate it.

Backend: Python 3.12.11, SymPy 1.14.0, exact integer and polynomial arithmetic.
Program SHA256: `8ee7212a0ce0eff69a7be45d5b48edb0fb54c4b92d0dc1dcfc56bc3016f9c660`.
Output SHA256: `4b952b66d0b8687aa84eb50975c8ac6d55d34143409508968a7ea55a565ca96d`.
