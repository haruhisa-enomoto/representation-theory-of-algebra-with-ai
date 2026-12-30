# Exterior-algebra explanation of the factorial sign

Date: 2026-08-12T16:58:19+09:00
Agent: codex
Type: proof
Strand: MIN-CUBE

## Summary

Let `C_n(q)` be Claim 56's positive quotient and let `R_n` be its canonical
set of reduced-reflection Boolean-orbit minima, so that

```text
C_n(q)=sum_(w in R_n)q^ell_R(w).
```

Claim 54 gives the surprising signed value

```text
sum_(w in R_n)(-1)^ell_R(w)
 =(-1)^floor((n-1)/2) floor(n/2)!.                  (1)
```

The tangent-operator proof of Claim 54 explains the value algebraically.
The Boolean representatives admit a different, direct finite explanation:
their signed sum is a coefficient of a product of two-forms.  All terms with
two or more corrections vanish because every correction contains the same
vector.  The surviving exterior coefficient is exactly the factorial in
(1).

This proof is `proved/agent`.  It adds a structural explanation to Claim 56
rather than a new scalar identity.

## 1. Two-forms for canonical pair orientations

Let `V` have ordered basis `e_1,...,e_n`, and set

```text
E=e_1+...+e_n,
L_i=e_1+...+e_i,
Omega=sum_(1<=a<b<=n)e_a wedge e_b.                 (2)
```

For odd `i`, Claim 56 orients the two values placed in positions `i,i+1` by
the total order

```text
i, i-1, ..., 1, n, n-1, ..., i+1.
```

Let `F_i` be the sum of `e_a wedge e_b` over all ordered pairs `(a,b)` in
this order.  Relative to the ordinary order `a<b`, a pair has coefficient
`+1` precisely when it crosses the cut `{1,...,i}|{i+1,...,n}`, and
coefficient `-1` otherwise.  Hence

```text
F_i=-Omega+2L_i wedge E.                            (3)
```

If `n=2r`, choosing one term from each
`F_1,F_3,...,F_(2r-1)` chooses exactly one canonical representative when the
chosen pairs are disjoint.  Its contribution to the top exterior coefficient
is the sign of its one-line word.  Since

```text
(-1)^ell_R(w)=(-1)^inv(w)=sign(w),                  (4)
```

we obtain

```text
sum_(w in R_(2r))(-1)^ell_R(w)
 =[e_1 wedge ... wedge e_(2r)]
   F_1 wedge F_3 wedge ... wedge F_(2r-1).          (5)
```

For `n=2r+1`, the last position is unpaired; wedging with `E` chooses its
value.  Thus

```text
sum_(w in R_(2r+1))(-1)^ell_R(w)
 =[e_1 wedge ... wedge e_(2r+1)]
   F_1 wedge F_3 wedge ... wedge F_(2r-1) wedge E.  (6)
```

## 2. The universal Pfaffian coefficient

For any even ordered subset of the basis, the restriction of `Omega` has
skew matrix with every entry above the diagonal equal to one.  Its Pfaffian
is one: expansion in the first row gives the alternating sum of an odd number
of ones, and induction starts in size two.  Consequently

```text
[e_1 wedge ... wedge e_(2r)] Omega^r=r!.            (7)
```

In odd dimension, expand `Omega^r wedge E` according to the basis vector
chosen from `E`.  Every complementary Pfaffian is one, and the alternating
sum over the omitted position is one.  Therefore

```text
[e_1 wedge ... wedge e_(2r+1)] Omega^r wedge E=r!. (8)
```

We also need, for odd `i`,

```text
[e_1 wedge ... wedge e_(2r)]
 (L_i wedge E) wedge Omega^(r-1)=(r-1)!.            (9)
```

Indeed,

```text
L_i wedge E=sum_(a<=i<b)e_a wedge e_b.
```

After choosing `(a,b)`, the complementary Pfaffian is one and the sign needed
to restore basis order is `(-1)^(a+b-3)`.  Hence the coefficient in (9),
divided by `(r-1)!`, is

```text
sum_(a=1)^i sum_(b=i+1)^(2r)(-1)^(a+b-3)=1,        (10)
```

because `i` is odd: the two alternating sums over the two sides of the cut
are `-1` and `+1`, respectively.

## 3. Evaluation

Every correction in (3) contains `E`, so

```text
(L_i wedge E) wedge (L_j wedge E)=0.                (11)
```

The even product (5) therefore has only its constant and linear correction
terms:

```text
product_(j=1)^r F_(2j-1)
 =(-Omega)^r
  +2 sum_(j=1)^r
    (L_(2j-1) wedge E) wedge (-Omega)^(r-1).        (12)
```

Using (7) and (9), its top coefficient is

```text
(-1)^r r!+2r(-1)^(r-1)(r-1)!
 =(-1)^(r-1)r!.                                    (13)
```

In odd dimension, wedging (12) with `E` kills every correction term.  By
(8), the top coefficient is simply

```text
(-1)^r r!.                                         (14)
```

Equations (13)--(14) are exactly (1).

## 4. Significance

The factorial residual is not merely the first nonzero Taylor coefficient of
the minimum-middle operator.  After Claim 56, it is the determinant-like
signed enumeration of a concrete set of `n!/2^floor(n/2)` canonical
permutations.  Formula (11) is the reason only a factorial-sized residue
survives: the exterior expansion truncates after one correction.

## Canonical implications

- Add this note as a second proof and structural explanation of Claim 56's
  signed factorial evaluation.
- Keep the direct minimum-middle cubulation open; the exterior proof operates
  on the canonical permutation representatives.
