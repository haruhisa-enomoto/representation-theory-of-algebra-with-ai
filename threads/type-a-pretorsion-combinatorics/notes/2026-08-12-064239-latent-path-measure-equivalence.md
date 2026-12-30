# Chi-square equivalence of the two latent path measures

Date: 2026-08-12T06:42:39+09:00
Agent: codex
Type: proof, literature boundary, and computation
Strand: RANK

## Summary

There is an unexpectedly strong all-rank comparison between the zero-tilt
latent paths for pretorsion theories and image-closed subcategories.  Align a
pretorsion path for `A_(N-1)` with an image-closed path for `A_N`; both then
have Dyck semilength `N`.  If `P_N` and `I_N` denote the two normalized path
laws, then

```text
chi^2(I_N || P_N)=(pi^2+4)/(8N)+O(N^(-2)),          (1)

||I_N-P_N||_TV <= (1/2)sqrt(chi^2(I_N || P_N))
                =O(N^(-1/2)).                       (2)
```

Thus the two *complete path measures* are asymptotically equivalent in total
variation.  In particular, every path statistic has asymptotically the same
law whenever it has a limit under either family.  A path central limit theorem
or functional central limit theorem for one family automatically transfers to
the other; only one of the two continuous-dual-Hahn bridges in Claim 23 needs
to be analyzed.

The mechanism is a hidden likelihood closure.  The two down-weight systems
differ only at odd heights.  Their raw likelihood ratio on a Dyck path `D` is

```text
R_N(D)=product_(odd down-steps from 2r-1) (r+1)/r.   (3)
```

The zeroth, first, and second pretorsion moments of `R_N` are partition
functions of three continuous-dual-Hahn Jacobi paths:

```text
likelihood exponent 0: (a,b,c;d)=(0,1,1;0),
likelihood exponent 1: (a,b,c;d)=(1/2,1/2,3/2;-1/4),
likelihood exponent 2: (a,b,c;d)=(1,1,1;-1).        (4)
```

The middle model is the image-closed path from Claim 23.  The third model is
new to the comparison and makes the chi-square divergence exactly solvable.
Equivalently, under `P_N`,

```text
E[R_N]=(2/pi)N+(3/pi+pi/8)+O(N^(-1)),
Var(R_N)/E[R_N]^2=(pi^2+4)/(8N)+O(N^(-2)).          (5)
```

Thus the multiplicative statistic (3), despite involving the whole path,
concentrates in relative `L^2` around `2N/pi`.

## 1. Exact likelihood identity

At zero tilt the two q-Gandhi Dyck paths have unit up-weight.  Their down-step
weights from heights `2r-1` and `2r` are

```text
                         alpha_(2r-1)       alpha_(2r)
pretorsion                    r^2              r(r+1)
image-closed                 r(r+1)            r(r+1). (6)
```

They therefore have the same support, and division of the raw path weights
gives (3).  Let

```text
Z_s(N)=sum_D w_P(D) R_N(D)^s,       s=0,1,2,       (7)
```

where the sum is over Dyck paths of semilength `N`.  Normalization gives

```text
dI_N/dP_N=(Z_0(N)/Z_1(N))R_N,
E_(P_N)[R_N]=Z_1(N)/Z_0(N),
E_(P_N)[R_N^2]=Z_2(N)/Z_0(N).       (8)
```

Consequently

```text
chi^2(I_N || P_N)=Z_2(N)Z_0(N)/Z_1(N)^2-1.         (9)
```

This is an identity at every `N`, before taking an asymptotic limit.

## 2. The third continuous-dual-Hahn closure

For likelihood exponent `s`, the odd down-weight in (6) becomes

```text
r^(2-s)(r+1)^s,
```

while the even down-weight remains `r(r+1)`.  Pair consecutive Dyck steps as
in Claim 23.  The contracted Jacobi coefficients for `s=0,1,2` are

```text
s=0: beta_r=(r+1)(2r+1),     lambda_r=r^3(r+1),
s=1: beta_r=2(r+1)^2,        lambda_r=r^2(r+1)^2,
s=2: beta_r=2r^2+5r+4,       lambda_r=r(r+1)^3.     (10)
```

For monic continuous dual Hahn polynomials, write
`P_r(x)=p_r(x+d;a,b,c)`.  Their coefficients are

```text
B_r=(r+a)(r+b)+(r+a)(r+c)+(r+b)(r+c)-r(r+1),
L_r=r(r-1+a+b)(r-1+a+c)(r-1+b+c),
beta_r=B_r-d,                 lambda_r=L_r.          (11)
```

Substitution of the three parameter sets in (4) gives (10) identically in
`r`.  The `s=2` line is therefore not merely a moment match: squaring the
likelihood produces the shifted continuous-dual-Hahn system
`(1,1,1;-1)` at every Jacobi level.

There is also an exact binomial relation.  The unshifted `(1,1,1)` moments
are the ordinary Genocchi moments one index beyond the `(0,1,1)` moments,
and the spectral shift `d=-1` replaces `y^2` by `y^2+1`.  Hence

```text
Z_2(N)=sum_(k=0)^N binom(N,k) Z_0(k+1).             (12)
```

Thus the second likelihood moment is a binomial transform of the original
pretorsion totals.

## 3. Explicit spectral densities and partition functions

The normalized continuous-dual-Hahn density is

```text
1/[2pi Gamma(a+b)Gamma(a+c)Gamma(b+c)]
  * |Gamma(a+iy)Gamma(b+iy)Gamma(c+iy)/Gamma(2iy)|^2 dy. (13)
```

Using

```text
|Gamma(iy)|^2       =pi/[y sinh(pi y)],
|Gamma(1+iy)|^2     =pi y/sinh(pi y),
|Gamma(1/2+iy)|^2   =pi/cosh(pi y),
|Gamma(3/2+iy)|^2   =pi(y^2+1/4)/cosh(pi y),
|Gamma(2iy)|^2      =pi/[2y sinh(2pi y)],
```

the three probability measures and their spectral variables are

```text
s=0: x=y^2,       dnu_0=2pi y^2 cosh(pi y)/sinh(pi y)^2 dy,
s=1: x=y^2+1/4,   dnu_1=2pi y(y^2+1/4)sinh(pi y)/cosh(pi y)^2 dy,
s=2: x=y^2+1,     dnu_2=2pi y^4 cosh(pi y)/sinh(pi y)^2 dy.       (14)
```

In particular, `Z_s(N)=integral x^N dnu_s`.  Put

```text
S_m=sum_(j>=0)(2j+1)^(-m)=(1-2^(-m))zeta(m),
D_m=sum_(j>=0)(-1)^j(2j+1)^(-m),                   (15)
```

so `D_m` is the Dirichlet beta value.  Expanding

```text
cosh(x)/sinh(x)^2=2 sum_(j>=0)(2j+1)e^(-(2j+1)x),
sinh(x)/cosh(x)^2=2 sum_(j>=0)(-1)^j(2j+1)e^(-(2j+1)x),          (16)
```

and integrating the monomials in (14) gives the following exact formulas:

```text
Z_0(N)=4(2N+2)!/pi^(2N+2) S_(2N+2),                (17)

Z_1(N)=4 sum_(l=0)^(N+1) binom(N+1,l)4^(-l)
              *(2N+3-2l)!/pi^(2N+3-2l)
              *D_(2N+3-2l),                        (18)

Z_2(N)=4 sum_(l=0)^N binom(N,l)
              *(2N+4-2l)!/pi^(2N+4-2l)
              *S_(2N+4-2l).                        (19)
```

These formulas also give a direct analytic proof of (12).

## 4. Asymptotic evaluation

In (16), every term after the first has exponentially smaller high moments.
In (18)--(19), divide the `l`-th summand by the `l=0` summand.  The factorial
ratio makes a fixed `l` term `O(N^(-l))`; splitting at `l=N/2` and applying
the same factorial-ratio estimate followed by Stirling bounds makes the
entire tail `l>=2` equal to `O(N^(-2))`.  The `l=1` terms are explicit.  This
gives

```text
Z_0(N)=4(2N+2)!/pi^(2N+2) [1+O(3^(-2N))],

Z_1(N)=4(2N+3)!/pi^(2N+3)
             [1+pi^2/(16N)+O(N^(-2))],

Z_2(N)=4(2N+4)!/pi^(2N+4)
             [1+pi^2/(4N)+O(N^(-2))].              (20)
```

It follows first that

```text
Z_1(N)/(N Z_0(N))
 =2/pi + (2/pi)(3/2+pi^2/16)/N+O(N^(-2)).          (21)
```

This is (5)'s mean assertion.  Substitution in (9) gives

```text
Z_2Z_0/Z_1^2
 =(2N+4)/(2N+3)
   *[1+pi^2/(4N)-2pi^2/(16N)+O(N^(-2))]
 =1+(pi^2+4)/(8N)+O(N^(-2)),                       (22)
```

which proves (1).  Finally,

```text
||I_N-P_N||_TV
 =1/2 E_(P_N)|dI_N/dP_N-1|
 <=1/2 sqrt(chi^2(I_N || P_N)),                    (23)
```

proving (2).

## 5. Consequences and limits of the theorem

Total variation decreases under measurable maps.  Therefore, for any
sequence of path functionals `F_N`,

```text
||Law_(I_N)(F_N)-Law_(P_N)(F_N)||_TV=O(N^(-1/2)).  (24)
```

In particular:

- the two latent paths are mutually contiguous;
- there is a maximal coupling under which the two whole paths agree with
  probability `1-O(N^(-1/2))`;
- a finite-dimensional, functional, or scalar CLT for a path statistic under
  either family transfers immediately to the other;
- Claim 23's open bridge analysis may be carried out for only one of the two
  Jacobi systems.

Equation (24) does not by itself compare expectations of unbounded
functionals; that additionally requires uniform integrability.  The theorem
also concerns the latent q-Gandhi paths, not an object-level bijection between
pretorsion theories and image-closed subcategories, and it does not yet prove
the path CLT.

## 6. Literature boundary

Gessel and Zeng, *Moments of Orthogonal Polynomials and Exponential
Generating Functions*, arXiv:2107.00255v3, define the continuous-dual-Hahn
measure at source lines `601--632`, identify the `(1,1,1)` and `(0,1,1)`
Genocchi specializations at `653--723`, record recurrence (11) at `811--872`,
and give the median-Genocchi specialization at `924--943`.  Those classical
moment identifications are proved/literature.  The likelihood identity, the
third closure `(1,1,1;-1)`, and the chi-square comparison are proved/agent.

A search of the local reference catalog for `Christoffel Genocchi continuous
dual Hahn`, `size biased median Genocchi`, `Dumont Foata path measure
asymptotic`, and `q-Gandhi path measure`, followed by a targeted arXiv search
on 2026-08-12, found no direct statement of (1)--(5).  This is a scoped
novelty check, not an exhaustive proof of priority.

## 7. Closed finite verification

The deterministic program

```text
experiments/type-a-pretorsion-combinatorics/path_measure_equivalence.py
```

uses exact integer Jacobi transfer for `Z_0,Z_1,Z_2`.  It checks all three
continuous-dual-Hahn contractions exactly through Jacobi level `100`, checks
(12) for every `0<=N<=640`, and reports (21)--(23) at
`N=20,40,80,160,320,640`.  The machine-readable and human-readable artifacts
are

```text
data/type-a-pretorsion-combinatorics/path_measure_equivalence_v1.json,
results/type-a-pretorsion-combinatorics/path_measure_equivalence_v1.md.
```

At `N=640`, the computed values are

```text
Z_1/(N Z_0)                         =0.638725737837,
N[Z_1/(N Z_0)-2/pi]                 =1.347817901,
N chi^2(I_N || P_N)                 =1.724108297,
sqrt(N) * (chi-square TV upper bound)=0.656526522,
```

approaching the respective predictions

```text
2/pi                                =0.636619772368,
(2/pi)(3/2+pi^2/16)                 =1.347628740,
(pi^2+4)/8                          =1.733700550,
sqrt((pi^2+4)/8)/2                  =0.658350315.
```

## Canonical implications

Add the all-rank chi-square and total-variation comparison as Claim 24.
Update O5: the paired path CLT now reduces to proving the bridge theorem for
one continuous-dual-Hahn family rather than two; the singular endpoint and
uniform transition asymptotics remain the genuine obstruction.
