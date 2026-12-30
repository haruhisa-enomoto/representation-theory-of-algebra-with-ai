# Supporting-stable annihilators reflect functorial finiteness

Date: 2026-11-11T13:29:07+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

Let A be finite-dimensional over any field k, and let
(T,F)=(T_A(M),F_A(N)) be bicompact. Use right modules and composition vectors
in the basis of ordinary simple classes. Let S_T consist of modules in T
stable for some real weight nonnegative on T. Dually, let S_F consist of
modules in F stable for some real weight nonpositive on F. Stability uses
weight zero on the module and strictly positive weight on every proper
nonzero quotient, equivalently strictly negative weight on every proper
nonzero submodule.

Both sets are finite, and

    cone(T)=cone{[B]:B in S_T},
    cone(F)=cone{[C]:C in S_F},                       (1)

by the [dimension-cone theorem](2026-11-11-130210-supporting-stable-quotients-generate-the-dimension-cone.md)
and its dual. An empty half has an empty set and cone {0}.

## Quotient reduction

**Theorem.** Suppose a two-sided ideal I annihilates every member of
S_T and S_F. Then I is contained in rad A. Restriction to A/I preserves
both dimension cones, both supporting-stable sets, and functorial finiteness
of the pair, in both directions.

In particular this applies to

    I = intersection_{B in S_T union S_F} ann_A(B).   (2)

The hypothesis is weaker than requiring I to annihilate M and N: every
member of S_T is a quotient of M, and every member of S_F embeds in N.

**Proof.** Every ordinary simple lies in T or F. It is stable for the zero
weight, so belongs to S_T or S_F respectively. Thus I annihilates every
ordinary simple and lies in rad A. Inflation identifies the composition
Grothendieck groups of A/I and A.

The restricted pair is bicompact, with halves

    T' = T intersect mod(A/I) = T_{A/I}(M/MI),
    F' = F intersect mod(A/I) = F_{A/I}(N[I]),
    N[I] = {n in N : nI=0}.                          (3)

This is the [quotient-restriction theorem](../../brick-semibrick-bicompact/notes/2026-09-05-092619-rigid-semibrick-candidate-and-quotient-obstruction.md#quotient-detection-and-a-general-minimality-restriction).
Since every member of S_T belongs to T', (1) gives

    cone(T) = cone(S_T) subset cone(T') subset cone(T).

The dual argument gives cone(F')=cone(F).

For bicompact pairs over arbitrary fields, functorial finiteness is
equivalent to cone(T) intersect cone(F)={0}. The equality of the cones
therefore proves preservation and reflection. The source is Sota Asai,
*Bicompact torsion classes and conjectures on brick infinite algebras*,
arXiv:2604.04505v1, source `bicompact_tors1_arXiv1.tex`, lines 953–1059:
Theorem `Thm_bicom_num_dis` and Lemma `Lem_C_F_C_S`. The algebraically
closed-field assumption starts after this argument.

Finally, a supporting weight for T' is supporting for T by cone equality.
A module annihilated by I has the same submodules and quotients on either
side of inflation, so its stability is unchanged. Every member of S_T
is annihilated by I, and every supporting-stable member of T' belongs to T.
Hence the two torsion supporting-stable sets coincide. The same argument
applies to F. This proves the theorem.

## Restrictions on a least counterexample

Suppose a counterexample to Asai over k has minimum algebra dimension.
Then the finite module

    E = direct-sum_{B in S_T union S_F} B

is faithful. Otherwise (2) and the theorem give a counterexample over a
strictly smaller quotient. This strengthens joint faithfulness of the full
controllers; it does not assert that E generates either half by filtrations.

Write J=rad A and let L be the Loewy length of A, so J^L=0 and
J^(L-1)!=0. Some B in S_T union S_F satisfies

    B J^(L-1) != 0.

Thus at least one supporting-stable brick has Loewy length exactly L.
More generally, every nonzero two-sided ideal acts nontrivially on at least
one member of these finite sets. If A has a unique minimal nonzero two-sided
ideal, a member on which that ideal acts nontrivially is itself faithful:
any nonzero annihilator would contain the minimal ideal.

These are necessary conditions on a least counterexample, not a proof that
one cannot exist. In particular the finite Ext test for a canonical semibrick
generator in higher projective dimension remains open.

## Canonical implications

Strengthen Claim 6 by replacing the common-annihilator hypothesis on M,N
with the hypothesis on S_T,S_F and record their joint faithfulness in a least
counterexample. The Loewy-length consequence stays in this evidence note.
No catalog entry is added. General Asai remains open.

This is a symbolic proof. It uses no computation or data artifact.
