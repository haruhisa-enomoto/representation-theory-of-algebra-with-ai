# The C2-source in an odd W-only CN tail

Constructing author: `/root/fresh_candidates`, 2026-09-27.
This is a new exact local pulse calculation, supplied as an optional
ingredient. It does not replace the outstanding odd core construction.

Use the CN convention with C1 selected, D1,C2,D2 free, and rightmost
occupied column h containing only selected a_h. All ordinary vertices
strictly right of h are free. Suppose d=L-h=2m+1 is odd. Then the
C2-source has approximation kernel C1, with middle a_h. In particular

```
pd Hom_R(M,C2)≤1.
```

Translate h to zero and write z for the time-generating variable. Put
U_r=1+z⁴+...+z^(4r-4), U_0=0. The exact retained response to the unit
source C2 is

```
a_i=z^(d-i+1) U_ceil(i/2),
b_i=z^(d-i+3) U_floor(i/2)       (1≤i≤d),
C2=U_(m+1), D1=z²U_(m+1), D2=0.
```

Every displayed polynomial is nonnegative. In particular b_1=0, so no
signal reaches the arbitrary core through the free coordinate b_0. The
other exit is the selected a_0, and all core retained coordinates stay
zero. Thus the formulas are independent of the opposite boundary.

For a direct verification of the ordinary recurrences, set
α_i=a_i-z b_(i-1), β_i=b_i-z a_(i-1), with a_0=b_0=0. The formulas give

```
α_i=z^(d-i+1), β_i=0.
```

Hence α_i=zα_(i+1) and β_i=zβ_(i+1), exactly the homogeneous interior
recurrences. At the fork they give

```
X=zU_(m+1), Y=z³U_m,
D1=zX,
C2=1+zY-z²D2,
D2=zX-z²C2=0.
```

The two terminal equations hold as well: the nonfork terms are
`a_(d-1)=z²U_m`, `b_(d-1)=z⁴U_m`, interpreted as zero for d=1.
All residuals at free coordinates therefore equal the next coefficients
of the displayed nonnegative polynomials. They are exactly the clipped
recurrence, without an unselected negative output.

The selected a_0 has raw response z a_1=z^(d+1), hence contributes one
middle summand a_h. The only other selected coordinate which can receive
a nonzero response is C1, whose raw series is

```
zY-z²D1=z⁴U_m-z⁴U_(m+1)=-z^(2d+2).
```

Thus the only negative output is one copy of C1. No middle term occurs
at C1. The approximation kernel and middle are consequently C1 and
a_h. Both belong to add(M), so applying Hom_R(M,−) gives a projective
resolution of Hom_R(M,C2) of length at most one.

This symbolic identity holds for every positive odd d. It is not a
bounded computational observation. No independent audit, canonical edit,
or data output was performed.
