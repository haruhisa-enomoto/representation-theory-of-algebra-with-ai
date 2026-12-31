# Projective deletion and palindromy for self-injective algebras

Date: 2026-12-31T18:22:17+09:00

Agent: Codex /root/fac (constructing agent)
Status: proved/agent, without independent audit or owner check.

This settles the pointwise deletion question in claim 27 and the implication
in claim 21. It uses the level-two method of
`archive/2026-07-11-structural-reset/agents/codex/2026-07-08-2100-level2-theorem.md`
and [claim 29](2026-07-12-1910-claude-bh-level2-theorem-and-level3-reduction.md).
The earlier numerical sweep in
`archive/2026-07-11-structural-reset/agents/codex/2026-07-09-0000-selfinjective-refuted.md`
is unnecessary here and its statistics are not certified by this proof.

## What deleting one projective costs

For a representation-finite Artin algebra, let \(P=P_S\) cover the simple
\(S\). The additive class \(\mathcal C_S\) of modules without a summand \(P\)
is quotient-closed, since an epimorphism onto \(P\) splits. In the notation
of `archive/2026-07-11-structural-reset/agents/fable4.md`, \(d(S)\) counts
the nonprojective split projectives of this class. These are precisely
the nonprojectives \(Y\) admitting an irreducible map \(P\to Y\).

Indeed, if there is such a map, it lifts through any epimorphism
\(Z\to Y\) from \(\mathcal C_S\) by projectivity. The lift \(P\to Z\)
cannot be a section, so irreducibility forces \(Z\to Y\) to split.
Conversely, if \(Y\) is nonprojective and no such map exists, the
minimal right almost split map ending at \(Y\) is a nonsplit epimorphism
whose source has no summand \(P\). Thus \(Y\) is not split projective
in \(\mathcal C_S\).

By translating the adjacent pair \(P\to Y\) to \(\tau Y\to P\), and using
the right almost split inclusion \(\operatorname{rad} P\hookrightarrow P\),
we get
\[
 d(S)=\#\{\text{distinct noninjective indecomposable summand types of }
                 \operatorname{rad}P_S\}.
\]
This identifies the pointwise quantity with the summand of the known
corank-two count. Over an algebraically closed field \(d(S)\) is bounded
by the outdegree at \(S\), with equality precisely when every radical
summand is local and noninjective and no two are isomorphic. Indeed the
outdegree counts the simple constituents with multiplicity in
\(\operatorname{top}(\operatorname{rad}P)\).

## Self-injective classification

Let \(A\) now be representation-finite and self-injective over an
algebraically closed field. The following are equivalent.

1. \(R_A(q)\) is palindromic.
2. The rank-two and corank-two counts agree (take nonexistent ranks as zero).
3. \(A\) is Nakayama.

In that case the lattice is a product of chains and is Peck. If \(c_S\)
is the composition length of \(P_S\), its polynomial is
\(\prod_S [c_S+1]_q\), a cyclotomic product.

Work in a basic Morita representative. A nonsimple indecomposable
projective is injective, so it has simple socle. Its radical is
indecomposable and noninjective since its inclusion cannot split. Thus
\(d(S)=1\) for a nonsimple \(P_S\), and \(d(S)=0\) for a simple one.
Claim 29 now gives, for at least two indecomposables,
\[
 a_2-a_{n-2}=\sum_x\max(\operatorname{outdeg}(x)-1,0).
\]
The same aggregate equals the sum for indegrees by the dual injective
version of the level-two formula and self-injectivity. The one-simple
semisimple case is immediate. Equality forces at most one arrow entering
and at most one leaving each vertex. Thus every projective and every
injective is uniserial, by the radical-layer path bounds and their dual,
which gives (3). The implication (1) to (2) is immediate.

For completeness, the indecomposables in this quiver situation are the
single path chains of lengths 1 through \(c_S\) starting at each \(S\).
Indeed on the sum of the vertex spaces the sum of the arrow maps is a
nilpotent operator \(x\). Images and kernels of its powers respect vertex
spaces since each vertex has at most one predecessor and one successor.
Choose vertex-homogeneous bases of \(\ker x\cap\operatorname{im} x^{j-1}\)
adapted to their decreasing flag, and lift each new basis vector at
level \(j\) to a vertex-homogeneous head of a chain of length \(j\).
These are Jordan chains, independent by applying powers of \(x\) and
of total size the module dimension by rank-nullity. Each chain is an
\(A\)-submodule. The quotients of \(P_S\) supply all the indicated lengths.
A sum generates such a module exactly when some summand with the same
simple top has at least its length. This proves the product formula,
palindromy and the chain description. Peckness follows, for instance,
from the rectangle argument in
[the distributive case](2026-12-31-182139-distributive-rectangles-and-peckness.md).

## A symmetric counterexample

On \(1\rightleftarrows2\rightleftarrows3\) kill the two nonreturning
paths of length two, identify the two length-two returns at 2, and kill
all length-three paths. Use right modules and travel order. The basis
consists of the three vertex idempotents, four arrows and the three
returns \(z_i\). The functional taking each \(z_i\) to 1 and all shorter
paths to zero gives a symmetric nondegenerate associative pairing
\((u,v)\mapsto f(uv)\). Idempotents pair with the corresponding returns
and each arrow pairs with its reverse. Hence the algebra is self-injective.

Any indecomposable on which some \(z_i\) acts nontrivially is \(P_i\):
mapping \(P_i\) by a suitable element gives a map nonzero on its simple
essential socle \(kz_i\), hence an embedding which splits. All other
indecomposables are modules over the radical-square-zero quotient. To see
finiteness directly choose vector-space complements to the radical at
each vertex. The only maps run from those complements to radical spaces.
They separate into two diagrams, a fork with center a source and a fork
with center a sink. A pair of maps into a common space splits by choosing
bases of the kernels, intersection of the images, complements in the
images and a remaining complement. The outward fork is dual. Hence just
finitely many elementary summands occur, also after viewing these as
modules for the original quiver.

Here \(P_2\) has indecomposable radical with top \(S_1\oplus S_3\).
Therefore \(d(S_2)=1<2=\operatorname{outdeg}(2)\), refuting the proposed
equality, and \(a_2-a_{n-2}=1\), refuting palindromy even for symmetric
algebras.
