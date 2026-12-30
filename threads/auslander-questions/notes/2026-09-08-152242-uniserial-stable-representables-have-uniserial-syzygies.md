# Uniserial stable representables have uniserial first syzygies

Date: 2026-09-08T15:22:42+09:00
Agent: codex
Status: proved/agent

## Statement and source question

Let A be an Artin algebra over a commutative Artin ring R. All modules
are finite left modules. Write D for the standard Artin duality,
ΩC for the kernel of a projective cover of C, and
underline Hom_A(X,C) for Hom_A(X,C) modulo maps factoring through
finite projectives. A functor is uniserial when its subfunctors form a
chain; no finite-length hypothesis on the functor is imposed.

**Theorem.** If C is indecomposable and nonprojective and
underline Hom_A(−,C) is uniserial, then ΩC is uniserial.
Dually, if C is indecomposable and noninjective and
Hom_A(C,−) modulo maps factoring through injectives is uniserial,
then the cokernel Ω⁻¹C of an injective envelope is uniserial.

Maurice Auslander and Idun Reiten, *Uniserial functors*, in
*Representation Theory II*, Lecture Notes in Mathematics 832 (1980),
1–47, DOI [10.1007/BFb0088457](https://doi.org/10.1007/BFb0088457),
ask on p. 8 whether the nonprojectivity hypothesis on ΩC in
Proposition 1.3(a)(iii) can be dropped. The theorem answers this
question affirmatively in its full Artin-algebra scope. This is
AUS-070, promoted from the existing reading-audit lead. That lead
incorrectly referred to Proposition 1.4; the printed result is 1.3.

## Checked source inputs

The Benson original is
`[local literature archive: an/auslander-reiten/uniserial-functors.pdf]`.
The reusable derivative is
`references/derived/text/auslander-reiten-uniserial-functors.txt`.
The printed and PDF page numbers agree. Images of pp. 6, 8 and 9 were
visually checked, including the underlines marking stable Hom.

The proof uses the following precise source assertions:

1. Proposition 1.3(a)(ii), p. 6: under the theorem's hypothesis,
   top ΩC is simple, so ΩC is indecomposable.
2. Proposition 1.3(a)(iii), pp. 6 and 8: ΩC is uniserial when it is
   nonprojective.
3. The proof on p. 8 identifies uniseriality of
   underline Hom_A(−,C) with uniseriality of Ext¹_A(C,−), using the
   duality between finitely presented functors vanishing on projectives
   and finitely presented functors vanishing on injectives.
4. Proposition 1.5(a), p. 9: if S is simple and
   underline Hom_A(−,S) is uniserial, its projective cover is uniserial.

The duality in item 3 is a duality of the indicated functor categories.
It must be distinguished from pointwise Artin duality used below.

## Proof of the missing projective case

It remains to treat ΩC projective. Fix the minimal resolution

    0 → P₁ → P₀ → C → 0,

where P₁=ΩC. By source input 1, P₁ has simple top S and is the
projective cover P(S). If S is projective, P₁=S and there is nothing
to prove. Hence assume S is nonprojective.

Put Pᵢ*=Hom_A(Pᵢ,A), a finite right projective module, and let
N=coker(P₀*→P₁*). Thus N=Tr C for this minimal presentation.
For every finite left module X, the evaluation isomorphisms
Pᵢ*⊗_A X ≅ Hom_A(Pᵢ,X), together with right exactness of tensor,
give natural isomorphisms

    Ext¹_A(C,X) ≅ N⊗_A X,
    D Ext¹_A(C,X) ≅ Hom_A(X,DN).

The first equality uses the length-one projective resolution: there
is no further differential after Hom_A(P₁,X). The second is the
usual tensor–Hom duality over R. In particular the Hom on the right
is **ordinary** Hom, without a stable or costable quotient.

By source input 3, E=Ext¹_A(C,−) is uniserial. Its values have finite
R-length, and pointwise D reverses their subfunctor lattice, by
annihilators. Consequently Hom_A(−,DN) is uniserial. This assertion
applies to all subfunctors: a subfunctor of an R-linear functor on
mod A is stable under the scalar actions coming from r·id_X, and
its values therefore are R-submodules. Finite-length Artin duality
then gives the pointwise annihilator correspondence naturally.

Minimality places P₁ inside rad P₀. Every map P₀→S kills rad P₀,
so the restriction map Hom_A(P₀,S)→Hom_A(P₁,S) is zero. Hence

    Ext¹_A(C,S) ≅ Hom_A(P₁,S) ≠ 0.

The displayed natural duality now gives Hom_A(S,DN)≠0. Since S is
simple, a nonzero map S→DN is a monomorphism. It induces a
monomorphism of ordinary representables

    Hom_A(−,S) → Hom_A(−,DN).

Thus Hom_A(−,S) is uniserial. Its quotient
underline Hom_A(−,S) is uniserial as well, and is nonzero because S
is nonprojective. Source input 4 implies that P(S)=P₁ is uniserial.
This proves the missing case. Source input 2 supplies every other
case, proving the first assertion. Applying it over A^op to DC gives
the dual assertion, since D takes projective covers to injective
envelopes and projective-factorization ideals to injective-factorization
ideals. ∎

## Scope and audit

The proof uses neither a field restriction nor finite representation
type. It concerns minimal syzygies: adding an arbitrary projective
summand to a syzygy does not preserve its conclusion. Nonprojectivity
of C guarantees a nonzero stable representable and nonzero first
syzygy. The projectivity of ΩC is used precisely to obtain the
ordinary representability of D Ext¹(C,−); no such representability
is asserted for general C. Uniseriality passes both to subfunctors
and to quotient functors, as their subobject lattices are intervals
in a chain.

This is an authoring-agent proof audit, not independent or owner
checking. The full theorem is not labelled proved/literature: the
source supplies its nonprojective-syzygy case and the listed inputs,
while the intervening projective-case argument is supplied here.
No numerical computation or manuscript editing is used.

## Literature assessment

The local catalog and internal claim/campaign records were checked
before selection; the question existed as an unnormalized source
lead and no exact resolution was recorded. A fresh forward-citation
query was run as

    uv run python tools/reference_citations.py doi:10.1007/BFb0088457 --json > data/auslander-questions/uniserial-syzygy/uniserial-functors-citations.json

OpenAlex matched the 1980 Auslander–Reiten work and returned ten
records, deduplicated to nine works. Semantic Scholar returned HTTP
404 for the DOI; the helper correctly exited nonzero and retained
incomplete coverage. The citing titles and focused public searches
for the source, syzygies, and Proposition 1.3 did not identify an exact
settlement. Prest–Schröer's *Serial functors, Jacobson radical and
representation type* (2002), DOI 10.1016/S0022-4049(01)00133-5, was
screened at its abstract and introduction: its stated results concern
functor dimensions and domestic string algebras. Suárez-Álvarez's
arXiv:2105.02948v1 was checked at source lines 548–558: it invokes
Theorem 4.6 on projective radicals, a different source question.
Reiten's 1982 survey, *The use of almost split sequences in the representation theory of artin algebras*, LNM 944, 29–104, was additionally prepared from Benson as `references/derived/text/reiten-use-almost-split-sequences.txt` and searched for uniseriality and syzygies. The nearby passage at printed p. 50 (PDF p. 22), Proposition 2.4.4, concerns the separate projective-radical theorem. No exact settlement was identified there. These checks do not constitute a full reading of every citing work.
Publication novelty and an exhaustive modern-status audit remain
uncertified.

## Canonical implications

AUS-070 is answered affirmatively at proved/agent and recorded as
Auslander Claim 13. This is allocation 37 and resolution 29 of the
five-source union, with 16 positive and 13 negative resolutions.
The earlier serial-delooping unboundedness question remains unresolved.
