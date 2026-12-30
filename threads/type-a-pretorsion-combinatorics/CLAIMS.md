# Durable claims: type-a-pretorsion-combinatorics

This is the compact present-facing prerequisite catalog. Detailed proofs,
computational certificates, route history, and superseded intermediate results
remain in the linked notes and results.

### 1. Paired q-Gandhi enumerators

Status: proved/literature + Lean-verified (`hexagon:2611.00207v1` Theorems 7.5, 8.5, B; `PALOMAR-2026-11-14-000015`) for the equioriented `q`-Gandhi pretorsion and image-closed enumerators; `proved/agent` for the bivariate/trivariate refinements outside the paper.

Statement: Let `A=k(1->...->n)` over any field. For a pretorsion theory
`(T_beta,F_alpha)`, let `b(T)=#{a:M[a,n] in T}` and let `e(T,F)` count the
columns `d` with `alpha_d=d+1`, `beta_d>=d`, and `beta_a!=d-1` for every
`a<d`. Intrinsically, if `Z=T intersect F`, then

```text
e(T,F)=#{simple S:S notin F}=#{simple S:S in T and S notin Z}.
```

For `C in L_I(A)`, put `b_n(C)=#{a:M[a,n] in C}`. Then

```text
sum_((T,F) in PT(A)) x^b(T)y^e(T,F)q^|T intersect F|=D_(n+1)(x,y,q),
sum_(C in L_I(A)) x^b_n(C)q^|C|=C_(n+1)(x,q),
```

where `D_1=C_1=1`,
`D_m=Delta_q(x^2D_(m-1))+(y-1)xD_(m-1)`, and
`C_m=(1+qx)Delta_q(xC_(m-1))`. Consequently
`H_(A_n)(q)=B_(n+1)(1,q)` and `R_I(A;q)=C_(n+1)(1,q)`.

Evidence:

- [`Trivariate q-Gandhi pretorsion theorem`](notes/2026-08-11-210009-trivariate-q-gandhi-pretorsion-theorem.md)
- [`Second-kind q-Gandhi image-closed theorem`](notes/2026-08-11-211908-second-kind-q-gandhi-image-closed-theorem.md)
- [`Module-theoretic pivot-free characterization`](notes/2026-08-26-000440-module-characterization-pivot-free.md)

Dependencies: `pretorsion-partner:27`, `image-closed:49`

### 2. Direct q-Gandhi bijection

Status: proved/agent, conditional on `pretorsion-partner:27` and
`image-closed:49`

Statement: Let `IC_n=L_I(kA_n)` for the equioriented path and let `EF_n` be
the pretorsion theories with `e(T,F)=0` in Claim 1. Equivalently, `EF_n`
consists of the pairs whose second half contains every simple module, or whose
first half and middle contain the same simple modules. There is an explicit
recursive bijection `Phi_n:IC_n->EF_n` satisfying

```text
|C|=|T intersect F|,
#{a:M[a,n] in C}=#{a:M[a,n] in T}
```

when `Phi_n(C)=(T,F)`. On quotient-closed interval families it is the section
`T |-> (T,mod A_n)`.

Evidence:

- [`Direct q-Gandhi bijection`](notes/2026-08-11-213640-direct-q-gandhi-bijection.md)
- [`Module-theoretic pivot-free characterization`](notes/2026-08-26-000440-module-characterization-pivot-free.md)

Dependencies: claim 1

### 3. Terrain normalization cubes

Status: proved/agent, conditional on `image-closed:49`; Pilaud's plumbing
bijection is proved/literature

Statement: Let `TLbar_(n+1)` be the terrain-like graphs on `[n+1]` containing
no path edge `{i,i+1}`. For the equioriented path over any field there is a
rank-compatible Boolean-cube decomposition

```text
L_I(kA_n) ~= TLbar_(n+1) x 2^[n],
R_I(kA_n;q)=(1+q)^n sum_(G in TLbar_(n+1))q^|E(G)|.
```

Equivalently, `L_I(kA_n)` has a free commuting `(Z/2Z)^n` action whose
generators change rank by one; in particular the displayed quotient has
nonnegative integral coefficients.

Evidence:

- [`Terrain normalization cubes`](notes/2026-08-11-221745-terrain-normalization-cube-and-qneg-matching.md)

Dependencies: `image-closed:49`

### 4. Right-covered terrain q-Gandhi theorem

Status: proved/agent; the ambient terrain/Dumont and Han--Zeng models are
proved/literature

Statement: A terrain-like graph on `[r]` is right-covered when every `i<r`
has a neighbor to its right. If `RCT_r` is this class, then

```text
#RCT_r=G_(2r),
sum_(G in RCT_r)q^(|E(G)|-(r-1))=B_(r-1)(1,q)=H_(kA_(r-2))(q)  (r>=3).
```

There is an explicit bijection with Han--Zeng Genocchi permutations. Moreover
each `H in RCT_r` has a canonical path-edge-free lift `L(H)` on `[2r]` with
even projection `H` and `|E(L(H))|=2|E(H)|-(r-1)`.

Evidence:

- [`Right-covered terrain/Genocchi bijection`](notes/2026-08-11-235634-right-covered-terrain-genocchi-bijection.md)
- [`Terrain edge q-Gandhi theorem`](notes/2026-08-12-003457-right-covered-edge-q-gandhi-theorem.md)
- [`Ancestor-forest transfer and sparse lifts`](notes/2026-08-12-010125-ancestor-forest-transfer-and-sparse-lifts.md)

Dependencies: claims 1, 3

### 5. Stable Newton-positive top defect

Status: proved/agent, with Claim 1's conditionality for the pretorsion
interpretation

Statement: Put `N=binom(n+1,2)` and
`c_(n,k)=[q^(N-k)]H_(kA_n)(q)`. For every `k>=1` there are nonnegative
integers `a_(k,0),...,a_(k,k)` such that

```text
c_(n,k)=sum_(j=0)^k a_(k,j)binom(n-k+1,j)  (n>=max(1,k-1)).
```

Thus the stable polynomial has degree `k`, leading coefficient `2^k/k!`,
and `a_(k,k)=2^k`; moreover
`a_(k,k-1)=7(k-1)2^(k-2)` for `k>=2`. The coefficients count surjective
reduced defect histories on their active label sets.

Evidence:

- [`Fixed-defect polynomiality`](notes/2026-08-12-014935-fixed-defect-polynomiality-and-top-coefficients.md)
- [`Stable Newton positivity`](notes/2026-08-12-020839-stable-newton-positive-top-diagonals.md)
- [`Reduced defect histories`](notes/2026-08-12-022308-reduced-defect-histories-and-newton-edge.md)

Dependencies: claims 1, 4

### 6. Complete trivariate parity formula

Status: proved/agent, with Claim 1's conditionality for the pretorsion
interpretation

Statement: Put
`S_n(x,y)=D_(n+1)(x,y,-1)`, `z=x(1-x)`, and define

```text
U_0=1,  U_1=y,
U_(n+2)=yU_(n+1)+y(1-y)zU_n.
```

For every `n>=1`,

```text
S_n(x,y)=U_n(z,y)+(1-y)(1-x)U_(n-1)(z,y),
U_n(z,y)=sum_(k=0)^floor(n/2)binom(n-k,k)y^(n-k)(1-y)^kz^k.
```

In particular `S_n(1,y)=y^n`, `S_n(x,1)=1`, and the exact `y`-adic
valuation is `floor(n/2)`. Hence `H_(A_n)(-1)=1`, and all lower event levels
have the signed cancellations specified by these specializations.

Evidence:

- [`Cyclotomic balance and terrain involution`](notes/2026-08-12-031500-cyclotomic-balance-and-terrain-involution.md)
- [`Trivariate parity cancellation`](notes/2026-08-12-040955-trivariate-parity-nilpotent-transfer.md)
- [`Fibonacci parity formula`](notes/2026-08-12-041351-fibonacci-trivariate-parity-formula.md)

Dependencies: claim 1

### 7. Exact q-Gandhi root-of-unity spectrum

Status: proved/agent, with Claim 1's conditionality for the pretorsion
interpretation

Statement: If `zeta` is a primitive `d`th root of unity, `d>=2`, and
`lambda_j=[j]_zeta[d-j]_zeta`, then the reduced generating function

```text
sum_(n>=0)H_(A_n)(zeta)t^n
```

has denominator `product_(j=1)^(d-1)(1-lambda_j t)` and exact recurrence
order `d-1`. For `zeta=exp(2pi i/d)`,
`lambda_j=-zeta^(-1)(sin(pi j/d)/sin(pi/d))^2`, with repetitions exactly
from `j <-> d-j`. In particular

```text
H_(A_n)(q)=(1-nq)(1+q)^n mod (q^2+q+1),
H_(A_n)(i)=i^n(2n+3+2i-2^(n+1)(1+i)).
```

Evidence:

- [`Cyclotomic balance`](notes/2026-08-12-031500-cyclotomic-balance-and-terrain-involution.md)
- [`Exact root-of-unity spectrum`](notes/2026-08-12-033518-exact-root-spectrum-and-cyclotomic-equidistribution.md)

Dependencies: claim 1

### 8. Event interpolation and two D-permutation models

Status: proved/agent, with Claim 1's conditionality for the pretorsion
interpretation; the ambient D-permutation fractions are proved/literature

Statement: Put `F_n(y)=D_(n+1)(1,y,1)` and `Q_n(x)=F_n(x-1)`. For a
D-permutation `sigma` of `[2n]`, let `a(sigma)` count its
exclusive-antirecord cycle peaks and put
`ntcyc(sigma)=cyc(sigma)-fix(sigma)`. Then

```text
Q_n(x)=sum_sigma x^a(sigma)=sum_sigma x^ntcyc(sigma),
F_n(y)=sum_sigma (1+y)^a(sigma)=sum_sigma (1+y)^ntcyc(sigma).
```

Consequently

```text
F_n(0)=#L_I(kA_n),
F_n(1)=#PT(kA_n),
2F_n(2)=#L_I(kA_(n+1)),
```

and pretorsion theories with `e` events are equinumerous with a
D-permutation together with an `e`-subset of either statistic. The two
statistics are equidistributed, not equal objectwise.

Evidence:

- [`Event interpolation`](notes/2026-08-12-073008-mod-poisson-event-law.md)
- [`Exclusive-antirecord peak model`](notes/2026-08-12-093112-d-permutation-event-bridge.md)
- [`Nontrivial-cycle model`](notes/2026-08-12-104633-d-permutation-nontrivial-cycle-model.md)

Dependencies: claim 1

### 9. Event Hankel bridge and negative spectrum

Status: proved/agent, with Claim 1's conditionality for the pretorsion
interpretation

Statement: The moment sequence `F_n(y)` of Claim 8 has monic Jacobi
coefficients
`beta_r=(r+1)(2r+y+2)` and `lambda_r=r(r+1)^2(r+y)`. For every `m>=0`,

```text
det(F_(i+j)(y))_(0<=i,j<=m)
 =product_(r=1)^m[r(r+1)^2(r+y)]^(m+1-r).
```

Writing `I_n=#L_I(kA_n)` and `P_n=#PT(kA_n)`, one also has

```text
det(P_(i+j))=(m+1)!det(I_(i+j)),
det(I_(i+j+1))=(m+2)!det(P_(i+j)).
```

For every integer `s>=1`, `F_n(-s)` satisfies the constant-coefficient
recurrence with characteristic polynomial
`product_(j=1)^s(X-j(s+1-j))`.

Evidence:

- [`Event Hankel bridge and negative spectrum`](notes/2026-08-12-075052-hankel-bridge-negative-event-spectrum.md)

Dependencies: claims 1, 8

### 10. Separated-block expansion and interlacing

Status: proved/agent, with Claim 1's conditionality for the pretorsion
interpretation; the stability-preserver and factorial-transform inputs are
proved/literature

Statement: Let `A_(n,k)` count `k` pairwise disjoint separated supports
`(I,J)` with nonempty `I,J subseteq [n]` and `max I<=min J`. Then

```text
Q_n(x)=sum_(k=0)^n A_(n,k)(x)^overline(k).
```

The polynomial `A_n(t)=sum_k A_(n,k)t^k` has `n` distinct negative roots and
`A_(n-1)` strictly interlaces `A_n`. The polynomial `Q_n` likewise has `n`
distinct negative roots, any two separated by at least one, and
`Q_(n-1)` strictly interlaces `Q_n`. Hence `F_n(y)=Q_n(y+1)` has the same
strict interlacing, with all roots below `-1`.

Evidence:

- [`D-transition determinant`](notes/2026-08-12-110403-d-transition-determinant-collapse.md)
- [`Separated-block stability and unit-spaced roots`](notes/2026-08-12-113223-separated-block-stability-and-unit-spaced-roots.md)
- [`Full consecutive-rank interlacing`](notes/2026-08-12-123520-full-rank-factorial-interlacing.md)

Dependencies: claim 8

### 11. Factorial minimum middles and Stirling records

Status: proved/agent, conditional on `pretorsion-partner:2,25` for the
minimum-middle interpretation

Statement: For the equioriented path, let
`M_n={Z_0(T):T in L_Q(kA_n)}`. Each shifted row-prefix fiber has a canonical
coordinatewise maximum; let `kappa(Z)` be the number of its coordinates equal
to `n+1`. Then

```text
sum_(Z in M_n)q^kappa(Z)=q(q+1)...(q+n-1).
```

Thus `|M_n|=n!`, and there is an explicit recursive bijection `M_n->S_n`
carrying `kappa` to the number of left-to-right maxima.

Evidence:

- [`Factorial minimum middles`](notes/2026-08-12-150937-factorial-minimal-middles-stirling-bijection.md)

Dependencies: `pretorsion-partner:2,25`

### 12. Joint record/reduced-reflection model

Status: proved/agent, conditional on `pretorsion-partner:2,25`; the Coxeter
inputs are proved/literature

Statement: Put
`K_n(u,q)=sum_(Z in M_n)u^kappa(Z)q^|Z|`. If `rec` counts left-to-right
maxima and `ell_R` is reduced reflection length on `S_n`, then

```text
K_n(u,q)=sum_(w in S_n)u^rec(w)q^ell_R(w).
```

Both sides have Jacobi coefficients

```text
b_k=q^k u+(1+q)[k]_q,
lambda_k=q[k]_q(q^(k-1)u+[k-1]_q).
```

Moreover `K_n(u,-1)=u^ceil(n/2)(u-1)^floor(n/2)`. If
`P_n(q)=sum_(Z in M_n)q^|Z|` and `r=floor(n/2)`, then `(1+q)^r` is its exact
divisor at `q=-1` and

```text
[P_n(q)/(1+q)^r]_(q=-1)=(-1)^floor((n-1)/2)r!.
```

Evidence:

- [`Minimum-middle rank operator`](notes/2026-08-12-152657-minimum-middle-rank-operator-half-parity.md)
- [`Joint record/reduced-reflection model`](notes/2026-08-12-162714-joint-record-reduced-reflection-model.md)

Dependencies: claim 11

### 13. Reduced-reflection Boolean normalization

Status: proved/agent, conditional on `pretorsion-partner:2,25`; the
reduced-reflection/depth identity is proved/literature

Statement: Let `I` be pairwise nonconsecutive indices in `{1,...,n-1}` and
let `H_I` independently swap entries in positions `i,i+1`. Each orbit has a
unique `ell_R`-minimum `w_min`, and

```text
sum_(w in w_min H_I)q^ell_R(w)=q^ell_R(w_min)(1+q)^|I|.
```

For `I={1,3,...,2floor(n/2)-1}`, with `P_n` as in Claim 12,

```text
P_n(q)/(1+q)^floor(n/2)
 =sum_(orbit minima w_min)q^ell_R(w_min) in N[q].
```

Evidence:

- [`Reduced-reflection Boolean cosets`](notes/2026-08-12-164047-reduced-reflection-boolean-cosets.md)
- [`Rank-one correction`](notes/2026-08-12-164403-correction-rank-one-quotient-leading-term.md)

Dependencies: claim 12

### 14. Cyclotomic minimum-middle spectrum

Status: proved/agent, conditional on `pretorsion-partner:2,25`

Statement: Let `zeta` be a primitive `d`th root of unity. The sequence
`P_n(zeta)` from Claim 12, starting at `n=2`, has exact minimal recurrence
polynomial

```text
Q_d(x)=product_(j=2)^(d-1)
       (x-[j]_zeta(1-zeta^(1-j))).
```

For `zeta=exp(2pi i/d)`, the roots satisfy

```text
r_j=2i sin(j pi/d)sin((j-1)pi/d)/sin(pi/d),
r_j=r_(d+1-j).
```

In particular, for `n>=2`,

```text
P_n(omega)=(1+omega)(1+2omega)^(n-2)       (omega^2+omega+1=0),
P_n(i)=[n+(4-n)i](2i)^(n-2)/2.
```

Evidence:

- [`Cyclotomic minimum-middle evaluations`](notes/2026-08-12-174829-cyclotomic-finite-state-evaluations.md)
- [`Explicit cyclotomic spectrum`](notes/2026-08-12-175743-explicit-cyclotomic-spectrum.md)

Dependencies: claim 12

### 15. Alternating-subsequence factorization of image circuits

Status: proved/agent; field-independent

Statement: Fix an orientation word `w` of `A_n` and a root interval
`J=[a,b]`. Let `v_J=w_a...w_(b-1)` and let `N_p(v_J)` count occurrences of
the subsequence pattern `p`. Put

```text
alpha_q={1+(a-1)1_(w_(a-1)=L)}{1+(n-b)1_(w_b=R)},
alpha_s={1+(a-1)1_(w_(a-1)=R)}{1+(n-b)1_(w_b=L)},
```

with nonexistent boundary indicators zero. The q- and s-stem polynomials are

```text
Q_J(z)=(alpha_q-1)z
       +alpha_q sum_(r>=1)N_((RL)^r)(v_J)z^(r+1),
S_J(z)=(alpha_s-1)z
       +alpha_s sum_(r>=1)N_((LR)^r)(v_J)z^(r+1).
```

Every rooted image circuit at `J` splits uniquely into one q-stem and one
s-stem, so `H_J(z)=Q_J(z)S_J(z)`. Every image circuit has at most `n`
premises; an `n`-premise circuit exists exactly for an alternating orientation
when `n>=4`, and is then unique.

Evidence:

- [`Alternating-subsequence circuit factorization`](notes/2026-08-12-191234-alternating-subsequence-circuit-factorization.md)

Dependencies: `image-closed:49`

### 16. Universal finite subsequence kernel

Status: proved/agent; field-independent

Statement: For `u in {L,R}^m`, let `K_(r,m)(u)` be the number of non-image-
closed `r`-sets of intervals in oriented `A_(m+1)` whose internal boundary
cuts are all of `[m]`. If `N_u(w)` counts subsequences of `w` equal to `u`,
then

```text
binom(n(n+1)/2,r)-[q^r]R_I(Q_w;q)
 =sum_(m=0)^min(2r,n-1) sum_(u in {L,R}^m)K_(r,m)(u)N_u(w).
```

Thus the defect is a universal nonnegative integral subsequence statistic of
order at most `2r`. For prefixes of a fixed period-`d` orientation, each
fixed coefficient is an exact degree-`2r` quasipolynomial of period dividing
`d`, annihilated by `(E^d-1)^(2r+1)`.

Evidence:

- [`Finite subsequence-kernel theorem`](notes/2026-08-12-210438-finite-subsequence-kernel-theorem.md)

Dependencies: claim 15

### 17. Orientation-average polynomial and divisibility

Status: proved/agent; the explicit kernels through rank four are
verified-computationally

Statement: Put `N=n-1`, `M=n(n+1)/2`, and
`S_(r,m)=sum_(u in {L,R}^m)K_(r,m)(u)`. Then

```text
2^(-N)sum_(w in {L,R}^N)[q^r]R_I(Q_w;q)
 =binom(M,r)-sum_(m=0)^(2r)S_(r,m)2^(-m)binom(N,m).
```

If
`nu_r=min_(m:S_(r,m)>0)(2r-m+v_2(S_(r,m)))`, then for `N>=2r` the
orientation sum of nonclosed `r`-sets is divisible by
`2^(N-2r+nu_r)`. For `r=2,3,4`, one has `nu_r=3,4,3`, respectively.

Evidence:

- [`Orientation-average polynomial and divisibility`](notes/2026-08-12-211335-orientation-average-divisibility.md)
- [`Fixed-rank kernel sums`](../../results/type-a-pretorsion-combinatorics/fixed_rank_orientation_kernel_sums_v1.md)

Dependencies: claim 16

### 18. Boundary-matching 3-Helly theorem

Status: proved/agent; field-independent

Statement: A boundary-full rank-`r` interval family on the `2r` internal cuts
of `A_(2r+1)` is canonically a perfect matching of `[2r]`, independent of the
two exterior arrows. Every non-image-closed boundary matching contains a
non-image-closed subfamily of size two or three. Equivalently, such a matching
is image-closed exactly when it avoids the explicit binary crossing and
singleton-plus-crossing ternary chord patterns in the evidence. For a linear
internal orientation, these are precisely the noncrossing matchings, so the
number of image-closed matchings is the Catalan number `C_r`.

Evidence:

- [`Top-boundary perfect matchings`](notes/2026-08-12-215032-top-boundary-perfect-matchings.md)
- [`Boundary-matching 3-Helly theorem`](notes/2026-08-12-221441-boundary-matching-three-helly.md)

Dependencies: claims 15, 16

### 19. Bipartite colored-forest matching model

Status: proved/agent; field-independent for the model; the eighth Hankel
determinant is verified-computationally

Statement: The bipartite image-closed perfect matchings of Claim 18 are
counted by an explicit decorated-opener transfer whose barrier states are
plane-forest parent codes. Equivalently, their number `A_r` is the number of
alternating two-colored plane-forest histories of length `2r` from the empty
forest to itself. The sequence begins

```text
A_0,A_1,...=1,1,3,12,56,289,1600,9330,56622,... .
```

Its eighth leading Hankel determinant is
`-267748774128999`; hence `(A_r)` is not a Hamburger moment sequence of a
positive measure and admits no positive Jacobi continued fraction.

Evidence:

- [`Decorated opener transfer`](notes/2026-08-12-222644-decorated-top-matching-transfer.md)
- [`Plane-forest histories and Hankel obstruction`](notes/2026-08-12-224148-plane-forest-history-hankel-obstruction.md)
- [`Hankel certificate`](../../results/type-a-pretorsion-combinatorics/top_boundary_hankel_obstruction_v1.md)

Dependencies: claim 18

### 20. Two-sided defect supermodularity

Status: proved/agent; field-independent

Statement: For every fixed `r`, put
`F_r(w)=binom(n(n+1)/2,r)-[q^r]R_I(Q_w;q)`. Then

```text
F_r(ABC)-F_r(AB)-F_r(BC)+F_r(B)>=0
```

for all binary orientation words `A,B,C`. Its exact expansion is a sum of
nonnegative kernel weights times subsequence counts using nonempty
subsequences from both `A` and `C`; consequently the cross term has interior
subsequence order at most `2r-2`. Interval Möbius inversion over maximal
alternating phases expresses the complete bipartite defect gap as the sum of
these two-sided phase increments.

Evidence:

- [`Two-sided defect supermodularity`](notes/2026-08-12-235933-two-sided-defect-supermodularity.md)

Dependencies: claim 16

### 21. Rank-four endpoint-cross cap theorem

Status: proved/agent; field-independent; the finite contracted-kernel and
parity-polynomial components are verified-computationally

Statement: In the phase-interval Möbius decomposition of Claim 20, strip
alternating pairs from the two endpoint phases and write
`alpha,gamma in {1,2}` for their remainders. Every nonempty rank-four
two-sided endpoint cross is strictly positive. If an interior deviation word
has length `L>=5` and at least three phases, its cross is minimized by the
equal-length symmetric cap with phase lengths `(2,L-4,2)`, up to opposition.
On every parity chamber the difference from this cap is an ordinary
polynomial in the half-phase lengths of total degree at most four. The
remaining one- and two-phase and shorter interior families are also strictly
positive.

Evidence:

- [`Symmetric-cap cross theorem`](notes/2026-08-13-004132-symmetric-cap-cross-theorem.md)
- [`Arbitrary-phase cap degree drop`](notes/2026-08-13-033409-arbitrary-phase-cap-degree-drop.md)
- [`Rank-four endpoint-cross completion`](notes/2026-08-13-051019-rank-four-bipartite-maximality.md)
- [`Degree-zero cap certificate`](../../results/type-a-pretorsion-combinatorics/rank_four_degree_zero_cap_v1.md)
- [`Small-phase cross certificate`](../../results/type-a-pretorsion-combinatorics/rank_four_small_phase_cross_v1.md)

Dependencies: claims 16, 20

### 22. Orientation extrema through coefficient four

Status: proved/agent; field-independent

Statement: For every field, every orientation `Q` of `A_n`, and
`r in {2,3,4}`,

```text
[q^r]R_I(Q_lin;q)
 <= [q^r]R_I(Q;q)
 <= [q^r]R_I(Q_bip;q),
```

where `Q_lin` is either equioriented orientation and `Q_bip` either
alternating orientation. Whenever the coefficient distinguishes orientations,
equality at the lower endpoint occurs exactly for the two equioriented
orientations, and equality at the upper endpoint exactly for the two
bipartite orientations.

Evidence:

- [`Rank-two orientation energy`](notes/2026-08-12-181222-rank-two-orientation-energy.md)
- [`Rank-three orientation energy`](notes/2026-08-12-185041-rank-three-quartic-orientation-energy.md)
- [`Complete rank-four Fourier kernel and linear extremum`](notes/2026-08-12-203657-complete-rank-four-fourier-kernel.md)
- [`Rank-four bipartite maximality`](notes/2026-08-13-051019-rank-four-bipartite-maximality.md)

Dependencies: claims 15--16, 20--21

### 23. First signed-decimation breakdown and secondary matching

Status: verified-computationally for every projection fiber at `m=9,10`

Statement: For a path-edge-free terrain graph `G` on `[m]`, let
`delta_m(G)` be its compressed induced graph on the one-based even vertices
and put `Z_m(H)=sum_(delta_m(G)=H)(-1)^|E(G)|`. The conjectural
right-covered support formula holds for `2<=m<=8` but first fails at `m=9`:

```text
Z_9(empty)=-1,  Z_9({{1,4}})=1,
```

and every other `m=9` fiber is zero. At `m=10`, all `155` right-covered
graphs on `[5]` have value `1`, while exactly four further fibers are nonzero:

```text
{{1,5},{2,5}}                         -1,
{{1,4},{1,5},{2,5}}                   +1,
{{1,5},{2,5},{4,5}}                   +1,
{{1,4},{1,5},{2,5},{4,5}}             -1.
```

The corrections cancel in pairs under toggling `{1,4}`, so the global signed
sums remain `0` and `155=G_10`, respectively. On the union of each of these
three correction pairs, scanning the lifted edge `{2,8}` first and then all
non-even-even nonpath edges in reverse lexicographic order gives a perfect
one-edge matching. Hence every paired rank-polynomial sum has a
coefficientwise-nonnegative `(1+q)` quotient.

Evidence:

- [`Signed terrain decimation breakdown`](notes/2026-08-13-085115-signed-terrain-decimation-breakdown.md)
- [`Decimation breakdown certificate`](../../results/type-a-pretorsion-combinatorics/terrain_decimation_breakdown_v1.md)
- [`Perfect secondary terrain matching`](notes/2026-08-13-090320-secondary-terrain-matching.md)
- [`Secondary matching certificate`](../../results/type-a-pretorsion-combinatorics/terrain_secondary_matching_v1.md)

Dependencies: claims 3--4

### 24. Positive second-order Genocchi-core expansion

Status: proved/agent

Statement: Put

```text
P_(2r)(q)=sum_(G in TLbar_(2r))q^|E(G)|,
C_r(q)=q^(r-1)B_(r-1)(1,q^2).
```

Then, for every `r>=1`,

```text
P_(2r)'(-1)=2C_r'(-1),
P_(2r)(q)-C_r(q)-(1+q)C_r'(q) in (1+q)^2 N[q].
```

Equivalently, there is a unique `D_r(q) in N[q]` such that

```text
P_(2r)=C_r+(1+q)C_r'+(1+q)^2D_r.
```

Evidence:

- [`Second-order Genocchi core congruence`](notes/2026-08-13-103720-second-order-genocchi-core.md)
- [`Positive second-order Genocchi core by arch flattening`](notes/2026-08-13-113812-positive-second-order-genocchi-core.md)

Dependencies: claims 3--4

### 25. Fixed-edge terrain polynomiality and Catalan support layer

Status: proved/agent

Statement: Put

```text
P_m(q)=sum_(G in TLbar_m)q^|E(G)|.
```

For fixed `k`, let `R_k` be the terrain-like ordered graphs with `k` edges
and no isolated vertices. If `s(H)=|V(H)|` and
`f(H)=#{i:{i,i+1} in E(H)}`, then, for every `m`,

```text
[q^k]P_m(q)=sum_(H in R_k)binom(m-f(H),s(H)),
```

with the combinatorial zero convention. Hence this coefficient is eventually
a polynomial in `m` of degree `2k` and leading coefficient
`1/{k!(k+1)!}`. The types with `s(H)=2k` are the noncrossing perfect
matchings, and their distribution by `f(H)` is the Narayana row. In
particular,

```text
[q]P_m   =binom(m-1,2),
[q^2]P_m =2binom(m,4),
[q^3]P_m ={1/4}binom(m,3)binom(m-1,3).
```

Evidence:

- [`Fixed-edge terrain polynomiality`](notes/2026-08-13-120704-fixed-edge-terrain-polynomiality.md)
- [`Fixed-edge type certificate`](../../results/type-a-pretorsion-combinatorics/terrain_fixed_edge_types_v1.md)

Dependencies: claim 3

### 26. Reduced terrain species and two Catalan defects

Status: proved/agent; the normalized second-kind continued fraction is
proved/literature

Statement: Let `T_m(q)` enumerate all terrain graphs on `[m]`, and let
`R_s(q)` enumerate those on `[s]` with no isolated vertices. Then

```text
T_m(q)=(1+q)^(m-1)P_m(q)
      =sum_(s=0)^m binom(m,s)R_s(q).
```

If `r_(s,k)=[q^k]R_s(q)`, then for every `k>=1`,

```text
r_(2k,k)=Cat_k,
r_(2k-1,k)=3(k-1)Cat_k/2,
r_(2k-2,k)=Cat_k (k-1)(k-2)(9k-1)/{4(2k-1)}.
```

For `k>=3`, put `K_k=binom(2k-2,k-3)`. The last line splits into
noncrossing stars, noncrossing paths, and completed crossings with respective
counts `4K_k`, `(9k-11)K_k/2`, and `K_k`.

Writing `a_k=sum_s r_(s,k)` and
`F(t,q)=sum_(n>=0)P_(n+1)(q)t^n` for the normalized second-kind Stieltjes
fraction, one has

```text
sum_(k>=0)a_kq^k=1/2+1/4 F((1+q)/2,q).
```

Evidence:

- [`Reduced terrain species`](notes/2026-08-13-121614-reduced-terrain-species.md)
- [`Reduced support triangle certificate`](../../results/type-a-pretorsion-combinatorics/terrain_reduced_support_triangle_v1.md)
- [`Second Catalan support defect`](notes/2026-08-13-122631-second-catalan-support-defect.md)
- [`Second support-defect certificate`](../../results/type-a-pretorsion-combinatorics/terrain_second_support_defect_v1.md)

Dependencies: claims 3, 25

### 27. Noncrossing component grammar and generalized-Catalan tree atoms

Status: proved/agent; the generalized-Catalan nomenclature and Dyck model are
proved/literature

Statement: Let `C_j(q)` enumerate connected terrain graphs on `[j]`. Then

```text
R(z,q)=sum_(s>=0)R_s(q)z^s
      =1+sum_(j>=2)C_j(q){zR(z,q)}^j.
```

A connected atom of support `j` and defect `d` has `j<=d+2`. Moreover, if
`t_n=[q^(n-1)]C_n(q)` and `t_1=1`, then

```text
sum_(n>=1)t_n x^(n-1)=4/{3+sqrt(1-8x)}=1/{1-xCat(2x)},
t_n=C(2,n-1).
```

Consequently,

```text
r_(2k-3,k)
 =Cat_k (k-2)(9k^3-30k^2+13k-4)/{8(2k-1)}.
```

Evidence:

- [`Noncrossing component grammar and generalized-Catalan terrain trees`](notes/2026-08-13-124331-noncrossing-component-grammar-and-generalized-catalan-trees.md)
- [`Connected grammar certificate`](../../results/type-a-pretorsion-combinatorics/terrain_connected_grammar_v1.md)

Dependencies: claims 3, 26

### 28. Path-edge-refined connected terrain grammar

Status: proved/agent

Statement: Let `R(z,q,v)` enumerate reduced terrain graphs by support, edges,
and path edges, and let `C_j(q,w)` be the corresponding connected polynomial
on `[j]`. Then

```text
R(z,q,v)=1+sum_(j>=2)z^jR^j C_j(q,{R+v-1}/R).
```

If `T_n(v)` enumerates terrain trees on `[n]` by path edges and
`T(x,v)=sum_(n>=1)T_n(v)x^(n-1)`, then `T(0,v)=1` and

```text
x^3(v-1)^2T^4+2x^2(v-1)T^3
+{1+x(4-3v)+2x^2(v-1)^2}T^2+{4x(v-1)-3}T+2=0.
```

For fixed `h>=0`, put `a_h(n)=[v^(n-1-h)]T_n(v)`. Its ordinary generating
function is rational with unique pole `z=1`, of order `3h+1`; its top pole
coefficient is `binom(3h,h)/(2h+1)`. Hence `a_h(n)` is eventually a
degree-`3h` polynomial with leading coefficient `1/{h!(2h+1)!}`. In
particular, for every `n`,

```text
a_1(n)={(n-1)(n-2)(n+3)}/6,
a_2(n)={(n-3)(n-2)^2(n-1)(n^2+11n+20)}/240.
```

Evidence:

- [`Path-edge-refined connected terrain grammar`](notes/2026-08-13-125933-path-edge-refined-connected-grammar.md)
- [`Path-edge-refined tree certificate`](../../results/type-a-pretorsion-combinatorics/terrain_tree_path_refinement_v1.md)

Dependencies: claims 25, 27

### 29. Statistic-preserving marked-Dyck bijection for terrain trees

Status: proved/agent

Statement: There is an explicit size-preserving bijection from terrain trees
on `[n]` to Dyck paths of semilength `n-1` with an arbitrary subset of their
non-ground up-steps marked.  It sends the number `rho(G)` of
maximum-neighbor outer-prefix pieces to the number of returns.  Consequently,

```text
#{G:rho(G)=r}
 =2^(n-1-r){r/(2n-2-r)}binom(2n-2-r,n-1-r)
```

for `n>=2` and `1<=r<=n-1`.

On the corresponding `L/R`-edge-coloured plane forest, let `ell(u)` indicate
that the first-child spine from `u` consists of `L` edges and ends at a leaf,
and let `r(u)` dually use the last-child `R` spine.  The number of terrain
path edges is

```text
#leaves-sum_(adjacent siblings (a,b) coloured R,L){r(a)+ell(b)}.
```

Thus the bijection also preserves the complete path-edge refinement, with
`L/R` read as unmarked/marked non-ground up-steps.

Evidence:

- [`Terrain-tree/marked-Dyck bijection`](notes/2026-08-13-130719-terrain-tree-marked-dyck-bijection.md)
- [`Marked-Dyck path-edge statistic`](notes/2026-08-13-131357-marked-dyck-path-edge-statistic.md)

Dependencies: claims 27--28

### 30. Newton-positive path-defect skeleton triangle

Status: proved/agent

Statement: Let `a_h(n)` count terrain trees on `[n]` missing exactly `h`
path edges.  There are finite sets `D_(h,j)` of standardized active-gap
skeletons, for `h<=j<=3h`, and a bijection

```text
{terrain trees on [n] of path defect h}
 ~= disjoint_union_(j=h)^(3h) binom([n-1],j) times D_(h,j).
```

Thus, with `d_(h,j)=|D_(h,j)|`,

```text
a_h(n)=sum_(j=h)^(3h)d_(h,j)binom(n-1,j)
```

for every `n`; in particular it is exactly Newton-positive of degree `3h`.
Writing `Cat3_h=binom(3h,h)/(2h+1)`, the top three diagonals are

```text
d_(h,3h)=Cat3_h,
d_(h,3h-1)=2h Cat3_h,
d_(h,3h-2)={2(h-1)(3h+1)/3}Cat3_h.
```

The top skeletons are directly bijective with plane ternary trees, and the
first subdiagonal marks one of their `2h` admissible adjacent contractions.
The bottom entry `d_(h,h)` counts path-edge-free terrain trees on `[h+1]`.

Evidence:

- [`Newton-positive path-defect skeletons`](notes/2026-08-13-133850-newton-positive-path-defect-skeletons.md)
- [`Path-edge-refined tree certificate`](../../results/type-a-pretorsion-combinatorics/terrain_tree_path_refinement_v1.md)

Dependencies: claim 28

### 31. Terrain/Genocchi genus filtration

Status: proved/agent; D-cycles are counted by first-kind Genocchi numbers
proved/literature

Statement: For a terrain graph `G` on `[n]`, let `Pi(G)` be its
Froese--Renken Dumont derangement and let `c(G)` be its number of cycles.
Then

```text
delta(G)={|E(G)|-n+c(G)}/2
```

is a nonnegative component-additive integer, and `delta(G)=0` exactly when
`G` is a forest.  In the outer-to-inner Froese--Renken factorization,
`delta(G)` is exactly the number of transpositions that split a permutation
cycle.  If `Pi(G)` is a D-cycle, then `G` is connected and
`g=(|E(G)|-n+1)/2` is the Hurwitz genus of the defining transposition
factorization; it has exactly `g` split steps and `n-1+g` join steps.
Consequently

```text
J_n(t)=sum_(D-cycles sigma on [2n])t^{(ell(sigma)-n+1)/2}
```

satisfies `J_n(1)=G_(2n)` and `J_n(0)=C(2,n-1)`.  The genus-zero objects are
explicitly bijective with marked Dyck paths as in Claim 29.

If `F(z,y)` counts terrain forests by vertices and components, then

```text
F(z,y)=1+yB(zF),              B(u)=u/{1-u Cat(2u)}.
```

Thus, for `n>=1` and `1<=c<=n`, the number with `n` vertices and `c`
components is

```text
{1/(n+1)}binom(n+1,c)[u^(n-c)]{1/(1-u Cat(2u))}^c.
```

Evidence:

- [`Terrain/Genocchi genus filtration`](notes/2026-08-13-135428-terrain-genocchi-genus-filtration.md)
- [`Terrain cut-and-join defect`](notes/2026-08-13-141530-terrain-cut-and-join-defect.md)
- [`Genus-filtration certificate`](../../results/type-a-pretorsion-combinatorics/terrain_genocchi_genus_v1.md)

Dependencies: claims 4, 27, 29

### 32. Quadratic genus-one theta cores

Status: proved/agent

Statement: The cycle defect of Claim 31 is additive over the graph-theoretic
blocks of a connected terrain graph.  Consequently, the terrain preimage of
a genus-one D-cycle has one cyclic block, which is a theta graph, and all its
other blocks are bridges; conversely this condition with a one-cycle theta
block gives a genus-one D-cycle.

Let `u_n` count terrain theta graphs on `[n]` whose Froese--Renken image is
one cycle, and let `p_n` count those whose image has three cycles.  Then

```text
u_4=4,  u_5=17,  u_n=2n^2-6n-2  (n>=6),
p_4=1,  p_5= 6,  p_n=8n-34       (n>=6).
```

Thus the number of leafless genus-one D-cycles is eventually quadratic, and
the total number of terrain theta graphs is `2n^2+2n-36` for `n>=6`.

Evidence:

- [`Quadratic genus-one theta cores`](notes/2026-08-13-142945-quadratic-genus-one-theta-cores.md)
- [`Theta-core certificate`](../../results/type-a-pretorsion-combinatorics/terrain_theta_cores_v1.md)

Dependencies: claim 31

### 33. Cubic one-leaf genus-one decorations

Status: proved/agent

Statement: Let `L_n` count genus-one D-cycles on `[2(n+1)]` whose terrain
preimage has a theta `2`-core on `n` vertices and exactly one remaining
vertex, which is a leaf.  Let `L_n^int` count those whose leaf lies in an
internal gap of the standardized theta core, and let `L_n^piece` count those
whose final graph contains its ambient outer edge.  Then

```text
L_4=56,       L_5=288,
L_n=4n^3+4n^2-64n+28                   (n>=6),

L_4^int=40,    L_5^int=220,
L_n^int=4n^3-4n^2-40n+36               (n>=6),

L_4^piece=48,  L_5^piece=254,
L_n^piece=4n^3-52n+32                  (n>=6).
```

Evidence:

- [`Cubic one-leaf theta decorations`](notes/2026-08-13-145255-cubic-one-leaf-theta-decorations.md)
- [`Internal-gap/outer-piece correction`](notes/2026-08-13-145750-one-leaf-outer-piece-correction.md)
- [`One-leaf decoration certificate`](../../results/type-a-pretorsion-combinatorics/terrain_theta_one_leaf_v1.md)

Dependencies: claim 32

### 34. Quartic two-vertex genus-one decorations

Status: proved/agent

Statement: Let `P_n` and `Q_n` count genus-one D-cycles whose terrain
preimage has a theta `2`-core on `n` vertices and whose two remaining
vertices form, respectively, a length-two branch or two leaves attached to
the core; put `F_n=P_n+Q_n`.  Then

```text
P_4=136, P_5=678,
P_n=8n^3+20n^2-164n+44                         (n>=6),

Q_4=444, Q_5=2715, Q_6=6872,
Q_n=4n^4+24n^3-58n^2-289n+325                 (n>=7),

F_4=580, F_5=3393, F_6=8380,
F_n=4n^4+32n^3-38n^2-453n+369                 (n>=7).
```

For every fixed theta core `H`, its length-two count satisfies
`p(H)=2l(H)+6`, hence `P_n=2L_n+6u_n`.  The stable Newton coefficient
vectors of `P_n,Q_n,F_n` are, respectively,
`(1508,1112,376,48)`, `(13296,9677,4116,960,96)`, and
`(15916,11165,4540,1008,96)`.

Evidence:

- [`Quartic two-vertex theta forests`](notes/2026-08-13-151051-quartic-two-vertex-theta-forests.md)
- [`Two-vertex decoration certificate`](../../results/type-a-pretorsion-combinatorics/terrain_theta_two_vertex_forest_v1.md)

Dependencies: claims 32--33

### 35. Dumont crossing formula for terrain rank and genus

Status: proved/agent; the ambient inversion decomposition is
proved/literature

Statement: For every strict D-permutation `sigma` on `[2n]`,

```text
ell(sigma)=cdfall(sigma)+ucross(sigma)+lcross(sigma).
```

If `sigma` is a D-cycle, its Froese--Renken Hurwitz genus is

```text
g(sigma)={1-cpeak(sigma)+ucross(sigma)+lcross(sigma)}/2.
```

In particular, genus one is equivalent to
`ucross+lcross=cpeak+1`.

Evidence:

- [`Dumont crossing rank and genus`](notes/2026-08-13-162141-dumont-crossing-rank-and-genus.md)
- [`Crossing-rank certificate`](../../results/type-a-pretorsion-combinatorics/dumont_crossing_rank_v1.md)

Dependencies: claims 4, 31

### 36. Theta-decoration pattern languages

Status: proved/agent

Statement: Bridge decorations of every ordered one-cycle terrain theta core,
with extreme core vertices fixed as ambient endpoints, have a canonical
gap-word encoding by outer-edge terrain trees.  Its complete obstruction basis
consists of forbidden subsequences of size at most two.  If `D_H(B)` is the
series of a core `H` on `r>=7` vertices, `a=1-B`, `p=1-2B`, and
`h=a^2+B^2`, then the multiset of `a^2p^(r+3)D_H` consists of

```text
weight: ap aph a^2 a^2h a^3p a^4 a^6 ph a^2p a^2ph a^4p h
count:   2   2  1+binom(r-5,2) r-3 2(r-5) (r-4)(r-3) r(r-3)/2
         2 2(r-6) 2 2(r-4) r-5.
```

For the minimal `K_3` and two `K_4-e` types this specializes to
`W^3(1+Z)`, `W^5(1+Z)^2`, and `W^5(1+2Z)`, where
`W=(1-2B)^(-1)` and `Z=B^2W`.

Evidence:

- [`Exact genus-one Genocchi series`](notes/2026-08-13-181800-exact-genus-one-genocchi-series.md)
- [`Minimal-theta pattern languages`](notes/2026-08-13-174623-minimal-theta-pattern-languages.md)
- [`Theta pattern-series certificate`](../../results/type-a-pretorsion-combinatorics/terrain_theta_pattern_series_v1.md)

Dependencies: claims 29, 32

### 37. Exact genus-one Genocchi series

Status: proved/agent

Statement: Let `B=x/(1-2B)`, let
`A_1(x)=sum_(n>=1)[t]J_n(t)x^(n-1)`, and let `C(x)` count genus-one outer
pieces whose outer edge lies in the theta core.  Then

```text
C=B^3(4-15B+26B^2-26B^3+12B^4)/{(1-B)^4(1-2B)^4},
A_1=B^3(4-15B+26B^2-26B^3+12B^4)
       /{(1-B)^6(1-2B)^3(1-4B)}.
```

The former rational conjecture is smaller by
`B^11(2-B)/{(1-B)^6(1-2B)^3(1-4B)}`; hence its first false prediction is
`[x^11]A_1=529371962`, while the exact value is `529371964`.

Evidence:

- [`Exact genus-one Genocchi series`](notes/2026-08-13-181800-exact-genus-one-genocchi-series.md)
- [`Positive marked-Dyck coefficient transform`](notes/2026-08-13-183350-positive-marked-dyck-transform-genus-one.md)
- [`Theta pattern-series certificate`](../../results/type-a-pretorsion-combinatorics/terrain_theta_pattern_series_v1.md)
- [`Genus-one canonical-growth certificate`](../../results/type-a-pretorsion-combinatorics/terrain_genus_one_series_v1.md)

Dependencies: claims 31--32, 36

### 38. Primitive Genocchi free-monoid factorization

Status: proved/agent; the unrefined D-cycle S-fraction is proved/literature

Statement: For a D-cycle on `[2n]`, call `p` a pair separator when deleting
the labels `{2p+1,2p+2}` leaves no cycle arrow between `[1,2p]` and
`[2p+3,2n]`.  Pair separators are exactly the internal maximum-neighbor
boundaries of its terrain preimage.  Cutting at them is a unique ordered
factorization into primitive D-cycles; equivalently, a primitive terrain
preimage contains its outer edge.  Genus is additive, and if `P(x,t)` counts
the primitive factors, then

```text
J(x,t)=1/{1-P(x,t)}.
```

Hence `1-1/J(x,1)` is coefficientwise nonnegative, beginning
`x+2x^2+12x^3+120x^4+1728x^5+33552x^6+844560x^7`.  If
`B=x/(1-2B)`, `a=1-B`, and `S(B)` is Claim 37's positive reduced scheme
series, then

```text
[t^0]P=B,
[t^1]P=B^3S(B)/{(1-2B)^3(1-4B)}.
```

For `mu_m=[x^(m+1)]P(x,1)`, its Hankel determinants are
`det(mu_(i+j))_(0<=i,j<n)=product_(k=1)^(n-1){k(k+1)^3}^(n-k)`.

Evidence:

- [`Primitive Genocchi free-monoid factorization`](notes/2026-08-13-184546-primitive-genocchi-free-monoid.md)
- [`Intrinsic pair separators`](notes/2026-08-13-185947-intrinsic-pair-separators.md)
- [`Genus and primitive-row certificate`](../../results/type-a-pretorsion-combinatorics/terrain_genocchi_genus_v1.md)

Dependencies: claims 29, 31, 37

### 39. Primitive two-theta genus-two stratum

Status: proved/agent

Statement: The cyclic blocks of a genus-two D-cycle terrain graph are either
one one-cycle block of cycle rank four or two one-cycle theta blocks.  Let
`u_4=4`, `u_5=17`, and `u_r=2r^2-6r-2` for `r>=6`.  The total number `W_r`
of root-gap slots in `r`-vertex one-cycle theta cores into which another such
core may be inserted while preserving terrain closure is

```text
W_4=40,  W_5=220,
W_r=4r^3-4r^2-40r+36                  (r>=6).
```

Consequently, the number `V_n` of primitive bridge-free genus-two cores with
two theta blocks is the positive convolution

```text
V_n=sum_(r=4)^(n-3) W_r u_(n+1-r),
```

and, for `n>=10`,

```text
V_n={2/15}(n^6-5n^5-90n^4+585n^3+119n^2-2650n-4350).
```

Evidence:

- [`Primitive two-theta genus-two stratum`](notes/2026-08-13-192650-primitive-two-theta-genus-two.md)
- [`Two-theta core certificate`](../../results/type-a-pretorsion-combinatorics/terrain_two_theta_cores_v1.md)

Dependencies: claims 27, 31--32, 38

### 40. Reflection monodromy and `K_0` genus

Status: proved/agent; the plumbing/Dumont bijections and the first-kind
Genocchi enumeration are proved/literature

Statement: Let `A=k(1->...->n)` and `B=kA_(2n+1)`.  Replace every interval
`M[a,b]` by `M_B[2a,2b]`, adjoin the odd simples of `B`, and multiply their
dimension-vector reflections in the Froese--Renken nesting order.  This gives
a size-preserving bijection `C |-> Omega(C)` from image-closed subcategories
of `mod A` to Dumont derangements on `[2n+2]`.  If `Omega(C)` is one cycle,
then the indecomposable classes of `C` span `K_0(A)`, their nullity is even,
and

```text
g(C)={|ind C|-n}/2.
```

Consequently these monodromy-connected subcategories are counted by the
first-kind Genocchi number `G_(2n+2)`, and their nullity-refined enumerator is
`J_(n+1)(t)` from Claim 31.

Evidence:

- [`Reflection monodromy, root bases, and exceptional supports`](notes/2026-08-13-221909-reflection-monodromy-root-bases.md)

Dependencies: claims 3, 31; `image-closed:49`

### 41. Image-closed root bases and the tilting--exceptional hierarchy

Status: proved/agent; Araya's and Igusa--Schiffler's exceptional-sequence
theorems and the classical tilting count are proved/literature

Statement: For `A=k(1->...->n)`, the following are equivalent for an
image-closed subcategory `C`: its indecomposable classes form a `Z`-basis of
`K_0(A)`; its interval-chord graph is a crossing-internally-closed spanning
tree; it is monodromy-connected of genus zero.  The number `a_n` of these
root-basis subcategories satisfies

```text
sum_(n>=0)a_nx^n=4/{3+sqrt(1-8x)},
a_n=sum_(r=1)^n 2^(n-r){r/(2n-r)}binom(2n-r,n-r).
```

Within them, the supports orderable into complete exceptional sequences are
exactly the noncrossing chord trees; equivalently, their original type-`A_n`
root reflections admit an ordering whose product is the fixed inverse Coxeter
element of the quiver.  Hence there are strict inclusions

```text
{basic tilting modules}
 subset {complete-exceptional-sequence supports}
 subset {image-closed root bases}
 subset {all positive-root bases of K_0(A)}
```

for `n>=3`, with respective counts

```text
{1/(n+1)}binom(2n,n),
{1/(2n+1)}binom(3n,n),
a_n,
(n+1)^(n-1).
```

The first inclusion is already strict for `n=2`; the second first becomes
strict for `n=3` at
`add(M[1,2] direct-sum S_2 direct-sum M[2,3])`.

Evidence:

- [`Reflection monodromy, root bases, and exceptional supports`](notes/2026-08-13-221909-reflection-monodromy-root-bases.md)

Dependencies: claims 29, 40; `image-closed:49`

### 42. First exceptionality defect and categorical repairs

Status: proved/agent; Araya's exceptional-support theorem and Noy's
noncrossing-tree root decomposition are proved/literature

Statement: Let `A=k(1->...->n)`, let `RB_n` be the image-closed root-basis
subcategories, and set

```text
excdef(C)=#{(X,Y) in ind(C)^2:
             Hom_A(Y,X)!=0 and Ext_A^1(X,Y)!=0},
D_n(q)=sum_(C in RB_n)q^excdef(C).
```

Then `excdef(C)=0` exactly for complete-exceptional-sequence supports, and

```text
D_n(0)={1/(2n+1)}binom(3n,n),   D_n(1)=a_n,
[q]D_n(q)=binom(3n-2,n-3)                    (n>=3).
```

Equivalently, if `S=1+xS^3`, then
`sum_(n>=3)[q]D_n(q)x^n=x^3S^7/(1-3xS^2)=x^3S^4S'`.
If `excdef(C)=1`, its unique bad pair has the form
`X=M[a,c-1],Y=M[b,d-1]` with `a<b<c<d`; for a nonzero `f:Y->X`, put
`K=ker f`, `Z=im f`, `Q=coker f`, and `U=M[a,d-1]`.  The four one-summand
replacements

```text
C-X+Q,   C-Y+K,   C-X+U,   C-Y+U
```

are complete-exceptional-sequence supports.

Evidence:

- [`The first exceptionality defect of image-closed root bases`](notes/2026-08-13-225100-first-exceptionality-defect.md)

Dependencies: claim 41

### 43. Second exceptionality coefficient and defect-site calculus

Status: proved/agent; Araya's exceptional-support theorem, Noy's root-degree
decomposition, and the Okoth--Wagner butterfly decomposition are
proved/literature

Statement: Retain Claim 42's exceptionality polynomial `D_n(q)`.  Every
image-closed root basis with `excdef=2` has exactly one of three Hom--Ext
interaction types: the two bad pairs share `X` or `Y` and have the same image
(coherent type I), identify the first `Y` with the second `X` (chained type
II), or use four distinct bad modules (separated type III).  Their counts are

```text
I_n  =2binom(3n-3,n-4),
II_n = binom(3n-4,n-5),
III_n=P_n-2binom(3n-4,n-5),

P_n={(n-3)(n-4)}/{6(3n-2)}binom(3n-2,n-3).
```

Consequently

```text
[q^2]D_n(q)
 =2binom(3n-3,n-4)-binom(3n-4,n-5)
  +{(n-3)(n-4)}/{6(3n-2)}binom(3n-2,n-3).
```

If `S=1+xS^3` and `Delta=1-3xS^2`, the three type series are

```text
2x^4S^9/Delta,
x^5S^11/Delta,
x^6S^13(7-18xS^2)/Delta^3.
```

A coherent object has distinguished direct exceptional diamond repairs; six
of the eight diamond moves at a chained object and all eight at a separated
object leave a unique defect.  Hence every second-layer object reaches a
complete exceptional support by at most two distinguished
kernel/cokernel/extension-diamond moves.

Evidence:

- [`The second exceptionality coefficient and defect-site calculus`](notes/2026-08-13-233106-second-exceptionality-coefficient.md)

Dependencies: claim 42

### 44. Orientation-uniform exceptional core

Status: proved/agent; the arbitrary-orientation strand classification of
exceptional collections and generalized-Catalan enumeration are
proved/literature; the opening census is verified-computationally for every
orientation orbit through `A_6` and alternating `A_7`

Statement: Let `Q` be any orientation of `A_n`.  Every rooted image circuit
contains modules `B,A`, respectively on its source-cover and sink-cover
sides, with `Hom(B,A)!=0` and `Ext_A^1(A,B)!=0`.  Consequently every additive
subcategory with zero exceptionality defect is image-closed, and in particular
every exceptional-sequence support is image-closed.  For image-closed
`K_0`-bases, zero defect is equivalent to being a complete-exceptional-
sequence support, so for every orientation

```text
D_Q(0)={1/(2n+1)}binom(3n,n).
```

A first defect is monic, epic, or proper-image.  Only proper-image defects
occur for an equioriented path.  In the proper-image case the four
kernel/cokernel/extension replacements of Claim 42 are complete exceptional
supports for every orientation; monic and epic defects are degenerate
diamonds and require a different repair calculus.

Evidence:

- [`The orientation-uniform exceptional core of image-closed root bases`](notes/2026-08-14-001831-oriented-exceptional-core.md)
- [`Oriented root-basis census`](../../results/type-a-pretorsion-combinatorics/oriented_root_basis_census_v1.md)
- Garver--Igusa--Matherne--Ostroff, *Combinatorics of exceptional sequences in type A*: `references/items/arxiv/1506.08927/source/GIMO_v2.tex`, lines 292--365

Dependencies: claim 15; `image-closed:49`
