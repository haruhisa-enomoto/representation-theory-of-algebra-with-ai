# What the enhanced left singularity category remembers about all right resolutions

Date: 2026-12-24T06:17:19+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use nonzero finite-dimensional algebras over any field k. Write

    𝒮_A   for the natural dg singularity category of finite left modules,
    T_A   for H⁰(𝒮_A) = Dᵇ(A-mod)/per A,
    q_A   for the quotient,            S_A = A/rad A.

For right modules write |−| for k-dimension, Ω for minimal syzygy,
and use Ω⁰X=X. In particular projective summands count at time zero.
Finite means finite-dimensional. All functors between dg categories
are k-linear.

## 1. A uniform theorem

**Theorem.** Let F:𝒮_A→𝒮_B be a dg quasi-functor whose image
thickly generates T_B. There are constants C≥1 and h≥0 such that
to each finite right B-module X one can assign a finite right
A-module W_X with

    |Ω_B^{n+h} X| ≤ C |Ω_A^n W_X|,       |Ω_A^n W_X| ≤ C |Ω_B^n X|      (1)

for **every** n≥0. In particular X and W_X have finite projective
dimension together, and their last nonzero indices then differ by
at most h, using −1 for the zero module. This assignment is only
an existence statement about objects.

A k-linear quasi-equivalence of the enhanced left singularity
categories thus preserves on the **right**

* finiteness of the little finitistic dimension,
* the growth laws of the largest syzygy ratios and smallest
  dimensions at given finite projective dimensions, in Section 3,
* all two-sided orbits of syzygy on the cone of Hom profiles,
  with the subcone using only finite-pd approximants, as topological
  cones with translation,
* all [eight tests](2026-12-24-045846-which-kinds-of-unbounded-finite-resolutions-imply-each-other.md) of unbounded resolutions.

Zigzags of quasi-equivalences work throughout. No hypothesis on
the regular injective dimensions or the residue algebras is
needed. We use the enhancement. We do not deduce such a result
for every abstract triangle equivalence.

For context, the **big** finitistic dimension finiteness test
already works with the ordinary opposite singularity category.
See [Kostas, Theorem A'](https://arxiv.org/abs/2608.15482v2),
main.tex lines 489–516, including the attribution to Dey and
Šťovíček, and [the conventions here](2026-12-24-012707-compatible-strings-of-syzygies-in-the-opposite-singularity-category.md#1-what-finiteness-adds).
We give a common construction for little and big below.

## 2. An intrinsic description with no normalization

Fix any nonempty index set I. For a family of finite right
A-modules X_i and one integer a, record on all arrows f of
Dᵇ(A-mod) the arrays

    r(f)_{ij} = rankₖ H^{j+a}(X_i⊗ᴸ_A f),             i∈I, j∈ℤ.         (2)

In each coordinate f identify arrays agreeing for **all i** and
all j≤−c for some c. The cutoff can depend on f. These ranks
are well defined on T_A by roofs, using bounded complexes of
projectives in the kernel. Indeed tensoring a fixed such complex
with modules gives a uniform bound on the support, and a fixed
denominator gives isomorphisms in the relevant range by its cone.

The set of all these records is intrinsic to 𝒮_A. In fact it
is the union of the [graded coefficient invariants](2026-12-24-061534-keeping-every-position-of-a-family-of-resolutions-in-a-dg-quotient.md#1-the-positions-and-the-invariant)
over all allowed choices of n_{ij} with the first filter there.
In one direction take minimal resolutions shifted by a. Their
term dimensions are bounded on the required scale for

    n_{ij}=(1+|X_i|) M^{|j|}

with a fixed sufficiently large integer M, by the linear size
bound on projective covers. In the other direction take the
minimal complexes Q_i of that theorem. Vanishing on A gives
one c≥0 such that all Q_i are exact in j<−c. Truncating brutally
above −c gives shifted resolutions of the finite cokernels at
−c. This computes (2) with a=c since only a fixed range around j
is needed for any fixed bounded roof. In particular any dg
quasi-functor induces pullback on these records.

There is an intrinsic subcollection. At q_A S_A require

    for each i, the array is zero for all j sufficiently negative.       (3)

This condition is well defined modulo the common cutoffs.
On (2) it means that every X_i has finite pd, by minimality.
Any thick generator can be used in place of q_A S_A. Indeed a
finite construction by shifts, sums, summands and triangles
bounds the array by a fixed finite sum of translates of the
generator array, with repetitions allowed. These inequalities
hold on the indicated tails with uniform cutoffs. In particular
(3) is preserved by every pullback and reflected if the image
thickly generates.

A nonzero record satisfying (3) exists precisely when the right
little finitistic dimension is infinite. For the reverse implication
take I the positive integers and modules of pd at least i and
finite. The forward implication uses that a **common** cutoff for
(3) would kill the whole record by generation. This explains the
difference between (3) and zero in the invariant.

One can use arbitrary modules for the big test. To see this,
replace the size bounds on finite families in the graded
coefficient proof by a fixed infinite cardinal κ, and the spaces
U_{ij} by free k-spaces of dimension κ. Record cardinal dimensions
of images modulo agreement on large sets. Here are details of
the changes. Every family of spaces of dimension ≤κ remains a
retract of U. Matrices defining maps have finite support per
column, and the identification using a finite basis of the
algebra C still works. Every projective right C-module of
dimension ≤κ splits off C^{(κ)} by a free surjection, and
partial inverses over semisimple C still exist. All projectivity
and finite generation over the **coefficient ring** in the proof
are unchanged. The proof uses only agreement, addition, upper
bounds and detection of zero for sizes. Minimality for arbitrary
resolutions follows by lifting a projective cover from the top
and using nilpotence of the radical. The dimensions of the terms
are ≤κ for input of dimension ≤κ with κ infinite. Thus (2)–(3)
with such cardinals now apply. A countable family witnessing
infinite big dimension fits in some one κ. Taking the union over
κ proves the assertion about the big test as well.

## 3. Proof of (1) and growth laws

Use (2) with I indexing all finite right B-modules up to isomorphism,
a=0. Pull back along F. This gives finite right A-modules Z_X and
an integer a common to all of them. Write

    u_X(n)=dim top Ω_B^n X=dim H^{−n}(X⊗ᴸ_B S_B)

and similarly for Z_X. Both q_B S_B and F(q_A S_A) thickly
generate T_B. The two finite constructions expressing either
generator in terms of the other give constants L,t,N with

    u_{Z_X}(n−a) ≤ L Σ_{|j|≤t} u_X(n+j),
    u_X(n)       ≤ L Σ_{|j|≤t} u_{Z_X}(n−a+j)                          (4)

for all X and n≥N. Enlarge N so all indices are nonnegative.
Top dimensions are comparable to dimensions by covers, and
each next dimension is at most a fixed multiple of the preceding
one. Apply the first line at n+m+a with m≥0 large and m+a≥max(N,t).
Apply the second at n+h with h≥max(N,m+a+t). In the first
application every index on the right is ≥n, in the second
every such index is ≥n+m. All differences from these lower
bounds are bounded. This proves (1) with W_X=Ω_A^m Z_X. The
cardinal variant of the construction gives the corresponding
bounds for modules up to any one fixed κ.

On right modules put

    b_n(A)=sup |Ω_A^n V|/|V|,           D_n(A)=min |V| for pd V=n,

using nonzero finite V of finite pd, with empty minimum ∞.
Under the hypothesis of (1),

    b_{n+h}(B) ≤ C² b_n(A),              D_n(A) ≤ C' D_{n+h}(B)         (5)

for all n≥0. The first assertion follows from (1) at n and at
zero. It holds also for the unrestricted ratios. For the second,
if pd X=n+h then W_X has pd between n and n+h. Take at most h
further syzygies to get pd n and use the fixed linear bounds.
In the equivalence case one can take the same enlarged h in
both directions since (1) lets us increase h using the linear
bounds. In particular the largest finite pd up to dimension N
transfers with a constant factor in N and a bounded additive
change in pd. These are precisely the comparisons used in the
[growth laws](2026-12-24-052142-all-growth-laws-for-the-largest-syzygy-ratios-up-to-bounded-shifts.md), now for equivalence of the opposite dg
singularity categories. The family with [double exponential
minimum dimension](2026-12-24-053025-two-elementary-trees-and-finite-dimensions-growing-like-log-log-n.md) gives, for example, distinct such
categories for distinct coefficients of log log N in the largest
finite pd up to dimension N.

## 4. Orbits, including the restriction to finite pd

Recall the [two faces of the cone of ranks](2026-12-24-035234-the-two-syzygy-actions-as-faces-of-a-single-cone-of-ranks.md#2-a-second-restriction-on-the-approximating-objects).
Write Dₖ for k-duality. Take a net of indices i with j_i→−∞
and positive scalars c_i. On each arrow take the limit, when it
exists finitely on all arrows, of

    c_i r(f)_{i,j_i}.

Use all index sets and records (2). This is well defined because
any one agreed cutoff is eventually passed. These limits give
precisely the face for all right orbits in the cited theorem,
and using (3) gives precisely the cone for right orbits of profiles
of finite-pd modules. Indeed by k-duality (2) is the rank of

    Hom(f,Dₖ X_i[−j−a]).

This gives one inclusion by the translated test in Section 2 of
that theorem. Conversely its finite positive sums at each cutoff
may be approximated by a common scalar times a direct sum, using
positive rational coefficients on any finite set of tests. In
such sums the translations n≥N there need not be equal. Bring
them all to N by replacing X by Ω^{n−N} X. For a fixed finite
list of bounded roofs this gives equality on that list for
sufficiently large N, by dimension shifting, uniformly in n≥N.
Indeed the n−N terms discarded from the start of a resolution
are then outside the range that computes
the required cohomology on every such roof. This preserves finite
pd. Taking the directed system of finite tests, accuracies and
cutoffs gives the required single family with a=0.

Invariance under the enhanced equivalence is therefore by ordinary
precomposition on arrows of T_A,T_B, linear, homeomorphic and
commuting with translation. Here the action corresponding to
advance of right syzygy is f↦f[−1]. In particular the positive
eigencones with and without the restriction correspond.

To see the tests concerning ends of orbits, on a right orbit
d_t write ρ for its rank. The value ρ(1_{q_A S_A[−t]}) is the
top size at time t. This follows by taking the above limits of
minimal resolutions. It lies between |d_t|/|A| and |d_t| by
covers, where |d_t| is dimension extended linearly and continuously
to profiles. Thus eventual vanishing as t→+∞, and an exponential
bound as t→−∞, can both be tested on a thick generator using
the finite comparisons as in Section 2. This treats O,R,E,Eₑ of
the eight tests. The tests C,Cₑ for compatible predecessors by
actual finite modules already follow from the [pointwise finite
functor criterion](2026-12-24-012707-compatible-strings-of-syzygies-in-the-opposite-singularity-category.md). Together with Section 2 this finishes
the proof.
