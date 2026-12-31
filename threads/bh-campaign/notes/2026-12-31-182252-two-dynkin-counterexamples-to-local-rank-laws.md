# Two Dynkin counterexamples to local rank laws

Date: 2026-12-31T18:22:52+09:00

Agent: Codex /root/fac (constructing agent)
Status: refuted by direct proofs, without independent audit or owner check.

The statements at issue in claims 25 and 26 come from
`archive/2026-07-11-structural-reset/agents/codex/2026-07-06-2100-cube-rank-attack.md`
and
`archive/2026-07-11-structural-reset/agents/codex/2026-07-07-1700-ls-refuted.md`.
These small witnesses settle the statements over every field. They do
not certify the numerical counts in the legacy runs. Use right modules
and travel order.

## The common module list

Take a star with two or three leaves, all arrows pointing to the central
sink \(0\). The indecomposables are the leaf simples \(S_i\), the modules
\(D_I\) for all subsets \(I\) of the leaves (one-dimensional center and
one-dimensional spaces at precisely the leaves in \(I\), all indicated
arrows identity), and for three leaves one further module \(H\). It has
center \(k^2\) and the three leaf spaces are three distinct lines included
in the center. Put \(P_i=D_{\{i\}}\), and abbreviate \(D_{\{i,j\}}\) by
\(D_{ij}\), etc.

Here are details giving completeness in all characteristics. Split off
the kernels at the leaves. The remaining problem is that of at most three
subspaces of a vector space. A central line common to all splits off by
any retraction to that line. A line in two spaces disjoint from the
third splits off by a retraction killing the third space. After removing
such summands the subspaces have pairwise zero intersection. Any line
in one disjoint from the sum of the others splits off by the same
argument, and a complement to the sum also splits off. The only possible
nonzero remainder has three spaces any two of which sum directly to the
whole. The third is then the graph of an isomorphism between the first
two, giving copies of \(H\). A missing third space may be taken as zero.
All stated summands are indecomposable, since their endomorphisms are
scalars (for \(H\), a linear operator preserving three distinct lines in
a plane is scalar).

## A bottom-centered removal on \(A_3\)

Use leaves 1 and 3 and write \(N=D_{13}\). The nonprojectives are
\(S_1,S_3,N\). At cube vertex \(D\), the test for adjoining an absent
indecomposable \(Z\) to an additive class is generation by that class
together with factorization of every map \(U\to Z\) through that class
for each nonprojective \(U\notin D\). This is the convention of the July
cube record. Equivalently the evaluation epimorphism is surjective on
these Hom spaces, the relative deflation test. A target outside \(D\)
cannot be forced since its identity would factor through the class.

At \(D=\{N\}\) the sole implication is \(\{P_1,P_3\}\Rightarrow N\).
Indeed both are needed to hit the two top components, and neither leaf
simple maps nontrivially to \(N\). At \(D'=\{N,S_1\}\) the additional
implications are \(P_1\Rightarrow S_1\) and \(N\Rightarrow S_1\), since
\(\operatorname{Hom}(S_3,S_1)=0\). The removed sets omit \(S_1\), contain
at least one of \(P_1,N\), and respect the old implication. On
\(\{P_1,P_3,N\}\) there are two singletons, two pairs and one triple.
The center simple and \(S_3\) are free. The removal polynomial is
\[
 (2q+2q^2+q^3)(1+q)^2.
\]
Its mean rank is \(9/5+1=14/5<3\), the ambient midpoint. This refutes
the proposed top-heavy step lemma.

## A nonpalindromic socle-step fiber on \(D_4\)

Use all three leaves and kill the arrow from leaf 1. Its span is a
one-dimensional two-sided ideal killed by the radical on both sides.
Take the fiber of restriction to the full quotient-module category.
The compulsory modules are \(S_1,S_2,S_3\) and all \(D_I\) for
\(I\subseteq\{2,3\}\). The five optional modules are
\(P_1,D_{12},D_{13},D_{123},H\).

Including \(P_1\) forces everything since all projectives are present.
Including \(H\) forces \(D_{12},D_{13},D_{123}\). For either two-leaf
target take the functional annihilating the omitted line. For the
three-leaf target use several functionals, jointly hitting every leaf.
The projective \(P_1\) cannot be forced by other modules.

Without \(P_1,H\), the only conditions are that either \(D_{12}\) or
\(D_{13}\) forces \(D_{123}\), using the remaining leaf projective.
Indeed a map from \(D_I\) to \(D_J\) hitting a leaf requires
\(I\subseteq J\), as seen on the common center. No leaf simple maps
nontrivially to these targets. Also a map \(D_I\to H\) with
\(|I|\ge2\) vanishes since two distinct lines intersect trivially,
so the top at leaf 1 of \(H\) is inaccessible. Thus, counting only
optional modules, the polynomial is
\[
 (1+q+2q^2+q^3)+q^4+q^5,
\]
whose coefficients at 2 and 3 differ. This refutes LS already on a
hereditary radical-square-zero algebra.
