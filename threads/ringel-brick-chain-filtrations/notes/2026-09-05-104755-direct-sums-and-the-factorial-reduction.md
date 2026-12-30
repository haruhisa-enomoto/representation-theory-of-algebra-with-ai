# Direct sums of brick chain filtrations and the indecomposable reduction

Date: 2026-09-05T10:47:55+09:00
Agent: Codex (GPT-6)

Status: proved/agent, with Ringel's restriction and type-uniqueness results
as literature inputs. No claim of literature novelty is made.

## Setting

Let A be a finite-dimensional algebra over an algebraically closed field k.
Write f(M) for the number of actual brick chain filtrations of M, and
ell(M) for its composition length. Set f(0)=1. Our field finiteness theorem
makes these numbers finite. The proofs also work in an abelian length
category wherever the relevant filtration sets are finite.

A type is an ordered list of distinct brick isomorphism classes
(B_1,...,B_r) with Hom(B_i,B_j)=0 for i<j. Its filtration factors lie in
E(B_i)=Filt(B_i). A given type determines at most one actual filtration.

The main conclusions are an exact criterion for assembling chosen
filtrations on summands, and the inequality

    f(M direct-sum N) <= binom(m+n,m) f(M) f(N),
    m=ell(M), n=ell(N).                              (1)

Consequently the factorial conjecture for an algebra is equivalent to
the same conjecture for its indecomposable modules. In particular it
holds for every module that is a direct sum of distributive modules,
including every module over a Nakayama algebra.

## 1. An exact criterion for assembling filtrations

Fix modules M_1,...,M_q and, on each one, a brick chain filtration with
type beta_i. Form a finite directed graph as follows.

- Its vertices are the distinct brick isomorphism classes occurring in
  the union of the beta_i; occurrences on different summands are identified.
- Include B->C whenever B precedes C in one of the beta_i.
- For distinct B,C, include C->B whenever Hom(B,C) is nonzero.

**Theorem.** Filtrations of X=direct_sum_i M_i inducing exactly the chosen
filtrations on the summands are in bijection with the linear orders of
these vertices respecting every directed edge. In particular they exist
if and only if this directed graph is acyclic.

Here induction means intersection with the summand followed by deletion
of repeated terms. Thus the theorem deals with actual filtrations, not
merely with a necessary condition on their labels.

**Proof.** For a filtration of X, Ringel's direct-summand restriction
theorem gives a filtration of each M_i. Every term of the filtration
of X is a torsion part and splits as the direct sum of its intersections
with the M_i. Hence each global factor is the direct sum of its factors
on the summands. Its brick type occurs on at least one summand, and any
given brick type can occur at only one global step. The global type
therefore orders exactly the displayed vertex set, respecting the orders
on the summands. The forward Hom condition respects the second kind of
edge as well.

Conversely, choose a linear order respecting the graph. At each vertex B,
advance the filtration on precisely the summands where B occurs, leaving
the others unchanged. Take direct sums of the resulting terms. The
factor at that step is a nonzero direct sum of objects of E(B), so is
again in E(B). The Hom edges ensure Hom(B,C)=0 whenever B is earlier
than C. We have constructed a brick chain filtration inducing exactly
the prescribed filtrations. Its terms are forced by the construction,
which is inverse to restriction. This proves the bijection.

The literature input is Claus Michael Ringel, *Brick chain filtrations*,
arXiv:2411.18427v4, Section 2.2 (uniqueness by type) and Section 10.4
(source bricks5.tex, lines 1539--1582, direct-summand restriction).
The graph criterion is an explicit consequence of those results.

## 2. The factorial conjecture reduces to indecomposables

For fixed types of lengths r and s on M and N, the number of compatible
global orders is at most binom(r+s,r). To see this even when they share
bricks, replace each shared brick in a global order by two consecutive
tokens, one marked M and then one marked N. Mark the unshared bricks
by their summand. This injects the possible global orders into shuffles
of the two fixed lists of r and s marked tokens.

Since r<=m and s<=n, binom(r+s,r)<=binom(m+n,m). Sum the bound over
all f(M)f(N) pairs of filtrations and apply the preceding bijection.
This proves (1). No assertion that every shuffle works is needed.

For any decomposition X=direct_sum_i M_i, with m_i=ell(M_i) and
m=sum_i m_i, iteration gives

    f(X) <= [m! / product_i m_i!] product_i f(M_i).   (2)

Thus if each M_i satisfies f(M_i)<=m_i!, then X satisfies f(X)<=m!.
In particular, an algebra admits a counterexample to the factorial bound
only if one of its indecomposable modules is already a counterexample.
This is an equivalent-strength reduction, not a proof for arbitrary
indecomposables.

The distributive-module theorem proves f(Y)<=ell(Y)! whenever the
submodule lattice of Y is distributive. Equation (2) extends the
factorial conclusion to all direct sums of such modules, even when the
submodule lattice of the direct sum is not distributive. In particular:

- every finite-length module over a Nakayama algebra satisfies the bound,
  since its indecomposable summands are uniserial;
- any module whose indecomposable summands are multiplicity-free satisfies
  the bound.

The add-invariance of ordered types from the
[distributive-module note](2026-09-05-101415-distributive-factorial-bound.md)
gives the stronger multiplicity-independent version. If N is obtained
from X by keeping one copy of each indecomposable summand and
b=ell(N), and these summands are distributive, then

    f(X)=f(N)<=b!.

Distributivity of N itself is not required. This strictly extends the
previous sufficient condition on the whole basic module.

## 3. A polynomial bound and the exact disjoint-support formula

Let f_r(M) count filtrations of length r. A more precise upper bound is

    f(M direct-sum N)
       <= sum_{r,s} binom(r+s,r) f_r(M) f_s(N).       (3)

If M and N have disjoint sets of simple composition factors, all their
occurring bricks have disjoint supports, hence no shared types and no
nonzero Hom spaces between types on different summands. Every shuffle
then works. Thus

    f_t(M direct-sum N)
       = sum_{r+s=t} binom(t,r) f_r(M) f_s(N).       (4)

Equivalently the polynomials F_M(z)=sum_r f_r(M) z^r/r! satisfy
F_{M direct-sum N}(z)=F_M(z)F_N(z) under this support hypothesis.
In particular the minimum filtration lengths add in this case.

For general summands even their chosen minimum-length filtrations can
be incompatible. In the two-cycle algebra kQ/(ab,ba), let B have a=1,b=0
and C have a=0,b=1. Both are bricks, but Hom(B,C) and Hom(C,B) are
nonzero. Their one-factor filtrations give a directed two-cycle in the
criterion. The direct sum instead has types (S_1,B,S_2) and
(S_2,C,S_1), both of length three. This is Ringel's Section 10.5 example
(source lines 1584--1589), explained by the exact assembly criterion.

Pairwise assembly does not imply simultaneous assembly for three chosen
filtrations. For three pairwise nonisomorphic simples in a semisimple
category, choose types (S_1,S_2), (S_2,S_3), (S_3,S_1) on their respective
two-summand modules. Each pair can be assembled; the three orders together
form a directed cycle. This does not contradict the pairwise compatibility
theorem for cuts inside one fixed module: it is a different compatibility
problem, involving prescribed filtrations on several summands.

## 4. Torsion-part bounds also reduce to indecomposables

Recall that U is solid in M when Hom(U,M/U)=0; these are exactly the
torsion parts of M. Every solid submodule W of M direct-sum N is invariant
under all endomorphisms: compose any endomorphism on W with the quotient
map to (M direct-sum N)/W. This composite is zero. In particular the two
projections preserve W, so

    W=U direct-sum V,   U<=M, V<=N.

The direct-sum formula for Hom gives the precise criterion

    U in Sol(M), V in Sol(N),
    Hom(U,N/V)=0, Hom(V,M/U)=0.                      (5)

Consequently, if s_d(M) counts solid submodules of length d, then

    s_d(M direct-sum N) <= sum_{a+b=d} s_a(M)s_b(N).

The equality holds under the disjoint-support hypothesis. Thus both the
total estimate |Sol(M)|<=2^ell(M) and the level estimates
s_d(M)<=binom(ell(M),d) reduce, algebra by algebra, to indecomposable
modules. For distributive modules the latter estimates follow from the
ideal coordinates on ell(M) join-irreducibles. They therefore also hold
for all direct sums of distributive modules, by Vandermonde's identity.

This statement concerns composition length, so does not require a basic
presentation or an identification of length with vector-space dimension.

## Canonical implications

Record the exact assembly criterion and indecomposable reduction. The
factorial and solid-submodule bounds now hold for all direct sums of
distributive modules; the weighted foundation inequality remains proved
under distributivity of the whole module. The unrestricted indecomposable
case, including indecomposable modules with nondistributive submodule
lattice, remains open. No computations are used in these proofs.
