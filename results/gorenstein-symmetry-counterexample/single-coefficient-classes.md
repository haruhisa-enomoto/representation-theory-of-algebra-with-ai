# Integral single-coefficient corrections in dimension 628

Date: 2026-12-01T14:44:29+09:00
Agent: Codex
Status: verified-computationally over ℚ and ℤ for the two stated rank-one equations.

The old three-vertex matrix in the [628-dimensional algebra](moving-point-transfer.md) has characteristic polynomial t³−6t²+27t+2. The [proof](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-01-144429-no-single-coefficient-repairs-the-two-line-construction.md) reduces a nilpotent single-coefficient correction to one of two integral equations. In each the unknown column or row is solved by Cramer's rule, where a primitive vector of rank zero is specified by (m−h,m,m+h).

In the source case the three quadratic numerator rows, in order of the coefficients of h²,hm,m², are (3500,−965,64), (2620,−729,49), (1688,−448,28). In the quotient case they are (−538,−497,−107), (1903,1338,235), (−1498,−904,−134). Each determinant has absolute value eight, so the primitive denominator divides eight. Its negative is the homogenization of the polynomial in the following table.

| Specified vector | Monic polynomial | Primitive (m,h), m≥abs(h), m>0 | Answer at that scale |
|---|---|---|---|
| Source of rank zero | t³−12t²+63t−164 | (1,0), (6,1) | (−64,−49,−28), (7,5,4) |
| Quotient of rank zero | t³+15t²+90t+160 | (1,0), (3,−1) | (107,−235,134), (5,−2,−4) |

The [verifier](../../experiments/gorenstein-symmetry-counterexample/check_single_coefficient_classes.py) constructs the equations from the old block, checks irreducibility and the two numerator determinants, and calls PARI/GP for both cubics and every right side ±1, ±2, ±4 and ±8. It initializes each cubic with thueinit(P,1) to obtain unconditional integer solutions. The local JSON contains the solutions before positivity and primitivity filtering, the Cramer determinants and numerators, tool versions and verifier hash. This run used PARI/GP 2.13.3. [PARI/GP documentation for thue](https://pari.math.u-bordeaux.fr/dochtml/html/Polynomials_and_power_series.html#thue).

Run from the repository root with gp on the executable path.

    uv run python experiments/gorenstein-symmetry-counterexample/check_single_coefficient_classes.py
