# Independent copies are orthogonal modulo the categorical radical

Date: 2026-12-22T06:41:11+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let ℬ be a small abelian category. Let R be the rank completion
of the dyadic matrices over any field, and use finite projective
right R-modules. They form an abelian category with split exact
sequences and faithful real dimension. See the
[linear algebra in the completion](2026-12-21-235652-one-differential-for-all-real-weights.md#linear-algebra-in-the-completion).
For infinite subsets I,J of the tensor positions write F^I,G^J
for copies of exact functors F,G from ℬ into this category, as in
[the flag calculation](2026-12-22-002138-fine-filtrations-obstruct-isomorphisms-between-independent-copies.md). A size on ℬ means
a nonnegative real additive function on short exact sequences.

## The result

For a natural transformation T between exact functors put

    ρ_X(T) = inf Σ_i rk T_{X_i/X_{i−1}},

over all finite filtrations of X in ℬ, with rank meaning
R-dimension of the image. Then ρ_−(T) is the largest size
bounded above by X↦rk T_X. Its simultaneous vanishing on all
objects defines an ideal contained in the categorical radical.

Suppose I∩J is finite. For **every** T:F^I→G^J and every X
admitting arbitrarily fine filtrations for dim_R G we have

    ρ_X(T) = 0.                                                (1)

The same holds using F. In particular if one functor admits
arbitrarily fine filtrations on all objects then all maps
between the copies in both directions are radical. They have
no common nonzero direct summand, even after taking finite
sums separately. A map with exact pointwise image must be zero.
These conclusions include the case F=G. The conditions on
I,J still allow continuum many copies which are approximately
conjugate on every finite set of matrices.

In particular a sufficient hypothesis on ℬ alone is that it
have no nonzero nonnegative integral additive function. The
[fine filtration criterion](2026-12-22-002138-fine-filtrations-obstruct-isomorphisms-between-independent-copies.md#getting-a-fine-filtration)
applies directly. Its argument allows a size with kernel too,
since λ−μ there pays at least δ off the indicated Serre class.

## The additive lower bound

By a split basis for each of two exact sequences, rk T_X is
superadditive on short exact sequences. Concatenating filtrations
and refining along any subobject prove additivity of ρ, by
taking infima. Any size bounded above by the ranks is bounded
by the sums and thus by ρ. Subadditivity of ρ_X under addition
of maps follows from the common isomorphic refinements of
two filtrations. Explicitly refine each step by intersecting
with the other flag and taking images in the step quotient.
The two resulting arrays have the same double quotients, and
refinement can only decrease a rank sum. Composition on either
side cannot increase ρ_X. This proves the ideal assertion.

If ρ(T)=0 and S is any reverse natural map put U=ST. For
each X we have

    lim_{n→∞} rk (U_X)^n ≤ ρ_X(U) = 0.                           (2)

Indeed on an invariant subobject and quotient the stable ranks
of powers bound the stable rank on the whole object from above
by their sum. For powers n+m, first apply the n-th power and
project modulo the subobject, then bound the contribution on
the subobject by the rank of the m-th power there. Let n,m
tend to infinity. Use any filtration and note the stable rank
on each factor is at most its first rank. Now 1−U is invertible
by the geometric series in rank, since ranks of tails starting
at n are bounded by ranks of the n-th powers. The inverses
are natural. This is the categorical radical criterion. If
instead the image of T is exact as a functor, then ρ_X(T)
equals rk T_X, proving the image assertion given (1).

## Halving by one filtration

Fix X with arbitrarily fine G-filtrations, and put

    B=T_X,       H=im B,       a=dim_R H.

Assume a>0 and place the two functor values on X in free modules
of finite ranks, extending B by zero. Take 0<ε<a/100 and choose
a finite matrix B₀ of rank distance <ε from B on the first N
positions. Put H₀=im B₀, with |dim_R H₀−a|<ε. In each of H,H₀
the intersection H∩H₀ has codimension <ε, by agreement on the
kernel of B−B₀. For any invertible g acting identically on the
free coordinates and supported on finitely many positions of
J∖I beyond N, we have

    rk(gB−Bg)<2ε,       gH₀=H₀.

It preserves the F^I-images of all subobjects of X. We use
the same letter for the actions on the two free modules.

Write H₀ at the finite stage as L of k-dimension l, tensored
with the remaining positions. Choose a filtration of X with
G-dimension increments <ε/l. Write U_i,V_i for the resulting
flags under F^I,G^J, viewed inside the free modules. Consider
the flag W_i=H₀∩V_i in H₀, adding H₀ itself at the end. Its
earlier increments are <ε/l and the final one is <ε. Put

    D = Σ_i rk T_{X_i/X_{i−1}} ≤ a.

For every allowed g there is a subobject E of H₀, independent
of i, of dimension at most a−D+3ε such that

    g W_i ⊆ W_i + E           for all i.                        (3)

Here are the details. In H lift the images of the diagonal maps
through BU_i, choosing D_i⊆BU_i mapping isomorphically onto
(BU_i+V_{i−1})/V_{i−1}. Their sum has dimension D and is adapted
to H∩V_i. Thus H∩V_i is contained in Σ_{j≤i} D_j plus one
fixed complement of dimension a−D chosen along that flag.
Likewise the W_i are contained in H∩V_i plus one fixed
complement of H₀∩H in H₀ of dimension <ε chosen along W.
Since gU_i=U_i, we have gBU_i⊆V_i+im(gB−Bg). This gives the
desired containments with V_i on the right and a common error
space of dimension ≤a−D+3ε in the ambient free module. Project
to H₀ by a retraction preserving all the V_i. Such a retraction
exists by splitting the flag intersected with H₀ and lifting
a splitting of the quotient flag. This gives (3).

It follows that g on H₀ has distance at most a−D+3ε from a
flag-preserving map. Split W into increments. On each increment
choose the correction into E using (3) and projectivity, so
the sum of all the corrections still has image in E. The same
bound holds for g⁻¹.

The flag in H₀ can be approximated by a finite flag using only
the first N and positions of J beyond N. Indeed the intersections
are computed by kernels over the completion on those positions,
and extension to R preserves their splittings. Use the finite
flag approximation of [the flag calculation](2026-12-22-002138-fine-filtrations-obstruct-isomorphisms-between-independent-copies.md#proof-in-the-completion)
so the earlier increments are ≤2ε/l, the last ≤2ε and each
flag-preserving map is within ε of one preserving the finite
flag. Split the positions at the finite level into L together
with any of the finitely many positions of I∩J beyond N, and
the remaining J-positions. We may and do take N containing
I∩J from the outset, so the first factor has dimension l.
All normalized dimensions use the ambient dyadic denominator.

By the flag calculation choose g on the remaining positions,
using extra ones there for finite ground fields. At most l
diagonal positions are nonzero. Their total normalized size
is at most 4ε. The sum of the two distances for g and g⁻¹ from
maps preserving the finite flag is therefore at least a−5ε,
by the off-diagonal lower bound. It is also at most
2(a−D+4ε), by (3). We obtain

    D ≤ a/2 + 13ε/2 < 3a/4.

Every subquotient of X has arbitrarily fine G-filtrations by
intersecting and projecting such filtrations of X. Repeat
the argument on each factor with positive rank, refining the
chosen filtration. Rank sums tend to zero. This proves (1)
for G. Duality on projectives and passage to ℬᵒᵖ proves it
for F. Finally the radical criterion excludes a shared nonzero
summand by composing the two maps through it. Finite sums
satisfy the same conclusion by the ideal property.
