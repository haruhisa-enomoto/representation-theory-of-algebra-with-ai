# A nonzero orbit of syzygy profiles with neither a positive rate nor an end

Date: 2026-12-24T04:56:21+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

**Theorem.** Over each field k of characteristic zero there is a
split basic finite-dimensional algebra A with r_f=0 such that the
closed cone from left modules of finite pd contains a nonzero
two-sided orbit, but every such nonzero orbit has **all** its
terms nonzero. Thus one cannot start an infinite backwards sequence
of profiles at a nonzero projective profile. Here an orbit means
h_t with Φh_t=h_{t+1} for all integer t, where Φ is induced by Ω.

Use the [construction with two different actions](2026-12-24-045435-compatible-predecessors-with-and-without-integral-multiplicities.md)
with p=1, without assuming its hypothesis (1). Here the finite
strings used to produce a limit will lengthen at both ends.

## 1. A bounded interval with variable endpoints

In the [factorial construction](2026-12-24-044820-an-exact-corner-functor-with-factorial-loss-of-dimension.md) add a central
letter h₀, three further letters x',y',u', and the law (u')²=u'.
Use

    (z₁,…,z₉)=(x,y,b,c,d,u,x',y',u')

and all nine pairs in the same encoding, with [h,z_i]=0 and the
same transport relations. Retain the partial inverse and shift
relations, replacing the single equation for [x,y] by

    [x,y]=(h−h₀)(1−f(h)u),        f(H)=H²+3,
    [x',y']=1−(1−h−h₀)u'.                                             (1)

All letters except s,t commute with e=ts, so the same compression
gives σ. Sending u' to 1 and all generators other than u' to zero
is a character killing e.

On a finite module V work over an algebraic closure with joint
generalized weights (λ,η) for (h₀,h). The first trace in (1)
forces every weight with η≠λ to have a predecessor (λ,η−1).
Thus η=λ+j with j≥0 integral. The second trace forces

    dim V_{λ,η}=(1−η−λ) dim u' V_{λ,η}.

Hence η+λ≤0 is rational and λ itself is rational. Comparisons use
the ordinary order on the rational numbers. Writing v_{λ,j} for
these dimensions, we obtain

    λ≤0,       0≤j≤−2λ,         v_{λ,j}(TV)=v_{λ,j+1}(V)/f(λ+j+1).       (2)

The last equality is the first trace for j+1 and the identification
by s and t. All finite modules terminate. Also ρ=0, since among m
successive arguments in the product of f at least ⌊m/2⌋−1 have
absolute value ≥m/4. This uniform bound on the size ratios gives
r_f=0 by the radius formula.

## 2. Existence near the center

For every m≥1 take λ=−m and all j=0,…,2m. Choose the dimension at
j=0 to be (2m+1)! and at j>0 use f(j−m) copies of the preceding
space. There is a module V_m with these weights such that applying
T simply deletes the last level. Indeed use the first block
inclusion and projection for s and t, zero in the missing directions.
At level j>0 use the first three blocks and the nine positions of
the matrix of d to encode the previous operators as in Section 4
of the factorial construction. Use zero b,c,d,x,y on the bottom
level. On q=f(j−m) blocks at j>0 use the forward shift x and
backward shift y with coefficient j(q+1−i) from block i≥2.
This gives the first relation of (1).

Independently at each level j, including zero, take 2m−j+1 equal
blocks, possible by the initial factorial. Use u' the first
projection, x' the forward shift and y' the backward shift with
coefficient 2m−j+2−i from block i≥2. This gives the second relation,
also for one block. These three operators are included in the
encoding at the next level. No commutation with x,y is required.

The sizes |T^{m+i} V_m|/|T^m V_m| for each fixed integer i are
bounded above and below away from zero for m sufficiently large.
In fact each sum of levels is between one and 3/2 times the last
dimension, and the ratios of those dimensions are products or
reciprocal products of fixed integers f(j) near j=0.

Apply the inflated-module calculation of Section 1 of the two-action
construction to X_m=N(V_m). Center the minimal resolution at dm
and divide by |T^m V_m|. At each fixed offset the size of the
reduced homology divided by this normalizer is bounded by the
preceding comparisons and the two adjacent output degrees. The
[cover bound (7)](2026-12-24-044820-realizing-a-nonunital-endomorphism-in-finite-projective-resolutions.md#5-the-tail-of-every-finite-resolution)
therefore bounds the normalized size of each corresponding syzygy.
At offset zero the normalized size is bounded below by a positive
constant by the contribution of T^m V_m and the linear bound on
a cover. A cluster point of these normalized profiles in the product
over offsets exists and gives the asserted nonzero orbit, since
each X_m has finite pd and Φ is continuous.

## 3. Why no orbit can end

Write u_{t,b} for the normalized size of T^b W_n on the profile
at time t−n for large n, as in [the linear tests on an orbit](2026-12-24-045305-a-moment-measure-for-two-sided-orbits-and-an-example-with-none.md#1-reading-the-iterated-sizes).
Those definitions and the bounds comparing profile masses with
u_{t,0} still apply. Here the filtration (3) of the two-action
construction gives

    u_{t,0}=u_{t−d,1}+u_{t−d−1,1},        u_{t,b}=u_{t−d,b+1}   (b≥1).

The weight constraint in (2) gives an extra estimate. For R,q
positive integers and a≥q+2R+2, every finite V satisfies

    |T^a V| ≤ R^{−2}|T^{a−1} V| + ((R+q)²+3)^q |T^{a+q} V|.             (3)

Indeed on an output weight η=λ+j with |η+1|≥R the last loss
factor is f(η+1)≥R². For the remaining weights |η+1|<R, the
existence of the original weight at j+a implies

    j+a≤−2λ,      hence j≥a+2η≥q.

Their sizes are recovered from those at j−q in T^{a+q} V by at
most q factors f on the interval from η−q+1 to η, each bounded
by (R+q)²+3. This proves (3).

Read (3) on the high homologies at time t−d(a−1). Using the
recurrence for b≥1 gives

    u_{t,1} ≤ R^{−2} u_{t−d,1} + ((R+q)²+3)^q u_{t+dq,1}.

If an orbit is zero for all large times, take q large enough at
any fixed t to kill the last term. Let R tend to infinity to get
u_{t,1}=0. Hence every u_{t,0}=0 and the cover bound forces the
zero orbit. A zero term would give a zero tail, so no nonzero
orbit has a zero term.
