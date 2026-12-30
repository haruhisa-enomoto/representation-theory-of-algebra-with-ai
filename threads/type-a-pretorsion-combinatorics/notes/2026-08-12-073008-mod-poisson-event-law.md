# Mod-Poisson law for pretorsion events

Date: 2026-08-12T07:30:08+09:00
Agent: codex
Type: proof, asymptotic theorem, literature boundary, and computation
Strand: EVENT

## Summary

Let

```text
F_n(y)=D_(n+1)(1,y,1)
      =sum_((T,F) in PT(kA_n)) y^e(T,F),
```

where `e(T,F)` is Claim 1's distinguished event count.  The second equality
inherits Claim 1's stated conditionality.  This single polynomial has the
three exact specializations

```text
F_n(0)  =#L_I(kA_n),
F_n(1)  =#PT(kA_n),
2F_n(2) =#L_I(kA_(n+1)).                            (1)
```

Thus the event fugacity interpolates between the image-closed count in one
rank, the pretorsion count, and half the image-closed count in the next rank.

If `E_n` is the event count of a uniformly random pretorsion theory and

```text
lambda_n=log(2(n+1)/pi),
```

then, locally uniformly for complex `z` near zero,

```text
E[exp(zE_n)] exp(-lambda_n(exp(z)-1))
   =1/Gamma(1+exp(z))+O(1/n).                       (2)
```

This is analytic mod-Poisson convergence with diverging parameter
`lambda_n` and residue `1/Gamma(1+exp(z))`.  In particular,

```text
E[E_n]   =lambda_n+gamma-1+O(1/n),
Var(E_n) =lambda_n+gamma-pi^2/6+O(1/n),             (3)

(E_n-lambda_n)/sqrt(lambda_n) => Normal(0,1).       (4)
```

For each fixed nonnegative integer `e`,

```text
Pr(E_n=e)
 ~[pi/(2(n+1))] lambda_n^e/e!.                     (5)
```

So a typical theory has logarithmically many events, while the event-free
locus has probability asymptotic to `pi/(2n)`.  Moreover,

```text
E[2^E_n]~(n+1)/pi,                                 (6)
```

and (1) turns (6) into the leading image/pretorsion count ratio underlying
Claims 24--25.

The exact continued-fraction contraction and all asymptotic assertions in
this note are `proved/agent`.  The accompanying deterministic computation is
`verified-computationally` in the exact scope of Section 6.

## 1. The event Stieltjes system and exact interpolation

Han--Zeng's trivariate continued fraction, at `x=q=1`, says that the
Stieltjes moment `M_N(y)` with down-step weights

```text
alpha_(2r-1)=r(r-1+y),
alpha_(2r)  =r(r+1)              (r>=1)             (7)
```

satisfies

```text
M_N(y)=yD_N(1,y,1).                                (8)
```

The factor `y` is also immediate from the first down-weight
`alpha_1=y`.  Pairing consecutive Dyck steps contracts (7) to the monic
Jacobi coefficients

```text
beta_r  =(r+1)(2r+y),
lambda_r=r^2(r+1)(r-1+y).                          (9)
```

For monic continuous dual Hahn polynomials use the convention

```text
P_r(x)=p_r(x+d;a,b,c).
```

Put

```text
a=(3-y)/2,  b=(y-1)/2,  c=(y+1)/2,
d=-(y-1)^2/4=-b^2.                                 (10)
```

The standard recurrence coefficients are

```text
B_r=(r+a)(r+b)+(r+a)(r+c)+(r+b)(r+c)-r(r+1),
L_r=r(r-1+a+b)(r-1+a+c)(r-1+b+c).
```

Since

```text
a+b=1,  a+c=2,  b+c=y,
```

direct substitution gives

```text
B_r-d=beta_r,  L_r=lambda_r.                       (11)
```

Hence the whole event polynomial, not only its value at `y=0,1`, lies on
the one-parameter continuous-dual-Hahn curve (10).

The first two identities in (1) are Claims 1 and 3: `y=0` is the
event-free locus, which is size-preservingly equinumerous with image-closed
subcategories, and `y=1` forgets the events.  At `y=2`, (7) becomes

```text
alpha_(2r-1)=alpha_(2r)=r(r+1),
```

which is exactly the second-kind/image-closed Stieltjes system.  Its
semilength-`N` moment is `#L_I(kA_N)`.  Taking `N=n+1` in (8) proves the
third identity in (1):

```text
#L_I(kA_(n+1))=M_(n+1)(2)=2F_n(2).                 (12)
```

This proves (1) in every rank; the finite checks in Section 6 are
verification, not the basis of the theorem.

## 2. Spectral moment and the parameter crossing

First suppose `1<y<3`, so all three parameters in (10) are positive.  The
normalized continuous-dual-Hahn density gives

```text
M_N(y)=1/[2pi Gamma(y)] integral_0^infinity
 (u^2+b^2)^N
 |Gamma(a+iu)Gamma(b+iu)Gamma(c+iu)/Gamma(2iu)|^2 du.   (13)
```

The normalization simplifies because the three pairwise sums in (10) are
`1,2,y`.  The shifted spectral variable is `u^2-d=u^2+b^2`.

There is one subtlety in continuing (13) through `y=1`.  When `0<y<1`,
the sole negative parameter is `b in (-1/2,0)`.  The standard continued
dual-Hahn measure then acquires one atom at the unshifted spectral point
`-b^2`.  After the shift (10), that atom is at `x=0`.  It therefore
contributes zero to `M_N(y)` for every `N>=1`.  The continuous part of (13),
continued across the pole in the usual way, consequently still gives every
positive moment.  At `y=0`, both sides of (8) vanish and division by `y`
gives the analytic continuation `D_N(1,y,1)`.

For a checkable source on this crossing, Bryc records the continuous gamma
density and the atoms `-(a+k)^2` associated with a negative continuous-dual-
Hahn parameter at

```text
references/items/arxiv/2105.06969v3/source/arxiv-source.tex:485-520.
```

The recurrence and moment polynomial themselves also show that the
continuation is unique.  In particular, for `N>=1`, (13) after division by
`y` is holomorphic in a fixed complex neighborhood of the interval
`0<=y<=1`; the only crossed residue is killed by the factor `x^N`.

## 3. Uniform high-moment asymptotic

Uniform Stirling expansion for `y` in that complex neighborhood gives,
on the unbounded part of the continued contour,

```text
1/[2pi Gamma(y)]
 Gamma(a+iu)Gamma(a-iu)
 Gamma(b+iu)Gamma(b-iu)
 Gamma(c+iu)Gamma(c-iu)
 /[Gamma(2iu)Gamma(-2iu)]

 =4pi/Gamma(y) u^(y+1) exp(-pi u)(1+O(u^(-2))).   (14)
```

The estimate and its parameter derivatives are uniform on compact subsets.
The bounded contour part is exponentially negligible relative to the
factorial-size main moment.  On the saddle scale `u asymp N`,

```text
(u^2+b^2)^N
 =u^(2N)(1+O(N/u^2)),                              (15)
```

uniformly in the parameter.  Comparing (13)--(15) with the gamma integral

```text
integral_0^infinity u^(2N+y+1)exp(-pi u)du
 =Gamma(2N+y+2)/pi^(2N+y+2)
```

shows, after dividing (8) by `y`, that

```text
D_N(1,y,1)
 =4 Gamma(2N+y+2)/[Gamma(y+1)pi^(2N+y+1)]
    *(1+O(1/N)).                                   (16)
```

The error is locally uniform in a complex neighborhood of `[0,1]`.  To see
the stated rate directly, the density error in (14) has gamma-expectation
`O(N^(-2))`, while the shift error `N/u^2` in (15) has expectation
`O(N^(-1))`.  The apparent zero `1/Gamma(y)` at `y=0` is cancelled by the
exact factor `y` in (8), leaving `1/Gamma(y+1)` in (16).  Cauchy's formula
therefore permits termwise parameter differentiation at both `y=0` and
`y=1` with the same `O(1/N)` control.

The continuous-dual-Hahn recurrence and density used here are recorded by
Gessel--Zeng at

```text
references/items/arxiv/2107.00255v3/source/arxiv-source.tex:601-632,
references/items/arxiv/2107.00255v3/source/arxiv-source.tex:811-872.
```

The one-parameter specialization (10) and the uniform asymptotic (16) are
the new deductions.

## 4. Mod-Poisson convergence

Set `N=n+1`.  Dividing (16) by its value at `y=1`, and using the uniform
gamma-ratio estimate

```text
Gamma(2N+y+2)/Gamma(2N+3)
 =(2N)^(y-1)(1+O(1/N)),
```

gives the probability-generating function

```text
E[y^E_n]
 =(2N/pi)^(y-1)/Gamma(y+1)*(1+O(1/N)).             (17)
```

This is locally uniform both near `y=1` and near `y=0`.  Substituting
`y=exp(z)` near `z=0` proves (2).  On the characteristic-function line
`z=it`, equation (2) is precisely mod-Poisson convergence in the sense of
Kowalski--Nikeghbali, whose definition is at

```text
references/items/arxiv/0905.0318v2/source/arxiv-source.tex:278-305.
```

Equation (2) is slightly stronger because the convergence is holomorphic
near the origin and has the explicit rate `O(1/n)`.

## 5. Consequences

Taking logarithms in (2) yields

```text
log E[exp(zE_n)]
 =lambda_n(exp(z)-1)-log Gamma(1+exp(z))+O(1/n).   (18)
```

Local uniformity and Cauchy's formula allow differentiation.  Using the
standard values of the di- and polygamma functions at `2` gives

```text
kappa_1(E_n)=lambda_n+gamma-1+O(1/n),
kappa_2(E_n)=lambda_n+gamma-pi^2/6+O(1/n),
kappa_3(E_n)=lambda_n+gamma+2zeta(3)-pi^2/2+O(1/n). (19)
```

The residue in (2) is analytic and nonzero at the origin, whereas
`lambda_n` tends to infinity.  Applying (18) at
`z=it/sqrt(lambda_n)` proves the central limit theorem (4).

For fixed `e`, use the version of (17) uniform near `y=0` and extract the
coefficient by Cauchy's formula:

```text
Pr(E_n=e)
 =[pi/(2N)] [y^e] exp(lambda_n y)/Gamma(1+y)
    *(1+O(1/N))
 =[pi/(2N)] lambda_n^e/e!*(1+O_e(1/lambda_n)).      (20)
```

This proves (5), including `Pr(E_n=0)~pi/(2n)`.  Finally, putting `y=2`
in (17) gives (6).  Combining it with (12) gives

```text
#L_I(kA_(n+1))/#PT(kA_n)
 =2E[2^E_n]~2(n+1)/pi,                             (21)
```

the leading likelihood-normalization ratio in Claim 24.

## 6. Exact computation

The deterministic program

```text
experiments/type-a-pretorsion-combinatorics/event_mod_poisson.py
```

constructs the complete exact coefficient polynomial `F_n(y)` for every
`0<=n<=320` by the Jacobi transfer (9).  It performs three independent
checks:

1. the alive-state transfer from Claim 1 agrees coefficientwise for every
   `0<=n<=20`;
2. the continuous-dual-Hahn parameter identities (11) agree as exact
   rational-polynomial identities through Jacobi level 100;
3. both nontrivial count specializations in (1) agree with an independent
   image-closed Jacobi transfer for every `0<=n<=320`.

At `n=320`, the computed corrections are

```text
mean-lambda_n       =-0.418895729901  -> gamma-1,
variance-lambda_n   =-1.058446850858  -> gamma-pi^2/6,
kappa_3-lambda_n    =-1.933467458880  -> gamma+2zeta(3)-pi^2/2,
n Pr(E_n=0)          = 1.564037821940  -> pi/2.
```

The normalized transforms in (17) at `y=0,1/2,3/2,2` are respectively

```text
0.998808956560, 0.998730044027, 1.002619927653, 1.006596393828.
```

Reproduction command:

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/event_mod_poisson.py
```

The exact machine-readable output and human-readable summary are

```text
data/type-a-pretorsion-combinatorics/event_mod_poisson_v1.json,
results/type-a-pretorsion-combinatorics/event_mod_poisson_v1.md.
```

The run is deterministic, uses exact integer/rational arithmetic for every
identity, and uses 80-digit `mpmath` arithmetic only for the displayed
asymptotic diagnostics.

## 7. Literature boundary

Han--Zeng, *q-Polynomes de Gandhi et statistique de Denert*, Discrete
Mathematics 205 (1999), pages 2--9 and 14--19 of the page-delimited local
derivative, supplies the trivariate recurrence, continued fraction, and
surjective-pistol event statistic.  Gessel--Zeng, *Moments of Orthogonal
Polynomials and Exponential Generating Functions*, arXiv:2107.00255v3,
supplies the general continuous-dual-Hahn recurrence and measure at the line
ranges cited above.  Bryc, *On the continuous dual Hahn process*,
arXiv:2105.06969v3, supplies the continuous-plus-atomic measure formula used
to check the parameter crossing.  Kowalski--Nikeghbali,
*Mod-Poisson convergence in probability and number theory*,
arXiv:0905.0318v2, supplies the named convergence framework.

Searches of the local catalog and targeted web/arXiv queries for Dumont--
Foata or Gandhi-polynomial event counts, surjective-pistol fixed/non-doubled
points, and mod-Poisson asymptotics found no statement matching (2), (5), or
the interpolation (1).  This is a literature boundary, not a claim of an
exhaustive novelty search.

## Canonical implications

1. Add the exact event interpolation and mod-Poisson law as Claim 26.
2. Record that the marginal event count is now understood at the global and
   fixed-event scales; O7 remains a genuinely joint event/middle-rank
   correlation problem.
3. Use (1) and (21) as the conceptual count-level explanation for the
   cross-rank normalization in Claims 24--25.
