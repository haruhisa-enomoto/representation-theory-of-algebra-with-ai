# Seven-phase symbolic cap theorem

Date: 2026-08-13T02:30:09+09:00
Agent: codex
Type: theorem with closed finite coefficient certificate
Strand: BIP-I
Campaign: rank-four bipartite maximality

## Summary

Claim 75 proves that, for interior deviation words with three through six
phases, the rank-four endpoint cross is minimized by the symmetric cap

```text
(2,L-4,2).                                           (1)
```

The same conclusion holds for every interior with exactly seven deviation
phases, in every path rank and over every field.  More precisely, fix endpoint
phase lengths `alpha,gamma in {1,2}` and write the seven interior phase
lengths as

```text
L_j=2a_j+epsilon_j,
a_j>=0,  epsilon_j in {1,2}.                         (2)
```

In each of the `4*2^7` endpoint/parity chambers, the difference between the
ordinary endpoint cross of `(L_1,...,L_7)` and that of (1), at equal total
length, is a polynomial in `a_1,...,a_7` of ordinary degree at most four.
Every coefficient is nonnegative and the constant coefficient is positive.
Thus the cap is a strict minimum throughout all seven-phase chambers.

Reflection reduces the four endpoint types to `(1,1)`, `(1,2)`, and `(2,2)`.
The exact certificate checks all `3*2^7=384` remaining chambers.  The symbolic
transfer and the implication from coefficient positivity are `proved/agent`;
the complete finite coefficient check is `verified-computationally` by exact
rational arithmetic.

This advances the all-phase endpoint-cross route by one phase beyond Claim
75.  It does **not** prove arbitrary-phase positivity: the phase-parity
constant terms still form an infinite family, and the natural phase-subword
Möbius kernels are signed.

## 1. Nilpotent alternating-pair transfer

Claim 74 writes the raw two-sided rank-four cross as

```text
C(B)=sum_(|v|<=6) W(v)N_v(B),                       (3)
```

where `W(v)>=0` is the contracted boundary kernel and `N_v(B)` is the number
of scattered copies of the binary pattern `v` in the interior orientation
word `B`.

Fix the parity chamber in (2).  The orientation word carried by phase `j`
is an alternating block.  Its variable portion consists of `a_j` copies of
one fixed two-letter alternating pair, followed by a fixed residue of length
`epsilon_j`.  On the vector of all binary subsequence counts through order
six, let `P_j` append that pair and put

```text
Delta_j=P_j-I.
```

The append operators are upper unitriangular with respect to subsequence
length.  Hence `Delta_j^7=0`, and exactly

```text
P_j^(a_j)=sum_(k=0)^6 binom(a_j,k)Delta_j^k.         (4)
```

Processing the seven phases with (4) constructs every `N_v(B)`, and hence
(3), directly in the multivariate Newton basis.  No interpolation in the
phase lengths is used.  Expanding the binomial polynomials converts the result
exactly to the ordinary monomial basis.

## 2. Equal-length cap subtraction

Let `L=sum_j L_j`.  Put

```text
eta = 1 if L is odd, and eta = 2 if L is even,
M = sum_j a_j +(sum_j epsilon_j-4-eta)/2.            (5)
```

Then the cap of equal total length is `(2,2M+eta,2)`.  Its raw cross is an
exact univariate polynomial in `M`, obtained by the same nilpotent transfer.
Subtracting it from (3) is legitimate because the bipartite four-term cross
depends only on `L` and therefore cancels at equal total length.  The
certificate performs the substitution (5) symbolically over `Q`.

Although the individual raw crosses have degree at most six, all degree-five
and degree-six terms cancel in every seven-phase chamber.  The cap difference
therefore has degree at most four.  The certificate then checks its ordinary
coefficients exactly.

Across the `384` directly checked chambers there are `126122` nonzero
coefficients.  Their SHA-256 digest, in the certificate's stable ordering, is

```text
207322b50846266d8b95accac324f681540322e39b1a31d09a9182bb81777cf8.  (6)
```

The smallest nonzero coefficient is `9/8`.  The smallest constant
coefficients for endpoint types `(1,1)`, `(1,2)`, and `(2,2)` are respectively

```text
5328, 10304, 19204.                                 (7)
```

Equations (6)--(7), together with coefficientwise nonnegativity, prove strict
cap minimality for all nonnegative `a_j`.

## 3. Consequence and remaining boundary

Claim 75 gives a strictly positive explicit formula for the ordinary cross of
the cap itself.  The seven-phase cap comparison therefore proves

```text
J_(alpha,gamma)(B)>0
```

for every seven-phase interior `B`.  Combining with Claim 75, the endpoint
cross inequality is now proved for every interior with at most seven phases.

The exact calculation also suggests a stronger arbitrary-phase statement:
the equal-length cap difference appears always to have ordinary degree four
and nonnegative coefficients.  This is currently `open`, not a consequence
of the seven-phase certificate.  Exact exploratory checks found the same
behavior in all `(1,1)` eight-phase parity chambers and selected longer
chambers, but those scopes are not promoted here.

## Evidence

- [`Rank-four seven-phase cap certificate`](../../../results/type-a-pretorsion-combinatorics/rank_four_seven_phase_cap_v1.md)
- Machine-readable summary:
  `rank_four_seven_phase_cap_v1.json`
- Verification program:
  [`rank_four_seven_phase_cap.py`](../../../experiments/type-a-pretorsion-combinatorics/rank_four_seven_phase_cap.py)

## Canonical implications

- Extend Claim 75's cap-minimality and ordinary cross-positivity scope from
  three through six interior phases to three through seven.
- Record the sharper degree-four cap-difference phenomenon in the seven-phase
  scope.
- Keep arbitrary-phase cap coefficient positivity and the minimal-parity
  constant problem as the live all-phase boundary.
