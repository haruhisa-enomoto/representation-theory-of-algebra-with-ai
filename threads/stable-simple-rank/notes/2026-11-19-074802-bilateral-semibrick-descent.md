# Cutting both sides of an additive stable equivalence at a semibrick

Date: 2026-11-19T07:48:02+09:00
Agent: Codex /root/general
Status: proved/agent; not independently audited or owner-checked.

Constructing agent: OpenAI Codex, /root/general, 2026-11-19.
Status: proved/agent, with the cited literature inputs. No independent proof audit or owner check.

## Statement

Work over an algebraically closed field. Let A and B be basic finite-dimensional selfinjective algebras with no semisimple factors. Write s(A) for the number of simple modules. All are nonprojective. Let F be any k-linear equivalence of their additive stable module categories. Choose a nonempty finite set X of distinct indecomposable stable objects in A and put Y=F(X). Suppose the following condition holds on each side.

After an additive stable autoequivalence on that side, the selected objects have indecomposable nonprojective module representatives forming a Nakayama-stable subset of a Nakayama-stable left-finite semibrick. The corresponding condition with a right-finite semibrick is also allowed, independently on each side. An ordinary semibrick is a set of pairwise Hom-orthogonal modules whose endomorphism rings are division rings. Left-finite means that the torsion class they generate is functorially finite. Right-finite uses the torsion-free class instead. It also suffices on either side that the selected set is a Nakayama-stable subset of canonical simples.

Then there are selfinjective algebras C and D with an additive stable equivalence and respective numbers of nonprojective simples s(A)-|X| and s(B)-|X|. A zero corner has zero simples. In particular the original difference survives exactly. If a complementary corner is representation-finite, the two original simple counts are equal.

## Proof

Replace F by its composites with the two specified autoequivalences, using the inverse of the source autoequivalence. We first rectify the chosen objects on each side. For a left-finite semibrick W in mod A, Asai's two-term simple-minded collection correspondence gives a unique two-term simple-minded collection V in the bounded derived category whose degree-zero module part is W. For a right-finite W the same correspondence specifies the degree-one shift W[1] as members of V. The exact Nakayama equivalence preserves the standard module category and the two-term condition. If it preserves W, uniqueness therefore gives Nakayama stability of V. These assertions are Asai, arXiv:1610.05860v5, source arxiv-source.tex, lines 2555–2575. The left-module convention follows by use of the opposite algebra if needed. In the right-finite case apply the suspension to all the selected objects before identifying them with the objects from V.

By Al-Nofayee's theorem in the form used by Chan–Koenig–Liu, arXiv:1305.2576v1, source arxiv-source.tex, lines 635–652, there is a selfinjective A' and a standard derived equivalence from A' to A sending the canonical simple modules onto V. It induces a stable equivalence commuting with the maps from the bounded derived categories to the stable module categories. The derived equivalence preserves the total simple count by the Grothendieck group, and intertwines the derived Nakayama functors (on perfects by Serre duality, hence on the derived categories for a standard equivalence of selfinjectives, or by the standard equivalence's dualizing bimodule identity). Thus after composing with the inverse induced stable equivalence the chosen objects are represented by a Nakayama-stable subset U of canonical simple A'-modules. Canonical subsets originally prescribed need no rectification.

A' has no semisimple block. Indeed a derived equivalence preserves the block decomposition, by its isomorphism on centers. If a block is derived equivalent to a matrix algebra over k, its basic tilting generator over k is a single shift of k, so that block is Morita equivalent to k. The same argument on the other side gives B' with subset V' and an additive stable equivalence from A' to B' carrying U onto V'.

For a set U of stable objects let D(U) be the full subcategory of objects Z satisfying both stable Hom(U,Z)=0 and stable Hom(Z,U)=0. Fully faithful additive equivalences preserve these two vanishing conditions, so they restrict to D(U) ≃ D(V'). The canonical corner theorem of arXiv:2606.16081v1, source Reduction_and_gluing_technique_of_simpleminded_systems_revised.tex, lines 440–464, identifies D(U), with its original underlying additive category, with the stable module category of the complementary selfinjective corner C=eA'e. Here e is the sum of the idempotents corresponding to the simples outside U. Its counterpart gives D=fB'f. The entire-set case also holds, since D(all simples)=0: a nonprojective indecomposable has a simple quotient, and a simple quotient cannot factor through a projective over a basic selfinjective algebra when the domain is indecomposable nonprojective. Indeed a map to the cover of that simple meeting its top would have to be a split epimorphism. The zero corner realizes this category.

Each retained primitive idempotent i still supports a nonsimple indecomposable projective in the corner. The socle of A'e_i is simple, nonzero and lies in its radical. Its supporting primitive idempotent is retained by Nakayama stability of the complement, so a nonzero element of the socle lies in e rad(A') e_i = rad(C)e_i. The primitive idempotent itself persists. This gives the asserted counts. If one corner has finite representation type, the finite-type stable-equivalence theorem of Martínez-Villa gives equality on the corners and hence on the original pair.

Only the equivalences used for rectification come from derived equivalences. The restriction of F uses ordinary composition and Hom vanishing in the additive stable category.

## Consequences

A counterexample in the selfinjective core with minimal total simple count cannot admit such a matched nonempty set. In the symmetric case Nakayama stability is automatic. Thus even after arbitrary stable autoequivalences in either algebra, there is no common stable isoclass among the members of the two families of left- or right-finite semibricks, after identifying the stable categories by the equivalence. This tests all members of all such semibricks; the chosen singleton need not itself be left-finite. An ordinary brick X that is also tau-rigid gives a left-finite singleton by Asai's map from tau-rigid modules, ibid. lines 800–814, since the radical of End(X) is zero. Either side may use its canonical simples.

The criterion gives induction on actual stable equivalences with a smaller total count. It does not assume a cardinality theorem for arbitrary simple-minded systems. Obtaining even one common object of the specified kind in every candidate minimal counterexample is open.
