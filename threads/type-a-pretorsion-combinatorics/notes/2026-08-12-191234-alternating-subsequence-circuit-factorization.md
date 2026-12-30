# Alternating-subsequence factorization of all oriented type-A image circuits

Date: 2026-08-12T19:12:34+09:00
Agent: codex
Type: theorem
Strand: ORI-CIRCUIT / BIP-I

## Summary

Let `Q` be an arbitrary orientation of `A_n`, with orientation word
`w=w_1...w_(n-1)`.  For every root interval `J=[a,b]`, this note gives an
explicit factorization of the generating polynomial of all rooted circuits
of the image-closure convex geometry.

The q-stems at `J` are indexed by alternating subsequences `(RL)^r` of the
internal word `w_a...w_(b-1)`; the s-stems are indexed by `(LR)^r`.  Four
elementary boundary factors count the possible lifts of the first and last
image intervals outside `J`.  Since a nonroot interval cannot support both
the q- and s-requirements at `J`, every h-stem splits uniquely into one
q-stem and one s-stem.  Thus

```text
H_J(z)=Q_J(z)S_J(z).                               (1)
```

This is an all-size circuit classification, not a bounded computation.  It
contains Claim 58's crossing pairs in degree two and Claim 59's ternary
epi/subdirect stems in degree three, and it classifies the `1+3`, `2+2`,
and `3+1` rooted four-circuits which enter the next rank coefficient.

The factorization has two exact numerical consequences.

- In the equioriented case the complete rooted-circuit polynomial is just

```text
binom(n+1,4)z^2.                                   (2)
```

- For the alternating orientation, the total number `c_n` of rooted image
  circuits begins

```text
0,0,0,2,14,63,231,753,2280,6577,...               (n=1,2,...)
```

  and has the exact Fibonacci--Lucas formula and rational generating
  function in Section 6.  For every `n>=4`, there is exactly one circuit
  with `n` premises.  No orientation has a larger circuit, and the
  existence of an `n`-premise circuit characterizes the two alternating
  orientations.

All statements are `proved/agent` and field-independent.

## 1. Boundary notation

For a finite word `v` and a pattern `p`, let

```text
N_p(v)=# subsequences of v equal to p,              (3)
```

where subsequences need not be consecutive.  Fix a root

```text
J=[a,b],       v_J=w_a...w_(b-1).                  (4)
```

An indicator involving a nonexistent boundary arrow is zero.  Define

```text
lambda_q(J)=1+(a-1)1_(w_(a-1)=L),
rho_q(J)   =1+(n-b)1_(w_b=R),

lambda_s(J)=1+(a-1)1_(w_(a-1)=R),
rho_s(J)   =1+(n-b)1_(w_b=L),                      (5)

alpha_q(J)=lambda_q(J)rho_q(J),
alpha_s(J)=lambda_s(J)rho_s(J).                    (6)
```

The factor `lambda_q` counts either no extension or one of the `a-1`
possible left extensions of a submodule image touching the left endpoint
of `J`; the oriented-overlap Hom rule permits the latter exactly when the
left boundary arrow is `L`.  The factor `rho_q` is the analogous right
extension, permitted exactly at an `R` boundary.  The s-factors are dual.

## 2. Minimal connected submodule covers

Consider a q-stem at `J`.  By `image-closed:49`, its admissible overlaps
with `J` form an irredundant cover of the sources of `J`.  Equivalently,
their images are connected submodules whose union is all of `J`.

Let the distinct image intervals be ordered by increasing left endpoint:

```text
P_1,...,P_k.                                       (7)
```

No `P_i` contains another, since the smaller one would be redundant.  Thus
their right endpoints also increase strictly.  The first starts at `a`,
the last ends at `b`, consecutive intervals overlap, and every middle
interval has a private vertex.  For `k>=2`, put

```text
i_t=left(P_(t+1))-1,
j_t=right(P_t),              1<=t<=k-1.            (8)
```

The overlap and private-vertex conditions give

```text
a<=i_1<j_1<i_2<j_2<...<i_(k-1)<j_(k-1)<b.         (9)
```

A connected subinterval `[u,v]` is a submodule of `J` exactly when an
internal left boundary is an `R` arrow and an internal right boundary is
an `L` arrow.  Hence

```text
w_(i_t)=R,       w_(j_t)=L.                        (10)
```

Conversely, every subsequence `(RL)^(k-1)` at the positions (9) reconstructs
the unique irredundant submodule cover

```text
[a,j_1], [i_1+1,j_2], ...,
[i_(k-2)+1,j_(k-1)], [i_(k-1)+1,b].               (11)
```

Thus the image covers of size `k` are in bijection with the
`(RL)^(k-1)` subsequences of `v_J`.

Only the first image in (11) touches the left endpoint of `J`, and only the
last touches the right endpoint.  Lifting them to actual premise intervals
therefore gives `alpha_q(J)` independent choices.  For `k=1`, a premise
must map epimorphically onto all of `J`; there are `alpha_q(J)` containing
intervals including `J` itself, so there are `alpha_q(J)-1` valid nonroot
premises.

The dual argument replaces connected submodules by connected quotient
intervals.  Their internal left and right boundaries are respectively `L`
and `R`, so their irredundant covers are indexed by `(LR)^(k-1)`.

## 3. The q-, s-, and h-stem polynomials

Let `Q_J(z)` and `S_J(z)` enumerate q- and s-stems at `J` by their number
of premises.  Section 2 gives the exact formulas

```text
Q_J(z)=(alpha_q(J)-1)z
 +alpha_q(J) sum_(r>=1)N_((RL)^r)(v_J)z^(r+1),

S_J(z)=(alpha_s(J)-1)z
 +alpha_s(J) sum_(r>=1)N_((LR)^r)(v_J)z^(r+1).     (12)
```

The sums are finite because the pattern length is `2r`.

If `I!=J`, the oriented-overlap boundary conditions cannot permit both a
nonzero map `I->J` and a nonzero map `J->I`: at any unequal endpoint the
two directions require opposite orientations of the same boundary arrow.
Therefore a nonroot premise supports q-requirements or s-requirements at
`J`, never both.

It follows that an h-stem partitions uniquely into its q-supporting and
s-supporting premises.  Minimality of the h-stem is equivalent to
minimality of each part as a q- or s-cover.  Conversely, the disjoint union
of any q-stem and s-stem is an h-stem.  This proves the factorization

```text
H_J(z)=Q_J(z)S_J(z).                               (13)
```

Consequently the full rooted-circuit enumerator is

```text
mathcal C_Q(z)=sum_(1<=a<=b<=n)Q_[a,b](z)S_[a,b](z).  (14)
```

Equations (12)--(14) compute the complete circuit hypergraph directly from
the orientation word, without module enumeration or closure iteration.

In low degree, `[z^2]H_J` is the product of the epi and mono singleton
counts and recovers Claim 58's rooted crossing pairs.  The coefficient of
`z^3` is

```text
(alpha_q-1)alpha_s N_LR(v_J)
+(alpha_s-1)alpha_q N_RL(v_J),                    (15)
```

which contains Claim 59's primitive ternary count after the terms already
carrying a binary rooted crossing are removed.

## 4. Exact circuit-size boundary

In an irredundant q-cover, every premise has a private source of `J`, so
its size is at most the number of sources.  Dually, an s-cover has size at
most the number of sinks.  For a nonsimple oriented interval, sources and
sinks are disjoint, and their total is at most the number of vertices of
the interval.  For a simple root, each side has size at most one.

Hence every rooted image circuit in `A_n` has at most `n` premises.  If
`n>=4`, equality forces the root to be the whole interval and every vertex
to be either a source or a sink.  This is equivalent to the orientation
being alternating.

Conversely, in the whole interval of an alternating `A_n`, the maximal
`(RL)^r` and `(LR)^s` subsequences in (12) are unique and their associated
cover sizes sum to `n`.  Therefore

```text
[z^n]mathcal C_Q(z)=
 1       if Q is alternating and n>=4,
 0       otherwise.                               (16)
```

Thus the existence of a circuit of maximum possible size detects the
bipartite orientation exactly.  The small exceptions are: `A_1,A_2` have
no image circuits, while alternating `A_3` also has none and equioriented
`A_3` has one binary circuit.

## 5. Linear and alternating specializations

If the word is equioriented, neither `(RL)^r` nor `(LR)^r` occurs.  For the
all-`L` word,

```text
Q_[a,b](z)=(a-1)z,
S_[a,b](z)=(n-b)z.
```

The all-`R` case is dual.  Thus

```text
mathcal C_lin(z)
 =sum_(a<=b)(a-1)(n-b)z^2
 =binom(n+1,4)z^2,                                 (17)
```

proving (2).  In particular, every equioriented image circuit is binary.

For later exact evaluation, suppose an alternating word of length `ell`
begins with `L`.  A direct shifted-position bijection gives

```text
ell=2m:
 N_((LR)^r)=binom(m+r,2r),
 N_((RL)^r)=binom(m+r-1,2r);

ell=2m+1:
 N_((LR)^r)=N_((RL)^r)=binom(m+r,2r).              (18)
```

If the word begins with `R`, interchange `LR` and `RL` in the even case.
For example, in the first formula write the chosen positions as
`L_(a_1),R_(b_1),...,L_(a_r),R_(b_r)` with
`a_1<=b_1<a_2<=...<=b_r`; the shift

```text
(a_t,b_t) -> (a_t+t-1,b_t+t)
```

is a bijection to the `2r`-subsets of `[m+r]`.  The other formulas follow
from the same shift.

Summing (18) over `r>=1`, with `F_0=0,F_1=1`, gives

```text
ell=2m, starts L:
 sum_r N_((LR)^r)=F_(2m+1)-1,
 sum_r N_((RL)^r)=F_(2m-1)-1;

ell=2m+1:
 both sums=F_(2m+1)-1.                             (19)
```

## 6. Fibonacci--Lucas census for the bipartite orientation

Let

```text
c_n=mathcal C_(Q_bip)(1)
```

be the total number of rooted circuits in either alternating orientation of
`A_n`, and set `c_0=0`.  Substituting (19) and the parity-specific boundary
factors (5) into (14) gives the exact ordinary generating function

```text
sum_(n>=0)c_n t^n
 =t^4(2-2t-t^2+3t^3-t^4)
  /{(1-t)^5(1+t)(1-3t+t^2)(1-t-t^2)}.             (20)
```

Here is a direct exact summation description.  Put
`p=a-1,e=b-a,q=n-b`, so `n=p+e+q+1`.  In the alternating word beginning
with `L`, the q-boundary factors are `1+p` precisely when `p` is odd and
`1+q` precisely when `p+e` is odd; the s-factors use the complementary
parities.  Equations (19) give the two internal Fibonacci factors.
Summing

```text
{alpha_q(1+sum N_((RL)^r))-1}
{alpha_s(1+sum N_((LR)^r))-1}t^(p+e+q+1)           (21)
```

over `p,e,q>=0`, splitting the three variables by parity, yields (20) from
the standard Fibonacci series `t/(1-t-t^2)` and the polynomial sums
`sum p^j t^p`, `0<=j<=4`.  Thus (20) is a finite algebraic consequence of
the circuit factorization, not a fitted recurrence.

For an explicit algebra check, put

```text
P_0=1/(1-t^2),       P_1=t/(1-t^2),
U_epsilon=P_epsilon+t P_epsilon',
F=t/(1-t-t^2),       F_odd={F(t)-F(-t)}/2,

R=t(1-t)/{(1+t)(1-3t+t^2)}=sum_(j>=0)F_j^2t^j.
```

The odd-`e` internal product series is the odd part of `R`.  The even-`e`
product series is

```text
1+{R(t)+R(-t)}/2+t^2/(1-t^2),
```

by `F_(e-1)F_(e+1)=F_e^2+1` for even `e`.  The two even-`e` linear factors
are `1+tF_odd` and `1+(F_odd-t)/t`; the odd-`e` linear factor is
`F_odd`.  The exterior gap sums are `1/(1-t)` or `1/(1-t)^2` according as
the relevant boundary cannot or can be extended.  Substitution for the
four parity pairs `(p mod 2,e mod 2)` simplifies exactly to (20).

Let `L_n` denote the Lucas numbers, `L_0=2,L_1=1`.  Partial fractions in
(20) give

```text
c_n=
 n^4/48+n^3/6+5n^2/3+22n/3+493/32-(-1)^n/160
 -18F_n-8L_n+F_(2n)/2+3L_(2n)/10.                 (22)
```

The characteristic polynomial of the corresponding order-ten recurrence is

```text
(x-1)^5(x+1)(x^2-3x+1)(x^2-x-1).                 (23)
```

The first complete circuit polynomials are

```text
n=4: z^2+z^4,
n=5: 4z^2+2z^3+7z^4+z^5,
n=6: 11z^2+10z^3+31z^4+10z^5+z^6,
n=7: 24z^2+33z^3+106z^4+55z^5+12z^6+z^7,
n=8: 46z^2+86z^3+303z^4+224z^5+79z^6+14z^7+z^8.
```

Their totals are `2,14,63,231,753`, as asserted.

## Canonical implications

- Add the circuit factorization (12)--(14), maximum-size characterization
  (16), and the exact linear/bipartite censuses as Claim 60.
- Replace the provisional size-four stem classification in `BIP-I` by the
  all-size circuit theorem.  The degree-four defect is now exactly the
  union count of the rooted circuits of sizes two, three, and four; its
  remaining difficulty is overlap cancellation, not circuit discovery.
- Record the Fibonacci--Lucas total (20)--(23) as a new exact numerical law
  distinguishing the bipartite orientation from the linear binomial census
  (17).
