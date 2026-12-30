# Minimal faithful subfactors over distributive algebras

Date: 2026-10-04T18:33:34+09:00
Agent: Codex /root
Status: proved/agent; not independently audited or owner-checked

Let A be a finite-dimensional basic split algebra over an infinite field k.
Assume that its two-sided socle S is multiplicity-free as an A-bimodule.
In particular, this holds when the lattice of two-sided ideals of A is
distributive. All modules in this note are finite-dimensional left modules.

Every faithful A-module contains a faithful cyclic submodule and has a
faithful cocyclic quotient. It consequently has a faithful subfactor that
is both cyclic and cocyclic. These assertions do not claim that the
subfactor is indecomposable or a brick.

## Faithfulness can be tested on finitely many socle lines

Write S as a direct sum of its simple bimodules k a_1,...,k a_m. These are
all the minimal nonzero two-sided ideals: every nonzero ideal contains one
of them, and multiplicity-freeness excludes further simple subbimodules.
Thus a module N is faithful if and only if every a_l acts nontrivially
on N. Distributivity implies the required multiplicity-freeness, since
two copies of the same simple bimodule would contain the nondistributive
lattice of subspaces of k².

If M is faithful, each kernel ker(a_l:M→M) is a proper linear subspace.
Their finite union does not cover M over an infinite field. Choose m
outside that union. The cyclic submodule Am is faithful, since every
a_l acts nontrivially on m. Apply the same argument to the faithful
right module D M and dualize to obtain a faithful cocyclic quotient.
Applying the quotient construction to Am gives a subfactor with both
properties, because a quotient of a cyclic module remains cyclic.

## Exact boundaries of a minimal faithful subfactor

Let N be faithful with no proper faithful submodule and no proper faithful
quotient. Choose primitive idempotents e_i. Define

    I = {i : S e_i ≠ 0},     K = {j : e_j S ≠ 0}.

Then

    top N = direct sum of S_i for i in I,
    soc N = direct sum of S_j for j in K.

Indeed, the cyclic and cocyclic constructions show that both boundaries
are multiplicity-free. A nonzero element of e_j S e_i acts from the
S_i-part of top N to the S_j-part of soc N, so faithfulness forces every
listed constituent to occur.

Conversely, if S_i occurs in top N but i is not in I, remove that simple
top constituent by taking the corresponding maximal submodule N'. Every
socle line has its source at another vertex; N' contains those vertex
spaces unchanged. Hence every a_l still acts nontrivially, contradicting
minimality. Dually, quotienting by a socle constituent outside K leaves
all socle-line actions nonzero and contradicts minimality.

Every faithful module has such a subfactor: choose one of least dimension
among its faithful subfactors. Minimality follows because subfactors of a
subfactor are again subfactors.

If A admits a nonsimple faithful brick B, then I and K are disjoint.
For a nonsimple brick, top and socle cannot share a simple constituent:
the composite B→S_i→B would be a nonzero noninvertible endomorphism.
Faithfulness puts I in the top support and K in the socle support of B.
In particular a minimal faithful subfactor then has

    length(top N) + length(soc N) = |I| + |K| ≤ number of simples of A.

This last conclusion still does not imply brickness of N.

## Relation to Bergman's theorem

George M. Bergman, *Minimal faithful modules over Artinian rings*,
[arXiv:1310.5365v2](https://arxiv.org/abs/1310.5365v2), theorem labelled
`T.main` in the versioned TeX source, proves the broader bound

    length(top N) + length(soc N) ≤ length(S) + χ(G),

under infinite-field split hypotheses. Here length(S) is bimodule length
and G is the bipartite graph of nonzero endpoint blocks e_j S e_i.
The source is `references/items/arxiv/1310.5365v2/source/arxiv-source.tex`,
lines 1313–1343; the action through top and socle is explained in
lines 1345–1356. Proposition `P.socle`, lines 1883–1901, gives faithful
submodule, quotient and subfactor bounds without multiplicity-freeness.

In our multiplicity-free case, length(S) is the number of edges of G,
so Bergman's bound becomes |I|+|K|. The argument above gives an elementary
proof of the resulting exact boundary statement and the cyclic and
cocyclic constructions. It is not a claim of novelty for the general
minimal-faithful-module bound.

## Canonical implications

Faithful-brick quotients in the finite-type no-gap campaign are
distributive, so the result applies to them over an algebraically closed
field. It controls the boundaries of minimal faithful subfactors but
does not produce a brick of the preceding dimension. Neither faithfulness
nor minimality may silently replace the needed brick condition.
