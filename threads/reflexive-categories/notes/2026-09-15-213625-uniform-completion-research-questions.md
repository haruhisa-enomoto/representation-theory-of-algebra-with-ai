# Research questions on uniform intermediate completions

Date: 2026-09-15T21:36:25+09:00
Agent: /root
Status: open questions at recording

The owner authorizes recording these questions and attacking Question 1.
Questions 2 and 3 are recorded directions, not independently activated tasks.
They concern uniform operations, not separate arbitrary choices of closures
inside a fixed reflexive category. This numbering is local to this note;
Question 1 of the 13 September list concerned the original reflexive minimum
and has already been answered.

## 1. Does minimum reconstruction force fixed adjoining?

Let T be a Morita-invariant operation on all finite-dimensional k-algebras,
viewed as finite additive Hom-finite idempotent-complete k-categories, with
proj A ⊆ T(A) ⊆ ref A. Assume:

1. Each T(A) has finite additive type, and T is idempotent through Yoneda.
2. Adjoining any X in T(A), by replacing A with End_A(A⊕X), preserves
   T-equivalence under the natural reflexive enlargement equivalence.
3. Each unpointed T-equivalence class has a canonical least algebra
   representative, compatible with its projective images in the common
   completion. Least means containment in every representative, not merely
   the smallest number of simple modules.

Must T have the fixed adjoining form

    T(End_D(M)) ↔ add_D(M⊕Σ_D),

where D is the canonical basic reflexive minimum and Σ_D is a finite sum
of nonprojective reflexive modules depending only on D, preserved by Morita
equivalences? Every M here is a finite reflexive generator containing D.

The known adjoining theorem gives this form as a sufficient mechanism.
The question asks for necessity. A negative answer should supply a single
uniform module-theoretic rule whose additions depend on M, while retaining
all three hypotheses; independently assigning closures at particular D
would not address the intended classification problem.

## 2. Does reflexive restriction preserve the maximal exact structure?

For arbitrary Hom-finite additive idempotent-complete categories
C ⊆ U ⊆ ref_fp C, is the fully faithful restriction functor

    ref_fp U → ref_fp C

exact for their intrinsic maximal exact structures? The established
restriction theorem preserves categorical kernel–cokernel pairs. Preservation
of the stable pairs defining the maximal exact structures is the additional
issue. No finite additive type assumption is intended.

A positive answer would give the restriction property, hence idempotence,
for the uniform operation

    Δ(C) = {F in ref_fp C : F[0] belongs to thick(C)
            in Db(ref_fp C, maximal exact structure)}.

This would extend the existing finite-type result. It is not a request to
assume that the reflexive category is abelian.

## 3. Can another minimum be reconstructed directly homologically?

Find a strictly intermediate uniform completion with a direct homological
criterion over the input algebra A identifying its removable projective
summands, such that removing all identified summands gives the canonical
least representative. The model is the degree-0,1 simple-Ext test for
reflexive equivalence.

Defining removable to mean preservation of the completion is insufficient.
The known adjoining rules first compute the reflexive minimum D and then
make a selection over D; they do not yet give an independent mechanism of
the requested kind. The kernel–cokernel and perfection examples show why
alternative generators and changing relative resolutions must be addressed.

## Canonical implications

Question 1 is the owner's immediate directed investigation. Question 2 is
an alternative structural direction and Question 3 a longer-term objective.
The [preceding adjoining theorem](2026-09-14-185115-uniform-adjoining-completions-with-minima.md)
is the starting result, not an answer to the necessity question.
