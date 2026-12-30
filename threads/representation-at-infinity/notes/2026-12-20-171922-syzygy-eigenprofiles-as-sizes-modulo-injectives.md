# Syzygy eigenprofiles as sizes modulo injectives

Date: 2026-12-20T17:19:22+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over k, D=Dᵇ(mod A), and set

    Q_A = D / Kᵇ(inj A).

This Verdier quotient is opposite to the singularity category
of the opposite algebra by vector-space duality. Use the
outgoing coordinates and p_d,e_d of [the syzygy note](./2026-12-20-171836-syzygy-on-the-profile-cone-and-derived-equivalences.md).
Fix s>0.

**Theorem.** There is a linear homeomorphism of cones between

* nonnegative additive sizes d on finitely presented
  **contravariant** tests on mod A satisfying
  p_d−d+e_d=s d on the representables, and
* nonnegative sizes f on objects of Q_A, additive on sums,
  satisfying f(Y)≤f(X)+f(Z) on triangles X→Y→Z→X[1] and
  f(Z[1])=s f(Z).

At s=1 these are the usual shift-invariant triangulated rank
functions on the quotient. At arbitrary s we specify the
object inequalities directly. Topologies are pointwise. The
formula on modules is

    f(M) = e_d(M)/s,                 d(M) = (p_f(M)+s f(M))/(1+s),     (1)

where p_f(M)=Σ_T f(T) hom(P_T,M)/dim End(T) over simples T.
Thus an eigenprofile is recovered in full, including any
finite projective contributions.

The first cone in this statement allows abstract sizes. The
subcone in the closure of finite module profiles has a separate
approximation property addressed by the perfect-complex criterion.
We do not assume every abstract size is approximable.

## 1. Which functions on modules give sizes?

Write d(M) for the value on Hom(−,M). Additivity on direct
sums and the inequalities

    d(M)+d(K)−d(N) ≥ 0         for each u:N→M with K=ker u             (2)

suffice and are necessary. Indeed a presentation by
Hom(−,N)→Hom(−,M) has kernel Hom(−,K). The alternating
sum on projective resolutions therefore gives a well-defined
additive function by the comparison of resolutions and the
horseshoe lemma, nonnegative precisely by (2). The zero source
also gives d(M)≥0. For finite modules X the sizes of tests
at X give d_X(M)=hom(X,M), so the ordinary profile cone is
included. These are the dual versions of the coherent tests
in [the embedding note](./2026-12-20-152504-full-exact-embeddings-and-the-size-of-endomorphism-rings.md). Pointwise k-duality
interchanges the two categories by projective presentations
and injective copresentations.

## 2. Passing to the quotient

Suppose p_d−d+e_d=s d. On simples e_d(T)=s d(T):
p_d(T)=d(T). On injectives e_d(I)=0, so p_d(I)=(1+s)d(I).
For a cosyzygy sequence 0→M→I→N→0, additivity of p_d and the
definition of e_d now give

    e_d(N) = s e_d(M).                                                 (3)

Indeed substitute e_d(W)=(1+s)d(W)−p_d(W) at W=M,N
and use e_d(M)=d(M)−d(I)+d(N). Here e_d(M) is the size of
Ext¹(−,M).

For Z∈D and n sufficiently large put

    f(Z) = s^(−n) d[Hom_D(−,Z[n])|_{mod A}].                           (4)

The indicated test is coherent by an injective resolution.
For a module, dimension shifting and (3) give independence
of n≥1 and the first formula of (1). For a general bounded
complex, truncate an injective resolution above the last
cohomology. This expresses Z up to a bounded injective complex
as a shifted finite module: quotient the resolution by the
tail starting sufficiently high, with the tail quasi-isomorphic
to its first cycle in that degree. Hom from modules into high
shifts of the bounded injective complex vanishes uniformly.
Thus (4) stabilizes and gives the stated shift law.

Long exact sequences of coherent tests prove the triangle
inequality by additivity and positivity. Bounded injective
complexes have size zero with all their shifts, so maps with
such cones preserve size by rotation. This gives a function
on the Verdier quotient: a roof giving an isomorphism has
both maps invertible there and their cones in the thick
subcategory Kᵇ(inj A). Triangles in the quotient are isomorphic
to images of triangles in D. Formula (4) also shows continuity.

## 3. Recovering the ordinary size

Conversely, take f as in the theorem. In a cosyzygy sequence
as above f(I)=0 and f(N)=s f(M). Define d on modules by (1).
We have d(T)=f(T), so p_d=p_f. First check (2).
Let I₀=im u and C=coker u. In the quotient,

    f(N)≤f(K)+f(I₀),               f(I₀)≤f(M)+s^(−1)f(C)

by the two short exact sequences, rotating the second.
By a composition series, f(C)≤p_f(C). Since
p_f(M)+p_f(K)−p_f(N)=p_f(C), these estimates give (2)
on substituting (1). This proves positivity on all tests.

Using the cosyzygy sequence yields e_d(M)=s f(M), since
p_f is additive on short exact sequences. Hence
p_d−d+e_d=s d. The maps are inverse by the equality on simples,
the two formulas and the fact that every object in Q_A is
a shift of a module there. The inverse is coordinatewise
continuous as well.

## 4. A direct check on scales

For every nonzero abstract solution d, some simple has d(T)>0
since (2) bounds each d(M) above by its composition sum.
In particular the associated f is nonzero. The weight s
cannot be lost in taking the quotient. For self-injective A
the category Q_A is the usual stable category with suspension
cosyzygy. Formula (1) then distinguishes the shift scaling of
a size on that category from the size measured on an actual
finite module, even though either one determines the other
for a fixed s.
