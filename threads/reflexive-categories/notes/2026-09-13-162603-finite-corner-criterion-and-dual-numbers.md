# Finite corner tests and the reflexive equivalence class of the dual numbers

Date: 2026-09-13T16:26:03+09:00
Agent: /root
Status: proved/agent
Dependencies: reflexive-categories:1

## Scope

The owner asked whether all algebras reflexively equivalent to a fixed small
algebra can be obtained. The first example chosen here is the dual numbers.
The proof also supplies a finite list of candidates with explicit module
checks whenever the starting reflexive category has finite additive type.
These arguments have been checked by the recording agent, not by the owner.
No novelty claim is made. All assertions concern k-linear equivalence, any
field k, nonzero finite-dimensional algebras, and finite right modules.

## A finite list from a finite reflexive category

Assume A is basic and ref A has indecomposable representatives T₁,...,Tₙ.
Put T = ⊕ᵢ Tᵢ and C = End_A(T). The algebra C is basic. Since all
indecomposable projectives of A occur among the Tᵢ, the basic regular module
A is a direct summand of T. The reflexive enlargement lemma gives

ref A ≃ ref C.

Also add T = ref A, so the same functor has image proj C. Therefore

ref C = proj C,   and   ref A ≃ proj C.

The equality does not imply that C has finite global dimension. No
quasi-abelian hypothesis is used.

Let e₁,...,eₙ be the primitive orthogonal idempotents of C corresponding to
the Tᵢ. For each nonempty subset S of {1,...,n}, set

e = Σᵢ∈S eᵢ,   B_e = eCe,   P_e = Ce as a right B_e-module.

Perform these two finite-dimensional checks:

1. P_e is reflexive over B_e: its canonical evaluation into its algebra
   double dual is an isomorphism.
2. The canonical k-algebra map
   λ_e: C → End_{B_e}(P_e),  c ↦ (p ↦ cp),
   is an isomorphism.

**Theorem.** The corners B_e passing both tests form a complete list, possibly
with repetitions, of the basic algebras k-linearly reflexively equivalent
to A. Thus there are at most 2ⁿ−1 Morita classes in that equivalence class.
Once C and its primitive idempotents are given, the tests themselves use
only Hom spaces, module double duals, and ranks of finite-dimensional maps.
They do not require finding all reflexive B_e-modules. The prerequisite of
having found all the Tᵢ is separate; this is not an unrestricted algorithm
for arbitrary starting A.

The tests characterize the natural functor (−)e: proj C → ref B_e being
an equivalence. We do not assert that every embedding of an abstractly
qualifying corner algebra into C must pass: completeness means that every
qualifying basic algebra occurs at at least one passing corner.

### Sufficiency of the two checks

As a right B_e-module, P_e = Ce decomposes as

P_e = eCe ⊕ (1−e)Ce = B_e ⊕ (1−e)Ce.

If P_e is reflexive and λ_e is an isomorphism, the enlargement lemma gives

ref B_e ≃ ref End_{B_e}(P_e) ≃ ref C = proj C.

The functor in this direction is Hom_{B_e}(P_e,−). The idempotent e acts
on P_e by the projection onto its summand B_e, so

Hom_{B_e}(P_e,Z)e ≅ Hom_{B_e}(B_e,Z) ≅ Z.

Consequently its inverse is the natural corner functor (−)e. In particular
B_e is reflexively equivalent to A.

### Completeness

Let B be a basic algebra and let E: proj C → ref B be a k-linear
equivalence. The inverse image Q of the regular module B is a basic
projective C-module: the indecomposable summands of the basic regular
module B are pairwise nonisomorphic, and equivalence preserves this.
Hence Q ≅ eC for an idempotent e coming from a subset as above.
Full faithfulness identifies

B = End_B(B) ≅ End_C(eC) = eCe.

Choose E(eC) ≅ B and use this k-algebra identification. For every
V ∈ proj C there are natural right B-module isomorphisms

E(V) ≅ Hom_B(B,E(V)) ≅ Hom_C(eC,V) ≅ Ve.

Thus E is naturally the corner functor. In particular E(C) ≅ Ce is
reflexive, and full faithfulness on the object C says exactly that
λ_e: C → End_B(Ce) is an isomorphism. This proves both tests hold for
this e and completes the proof.

Passing to a basic algebra loses no k-linear Morita class. Ordinary Morita
equivalences preserve algebra reflexivity: replacing the regular module by
an additive projective generator preserves the reflexive category, also
following from the enlargement lemma and a common additive generator.
One can start by replacing A with a basic Morita representative.

## Complete example: A = k[ε]/(ε²)

Put S = A/(ε). Every finite A-module is A^a ⊕ S^b for integers a,b ≥ 0:
this is the elementary decomposition of a square-zero linear operator
into nilpotent Jordan blocks of sizes two and one, valid over every field.

All these modules are reflexive. For A this is immediate; for S,
Hom_A(S,A) is the one-dimensional ideal kε, and evaluation S → S**
is nonzero and hence an isomorphism. Finite sums preserve reflexivity.
It follows that ref A = mod A = add(A ⊕ S).

Set C = End_A(A ⊕ S). Write e_A and e_S for its two primitive idempotents.
The Hom-space dimensions are

 dim End_A(A) = 2,   dim End_A(S) = 1,
 dim Hom_A(A,S) = dim Hom_A(S,A) = 1.

Thus dim C = 5. The nonidentity generators are the quotient p: A → S,
the injection i: S → A sending 1 to ε, and their composite ip, which is
multiplication by ε on A. They satisfy p ∘ i = 0 and i ∘ p ≠ 0.
Accordingly C is the two-vertex quiver algebra with arrows p: A → S and
i: S → A and the relation p ∘ i = 0 (composition written right to left).
It is the classical Auslander algebra of the dual numbers.

There are exactly three nonempty subsets to test:

| e | eCe | Ce | Outcome |
|---|---|---|---|
| e_A | A | A ⊕ S as an A-module | Both checks hold by the definition of C and reflexivity above |
| e_S | k | k² as a k-module | Double-centralizer check fails: dim C = 5, dim End_k(k²) = 4 |
| 1 | C | C as its regular module | Both checks hold |

The two passing corners A and C are not Morita equivalent: they have one
and two simple modules respectively. This gives exactly two Morita classes.

### All algebra isomorphism classes, allowing multiplicities

More explicitly, for any finite-dimensional k-algebra B,

ref B ≃ ref A  ⇔  B ≅ End_A(A^a ⊕ S^b)

for some integers a ≥ 1 and b ≥ 0.

For necessity, pull B back along an equivalence ref A → ref B. Its inverse
image has the form M = A^a ⊕ S^b, and full faithfulness identifies
B ≅ End_A(M). If a = 0, then b > 0 and B ≅ M_b(k), whose reflexive
category has only one indecomposable isomorphism class. This contradicts
the two indecomposables A and S in ref A. Hence a ≥ 1.
For sufficiency, M is reflexive and contains A as a summand, so apply the
reflexive enlargement lemma.

The dimension is 2a² + 2ab + b². When b = 0 this is the Morita class of A;
when b > 0 it is the Morita class of C. This is an exhaustive description,
not a search with a dimension cutoff. No software computation was used.

## Literature relation

For the dual-numbers case, the equivalence with the original module category
also fits Morita–Tachikawa as explained by Norihiro Hanihara, *Reflexive modules
and Auslander-type conditions*, arXiv:2412.19625v1, in the section on Artin algebras:
`references/items/arxiv/2412.19625v1/source/reflexive.tex`, lines 715–733,
identifies ref End_A(M) with mod A for a generator-cogenerator M.
Public source: https://arxiv.org/abs/2412.19625v1.
The finite corner criterion above is recorded with its direct proof and
proved/agent status, rather than attributed to that source.

## Canonical implications

Reflexive equivalence is finitely classifiable up to Morita equivalence once
a finite additive generator of ref A is known: a finite list of corners
and two module checks suffice. The dual numbers supply the first complete
example, with exactly two Morita classes and an explicit parametrization
including multiplicities.
