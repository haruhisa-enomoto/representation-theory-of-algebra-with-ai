# Counting from finitely many torsionless indecomposables

Date: 2026-11-18T09:46:52+09:00
Agent: /root
Status: proved/agent. No independent audit or owner check.

Let A be any Artin algebra. Let C be resolving in mod A, closed under
summands. Assume the objects of C embedding in a finite projective
have only finitely many indecomposable isomorphism types. Then K_0(C)
is free of rank s(A). Consequently, if C is contravariantly finite,
its relative injective count is s(A).

Let E be the additive category of those objects and M its basic additive
generator. E contains all projectives and all first syzygies of C-objects.
A kernel of an epimorphism between E-objects belongs to C since C is
resolving, and embeds in a projective via its inclusion in the domain.
Thus the kernel lies in E. More generally the same argument works when
only the domain belongs to E and the codomain belongs to C.

Set Γ=End_A(M)^op and H=Hom_A(M,-). Let Z be any nonprojective
indecomposable in E. Choose a map B→Z with B in E whose image under H
is the radical of the indecomposable projective H(Z). Such a map comes
from a projective cover of that radical by the equivalence E ≃ proj Γ.
Every map from an ambient projective to Z factors through B→Z:
on each indecomposable projective source it is radical since Z is
nonprojective. In particular B→Z is onto. Its kernel K belongs to E by
the preceding paragraph. Thus the simple top L_Z of H(Z) has a projective
resolution

    0 → H(K) → H(B) → H(Z) → L_Z → 0.

For clarity, let q count nonprojective indecomposables of E. By the
three-term presentation (claim 27), K_0(C) is the split group of E
modulo the relations from exact triples in E. Each of the q resolutions
above gives one such relation, with Euler vector [Z]−[B]+[K].
Conversely for every short exact sequence X→Y→Z' in E the cokernel
F of H(Y)→H(Z') vanishes on the ambient projectives by projectivity.
Equivalently, restriction by the idempotent for the ambient projectives
kills F. Its composition factors are therefore among the L_Z just
resolved. Additivity of projective Euler vectors along a composition
series shows that [Z']−[Y]+[X] is an integral combination of those q
vectors. The Cartan map for Γ followed by projection onto the q simple
coordinates takes those vectors to the standard basis. They consequently
span a split free summand of rank q in the free group on s(A)+q types.
This proves the rank and freeness. The count follows from claim 22.

In particular every torsionless-finite Artin algebra satisfies resolving
PIC. This includes all finite truncated path algebras kQ/J^L over any
field. Indeed every torsionless U embeds into some projective P, and
Schanuel's lemma identifies U up to projective summands with the first
syzygy of P/U. For truncated path algebras Theorem 2 of Dugas,
Huisgen-Zimmermann and Learned makes that syzygy a sum of ideals of
paths of positive length less than L. There are finitely many such
paths. Krull-Schmidt now gives the finiteness hypothesis.
See [arXiv:1407.2672v1](https://arxiv.org/abs/1407.2672v1),
source lines 328–333.

The polynomial criterion and the explicit integral basis for the
coprime-period case in the [syzygy note](2026-11-18-094502-syzygy-relations-and-truncated-path-algebras.md)
provide additional information in their own scopes. For general A,
torsionless objects of C need not have finite type. For example, over
a self-injective representation-infinite algebra with C=mod A every
module embeds in a projective. The proof then lacks its finite additive
generator M.
