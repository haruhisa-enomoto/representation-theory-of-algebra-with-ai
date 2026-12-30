# Third and fourth cumulants of the type-A middle

Date: 2026-08-12T04:52:59+09:00
Agent: codex
Type: proof and computation
Strand: RANK

## Summary

Claim 16's Genocchi closure persists through the next two factorial moments.
For

```text
H_n(q)=B_(n+1)(1,q),
T_n=H_n(1)=|G_(2n+4)|,
```

one has

```text
H_n'''(1)
 =T_(n+3)/8-(4n+11)T_(n+2)/4
   +(16n^2+82n+103)T_(n+1)/8
   -(n+3)(2n+3)(2n+5)T_n/4,                          (1)

H_n''''(1)
 =T_(n+4)/16-(6n+19)T_(n+3)/8
   +(620n^2+3796n+5727)T_(n+2)/240
   -(2n+7)(18n^2+95n+122)T_(n+1)/12
   +(2n+3)(30n^3+285n^2+895n+928)T_n/60.             (2)
```

If `X_n` is middle size under the uniform distribution, its third and fourth
cumulants satisfy

```text
kappa_3(X_n)=8(10-pi^2)/pi^6 n^4+O(n^3),             (3)

kappa_4(X_n)
 =4(3pi^4-200pi^2+1680)/(5pi^8)n^5+O(n^4).          (4)
```

Together with Claim 16's variance, this gives standardized skewness and
excess kurtosis

```text
gamma_1
 =6sqrt(6)(10-pi^2)/(12-pi^2)^(3/2) n^(-1/2)
    +O(n^(-3/2)),                                    (5)

gamma_2
 =9(3pi^4-200pi^2+1680)/(5(12-pi^2)^2)n^(-1)
    +O(n^(-2)).                                      (6)
```

Numerically, these leading constants are `0.616310...` and `-0.671683...`.
Thus the first four cumulants are compatible with a central limit theorem,
but (5)--(6) alone do not prove one.

## 1. Rational-summand setup

Retain the notation from Claim 16's proof:

```text
F(q,t)=sum_(m>=1)B_m(1,q)t^m=sum_(r>=1)A_r(q,t),
a_r=A_r(1,t)=(r!)^2t^r/prod_(k=1)^r(1+k^2t),
D=t d/dt,
R_j=sum_(r>=1)r^j a_r,
F(t)=sum_(r>=1)a_r=sum_(m>=1)Z_m t^m.
```

Here `Z_m=|G_(2m+2)|`.  Put `s_k=(1+k^2t)^(-1)` and
`E_p=sum_(k=1)^r s_k^p`.  The elementary relations

```text
E_1=D log a_r,
E_(p+1)=E_p+(1/p)DE_p                                (7)
```

follow by differentiating `s_k^p` with respect to `t`.

As in Claim 16, the summand recursion

```text
r^2t a_(r-1)=(1+r^2t)a_r                             (8)
```

reduces powers of the rational-summand index.  Besides the formulas for
`R_1,R_2` already proved there, multiplying the telescoping version of (8)
by `r^2` and `r^3` gives

```text
4tR_3=R_2-2R_1+F,                                    (9)

5tR_4=(1+2t)R_3-(3+t)R_2+3R_1-F.                    (10)
```

## 2. Third derivative

Let `ell_r=log A_r`.  Direct differentiation of a denominator factor in
Han--Zeng's rational summand gives

```text
partial_q^3 log(q^k+[k]_q^2t)|_(q=1)
 =-(k-1)(k-3)/2 +(k^2-1)s_k^2/2+2s_k^3.
```

The polynomial first term cancels the squared-q-factorial contribution;
the factor `q^r` contributes `2r`.  Hence

```text
ell_r'''(1,t)
 =2r-(E_1-E_2)/(2t)+E_2/2-2E_3.                     (11)
```

Using (7), the complete Bell identity

```text
A_r'''/a_r=ell_r'^3+3ell_r'ell_r''+ell_r'''
```

reduces to the linear differential expression

```text
A_r'''|_(q=1)
 =-D^3a_r+(3r-5/2+1/(2t))D^2a_r
   +(-3r^2+11r/2-r/t-3/2)Da_r
   +(r^3-3r^2+r^2/(2t)+2r)a_r.                      (12)
```

Summing (12), substituting Claim 16's `R_1,R_2` and (9), and extracting
`[t^m]` gives

```text
partial_q^3 B_m(1,q)|_(q=1)
 =Z_(m+3)/8-(4m+7)Z_(m+2)/4
   +(16m^2+50m+37)Z_(m+1)/8
   -(m+2)(2m+1)(2m+3)Z_m/4.                         (13)
```

Taking `m=n+1` proves (1).

## 3. Fourth derivative

The fourth logarithmic derivative of a denominator factor is

```text
partial_q^4 log(q^k+[k]_q^2t)|_(q=1)
 =P_4(k)-6s_k^4+2(1-k^2)s_k^3
   -(k^2-1)^2s_k^2/12+(k^4-1)s_k/10,                (14)

P_4(k)=-k^4/60+11k^2/6-6k+251/60.
```

Again `sum P_4(k)` cancels the squared-q-factorial term, while `q^r`
contributes `-6r`.  Relations (7) and

```text
sum k^2s_k^p=(E_(p-1)-E_p)/t
```

therefore express `ell_r''''` using `E_1,...,E_4`.  Substitution in

```text
A_r''''/a_r
 =ell_r'^4+6ell_r'^2ell_r''+3ell_r''^2
    +4ell_r'ell_r'''+ell_r''''
```

gives

```text
A_r''''|_(q=1)
 =D^4a_r+c_3D^3a_r+c_2D^2a_r+c_1Da_r+c_0a_r,       (15)

c_3=-4r+5-1/t,

c_2=6r^2-16r+3r/t+97/12-5/(6t)+1/(12t^2),

c_1=-4r^3+17r^2-3r^2/t-19r+11r/(6t)-r/(6t^2)
       +251/60-11/(60t^2),

c_0=r^4-6r^3+29r^3/(30t)+11r^2-21r^2/(20t)
       +r^2/(12t^2)-6r-r/(60t)+11r/(60t^2).
```

Summing (15), then using Claim 16's reductions and (9)--(10), yields after
coefficient extraction

```text
partial_q^4 B_m(1,q)|_(q=1)
 =Z_(m+4)/16-(6m+13)Z_(m+3)/8
   +(620m^2+2556m+2551)Z_(m+2)/240
   -(2m+5)(18m^2+59m+45)Z_(m+1)/12
   +(2m+1)(30m^3+195m^2+415m+288)Z_m/60.            (16)
```

Putting `m=n+1` proves (2).

## 4. Cumulants and the Gaussian diagnostic

If `f_j=H_n^((j))(1)/T_n` denotes a normalized factorial moment, then

```text
E[X_n^2]=f_2+f_1,
E[X_n^3]=f_3+3f_2+f_1,
E[X_n^4]=f_4+6f_3+7f_2+f_1.
```

Insert (1)--(2) and Claim 16's first two formulas into the standard cumulant
identities.  Using

```text
T_(n+1)/T_n
 =(2n+6)(2n+5)/pi^2 * (1+O(9^(-n)))
```

and the analogous finite products for further shifts gives (3)--(4).
Dividing by Claim 16's variance to powers `3/2` and `2` gives (5)--(6).

## 5. Verification and next question

The exact Dyck-path verifier now checks (1)--(2), as well as Claim 16's
first two moments, for every `1<=n<=20`.  This bounded calculation is only a
sanity check for the all-rank algebra above.

The natural conjecture suggested by (5)--(6) is

```text
(X_n-E[X_n])/sqrt(Var(X_n))  ->  Normal(0,1)          (17)
```

in distribution.  Establishing (17) requires either control of all fixed
cumulants or a uniform analytic estimate for `H_n(e^s)/H_n(1)` near `s=0`;
the first four moments do not suffice.

## Canonical implications

1. Add (1)--(6) as the next bulk-rank claim.
2. Replace “compute third and fourth cumulants” by the all-cumulant or uniform
   moment-generating-function problem as the next rank-shape discriminator.
