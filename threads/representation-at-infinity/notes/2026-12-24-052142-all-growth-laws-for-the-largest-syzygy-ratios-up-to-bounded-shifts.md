# All growth laws for the largest syzygy ratios, up to bounded shifts

Date: 2026-12-24T05:21:42+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

For a nonzero finite-dimensional algebra A work on the left and put

    b_n(A)=sup |Ωⁿ X|/|X|

using nonzero finite modules of finite projective dimension and
ordinary vector-space dimension. Compare two sequences u,v by

    u_{n+h}≤C v_n,             v_{n+h}≤C u_n          (n≥0)               (1)

with one fixed integer h≥0 and finite C≥1. This is an equivalence
relation, adding the shifts under composition. The [derived
transfers](2026-12-24-044849-unbounded-finite-projective-dimensions-with-zero-syzygy-radius.md#invariance) show that b(A) up
to (1) is invariant under k-linear bounded derived equivalence.

**Theorem.** Over any characteristic-zero field, the set of such
growth laws consists **exactly** of the classes represented by
sequences u satisfying

1. u₀=1, and every u_n is a finite nonnegative real number,
2. u_{n+m}≤u_n u_m,
3. u is uniformly lower semicomputable, meaning that rational
   lower estimates increasing to u_n can be enumerated uniformly
   from n.

Necessity holds over every field. For sufficiency one can use
rational multiplication tables, split basic and connected, with
radical eighth power zero, Δ=0 and both right finitistic dimensions
zero. No such realizing algebra needs to have an infinite sequence
of actual finite predecessors of a nonzero projective. For any
fixed integer K≥1, all the laws with u₁≤K occur in **one fixed
dimension** with **uniform** h,C in (1), using a polynomial table
with one integer parameter. There is no rescaling of the index n
in the comparison.

## 1. Encoding a submultiplicative sequence

The first two conditions on b_n follow from a linear bound on
covers and closure under Ω. The third is proved over arbitrary
fields in [the descent argument](2026-12-24-052027-which-real-numbers-are-finite-projective-dimension-growth-radii.md#1-descent-of-finite-resolutions).

For the converse use the constants L,a of the [one-parameter
construction](2026-12-24-051912-a-fixed-multiplication-table-with-one-parameter-for-successive-dimension-losses.md) with different actions.
Use multiplicity p=L K^a for the stated K. These constants and
the table are fixed before the particular u is selected. The
sequence

    v_j=u_{aj}/K^{aj}

is nonincreasing, since u_n≤K^n. It is submultiplicative and
uniformly lower semicomputable.

We prescribe finite lists of losses in Section 1 of the
one-parameter construction, using one b for each finite tuple
of nonnegative integers t₁,…,t_m. At that b take the losses
L 2^{t_i} for i=1,…,m precisely if every nonempty subinterval
satisfies

    2^{−(t_{r+1}+⋯+t_{r+j})} < 2 v_j        (0≤r, 1≤j, r+j≤m).         (2)

Otherwise give b no entries. This is a computably enumerable
prescription. Wait for strict inequalities on lower estimates
for the finitely many tests. On success enumerate all triples
(b,i−1,L(2^{t_i}−1)) in the tuple. Thus there is an index e
for these data beyond all exceptional parameters.

The resulting supremum w_m of reciprocal products over intervals
of length m satisfies

    v_m/2 ≤ L^m w_m ≤ 2 v_m.                                            (3)

The upper bound is (2). For v_m>0 consider the actual integers
s_i=⌈−log₂ v_i⌉ for 0≤i≤m. They are nondecreasing and s₀=0.
For t_i=s_i−s_{i−1} one has

    2^{s_r−s_{r+j}} < 2 v_{r+j}/v_r ≤ 2 v_j.

Thus this tuple will be enumerated, whether or not we can compute
the rounded logarithms. Its full interval contributes at least
v_m/2 after removal of L^m. When v_m=0 the upper bound alone
suffices. In particular this includes all eventually zero laws.

## 2. Removing the fixed step

Write c_j for the supremum of ratios after j iterates in the
intermediate substitution. By (10) of the one-parameter proof,
(1−1/L) w_j≤c_j≤w_j. The [different-action estimates](2026-12-24-045435-compatible-predecessors-with-and-without-integral-multiplicities.md#1-changing-one-action)
are, for some constants C₁,C₂>0 and h₀,

    b_{am} ≥ C₁ p^m c_m,
    b_n ≤ C₂ p^{⌊n/a⌋} c_{⌊n/a⌋−h₀}           for n large.

The [additional vertex](2026-12-24-045732-one-vertex-preserving-all-long-left-resolutions-and-killing-the-quotient.md) keeps these bounds
after increasing h₀ and the upper constant if necessary. They are
uniform in the selected integer parameter by the fixed degrees
and dimensions in the one-parameter proof. Combining with (3)
gives, for uniform positive c,C',

    b_{am} ≥ c u_{am},              b_n ≤ C' u_{a(⌊n/a⌋−h₀)}.           (4)

Take h large enough, at least (h₀+1)a, so that the upper bound
holds at all n+h. Its u-index is between n and n+h. Thus
b_{n+h}≤C' K^h u_n. Conversely with m=⌈n/a⌉ we have

    u_{n+h} ≤ K^h u_{am} ≤ K^h b_{am}/c ≤ K^h b_n b_{am−n}/c.

The last factor b_{am−n} is uniformly bounded by the cover
estimate in the fixed dimension. This proves (1).

Finally p>1. The [divisibility obstruction](2026-12-24-045435-compatible-predecessors-with-and-without-integral-multiplicities.md#3-divisibility-prevents-a-compatible-sequence)
uses no compatible inputs on the substitution side. It prevents
a sequence of actual finite predecessors in every algebra just
constructed. The extra vertex preserves this absence.

## 3. Arbitrarily slow discovery in finite dimensions

Write D_n(A) for the minimum dimension at pd exactly n, and p_A(N)
for the largest finite pd visible in dimensions at most N when
the maximum exists. The following consequences use one fixed
algebra dimension, with the algebra itself allowed to vary.

* For **every** total computable function f:ℕ→ℕ there is an algebra
  of that dimension with infinite little finitistic dimension and
  D_n>f(n) for all sufficiently large n.
* For every nondecreasing computable g:ℕ→ℕ tending to infinity,
  such an algebra can have p_A(N)≤g(N) for all sufficiently
  large N.

Indeed replace f by its nondecreasing maximum up to each input.
Set M(n)=2^n(1+f(n²)) for n≥1 and take
u_n=1/∏_{i=1}^n M(i), with u₀=1. This is positive computable and
submultiplicative, with u₁≤1. The theorem gives b_n>0 at every
index, hence unbounded finite pd and modules of every exact pd
by taking syzygies. Moreover

    D_n ≥ 1/b_n ≥ 1/(C u_{n−h}) ≥ M(n−h)/C

for n>h. This exceeds f(n) eventually. In particular D_n tends
to infinity and p_A(N) exists for large N. For the second assertion
use f(n)=min {N : g(N)≥n}. The conclusion is about eventual growth
for one chosen algebra for each function. It does not assert a
single algebra whose D_n eventually exceeds every computable
function.
