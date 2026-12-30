# D-permutation model for the pretorsion event polynomial

Date: 2026-08-12T09:31:12+09:00
Agent: codex
Type: proof, combinatorial interpretation, and literature synthesis
Strand: EVENT

## Summary

Let

```text
F_n(y)=D_(n+1)(1,y,1)
```

be Claim 26's pretorsion event polynomial, and put

```text
Q_n(x)=F_n(x-1).
```

For a D-permutation `sigma` of `[2n]`, let `a(sigma)` be the number of
indices that are simultaneously cycle peaks and exclusive antirecords.
Then

```text
Q_n(x)=sum_(sigma in DPerm_[2n]) x^a(sigma),
F_n(y)=sum_(sigma in DPerm_[2n]) (1+y)^a(sigma).   (1)
```

The D-permutation continued fraction in (1) is a specialization of a theorem
of Deb--Sokal.  Its identification with `F_n(y)`, and hence the consequences
for module-category counts, are proved below.  In particular, if
`I_n=#L_I(kA_n)` and `P_n=#PT(kA_n)`, then

```text
I_n       =sum_sigma 1,
P_n       =sum_sigma 2^a(sigma),
I_(n+1)/2 =sum_sigma 3^a(sigma).                  (2)
```

Equivalently, pretorsion theories are equinumerous, event by event, with
pairs `(sigma,S)` in which `sigma` is a D-permutation of `[2n]` and `S` is a
subset of its exclusive-antirecord cycle peaks; the event number corresponds
to `|S|`.  This is an equality of refined enumerators, not yet an object-level
bijection.

The identities in (1)--(2) are `proved/agent` as a synthesis with the exact
Deb--Sokal theorem, which is `proved/literature`.  Their module-theoretic
interpretation inherits Claim 1's dependence on the proved/agent
alpha/beta-pair criterion.

## 1. Definitions

A D-permutation of `[2n]` is a permutation `sigma` satisfying

```text
sigma(2k-1)>=2k-1,       sigma(2k)<=2k
```

for every `k`.  An index `i` is a cycle peak when

```text
sigma^(-1)(i)<i>sigma(i).
```

It is an antirecord when every entry to its right is larger,

```text
sigma(j)>sigma(i) for all j>i,
```

and it is an exclusive antirecord when it is an antirecord but not a record.
Deb--Sokal denote the number of indices having both properties by
`eareccpeak`; this is `a(sigma)` here.

The definitions and conventions are source-matched in Deb--Sokal,
*Classical continued fractions for some multivariate polynomials
generalizing the Genocchi and median Genocchi numbers*, Adv. Appl. Math. 161
(2024), article 102756, doi:10.1016/j.aam.2024.102756; arXiv:2212.07232v1,
TeX lines 850--885 and 1825--1883.

## 2. The continued fraction of the shifted event polynomial

By Claim 27, the moment sequence `(F_n(y))_(n>=0)` has monic Jacobi
coefficients

```text
gamma_r =(r+1)(2r+y+2),
beta_r  =r(r+1)^2(r+y).                            (3)
```

After replacing `y` by `x-1`, define Thron coefficients

```text
alpha_(2k-1)=k(x+k-1),
alpha_(2k)  =(k+1)^2,
delta_1=1,              delta_j=0 for j>=2.       (4)
```

Even contraction of this T-fraction gives

```text
gamma_0=alpha_1+delta_1=x+1,

gamma_r=alpha_(2r)+alpha_(2r+1)
       =(r+1)^2+(r+1)(x+r)
       =(r+1)(2r+x+1)                 (r>=1),

beta_r=alpha_(2r-1)alpha_(2r)
      =r(r+1)^2(x+r-1).                            (5)
```

These are exactly (3) at `y=x-1`.  Consequently

```text
sum_(n>=0) Q_n(x)t^n
 =1/(1-t-alpha_1 t/(1-alpha_2 t/(1-alpha_3 t/(...))))  (6)
```

with the precise T-fraction convention encoded by (4).  The formal even
contraction used here is Deb--Sokal, arXiv:2212.07232v1, TeX lines
1149--1180.

## 3. Specialization of the D-permutation theorem

Deb--Sokal's second T-fraction theorem enumerates D-permutations by thirteen
simultaneous statistics.  In their notation specialize

```text
x_1=x,
lambda=y_1=x_2=yhat_2=u_1=u_2=v_1=vhat_2
      =w_e=w_o=z_e=z_o=1.
```

Every statistic except `eareccpeak` then has weight one.  Their theorem gives

```text
sum_(n>=0) [sum_(sigma in DPerm_[2n]) x^a(sigma)]t^n
```

as a T-fraction with

```text
alpha_(2k-1)=k(x+k-1),
alpha_(2k)=(k+1)^2,
delta_1=1,             delta_j=0 for j>=2.        (7)
```

Equations (6) and (7) are identical formal continued fractions, proving the
first identity in (1).  Substitution `x=1+y` proves the second.

The literature theorem, its weight polynomial, and its continued-fraction
coefficients are at arXiv:2212.07232v1, TeX lines 4358--4416.  Notice that
the more general statement needed here is the proved theorem, not the nearby
conjectural refinement at lines 4260--4337.

The first polynomials are therefore

```text
Q_0(x)=1,
Q_1(x)=x+1,
Q_2(x)=x^2+6x+1,
Q_3(x)=x^3+19x^2+35x+1,
Q_4(x)=x^4+48x^3+278x^2+280x+1.
```

These rows are displayed only as calibration; the proof is the all-rank
continued-fraction identity.

## 4. Decorated D-permutations and the three count families

Expanding the second identity in (1) gives, for every `e>=0`,

```text
[y^e]F_n(y)=sum_sigma binom(a(sigma),e).           (8)
```

Thus the coefficient counts pairs `(sigma,S)` with `|S|=e`.  Claim 26 gives

```text
F_n(0)=I_n,       F_n(1)=P_n,       F_n(2)=I_(n+1)/2.
```

Combining these evaluations with (1) proves (2).  More generally, every
nonnegative integer specialization has the coloring interpretation

```text
F_n(m)=sum_sigma (m+1)^a(sigma):
```

each distinguished peak is left unmarked or receives one of `m` colors.

If

```text
p_(n,e)=#{(T,F) in PT(kA_n): e(T,F)=e},
q_(n,j)=#{sigma in DPerm_[2n]: a(sigma)=j},
```

then (8) and binomial inversion give the exact mutually inverse transforms

```text
p_(n,e)=sum_(j>=e) binom(j,e)q_(n,j),
q_(n,j)=sum_(e>=j)(-1)^(e-j)binom(e,j)p_(n,e).    (9)
```

In particular, every alternating sum on the right in (9) is nonnegative.
At `j=0`, Claim 27's `F_n(-1)=1` says `q_(n,0)=1`.  The identity permutation
is a D-permutation with no cycle peak, so it is the unique D-permutation of
`[2n]` with no exclusive-antirecord cycle peak.  Equivalently, every
nonidentity D-permutation has at least one such peak.

There is also an exact probabilistic formulation.  Choose uniformly from all
decorated pairs `(sigma,S)` with `S` an arbitrary subset of the distinguished
peaks.  Then `|S|` has the pretorsion event distribution.  Equivalently,
first choose `sigma` with probability proportional to `2^a(sigma)` and then,
conditionally on `sigma`, take

```text
|S| ~ Binomial(a(sigma),1/2).                     (10)
```

Thus Claim 26's mod-Poisson event law is also a limit theorem for a binomial
thinning of the exclusive-antirecord cycle-peak statistic under this tilted
D-permutation measure.

## 5. Literature boundary and next question

Deb--Sokal prove the multivariate D-permutation T-fraction and hence, by
specialization, the statistic enumerator on the right side of (1).  They also
record the unweighted median-Genocchi and adjacent Genocchi specializations.
The present theorem does not claim those ingredients as new.

The local reference-catalog search for `eareccpeak` and `exclusive
antirecord`, together with targeted web/arXiv searches combining those terms
with Gandhi polynomials, pretorsion theories, and image-closed subcategories,
found no statement identifying Deb--Sokal's specialization with the shifted
pretorsion event polynomial, nor the three module-category evaluations (2).
This is a scoped novelty check, not proof of absence from the literature.

The coefficient polynomial `Q_n(x)` is now a natural target for a stronger
shape theorem.  Initial scratch calculations suggest simple negative roots
and rank-to-rank interlacing, but that evidence is not certified in this note
and no such assertion is made here.  A proof would simultaneously give
log-concavity and Pólya-frequency constraints on the new D-permutation
statistic and on the alternating binomial transform (9) of pretorsion event
counts.

## Canonical implications

1. Add (1)--(2) and the decorated-pair/binomial-transform interpretation as
   a new durable claim.
2. Add real-rootedness and interlacing of `Q_n(x)` as a focused open numerical
   direction, not as an established result.
