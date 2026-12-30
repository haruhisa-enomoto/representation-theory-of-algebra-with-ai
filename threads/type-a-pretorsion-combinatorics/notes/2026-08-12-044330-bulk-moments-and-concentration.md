# Exact bulk moments and concentration for the type-A middle

Date: 2026-08-12T04:43:30+09:00
Agent: codex
Type: proof and computation
Strand: RANK

## Summary

The first two moments of the middle-size distribution of equioriented
type-`A` pretorsion theories have unexpectedly short formulas involving only
three consecutive Genocchi numbers.  Put

```text
H_n(q)=B_(n+1)(1,q),
T_n=H_n(1)=|G_(2n+4)|.
```

Then, for every `n>=1`,

```text
H_n'(1)  = (T_(n+1)-(2n+3)T_n)/2,                    (1)

H_n''(1) = (3T_(n+2)-(14n+31)T_(n+1)
                +(12n^2+46n+42)T_n)/12.              (2)
```

Consequently, if `X_n` is middle size under the uniform distribution, and
`rho_n=T_(n+1)/T_n`, then

```text
E[X_n] = (rho_n-(2n+3))/2,                            (3)

Var(X_n) = (3rho_n rho_(n+1)-3rho_n^2
               -(2n+7)rho_n-(2n+3))/12.              (4)
```

The Genocchi asymptotic makes these formulas a concentration theorem:

```text
E[X_n] = (2/pi^2)n^2+(11/pi^2-1)n
             +(15/pi^2-3/2)+O(n^2 9^(-n)),            (5)

Var(X_n) = 2(12-pi^2)/(3pi^4) n^3+O(n^2).             (6)
```

In particular, for `N_n=binom(n+1,2)`,

```text
X_n/N_n -> 4/pi^2                                      (7)
```

in `L^2`, hence in probability.  The limiting density is
`4/pi^2=0.4052847345...`; the standard deviation is asymptotic to
`sqrt(2(12-pi^2)/(3pi^4)) n^(3/2)=0.120749... n^(3/2)`.

The proof uses Han--Zeng's rational-sum expansion rather than an empirical
fit.  The pretorsion formulation has Claim 1's conditionality; the
q-Gandhi identities themselves are unconditional.

## 1. Han--Zeng rational summands

Write

```text
F(q,t)=sum_(m>=1) B_m(1,q)t^m.
```

Han--Zeng Corollary 5 gives

```text
F(q,t)=sum_(r>=1) A_r(q,t),                            (8)

A_r(q,t)=([r]_q!)^2 q^r t^r
          /prod_(k=1)^r(q^k+[k]_q^2t).
```

This is their extracted text, lines 450--460.  At `q=1`, put

```text
a_r(t)=(r!)^2t^r/prod_(k=1)^r(1+k^2t),
F(t)=F(1,t)=sum_(r>=1)a_r(t)=sum_(m>=1)Z_m t^m,
Z_m=B_m(1,1)=|G_(2m+2)|.
```

The two appearances of a summation index are different: `r` labels the
rational summands, while `m` labels coefficients of the resulting formal
series.  Let

```text
D=t d/dt,
R_j(t)=sum_(r>=1) r^j a_r(t),
a_0(t)=1.
```

The elementary summand recursion is

```text
r^2t a_(r-1)=(1+r^2t)a_r.                             (9)
```

## 2. The first derivative

The logarithmic derivative of a q-integer at one is

```text
[k]_q'(1)/[k]_q(1)=(k-1)/2.
```

Using this in (8), the logarithmic q-derivative of the `r`th summand is

```text
(partial_q log A_r)(1,t)
 =r(r+1)/2-sum_(k=1)^r
      (k+k^2(k-1)t)/(1+k^2t)
 =r-sum_(k=1)^r 1/(1+k^2t).
```

On the other hand,

```text
D log a_r=sum_(k=1)^r 1/(1+k^2t).
```

It follows that

```text
(partial_q A_r)(1,t)=r a_r-Da_r,
(partial_q F)(1,t)=R_1-DF.                            (10)
```

Equation (9) gives the telescoping identity

```text
[1-(2r+1)t]a_r
 =r^2t a_(r-1)-(r+1)^2t a_r.
```

Summing over `r>=1` yields

```text
R_1=((1-t)F-t)/(2t).                                  (11)
```

Substitution in (10) and extraction of `[t^m]` prove, for every `m>=1`,

```text
(partial_q B_m)(1,1)
 =(Z_(m+1)-(2m+1)Z_m)/2.                              (12)
```

Putting `m=n+1` gives (1).

## 3. The second derivative

For the second logarithmic derivative one has

```text
(partial_q^2 log [k]_q)(1)=(k-1)(k-5)/12.             (13)
```

Put `s_k=(1+k^2t)^(-1)` and
`E_r=sum_(k=1)^r s_k=D log a_r`.  A direct calculation gives

```text
partial_q^2 log(q^k+[k]_q^2t)|_(q=1)
 =(k-1)(k-5)/6-(k^2-1)s_k/6-s_k^2.                   (14)
```

The first term in (14) cancels the contribution of the squared q-factorial
in (8).  The remaining `q^r` contributes `-r`, so, with
`ell_r=log A_r`,

```text
ell_r''(1,t)
 =-r+(r-E_r)/(6t)+(5/6)E_r+DE_r.                     (15)
```

Here we used

```text
sum k^2s_k=(r-E_r)/t,
sum s_k^2=E_r+DE_r.
```

Combining (15) with `ell_r'(1,t)=r-E_r` gives

```text
partial_q^2 A_r|_(q=1)
 =(r^2-r)a_r-2rDa_r+D^2a_r
     +(r a_r-Da_r)/(6t)+(5/6)Da_r.                   (16)
```

Multiplying the telescoping identity used for (11) by `r` and summing gives

```text
3tR_2=(1-t)R_1-F.                                    (17)
```

Indeed, if `b_r=r^2t a_(r-1)`, then
`sum r(b_r-b_(r+1))=sum b_r=F+tR_2`.  Summing (16), then substituting
(11) and (17), and extracting `[t^m]`, gives

```text
partial_q^2 B_m(1,q)|_(q=1)
 =[3Z_(m+2)-(14m+17)Z_(m+1)
       +(12m^2+22m+8)Z_m]/12.                        (18)
```

Again `m=n+1` is exactly (2).

## 4. Exact variance and asymptotics

The factorial-moment identity

```text
Var(X_n)=H_n''(1)/T_n+E[X_n]-E[X_n]^2
```

reduces (using (1)--(2)) to (4).

For `s>=1`, put

```text
L_s=(1-2^(-2s))zeta(2s)=sum_(j>=1, j odd)j^(-2s).
```

The Bernoulli-number formula for the unsigned Genocchi numbers is

```text
T_n=4(2n+4)! L_(n+2)/pi^(2n+4),                       (19)

rho_n=(2n+6)(2n+5)/pi^2 * L_(n+3)/L_(n+2).            (20)
```

Since `L_s=1+O(3^(-2s))`, equations (3)--(4) and elementary expansion give
(5)--(6).  Finally `N_n~n^2/2`, while (6) is `O(n^3)`.  Therefore

```text
E[(X_n/N_n-4/pi^2)^2] -> 0,
```

which proves (7).

## 5. Verification and literature check

The exact weighted-Dyck-path verifier reconstructs all coefficient rows and
checks (1)--(2) through `n=20`; it independently matches the earlier stored
rows through `n=12`.  The command is

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/pretorsion_bulk_moments.py --max-n 20
```

with artifacts

- `data/type-a-pretorsion-combinatorics/pretorsion_bulk_moments_v1.json`;
- `results/type-a-pretorsion-combinatorics/pretorsion_bulk_moments_v1.md`.

The all-rank result rests on the proof above, not on this bounded check.

The existing reference catalog and targeted searches for q-Gandhi moments,
variance, and asymptotics did not locate (1), (2), or (7).  Han--Zeng provide
the defining recurrence, combinatorial statistic, continued fraction, and
rational-sum expansion, but do not state these derivatives at `q=1`.  Yuan
Tian's 2026 talk *On the convoy of the ASEP speed process* (based on
arXiv:2512.19897) uses the same q-Genocchi polynomials and rational-sum formula
for a different asymptotic question; it likewise does not state the uniform
q-Gandhi moment formulas.  This is a novelty check, not a proof that the
identities are absent from the literature.

## Canonical implications

1. Add (1)--(7) as a new all-rank bulk-moment and concentration claim.
2. Update the rank-shape opportunity: both fixed edges and the global center
   are now controlled, while local limit shape, central limit behavior, and
   full log-concavity remain open.
