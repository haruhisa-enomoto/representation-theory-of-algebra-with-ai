# Equivalences of categories of sequences of finite modules

Date: 2027-01-01T10:33:33+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. Rigidity and cancellation

Fix a finite field k. Let Aₙ be nonzero finite-dimensional k-algebras,
one for each n∈ℕ. Write T(Aₙ) for the category of sequences Xₙ∈mod Aₙ
in which maps are sequences of maps modulo eventual equality. In other
words take the product of the categories and divide by maps factoring
through objects of finite support. Hom sets are reduced products modulo
Fin, the ideal of finite subsets. Kernels and cokernels are computed
coordinatewise by their universal properties, with arbitrary choices
at finitely many exceptions. The category is abelian and exactness is
eventual coordinatewise exactness. Use small skeleta throughout.

For a constant algebra A write T(A), and let D(A) be its full subcategory
on sequences of uniformly bounded dimension. Is an exact k-linear
autoequivalence which is naturally isomorphic to the identity on D(A)
already naturally isomorphic to the identity on T(A)?

* Under the continuum hypothesis (CH), there are 2^𝔠 pairwise
  nonisomorphic such autoequivalences of T(A), for every A. Here
  𝔠=2^ℵ₀. They can be distinguished on sequences of free modules.
  If A has infinite representation type, they can instead be
  distinguished on sequences of indecomposables. In finite type all
  such sequences belong to D(A).
* Under Todorčević's open coloring axiom OCA_T and
  MA_{ℵ₁}(σ-linked), the answer is yes, for every A. Fixing just
  the constant regular module with all its endomorphisms suffices.
  This last assertion also holds over any countable field.
* For connected Aₙ and Bₙ over the same finite field, under these
  axioms **every** k-linear equivalence T(Aₙ)→T(Bₙ) is given up to
  natural isomorphism by a bijection between cofinite index sets
  and k-linear Morita equivalences at the paired indices.
* In ZFC alone, for constant connected A,B over the same finite field,
  T(A) and T(B) are k-linearly equivalent iff A and B are. But for
  varying connected algebras even **existence** of an equivalence
  is independent. There are fixed disjoint subsequences of the
  algebras k[t]/(tⁿ) whose categories of sequences are equivalent
  under CH and inequivalent under the above forcing axioms.

These give independence relative to consistency of ZFC. The effect
in the first assertion already occurs over 𝔽₂ and fixes every
central idempotent. It need not arise by changing the index set.

## 2. The set-theoretic inputs

Use De Bondt–Farah–Vignati, [Trivial Isomorphisms between Reduced
Products](https://arxiv.org/abs/2307.06731v6), local
arXiv:2307.06731v6, TrivialAutomorphisms_arXiv.tex, lines 336–338,
528–539, 1428–1439, 1610–1616, 1705–1709. Under the indicated axioms

1. every automorphism of P(ℕ)/Fin is induced by a bijection of
   cofinite sets (OCA_T alone suffices here),
2. if Mₙ,Nₙ are countable sets of size at least two, a map
   ∏Mₙ/Fin→∏Nₙ/Fin preserving agreement modulo finite on every
   subset S of ℕ is induced by maps Mₙ→Nₙ at the same indices.

For (2) use the identity Boolean isomorphism in their proof of
T.OCACR, specifically P.Uniformization. No common lift across
different Hom sets is part of the input. For relative consistency
of the joint hypotheses see also Alekseev–Farah–Thom,
[arXiv:2606.03757v1](https://arxiv.org/abs/2606.03757v1), main.tex
1559–1561 and the references there to Farah §8.6 and Kunen.
OCA_T rules out CH by (1) and the CH construction for Boolean
algebras, so full Martin's axiom there includes the required instance.

## 3. Recovering the action on morphisms

Let G=(Aₙ) be the regular family. It is a projective generator.
Indeed a sequence of maps nonzero on infinitely many indices
is detected by picking one vector at each such index, giving a
single map from G. A family P is projective iff Pₙ is projective
cofinitely. To prove necessity take any sequence of epimorphisms
onto Pₙ, nonsplit at each bad index. Likewise P is a generator iff
Pₙ is a generator cofinitely, by assembling maps undetected by Pₙ
on the bad set. Hence any equivalence sends G to a sequence of
progenerators after finitely many replacements.

First consider an autoequivalence F and an isomorphism G→F(G)
identifying its action on End(G) with the identity. The induced
bijection

    φ_X : Hom(G,X) → Hom(G,F(X))

commutes with precomposition by End(G), in particular by each
idempotent e_S that is one on S and zero elsewhere. Agreement on
S modulo finite is exactly equality after this precomposition.
Hom(G,X) identifies with ∏Xₙ/Fin on underlying sets. Both X and
F(X) have the same support modulo finite, since the ideal of S
on which every such map vanishes is preserved. Modify finitely
many entries and restrict to that support. If it is finite both
objects are zero. Otherwise apply (2), with all factors of size
at least two, to get coordinate maps hₙ:Xₙ→F(X)ₙ.

These are bijections cofinitely. Any infinite set of failures of
injectivity gives two distinct tuples with the same image, and
failures of surjectivity supply a tuple with no preimage. The
same choice of witnesses on bad indices shows simultaneous
additivity and compatibility with all elements of Aₙ cofinitely,
using arbitrary sequences in End(G)=∏Aₙᵒᵖ/Fin. Thus φ_X is induced
by a module isomorphism in the quotient. These isomorphisms are
natural by faithfulness of Hom(G,−). This argument works over any
countable k.

## 4. Morita equivalences at the coordinates

The center of T(Aₙ) is ∏Z(Aₙ)/Fin. A natural endomorphism of the
identity is determined at G by the generator property. A central
element of End(G) is central coordinatewise cofinitely by choosing
a noncommuting witness at each bad coordinate, and central families
give natural transformations. Connectedness therefore identifies
the Boolean algebra of central idempotents with P(ℕ)/Fin.

An equivalence carries these idempotents by some Boolean
automorphism α. Under (1) reindex to arrange α=id. Put P=F(G)
and take all Pₙ to be progenerators. The isomorphism

    ∏Aₙᵒᵖ/Fin → ∏End_{Bₙ}(Pₙ)/Fin

respects agreement on every S by the central idempotents. By (2)
it lifts to maps at the same coordinates. These give unital ring
isomorphisms cofinitely by choosing witnesses as before. They are
k-linear cofinitely since there are only finitely many scalars.
Ordinary Morita theory now gives equivalences mod Aₙ→mod Bₙ carrying
the regular module and its endomorphisms to the specified data,
using the right actions on Pₙ. Composing by their inverses reduces
to §3. The converse construction needs no axioms.

If Aₙ=A is constant and finite, no forcing axiom is needed to
get the individual endomorphism ring isomorphisms, even when α
has no lift. Represent the images of the finitely many constants
in Aᵒᵖ by sequences. All the k-algebra laws hold cofinitely. Each
nonzero constant has full support, characterized by having no
nonzero annihilating central idempotent, so the maps are injective
cofinitely. Every sequence in the source is a finite sum of
constants times central idempotents. Its image therefore belongs
cofinitely to the coordinate images. Surjectivity of the original
isomorphism forces surjectivity cofinitely by choosing missing
values. This proves the ZFC cancellation assertion, even with
a varying target Bₙ required to be connected at each index.

## 5. A back-and-forth fixing all bounded families

Encode each small skeletal category by a countable first-order
structure with object and arrow sorts, endpoints, identity,
composition, addition and scalar operations, using graphs for
partial operations. For a formula on sequences of parameters
use the **Boolean value** given by the set of indices at which
the coordinate formula holds, modulo Fin. This does not require
Łoś's theorem for the cofinite filter.

Suppose two such sequences of structures agree on the Boolean
values of sentences. Partial sort-preserving bijections of
sequences modulo eventual equality preserving all Boolean values
on countably many parameters admit extension by any one sequence
on either side. Indeed enumerate all formulas in the new variable
with old parameters. For the first m formulas, each of the finitely
many possible truth patterns is realized at the target whenever
it is realized at the source, except on a finite set. Apply the
hypothesis to the existential closure in the new variable of each
pattern. At index n realize the required pattern for the largest
m≤n possible. This m tends to infinity. Equality formulas give
a partial bijection. The same argument goes backwards.

Under CH enumerate both sorts on both sides in ℵ₁ steps. Alternate
extensions in both directions, taking unions at limits. The resulting
bijection gives a k-linear equivalence of the indicated categories.
Indeed arrows whose endpoints are only eventually the specified
objects may be filled at exceptional indices by zero maps, and
the operation graphs hold cofinitely exactly when the corresponding
operations hold in the quotient. Using object sequences modulo
eventual equality gives a skeleton since the factors are skeletal.

In the constant case start by fixing all constant objects and arrows.
At every step one can branch in two ways. For example use only free
modules of positive finite rank for the new object. At coordinate n
pick two distinct ranks giving identical answers to the first n
formulas with the current parameters. There are infinitely many
ranks and finitely many patterns. Thus the two sequences are distinct
and have identical Boolean values over the domain, and neither was
already present by the equality tests. Extend temporarily by both,
then use either of the two images for the first sequence, keeping
only this one assignment. The branches differ on isomorphism
classes. Interleave the ordinary back-and-forth on each branch.
Infinite representation type permits instead using an infinite
list of distinct indecomposables. This gives 2^𝔠 different actions.
Over a finite field every bounded family and every arrow between
two bounded families is a finite pasting of constants. Agreement
on every S is preserved, so they are all fixed. In particular
these examples fix the action on End(G). A coordinate equivalence
with that property is already trivial in ZFC, by (1)'s definition
of a trivial reindexing, faithfulness of the action of cofinite
bijections on P(ℕ)/Fin, and the finite constant calculation in §4.
Indeed an infinite set of moved indices admits an infinite subset
disjoint from its image by greedy choice. With reindexing removed,
a chosen G≅F(G) intertwines the coordinate actions on all the
finitely many constant endomorphisms cofinitely, so ordinary
Morita theory gives the required natural isomorphisms.

## 6. Disjoint sequences of uniserial algebras

Enumerate the sentences in the language of §5, using a fixed
matrix coding of a skeleton for mod k[t]/(tⁿ), n≥1. Starting with
all positive integers retain successively an infinite subset on
which the next sentence has constant truth value, preferring
the true side when both are infinite. Choose the least remaining
index above the preceding choice at each step. Split the increasing
diagonal into its even and odd positions. All these choices can
be made in the ground universe. Satisfaction in each fixed countable
structure and the entire selection are preserved by forcing (use
induction on formulas and on the stages of selection).

The two sequences agree eventually on each sentence, so §5 applies
under CH. No two algebras at different indices are Morita equivalent,
as their centers already have different dimensions. Thus §4 rules
out an equivalence under the indicated forcing axioms.
