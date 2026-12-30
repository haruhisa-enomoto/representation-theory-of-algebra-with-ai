# Research questions on realizations of a reflexive category

Date: 2026-09-13T17:41:22+09:00
Agent: /root

The owner requested recording the following three questions and attacking
Question 1. This authorizes a directed investigation of Question 1, not a
campaign on all three questions or a manuscript project. These are proposed
research questions; no claim of literature novelty is made.

## Question 1: Minimal representatives

Current answer: positive at proved/agent for all finite-dimensional
algebras, including infinite reflexive type; see the
[minimal-representative proof](2026-09-13-174422-minimal-reflexive-representative.md).

For finite-dimensional k-algebras, call a corner reduction A→eAe admissible
when the natural functor (−)e restricts to an equivalence ref A≃ref(eAe).
Work with basic algebras and sums of a fixed complete set of primitive
orthogonal idempotents. A proper reduction strictly decreases the number of
simple modules, so a sequence of proper admissible reductions terminates.

Does every reflexive equivalence class have a unique minimal representative,
up to k-linear Morita equivalence, under these reductions? Does reduction
give the same minimum regardless of choices and of the starting algebra?

The first proposed test was finite additive type. If T is the sum of all
indecomposable objects of ref A and Γ=End_A(T), then ref Γ=proj Γ.
The [finite corner criterion](2026-09-13-162603-finite-corner-criterion-and-dual-numbers.md)
says that e passes exactly when Γe is reflexive over eΓe and the canonical
map Γ→End_{eΓe}(Γe) is an isomorphism. Are the passing subsets closed
under intersection? They are upward closed by reflexive enlargement.
Intersection closure would make them exactly the subsets containing one
fixed minimum.

The quasi-abelian finite-type baseline follows from existing results:
the maximum exact structure has enough projectives and injectives, and
Hanihara's realizing objects are its generator-cogenerators. Hence the
basic sum of intrinsic projectives and injectives is the minimum realizing
object. Relevant sources are Enomoto, *Classifications of exact structures
and Cohen-Macaulay-finite algebras*, arXiv:1705.02163v4, TeX
`references/items/arxiv/1705.02163v4/source/arxiv-source.tex`, the proposition
labeled `enough` at lines 1234–1255 and the discussion at lines 1126–1132;
and Hanihara, *Reflexive modules and Auslander-type conditions*,
arXiv:2412.19625v1, TeX
`references/items/arxiv/2412.19625v1/source/reflexive.tex`, theorem `refeq`
at lines 963–977. The investigation concerns what holds without
quasi-abelianity.

## Question 2: Which exact structures come from algebra realizations?

Fix C=ref A as a k-linear additive category. Which exact structures on C
are transported from the inherited exact structure of an extension-closed
ref B⊂mod B under some equivalence C≃ref B?

This is a restriction on the exact structures classified by Enomoto's
theory, not a request to classify all exact structures again. In finite
type, compare that classification with the passing corners from Question 1.

Not every exact structure is realizable. For A=k(1→2→3)/J², the reflexive
equivalence class has only one Morita class and its inherited exact
structure is split, while its intrinsic maximum exact structure is
nonsplit. See the [intrinsic exact-structure note](2026-09-13-172352-intrinsic-exact-structure.md).

## Question 3: Can extension-closure be obtained by changing the algebra?

For every finite-dimensional A, is there a finite-dimensional B with
ref B≃ref A such that ref B is extension-closed in mod B? More strongly,
can B be chosen as End_A(A⊕X) for one finite reflexive module X?

The finite-additive-type case is already answered positively: take the
sum T of all indecomposable reflexives, so ref End_A(T)=proj End_A(T).
The question is whether a finite enlargement can always achieve
extension-closure when ref A has infinitely many indecomposables.

## Canonical implications

Question 1 is the owner-authorized investigation and now has a positive
answer at proved/agent. Questions 2 and 3 are recorded opportunities, not
separately activated tasks. The ledger and claim catalog carry the current
answer and evidence, with the proof in the linked investigation note.
