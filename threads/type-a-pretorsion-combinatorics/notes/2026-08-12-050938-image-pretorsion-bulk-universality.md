# Image-closed/pretorsion four-cumulant bulk universality

Date: 2026-08-12T05:09:38+09:00
Agent: codex
Type: proof and computation
Strand: RANK

## Summary

The image-closed and pretorsion rank distributions are governed by different
q-Gandhi families and different total-count sequences, but their bulk
statistics agree to four leading cumulant orders.

Put

```text
R_n(q)=sum_(C in L_I(kA_n))q^|C|=C_(n+1)(1,q),
S_n=R_n(1)=H_(2n+3),
```

where `H_(2n+3)` is a median Genocchi number.  The first four factorial
moments are

```text
R_n'(1)=[S_(n+1)-(n+2)S_n]/2,                        (1)

R_n''(1)=S_(n+2)/4-2(n+3)S_(n+1)/3
              +(n+3)(3n+8)S_n/12,                   (2)

R_n'''(1)=S_(n+3)/8-(5n+18)S_(n+2)/8
              +(n+4)(5n+17)S_(n+1)/8
              -(n+3)(n+4)^2S_n/8,                   (3)

R_n''''(1)=S_(n+4)/16-(n+4)S_(n+3)/2
              +(115n^2+973n+2022)S_(n+2)/120
              -(15n^3+200n^2+879n+1272)S_(n+1)/30
              +(n+5)(15n^3+195n^2+830n+1152)S_n/240.
                                                               (4)
```

Let `Y_n` be the size of a uniformly random image-closed subcategory and let
`X_n` be Claim 16's middle size of a uniformly random pretorsion theory.
For `1<=j<=4`,

```text
kappa_j(Y_n)=kappa_j(X_n)+O(n^j).                    (5)
```

Their common leading terms are

```text
kappa_1 =2/pi^2 n^2+O(n),

kappa_2 =2(12-pi^2)/(3pi^4)n^3+O(n^2),

kappa_3 =8(10-pi^2)/pi^6 n^4+O(n^3),

kappa_4 =4(3pi^4-200pi^2+1680)/(5pi^8)n^5+O(n^4).
                                                               (6)
```

In particular,

```text
Y_n/binom(n+1,2) -> 4/pi^2                           (7)
```

in `L^2` and probability, with exactly the same limiting density and leading
variance as the pretorsion middle.  The standardized skewness and excess
kurtosis have the same leading constants `0.616310... n^(-1/2)` and
`-0.671683... n^(-1)`.

There is a sharper probabilistic interpretation.  Under Claim 3's
size-preserving bijection, `Y_n` has the law of `X_n` conditioned on the
event-free pretorsion locus.  That conditioning event has probability

```text
P(event-free)=S_n/T_n~pi/(2n).                       (RC)
```

Thus a conditioning event whose probability tends to zero leaves the first
four leading cumulants unchanged.

This is not a formal consequence of the two q-Gandhi identifications: their
finite-rank moment formulas (1)--(4) differ from Claims 16--17.  The
universality appears only after combining the two distinct Genocchi
asymptotics.

## 1. Second-kind rational summands

Han--Zeng Corollary 5 gives

```text
mathcal C(q,t)=sum_(m>=1)C_m(1,q)t^m
              =sum_(r>=1)A_r(q,t),                  (8)

A_r(q,t)=([r]_q!)^2q^rt^r
          /prod_(k=1)^r(q^k+[k]_q[k+1]_qt).
```

This is their extracted text, lines 461--467.  At `q=1`, write

```text
a_r(t)=(r!)^2t^r/prod_(k=1)^r(1+k(k+1)t),
F(t)=sum_(r>=1)a_r(t)=sum_(m>=1)Z_mt^m,
Z_m=C_m(1,1)=H_(2m+1),
D=t d/dt,
R_j=sum_(r>=1)r^j a_r,
a_0=1.
```

The summands satisfy

```text
r^2t a_(r-1)=(1+r(r+1)t)a_r.                        (9)
```

Equivalently,

```text
[1-(r+1)t]a_r=r^2t a_(r-1)-(r+1)^2t a_r.            (10)
```

Summing (10), and then multiplying it successively by `r,r^2,r^3`, gives

```text
tR_1=(1-t)F-t,                                       (11)

2tR_2=(1-2t)R_1-F,                                  (12)

3tR_3=(1-2t)R_2+(t-2)R_1+F,                        (13)

4tR_4=(1-t)R_3+(2t-3)R_2+(3-t)R_1-F.               (14)
```

Thus every power of the auxiliary rational-summand index needed through
four derivatives reduces to `F`.

## 2. Differentiation lemma

For a fixed denominator index `k`, put

```text
p=k(k+1),
s=(1+pt)^(-1),
d_k(q)=q^k+[k]_q[k+1]_qt.
```

The contribution of this index to the `j`th logarithmic q-derivative of
`A_r` is

```text
delta_j(k)=partial_q^j(2log[k]_q+log q-log d_k(q))|_(q=1).
```

Direct differentiation gives

```text
delta_1=(1-s)/2,                                     (15)

delta_2=(2ps-2k+3s^2+2s-7)/12,                      (16)

delta_3=-(p(s^2+s)-2k+s^3+s^2+s-5)/4,               (17)

delta_4=[45s^4+60(p+1)s^3
          +(10p^2+80p+70)s^2
          +(-12p^2+76p+76)s
          +4k^3+6k^2-216k-469]/120.                 (18)
```

Let `E_j=sum_(k=1)^r s_k^j`.  As in Claims 16--17,

```text
E_1=D log a_r,
E_(j+1)=E_j+(1/j)DE_j,                               (19)

sum p s^j=(E_(j-1)-E_j)/t       (j>=2),              (20)
sum p s=(r-E_1)/t.                                  (21)
```

The analogous `p^2s^j` sums follow by applying (20) twice.  Equations
(15)--(21), the ordinary complete-Bell formulas converting logarithmic to
ordinary derivatives, and (11)--(14) therefore express
`partial_q^j mathcal C(1,t)` for `j<=4` as a Laurent-polynomial differential
operator in `D` applied to `F`.

Coefficient extraction gives, for every `m>=1`,

```text
partial_q C_m(1,q)|_(q=1)
 =[Z_(m+1)-(m+1)Z_m]/2,                              (22)

partial_q^2 C_m(1,q)|_(q=1)
 =Z_(m+2)/4-2(m+2)Z_(m+1)/3
    +(m+2)(3m+5)Z_m/12,                              (23)

partial_q^3 C_m(1,q)|_(q=1)
 =Z_(m+3)/8-(5m+13)Z_(m+2)/8
    +(m+3)(5m+12)Z_(m+1)/8
    -(m+2)(m+3)^2Z_m/8,                              (24)

partial_q^4 C_m(1,q)|_(q=1)
 =Z_(m+4)/16-(m+3)Z_(m+3)/2
    +(115m^2+743m+1164)Z_(m+2)/120
    -(15m^3+155m^2+524m+578)Z_(m+1)/30
    +(m+4)(15m^3+150m^2+485m+502)Z_m/240.           (25)
```

Since `R_n(q)=C_(n+1)(1,q)` and `S_n=Z_(n+1)`, substituting `m=n+1`
in (22)--(25) proves (1)--(4).

## 3. Median Genocchi asymptotics

Han--Zeng recall the exact relation

```text
H_(2m+1)=sum_(i>=0)(-1)^i G_(2m-2i)binom(m,2i+1).   (26)
```

Put

```text
L_m=(1-2^(-2m))zeta(2m).
```

The unsigned Genocchi formula is

```text
G_(2m)=4(2m)!L_m/pi^(2m).                            (27)
```

Dividing (26) by (27), expanding the factorial ratio at fixed `i`, and
summing the resulting factorially convergent series gives

```text
H_(2m+1)/G_(2m)
 =2m/pi+(1/pi+pi/8)+pi^3/(256m)
   +pi^3(pi^2+24)/(12288m^2)+O(m^(-3)).             (28)
```

For completeness, the expansion used here is

```text
binom(m,2i+1)pi^(2i)(2m-2i)!/(2m)!
 =m(pi/2)^(2i)/(2i+1)!
   *[1-i(2i+3)/(2m)
      +i(i+1)(2i-1)(2i+1)/(8m^2)+O_i(m^(-3))].
```

The outer sign `(-1)^i` is supplied by (26).  Applying
`(x/2)d/dx` to `sin(x)/x` sums polynomial factors in `i`; at `x=pi/2` the
first three sums are

```text
2/pi,
1/pi+pi/8,
pi^3/256.
```

Continuing one further order gives the fourth term in (28).  The error is
uniform after splitting at `i=o(m)`; the factorial tail is smaller than every
fixed inverse power, while `L_(m-i)/L_m-1` is exponentially small in the
central range.

It follows from (27)--(28) that

```text
H_(2m+3)/H_(2m+1)
 =4m^2/pi^2+10m/pi^2+6/pi^2-1/4
   -1/(8m)+O(m^(-2)).                                (29)
```

## 4. Common cumulant law

Let

```text
rho_n=S_(n+1)/S_n.
```

Equations (1)--(2) give the exact mean and variance

```text
E[Y_n]=(rho_n-(n+2))/2,                              (30)

Var(Y_n)
 =[3rho_n rho_(n+1)-3rho_n^2-(2n+6)rho_n-n]/12.     (31)
```

Because `S_n=H_(2n+3)`, equation (29) gives

```text
rho_n=4n^2/pi^2+18n/pi^2+20/pi^2-1/4
       -1/(8(n+1))+O(n^(-2)).                        (32)
```

Substitution in (30)--(31) proves the first two image-closed lines of (6),
and hence (7).  Converting (3)--(4) from factorial moments to ordinary
cumulants and using (32) at the four consecutive indices gives the last two
lines of (6).

Claims 16--17 give precisely the same four leading constants for `X_n`.
Subtracting their expansions proves (5).

## 5. Rare-conditioning interpretation

Let `EF_n` be the event-free pretorsion theories from Claim 3.  Its direct
bijection

```text
Phi_n:L_I(kA_n) -> EF_n
```

preserves `|C|=|T intersect F|`.  Hence a uniformly random image-closed size
has exactly the conditional law

```text
Y_n =_d (X_n | (T,F) in EF_n).                       (33)
```

Moreover `#EF_n=S_n`, while `#PT(kA_n)=T_n=G_(2n+4)`.  Equations
(27)--(28) give

```text
S_n/T_n
 ~[2(n+1)/pi]G_(2n+2)/G_(2n+4)
 ~pi(n+1)/((n+2)(2n+3))
 ~pi/(2n),                                           (34)
```

which proves (RC).  Combining (33)--(34) with (5) gives the claimed rare-event
conditioning invariance through four leading cumulants.

In the terrain model, there is a compatible elementary picture: adjoining a
new universal rightmost vertex sends every terrain graph on `[n+1]` to a
right-covered terrain graph on `[n+2]`, and

```text
(new edge count)-(n+1)=old edge count.
```

This realizes a size-preserving section of the right-covered class.  It is an
interpretation of the conditioning locus, not an explanation of why its rare
conditioning preserves the bulk law.

## 6. Verification and novelty scope

The exact second-kind Dyck-path verifier reconstructs the complete
image-closed rank polynomial through `n=20`, checks (1)--(4) there, and
independently matches the earlier safe-start rows through `n=12`:

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/image_closed_bulk_moments.py --max-n 20
```

The artifacts are

- `data/type-a-pretorsion-combinatorics/image_closed_bulk_moments_v1.json`;
- `results/type-a-pretorsion-combinatorics/image_closed_bulk_moments_v1.md`.

The finite verification is not used to prove the all-rank identities.
Targeted catalog and web searches found the defining second-kind q-Gandhi
recurrence, continued fraction, median-Genocchi transform, and divisibility
theory, but no formulas (1)--(7).  This is evidence about the search
performed, not a proof of global novelty.

## Canonical implications

1. Add (1)--(7) and (RC) as the first theorem directly comparing the numerical bulk
   of image-closed subcategories and pretorsion middles.
2. The matching Gaussian diagnostics are now common evidence for a paired CLT
   conjecture, not merely a peculiarity of the first-kind q-Gandhi family.
3. A structural explanation should seek a coupling or common limiting path
   process; the finite-rank q-polynomials and exact moment formulas are not
   equal.
