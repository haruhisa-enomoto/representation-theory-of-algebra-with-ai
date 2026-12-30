# q-likelihood rank coupling and the event-order conjecture

Date: 2026-08-12T07:03:17+09:00
Agent: codex
Type: proof, conjecture, literature boundary, and computation
Strand: RANK

## Summary

Claim 24's likelihood closure persists before setting `q=1`.  At Dyck
semilength `N`, the first-kind path for pretorsion theories of `A_(N-1)` and
the second-kind path for image-closed subcategories of `A_N` have exact
`q`-likelihood ratio

```text
R_(N,q)(D)
 =q^e(D) product_(odd down-steps from 2r-1) [r+1]_q/[r]_q,       (1)
```

where `e(D)` is the number of even-height down-steps.  Squaring (1) again
closes inside positive q-Stieltjes weights:

```text
gamma_(2r-1)(q)=[r+1]_q^2,
gamma_(2r)(q)  =q^2[r]_q[r+1]_q.                    (2)
```

Thus all positive real rank tilts have an exact third path partition
function.  At `q=1`, an explicit coupling of the q-integer labels upgrades
Claim 24 from latent paths to the *complete rank variables*.  If `X_(N-1)`
is the middle size of a uniformly random pretorsion theory of `A_(N-1)` and
`Y_N` is the size of a uniformly random image-closed subcategory of `A_N`,
then, for the bounded-Lipschitz metric and every deterministic center `a_N`,

```text
d_BL(Law((X_(N-1)-a_N)/N^(3/2)),
     Law((Y_N-a_N)/N^(3/2)))
 <=sqrt(chi^2(I_N||P_N))+2/sqrt(N)
 =O(N^(-1/2)).                                      (3)
```

In particular, the centered rank variables have exactly the same possible
Gaussian or non-Gaussian subsequential limits at the natural fluctuation
scale.  A central limit theorem for one complete rank distribution transfers
to the other, including the label noise rather than only the path component.

The full q-screen also revealed a stronger and directly module-theoretic
conjecture.  Write

```text
A_n(e,k)=[y^e q^k]D_(n+1)(1,y,q),                  (4)
```

so `e` is the number of pretorsion events and `k` is middle size.  The data
suggest that `A_n` is reverse totally positive of order two:

```text
A_n(e_1,k_1)A_n(e_2,k_2)
 <=A_n(e_1,k_2)A_n(e_2,k_1)
       whenever e_1<e_2 and k_1<k_2.               (5)
```

Claim 3 identifies the zero-event row with image-closed subcategories.
Consequently (5) would say that the conditional probability for a
pretorsion theory to be event-free is nondecreasing with its middle size;
equivalently, rare event-free conditioning increases middle size in
monotone-likelihood-ratio order.  Every fixed Dyck path satisfies (5), but
arbitrary sums of path contributions do not preserve it.  Hence the global
conjecture is not a formal local-factor consequence.

## 1. Exact q-likelihood closure

For `q>0`, put `[r]_q=1+q+...+q^(r-1)`.  The two q-Gandhi path systems at
common semilength `N` have unit up-weights and down-weights

```text
                         height 2r-1          height 2r
pretorsion               [r]_q^2              [r]_q[r+1]_q
image-closed             [r]_q[r+1]_q         q[r]_q[r+1]_q.   (6)
```

Let `w_P(q;D)` and `w_I(q;D)` be their raw path weights, and let

```text
Z_0(N,q)=sum_D w_P(q;D)=B_N(1,q),
Z_1(N,q)=sum_D w_I(q;D)=C_(N+1)(1,q).              (7)
```

Dividing the two entries in each column of (6) proves

```text
w_I(q;D)/w_P(q;D)=R_(N,q)(D).                      (8)
```

For the normalized positive path laws `P_(N,q)` and `I_(N,q)`, this gives

```text
dI_(N,q)/dP_(N,q)=[Z_0(N,q)/Z_1(N,q)]R_(N,q).      (9)
```

Define the second likelihood partition function by

```text
Z_2(N,q)=sum_D w_P(q;D)R_(N,q)(D)^2.               (10)
```

Multiplying the first row of (6) by the square of its local ratio gives
exactly (2), so `Z_2(N,q)` is a polynomial with nonnegative integral
coefficients.  Moreover,

```text
chi^2(I_(N,q)||P_(N,q))
 =Z_2(N,q)Z_0(N,q)/Z_1(N,q)^2-1.                   (11)
```

Equations (8)--(11) hold for every `N` and every `q>0`.  At `q=1`, (2)
contracts to the continuous-dual-Hahn system `(1,1,1;-1)` and (11) becomes
Claim 24.  No asymptotic assertion for fixed `q!=1` is made here.

## 2. Explicit coupling of the complete ranks

Now set `q=1`.  Claim 20 realizes rank as a sum of independent q-integer
labels conditional on the latent path.  Couple the paths by a maximal
coupling of `P_N` and `I_N`; write `G_N` for the event that they agree.  By
Claim 24,

```text
Pr(G_N^c)=||I_N-P_N||_TV
 <=(1/2)sqrt(chi^2(I_N||P_N)).                      (12)
```

On `G_N`, use the common path `D`.  At an odd down-step from height `2r-1`,
the pretorsion contribution is

```text
U_r+V_r,
```

where `U_r,V_r` are uniform on `{0,...,r-1}`, while the image-closed
contribution is

```text
U_r+W_(r+1),
```

where `W_(r+1)` is uniform on `{0,...,r}`.  Couple `V_r` and `W_(r+1)` by
drawing an independent Bernoulli variable `B_r` with

```text
Pr(B_r=1)=1/(r+1)
```

and setting

```text
W_(r+1)=V_r       if B_r=0,
W_(r+1)=r         if B_r=1.                         (13)
```

Indeed (13) is uniform on `{0,...,r}`.  At an even down-step, use the same
two uniform labels in both models; the image-closed weight has one additional
deterministic q-power.  Therefore, on `G_N`, this coupling satisfies

```text
Y_N-X_(N-1)
 =e(D)+sum_(odd down-steps from 2r-1) rB_r >=0.     (14)
```

Conditionally on `D`,

```text
E[Y_N-X_(N-1)|D,G_N]
 =e(D)+sum_odd r/(r+1)
 <=2N.                                               (15)
```

Let `f:R->R` have supremum norm and Lipschitz constant at most one.  On
`G_N^c`, the difference of its two values is at most two.  On `G_N`, use
(15).  For every deterministic `a_N`,

```text
|E f((Y_N-a_N)/N^(3/2))-E f((X_(N-1)-a_N)/N^(3/2))|
 <=2Pr(G_N^c)+2/sqrt(N)
 <=sqrt(chi^2(I_N||P_N))+2/sqrt(N).                 (16)
```

Taking the supremum proves (3).  Claim 24 sharpens its displayed upper bound
to

```text
d_BL <=[2+sqrt((pi^2+4)/8)+o(1)]/sqrt(N).           (17)
```

This is a distributional coupling of q-Gandhi histories, not an object-level
injection between subcategories.

## 3. Natural centering and CLT transfer

Claims 16 and 18 give, after aligning `X_(N-1)` with `Y_N`,

```text
E[Y_N]-E[X_(N-1)]
 =(1/2+2/pi^2)N+(4/pi^2-5/8)+O(N^(-1)),             (18)
```

and

```text
Var(X_(N-1))=vN^3+O(N^2),
Var(Y_N)    =vN^3+O(N^2),
v=2(12-pi^2)/(3pi^4).                               (19)
```

Translate one variable in (3) by the difference (18).  Equations
(3), (18), and (19) imply

```text
d_BL(Law((X_(N-1)-E X_(N-1))/N^(3/2)),
     Law((Y_N-E Y_N)/N^(3/2)))=O(N^(-1/2)).         (20)
```

The same conclusion holds after standardizing each variable by its own
standard deviation.  Hence convergence of either standardized rank variable
to a law `L` is equivalent to convergence of the other to `L`.  In
particular, only one complete-rank CLT remains to be proved.

The `O(N^(-1/2))` comparison is on the same scale as a first Edgeworth
correction, so it does not by itself transfer Claim 22's correction constant.

## 4. The joint event/rank conjecture

Let `E_n` be Claim 1's event count.  The trivariate transfer says

```text
sum_((T,F)) y^E_n q^|T intersect F|
 =D_(n+1)(1,y,q),                                   (21)
```

so (4) counts pretorsion theories by event count and middle size, subject to
Claim 1's conditionality.  Claim 3 gives

```text
A_n(0,k)=[q^k]R_I(kA_n;q),
sum_e A_n(e,k)=[q^k]H_(A_n)(q).                     (22)
```

The reverse-TP2 conjecture is equation (5).  It has the following immediate
consequence.  For each fixed `e>0`, (5) says that

```text
A_n(e,k)/A_n(0,k)
```

is nonincreasing in `k` wherever it is defined.  Summing over `e` shows that

```text
Pr(E_n=0 | |T intersect F|=k)
 =A_n(0,k)/sum_e A_n(e,k)                           (23)
```

is nondecreasing in `k`.  Thus the event-free middle-size law dominates the
unconditional law in monotone-likelihood-ratio order, and hence also in
ordinary stochastic order.  By Claim 3, this says that a uniform
image-closed size stochastically dominates a uniform pretorsion middle size
at the same quiver rank.

There is a companion finite pattern at common path semilength:

```text
[q^k]C_(N+1)(1,q) / [q^k]B_N(1,q)
```

is also nondecreasing in `k`.  This compares image-closed `A_N` with
pretorsion `A_(N-1)` and is naturally adjacent to the exact likelihood
closure (1)--(11).  It too remains open in all rank.

## 5. A proved fixed-path reverse-TP2 lemma

For a fixed first-kind Dyck path `D` of semilength `n+1`, mark the events in
the trivariate Stieltjes weights.  If its down-steps have heights `h`, its
contribution after removing the mandatory factor `y` at height one is

```text
W_D(y,q)=y^(-1)
 product_(h=2r)   [r]_q[r+1]_q
 product_(h=2r-1) [r]_q(y+q[r-1]_q).               (24)
```

The division is harmless because every Dyck path has a height-one down-step.
Let

```text
A_D(e,k)=[y^e q^k]W_D(y,q).
```

Then `A_D` satisfies the reverse-TP2 inequalities (5).

To prove this, first consider one event factor

```text
y+q+...+q^(r-1).
```

Its coefficient array has a single entry at `(e,k)=(1,0)` and entries at
`(0,1),...,(0,r-1)`, so every reverse `2x2` minor is nonpositive.  Reverse
TP2 is closed under convolution after reversing the event coordinate.
The remaining univariate factor in (24) is a product of q-integers.  Its
coefficient sequence is log-concave with no internal zeroes, since uniform
sequences have this property and convolution preserves it.  It is therefore
a `PF_2` convolution kernel, and convolving every event row with it preserves
reverse TP2.  This proves the lemma.

The lemma does not prove (5), because reverse TP2 is not preserved by
arbitrary addition of arrays.  The obstruction occurs already at quiver rank
three.  The two fixed paths whose down-height sequences are

```text
(3,3,2,1),       (2,2,2,1)
```

are individually reverse TP2, but the minor of their sum on event rows
`0,1` and rank columns `0,1` equals `+2`.  Nevertheless, the sum over all
fourteen paths at that rank, and all later checked ranks, has every minor
nonpositive.  A proof of (5) therefore needs a collective path mechanism,
not merely the local factorization (24).

## 6. Closed finite verification

The deterministic exact-integer program

```text
experiments/type-a-pretorsion-combinatorics/q_likelihood_rank_coupling.py
```

performs three independent checks:

1. it propagates the three q-Stieltjes systems (6), (2), verifies the
   `q=1` binomial transform from Claim 24, and checks both coefficient-ratio
   patterns for every rank `1<=n<=20`;
2. it reconstructs the full joint array (4) from Claim 1's alive-state
   transfer, independently checks (22), and checks every `2x2` minor for
   every `1<=n<=13`;
3. it verifies the two-path obstruction following (24).

At rank `13`, the joint array has `833` nonzero cells.  All `380926` of its
`2x2` minors have the conjectured nonpositive sign; `199199` are strictly
negative.  The machine-readable and human-readable records are

```text
data/type-a-pretorsion-combinatorics/q_likelihood_rank_coupling_v1.json,
results/type-a-pretorsion-combinatorics/q_likelihood_rank_coupling_v1.md.
```

These are verified-computationally only in the stated closed ranges.

## 7. Literature boundary

Han and Zeng, *q-Polynomes de Gandhi et statistique de Denert*, Discrete
Mathematics 205 (1999), 119--143, DOI
`10.1016/S0012-365X(97)00189-1`, define `D_n,B_n,C_n` and the q-difference
recurrences on paper pages 2--3, derive the trivariate Stieltjes fractions and
rational sums on pages 5--9, and give the surjective-pistol interpretation of
event count and Denert rank on pages 14--19.  The page-delimited local
derivative is

```text
references/derived/text/han-zeng-q-polynomes-gandhi-denert.txt.
```

Those definitions and interpretations are proved/literature.  The exact
q-likelihood-square closure, the rank coupling (3), and the fixed-path lemma
are proved/agent.  The global reverse-TP2 and likelihood-ratio assertions are
open.  Searches of the local catalog and a targeted web/arXiv search on
2026-08-12 found no prior total-positivity, likelihood-ratio, or stochastic-
order statement for these q-Gandhi coefficients.  This is a scoped novelty
check, not an exhaustive proof of priority.

## Canonical implications

1. Add the exact q-likelihood closure and Gaussian-scale full-rank coupling
   as Claim 25.
2. Add the reverse-TP2 event/rank conjecture as a distinct numerical
   opportunity: it is directly about pretorsion conditioning, is strictly
   stronger than stochastic dominance, and is not explained by the proved
   fixed-path factorization.
3. Update the CLT route: proving one complete-rank CLT now settles both
   families, not just both latent paths.
