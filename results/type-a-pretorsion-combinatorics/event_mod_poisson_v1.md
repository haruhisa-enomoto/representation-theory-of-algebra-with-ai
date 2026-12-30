# Computation: mod-Poisson law for pretorsion events

Date: 2026-08-12T08:29:37.763828+09:00
Agent: codex
Status: verified-computationally

## Exact model and scope

The event polynomial `D_(n+1)(1,y,1)` is propagated by its exact
continuous-dual-Hahn Jacobi matrix through rank 320.  An independent
alive-state transfer agrees coefficientwise for every `0<=n<=20`.
The continuous-dual-Hahn parameter identity is checked exactly through
Jacobi level `100`.

## Exact interpolation

Writing `F_n(y)=D_(n+1)(1,y,1)`, exact integer transfers verify
for every `0<=n<=320`:

```text
F_n(0)  = #L_I(A_n),
F_n(1)  = #PT(A_n),
2F_n(2) = #L_I(A_(n+1)).
```

Thus the same event polynomial interpolates the image-closed count,
the pretorsion count, and half the next image-closed count.

## Hankel bridge and negative fugacity

The Christoffel-transformed event moments have Jacobi coefficients

```text
beta_r=(r+1)(2r+y+2),
lambda_r=r(r+1)^2(r+y).
```

Consequently the event-polynomial Hankel determinant factors as

```text
det(F_(i+j)(y))_(0<=i,j<=m)
 =product_(r=1)^m [r(r+1)^2(r+y)]^(m+1-r).
```

This polynomial identity is checked symbolically for every `0<=m<=6`.
The scalar count bridges

```text
det(PT_(i+j))    =(m+1)! det(I_(i+j)),
det(I_(i+j+1))   =(m+2)! det(PT_(i+j))
```

are checked exactly for every `0<=m<=10`.

At fugacity `y=-s`, the Jacobi system truncates to size `s` with
quadratic spectrum `{j(s+1-j):1<=j<=s}`.  The characteristic
factorization and induced recurrences are checked for every `1<=s<=40`
and every available rank through `320`.  In particular,

```text
F_n(-1)=1,
F_n(-2)=(1-n)2^n,
F_n(-3)=8*4^n-(7+4n)3^n.
```

More generally, put `delta_j=s+1-2j`, `x_j=j(s+1-j)`,
`C_j=binom(s-1,j-1)`, and

```text
L_j=H_(s-j)-H_(j-1)+1/j-1/(s-j+1)-2/delta_j.
```

Then the exact confluent dual-Hahn formula is

```text
F_n(-s)=-sum_(1<=j<=floor(s/2))
 C_j delta_j[n delta_j+x_j L_j]x_j^n
 +1_(s odd) binom(s-1,(s-1)/2)((s+1)/2)^(2n+2).
```

This formula, including integrality, is checked exactly for every `1<=s<=40` and `0<=n<=320`.
For fixed `h`, its leading terms are

```text
F_n(-2h)       ~-binom(2h-1,h-1)n[h(h+1)]^n,
F_n(-(2h-1))   ~ binom(2h-2,h-1)h^(2n+2).
```

The proved asymptotic prediction is

`E[y^E_n] = (2(n+1)/pi)^(y-1)/Gamma(y+1) * (1+O(1/n))`.

## Moment convergence

| `n` | mean minus `lambda_n` | variance minus `lambda_n` | third cumulant minus `lambda_n` | `n Pr(E_n=0)` |
|--:|--:|--:|--:|--:|
| 10 | -0.313591075273 | -0.815160548560 | -1.437551351953 | 1.381318328954 |
| 20 | -0.364508767312 | -0.930934578671 | -1.666601394894 | 1.469589856167 |
| 40 | -0.392628227978 | -0.996359943122 | -1.801605923179 | 1.518403011371 |
| 80 | -0.407437792063 | -1.031248474369 | -1.875252767606 | 1.544127712584 |
| 160 | -0.415042089664 | -1.049279156534 | -1.913766645811 | 1.557340777761 |
| 320 | -0.418895729901 | -1.058446850858 | -1.933467458880 | 1.564037821940 |

Predicted limits:

- mean correction `gamma-1 = -0.422784335098`;
- variance correction `gamma-pi^2/6 = -1.067718401947`;
- third-cumulant correction `gamma+2 zeta(3)-pi^2/2 = -1.953472729324`;
- `n Pr(E_n=0) -> pi/2 = 1.570796326795`.

## Mod-Poisson transform

For `y=0,1/2,3/2,2`, the normalized pgf

`E[y^E_n] exp(-lambda_n(y-1)) Gamma(y+1)`

approaches one.  At the largest rank the four values are:

- `y=0.0`: `0.998808956560`;
- `y=0.5`: `0.998730044027`;
- `y=1.5`: `1.002619927653`;
- `y=2.0`: `1.006596393828`;

## Event residues and log-periodic bias

The exact parity imbalance is one theory in every rank:

```text
Pr(E_n even)=1/2+1/(2#PT(A_n)),
Pr(E_n odd) =1/2-1/(2#PT(A_n)).
```

At rank `320`, `Pr(even)-Pr(odd)` is `3.3267236396007153211e-1212`.
For each `d>=3`, the dominant Fourier transform is normalized by

`Gamma(1+zeta_d) A_n^(1-zeta_d)`,  `A_n=2(n+1)/pi`,

and should approach one.  The implied residue-class bias is a
cosine in `log A_n` of order `A_n^(-(1-cos(2pi/d)))`.
The largest-rank checks are:

| `d` | decay exponent | normalized Fourier error | max scaled residue remainder |
|--:|--:|--:|--:|
| 3 | 1.500000000000 | 4.066888487220e-03 | 3.933606255705e-03 |
| 4 | 1.000000000000 | 4.171635449620e-03 | 3.827469908576e-03 |
| 5 | 0.690983005625 | 3.840530261141e-03 | 2.929620558810e-03 |
| 6 | 0.500000000000 | 3.448962668009e-03 | 4.211587546794e-03 |
| 7 | 0.376510198141 | 3.091020981554e-03 | 6.653425413732e-03 |
| 8 | 0.292893218813 | 2.783475874726e-03 | 9.694920437735e-03 |
| 9 | 0.233955556881 | 2.523191279911e-03 | 1.693554858591e-02 |
| 10 | 0.190983005625 | 2.302842906052e-03 | 2.504775141132e-02 |
| 11 | 0.158746467169 | 2.115211202739e-03 | 3.059878726407e-02 |
| 12 | 0.133974596216 | 1.954197433120e-03 | 3.749958068771e-02 |

## Reproduction

- Program: `experiments/type-a-pretorsion-combinatorics/event_mod_poisson.py`
- Command: `bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/event_mod_poisson.py`
- Backend: exact integer Jacobi and alive-state transfers; SymPy exact polynomial determinants
- Python `3.12.11`, mpmath `1.3.0`, SymPy `1.14.0`
- Seed: none (deterministic)

Machine-readable artifact:
`data/type-a-pretorsion-combinatorics/event_mod_poisson_v1.json`.
