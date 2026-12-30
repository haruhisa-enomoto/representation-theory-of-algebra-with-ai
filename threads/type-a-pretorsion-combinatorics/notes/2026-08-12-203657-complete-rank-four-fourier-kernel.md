# The complete rank-four Fourier kernel and the linear extremum

Date: 2026-08-12T20:36:57+09:00
Agent: codex
Type: theorem with closed finite lemma
Strand: BIP-I

## Summary

Let `x_1,...,x_(n-1) in {+1,-1}` encode an orientation of `A_n`, and put

```text
F_4(x)=binom(n(n+1)/2,4)-[q^4]R_I(Q;q).
```

Claim 63 proved that `F_4` has Fourier degree at most six and determined its
sextic part.  This note determines the complete Fourier expansion:

```text
F_4(x)=c_n
 +sum_(i<j)A_(i,j)x_i x_j
 -sum_(i<j<k<l)B_(i,j,k,l)x_i x_j x_k x_l
 +3/32 sum_(i_1<...<i_6)i_1(n-i_6)x_(i_1)...x_(i_6).  (1)
```

The constant is

```text
c_n=sum_(m=2)^8 kappa_m binom(n-1,m),             (2)

(kappa_2,...,kappa_8)
 =(3/2,163/4,909/4,8299/16,18543/32,2537/8,2187/32).
```

The coefficients `A` and `B` are explicit positive polynomials in the gaps,
given below.  Thus the nonconstant Fourier coefficients have the strict sign
pattern

```text
degree 2: positive;   degree 4: negative;   degree 6: positive.  (3)
```

This sign pattern yields an allocation inequality proving that, for every
`n>=3`, the two equioriented words uniquely maximize `F_4`.  Equivalently,

```text
[q^4]R_I(Q;q)
```

is uniquely minimized by the two linear orientations, over every field.

The same boundary theorem proves the exact degree-eight polynomiality needed
to upgrade the formerly provisional endpoint interpolants.  The linear and
bipartite rank-four coefficients displayed in Section 6 therefore hold for
every `n`.

The structural reduction and allocation proof are `proved/agent` and
field-independent.  The closed finite kernel and the finite coefficient
determination are `verified-computationally` by the exact certificates cited
below.

## 1. Finite binomial-gap kernel

Fix an even support

```text
S={i_1<...<i_d},       d in {0,2,4,6},
```

and let `g_0,...,g_d` be the numbers of arrow positions before, between, and
after the members of `S`.  A four-set `C` can contribute to the Fourier
coefficient on `S` only if `S subseteq B(C)`.  Since `|B(C)|<=8`, write
`e_h` for the number of extra cuts of `B(C)` chosen from the `h`th gap; then
`sum e_h<=8-d`.

Boundary-cut compression from Claim 63 shows that the aggregate contribution
of all compressed four-set types with this vector `e` is a universal rational
number `K_d(e)`.  Choosing the actual extra cuts gives

```text
hat F_4(S)
 =sum_(e_0+...+e_d<=8-d)
   K_d(e_0,...,e_d) product_(h=0)^d binom(g_h,e_h).  (4)
```

This is an exact finite formula, not interpolation in `n`.  The closed
boundary-type verifier computes every `K_d(e)` by Claim 49 truth tables and
integral Walsh transforms.  There are 84 quadratic, 126 quartic, and 36
sextic binomial-basis entries.  Respectively 70, 61, and 4 are nonzero.
Every nonzero quadratic entry is positive, every nonzero quartic entry is
negative, and the four sextic residues are positive.

Expanding the binomial basis in (4) and collecting exactly gives (1)--(3).

## 2. Quadratic coefficient

For `i<j`, put

```text
p=i-1,       e=j-i-1,       q=n-1-j.               (5)
```

Then

```text
A_(i,j)=i(n-j)P_2(p,e,q)/7680,                     (6)
```

where the following polynomial has strictly positive integer coefficients:

```text
P_2(p,e,q)=
 186p^4+250p^3e+575p^3q+2944p^3
 +820p^2e^2+700p^2eq+3150p^2e
 +820p^2q^2+7175p^2q+14506p^2
 +420pe^3+1170pe^2q+5480pe^2
 +700peq^2+5950peq+12920pe
 +575pq^3+7175pq^2+27840pq+25564p
 +390e^4+420e^3q+1740e^3
 +820e^2q^2+5480e^2q+7410e^2
 +250eq^3+3150eq^2+12920eq+11580e
 +186q^4+2944q^3+14506q^2+25564q+11520.          (7)
```

In particular, `A_(i,j)>0` for every arrow pair.

## 3. Quartic coefficient

For `i<j<k<l`, put

```text
p=i-1, r=j-i-1, s=k-j-1, t=l-k-1, q=n-1-l.        (8)
```

Then the magnitude of the quartic coefficient is

```text
B_(i,j,k,l)=i(n-l)P_4(p,r,s,t,q)/384,              (9)
```

where

```text
P_4=
 22p^2+18pr+66ps+66pt+75pq+374p
 +54r^2+12rs+108rt+66rq+258r
 +78s^2+12st+66sq+426s
 +54t^2+18tq+258t
 +22q^2+374q+1056.                                (10)
```

Again every displayed coefficient is positive, so `B_(i,j,k,l)>0`.

Together with Claim 63's sextic formula, (6)--(10) prove the sign pattern
(3).  Formula (2) comes from the zero-support kernel: a compressed boundary
type of size `m` lifts uniquely along every `m`-subset of the `n-1` arrow
cuts, and its average truth value is `kappa_m`.

## 4. Pair allocation at the linear word

Let `1` denote the all-`+1` word.  Since (1) is even, it also represents the
all-`-1` word.  For an arbitrary sign word `x`,

```text
F_4(1)-F_4(x)
 =sum_(i<j)A_(i,j)(1-x_i x_j)
  -sum_(|T|=4)B_T(1-x_T)
  +sum_(|U|=6)C_U(1-x_U),                          (11)
```

where `C_U=3 min(U)(n-max(U))/32>0`.

For four signs,

```text
1-product_(i in T)x_i
 <=1/3 sum_({a,b} subset T)(1-x_a x_b).            (12)
```

Indeed, if the product is positive the left side is zero.  If it is negative,
exactly three of the six pairs have opposite signs, so both sides equal two.

For a fixed pair `i<j` with gaps `(p,e,q)` as in (5), exact summation of the
six placements of the other two members of `T` gives

```text
A_(i,j)-1/3 sum_(T superset {i,j}, |T|=4)B_T
 =i(n-j)C(p,e,q)/23040,                            (13)
```

where

```text
C(p,e,q)=
 750e^4+300e^3p+300e^3q+3980e^3
 +1420e^2p^2+1530e^2pq+12320e^2p
 +1420e^2q^2+12320e^2q+18330e^2
 +310ep^3+860ep^2q+7090ep^2
 +860epq^2+11870epq+37120ep
 +310eq^3+7090eq^2+37120eq+40300e
 +462p^4+1375p^3q+8068p^3
 +1940p^2q^2+19935p^2q+42962p^2
 +1375pq^3+19935pq^2+82640pq+78108p
 +462q^4+8068q^3+42962q^2+78108q+34560.           (14)
```

All coefficients in (14) are strictly positive.  Hence (12)--(14) applied
to (11) give

```text
F_4(1)-F_4(x)
 >=sum_(i<j)i(n-j)C(p,e,q)(1-x_i x_j)/23040 >=0.  (15)
```

The discarded sextic sum is nonnegative.  If `x` is not constant, some pair
has opposite signs, and the corresponding term in (15) is strictly positive.
This proves the unique linear maximum of `F_4`, hence the unique linear
minimum of `[q^4]R_I`, for `n>=3`.

The certificate verifies (13) as a polynomial identity: both sides have
degree at most six in each gap, and they agree exactly on the unisolvent grid
`0<=p,e,q<=6`.  The six finite summation cases are: both additional arrows
before the pair, both between, both after, or one in each of two different
gaps.  Direct expansion gives (14).

## 5. Exact endpoint polynomiality

For a fixed compressed four-set boundary type with `m<=8` cuts, the linear
word gives a fixed truth value.  It has `binom(n-1,m)` lifts to `A_n`.
Therefore `F_4(Q_lin;n)` and `[q^4]R_I(Q_lin;n;q)` are exact polynomials in
`n` of degree at most eight.

For the alternating word, a lift depends only on the parities of its ordered
cuts.  For each fixed parity pattern, write the cuts as `t_h=2u_h+epsilon_h`.
The strict inequalities become a fixed weak/strict chain in the `u_h`, whose
bounded order polynomial is exact in `floor(n/2)` for each parity of `n`.
Summing the finitely many boundary types and parity patterns proves that the
alternating coefficient is an exact parity polynomial of degree at most
eight.

Consequently nine values determine the linear polynomial and nine values in
each parity determine the two alternating polynomials.  The endpoint
certificate computes the alternating values for `2<=n<=19` and the linear
values for `1<=n<=10`, using Claim 60's complete circuit rules; an independent
Claim 49 source/sink-cover scan checks the alternating defects through `A_8`.

## 6. Exact rank-four endpoint formulas

For the two linear orientations,

```text
[q^4]R_I(Q_lin;n;q)
 =n(n-2)(n-1)(n+1)(n+7)
  (n^3+11n^2+30n-72)/2880.                        (16)
```

For either alternating orientation, write `n=2m` or `n=2m+1`.  Then

```text
[q^4]R_I(Q_bip;2m;q)
 =m(m-1)(1173m^6+7745m^5+15788m^4-641m^3
          -25589m^2+864m+6516)/5040,              (17)

[q^4]R_I(Q_bip;2m+1;q)
 =m(m+1)(1173m^6+10091m^5+29165m^4+21249m^3
          -22712m^2-4322m+3156)/5040.             (18)
```

Equations (16)--(18) are now all-rank identities, not extrapolations from the
computed ranges.

## Exact certificates

- Boundary-type script:
  [`experiments/type-a-pretorsion-combinatorics/rank_four_boundary_fourier_types.py`](../../../experiments/type-a-pretorsion-combinatorics/rank_four_boundary_fourier_types.py)
- Boundary-type data:
  `data/type-a-pretorsion-combinatorics/rank_four_boundary_fourier_types_v1.json`
- Endpoint script:
  [`experiments/type-a-pretorsion-combinatorics/fixed_rank_four_orientation_endpoints.py`](../../../experiments/type-a-pretorsion-combinatorics/fixed_rank_four_orientation_endpoints.py)
- Endpoint data:
  `data/type-a-pretorsion-combinatorics/fixed_rank_four_orientation_endpoints_v1.json`

## Canonical implications

- Add the complete Fourier expansion, strict `+,-,+` sign pattern, and
  constant kernel as Claim 64.
- Mark the degree-four linear-minimum half of `BIP-I` proved in every rank and
  every field.
- Promote the linear and bipartite degree-four endpoint formulas from finite
  calibration to proved all-rank identities.
- Refocus the remaining bipartite-maximum half on proving that the alternating
  word minimizes the explicit signed quadratic--quartic--sextic energy (1).
