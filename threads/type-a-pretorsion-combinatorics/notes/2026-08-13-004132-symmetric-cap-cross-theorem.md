# The symmetric-cap cross theorem and its sharp-cross sign change

Date: 2026-08-13T00:41:32+09:00
Agent: codex
Type: theorem with closed finite coefficient certificate and exact obstruction
Strand: BIP-I

## Summary

Claim 74 reduces a rank-four phase increment to an order-six statistic of an
interior orientation word.  This note determines that statistic exactly when
the interior deviation word has three through six phases.

Fix the two endpoint phase lengths `alpha,gamma in {1,2}` and an interior
word of length `L>=5`.  Among all interiors of the same length having three
through six deviation phases, the two-sided cross increment is minimized by
the symmetric three-phase *cap*

```text
(2,L-4,2).                                           (1)
```

The same cap minimizes the increment after subtracting the four-term cross
of Claim 72's proposed first gap, because that subtraction depends only on
`L,alpha,gamma`.  Equality occurs only for (1), up to global opposition;
every interior with four through six phases is strict.

The ordinary, unsharpened cap cross has an explicit positive cubic formula
in every parity chamber.  Thus Claim 74's unsharpened cross inequality holds
in all these all-length strata.

The sharpened statement behaves differently.  For endpoint lengths `(1,1)`
and an odd middle phase `2m+1`, the cap's sharpened cross is

```text
(-m^4+126m^3+1377m^2+4338m+5904)/8.                (2)
```

It is positive exactly for `0<=m<=136` and negative for every `m>=137`.
The first negative member of this cap family has endpoint lengths `(1,1)`
and interior phase lengths

```text
(2,275,2),        L=279.                            (3)
```

Its sharpened cross is `-229970`, although its ordinary cross is the positive
integer `56552801`.  Hence positivity of every *sharpened* phase increment
cannot prove the sharp second-extremal conjecture.  This does not refute that
conjecture: Claim 73 proves the complete five-phase gap remains above the
Claim 72 value, so the negative local increment is compensated by the other
phase intervals.

The universal degree bound and the cap comparison are `proved/agent`.  The
complete ordinary-monomial coefficient determination in the 480 chambers is
`verified-computationally` by exact rational arithmetic.  The result is
field-independent.

## 1. The two cross statistics

Let

```text
D(w)=F_4(w)-F_4(w_bip),
F_4(w)=binom(n(n+1)/2,4)-[q^4]R_I(Q_w;q).
```

Given a nonempty interior word `B`, let `A` and `C` be the alternating
endpoint blocks of lengths `alpha` and `gamma` which form deviation-phase
boundaries at the two joins, as in Claim 74.  Define

```text
J_(alpha,gamma)(B)
 =D(ABC)-D(AB)-D(BC)+D(B).                          (4)
```

Write `g_N` for Claim 72's proposed first nonzero gap on an arrow word of
length `N`, with `g_N=0` for `N<=2`, and put

```text
Delta g_(alpha,gamma)(L)
 =g_(alpha+L+gamma)-g_(alpha+L)-g_(L+gamma)+g_L,

J^sharp_(alpha,gamma)(B)
 =J_(alpha,gamma)(B)-Delta g_(alpha,gamma)(L).      (5)
```

For fixed `L,alpha,gamma`, (4) and (5) differ by one scalar.  They therefore
have exactly the same minimizers.

Claim 74 gives the exact contraction

```text
F_4(ABC)-F_4(AB)-F_4(BC)+F_4(B)

 =sum_(p,q nonempty,v)
   K_(4,|pvq|)(pvq) N_p(A)N_v(B)N_q(C),            (6)
```

where `|v|<=6`.  The reusable verifier computes the finite nonnegative
kernel `K_(4,m)` directly from the full-boundary strata in Claim 65 and then
uses (6), rather than enumerating orientations of a growing path.

## 2. Coefficientwise cap comparison

Suppose the deviation word of `B` has `h` phases, `3<=h<=6`, with lengths

```text
L_j=2a_j+epsilon_j,
a_j>=0, epsilon_j in {1,2}.                         (7)
```

On each fixed parity chamber, (6) makes (4) and (5) exact polynomials of
total degree at most six in `a_1,...,a_h`.  This is the same degree drop as
in Claim 73, now after the two-sided contraction.

Let `epsilon` be `1` or `2` according as `L=sum L_j` is odd or even.  The cap
in (1) has middle length

```text
L-4=2M+epsilon,
M=sum_j a_j +(sum_j epsilon_j-4-epsilon)/2.         (8)
```

The certificate determines each chamber polynomial from its exact
multivariate forward differences of total order at most six, substitutes
(8) into the cap polynomial, and expands the difference in the ordinary
monomial basis.  The closed scope is

| interior phases | endpoint/parity chambers |
|---:|---:|
| 3 | 32 |
| 4 | 64 |
| 5 | 128 |
| 6 | 256 |

All coefficients in all `480` difference polynomials are nonnegative.  In
the two three-phase cap chambers the constant is zero, every monomial uses
an outer variable, and the two outer linear coefficients are positive.
Thus equality holds precisely when the two outer phases have length two.
Every other three-phase chamber and every chamber with four through six
phases has a positive constant.  This proves the cap theorem.

The comparison is valid whenever the cap is an actual phase composition,
namely `L>=5`.  The certificate also evaluates the formal cap polynomial in
the few smaller chambers, but no combinatorial claim uses a nonpositive
middle phase.

## 3. Exact cap formulas

Write the cap middle phase as `2m+epsilon`.  Reflection identifies endpoint
types `(1,2)` and `(2,1)`.  The ordinary crosses are

```text
(alpha,gamma) epsilon   J_cap

(1,1)  1   (61m^3+666m^2+2210m+2946)/3
(1,1)  2   (52m^3+681m^2+2993m+3636)/3

(1,2)  1   (67m^3+819m^2+3008m+4542)/2
(1,2)  2   (61m^3+842m^2+3967m+5068)/2

(2,2)  1   (158m^3+2214m^2+8944m+15357)/3
(2,2)  2   2(79m^3+1131m^2+5720m+7554)/3.          (9)
```

Every displayed numerator has strictly positive coefficients, so (9) and
the cap comparison prove `J_(alpha,gamma)(B)>0` throughout the stated
strata.

The sharpened cap crosses are

```text
(alpha,gamma) epsilon   J^sharp_cap

(1,1)  1   (-m^4+126m^3+1377m^2+4338m+5904)/8
(1,1)  2   (3m^4+346m^3+4389m^2+19574m+23328)/24

(1,2)  1   (52m^3+631m^2+2255m+3574)/2
(1,2)  2   (45m^3+625m^2+2986m+3602)/2

(2,2)  1   (223m^3+3213m^2+12686m+23412)/6
(2,2)  2   (223m^3+3174m^2+16415m+20046)/6.        (10)
```

Thus the first line of (10) is the unique cap chamber capable of changing
sign.

## 4. Exact cap-family sign change

Let

```text
E(m)=-m^4+126m^3+1377m^2+4338m+5904.              (11)
```

For `0<=m<=126`, the first two terms are

```text
m^3(126-m)>=0,
```

and all remaining terms are positive.  Moreover `E'(126)<0`, `E''(126)<0`,
and `E'''(m)=-24m+756<0` for `m>=126`.  Hence `E` is strictly decreasing
from `126` onward.  The exact adjacent values are

```text
E(136)=910304,
E(137)=-1839760.                                   (12)
```

Equations (11)--(12) prove the asserted sign classification without a
numerical approximation.  Dividing the second value by eight gives the
counterexample `-229970` in (3).  Direct evaluation of (9) gives its ordinary
cross `56552801`.

## Evidence

- [`Rank-four phase-cross cap certificate`](../../../results/type-a-pretorsion-combinatorics/rank_four_phase_cross_cap_v1.md)
- Machine-readable chamber summaries and exact cap coefficients:
  `rank_four_phase_cross_cap_v1.json`
- Verification program:
  [`rank_four_phase_cross_cap.py`](../../../experiments/type-a-pretorsion-combinatorics/rank_four_phase_cross_cap.py)
- Reusable exact subsequence contraction:
  [`type_a_rank_four.py`](../../../lib/python/subcat/type_a_rank_four.py)

## Canonical implications

- Add the symmetric-cap minimum and unsharpened cross positivity through six
  interior phases as Claim 75.
- Record (3) as an exact failure of universal sharpened-cross positivity and
  the first sign change in the cap family.
- Keep the unsharpened order-six cross as the localization route to
  rank-four bipartite maximality, but compare Claim 72's sharp gap only after
  summing the phase increments globally.
