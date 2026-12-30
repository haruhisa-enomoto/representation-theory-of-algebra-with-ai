# Chains of Gabriel–Roiter prefixes and a critical pure-injective

Date: 2026-12-22T18:21:29+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent for the deductions below. No independent audit or owner check.

In the [Gabriel–Roiter filtration paper](https://arxiv.org/abs/1112.0799v1)
Krause and Prest ask whether every Gabriel–Roiter measure
of a module over an artin algebra is realized by some
indecomposable pure-injective (arxiv-source.tex lines
483–487). We obtain a positive answer for finite fields
and for algebraically closed fields of infinite transcendence
degree over the prime field, in particular for ℂ. The proof
also gives a critical module and an indecomposable union
of a countable chain. We make no assertion of full scope.

Use composition length. Order subsets of the positive integers
by placing the one **containing** the first difference higher.
The measure μ(X) is the supremum of the sets of lengths in
finite chains of finite-length indecomposable submodules of X.
Use [Gabriel's main property](https://arxiv.org/abs/1107.2631v1),
as given by Krause, arxiv-source.tex lines 666–701.
For a finite indecomposable embedding in a finite sum the
measure is at most the largest summand measure, with the
embedding split in case of equality. We justify splitting
of the given embedding below.

## The element in the first simple

Let I={d₁<d₂<⋯} be infinite. Suppose there is a chain

    X₁ ⊂ X₂ ⊂ ⋯

of finite indecomposables of lengths dᵢ with measures the
corresponding prefixes Iᵢ. Thus d₁=1. Write X for its
union, of measure I, and take a nonzero x in X₁.

**Every map from X or one of the Xᵢ to any Y of measure
at most I that is nonzero on x is monic.** Thus X is
indecomposable. It embeds in a critical indecomposable
pure-injective J with the same finite submodules up to
finite sums, and μ(J)=I. One may take J in **every**
definable subcategory whose finite submodules up to sums
are exactly those of X.

Here and below sub Y denotes the finite modules embedding
in finite sums of copies of Y. The elementary observation
is that an object of measure ≤I of length <d_{i+1} has
measure ≤Iᵢ. Its measure is finite and could exceed Iᵢ
only by an earlier discrepancy or an additional entry.

For clarity, if U is indecomposable of measure J₀ and
embeds into a finite sum of modules each of measure ≤J₀,
this very embedding splits. Decompose the summands into
indecomposables. If none of the components is monic,
their images all have smaller length than U and measure
≤J₀. Their measures are therefore **strictly** smaller
since the largest entry of J₀ is the length of U.
Apply the inequality of the main property to the embedding
into the sum of the images, a contradiction. A monic
component must be an isomorphism as increasing the
indecomposable strictly increases the measure.

The map assertion starts at the simple X₁. If a map
on X_{i+1} nonzero on x is nonmonic, its image has
measure ≤Iᵢ by the observation. The map on Xᵢ is monic
by induction and therefore split into that image. This
splits Xᵢ⊂X_{i+1}, impossible. The assertion passes to
the union. Applying it to a nonzero projection on x gives
indecomposability.

Put C=sub X. Every object of L(C), the class with all
finite submodules in C, has measure ≤I by the main
property and directed unions. By the
[fiber theorem](2026-12-22-082857-least-definable-categories-with-prescribed-finite-submodules.md)
X embeds in a product of critical modules of L(C), all
in the least definable category for C. Project to any
coordinate J where x survives. This is the required
embedding. Thus sub J=C and μ(J)=I. Here critical means
there is a nonzero element of J such that every map
nonzero on that element to the category is a split
monomorphism. In fact the image of x has this property
if we choose a critical J **for the mark x**, by the
following optional refinement.

## A marked critical extension

In the preceding paragraph it suffices to have an
embedding into some indecomposable pure-injective.
We prove the stronger marked assertion. More generally
suppose X in L(C) has 0≠x such that every map X→L(C)
nonzero on x is monic. Enlarge X in L(C) preserving
this property to obtain a maximal such extension.

Here are size and existence details. Every such extension
embeds in one critical module by using the same product
argument and projecting where x survives. The critical
types form a set, since they are indecomposable
pure-injectives, and thus there is a uniform cardinal
bound. Equivalently each is a summand of the pure-injective
envelope of a small pure submodule containing its own
critical element, by extending the inclusion into that
envelope and using the element test. For this last bound
one can simply take the submodule of size at most
max(|A|,ℵ₀) given by the usual successive finite equation
construction. To see the extension, purity extends the
map from the small pure submodule to its envelope across
the critical module. Directed unions preserve the property,
so iterating proper extensions would violate the bound.
Let J be maximal. Given any map J→Y in L(C) nonzero
on x, embed its source by this map and take a quotient
of Y maximal in kernel among quotients lying in L(C)
in which x survives. Such a quotient exists since
directed colimits stay in L(C). Its map from J is still
monic. By maximality of kernel the quotient has the
element property, so it equals the embedded J by maximality
of extension. This splits the original map. The fiber
theorem gives criticality, pure-injectivity and membership
in the least definable category for C.

## Obtaining a chain

Let I=μ(Z) for an arbitrary module. A nonzero finite I
is attained by a finite indecomposable submodule by the
definition of supremum, because if the last
entry is d the upper bound for sets smaller than I is
(I∖{d})∪{d+1,d+2,…}, which is still strictly smaller.
The zero module gives the empty set, excluded when asking
for a nonzero indecomposable realization.

For infinite I and every n there is a finite chain in
Z realizing its first n entries. Indeed the corresponding
prefix is strictly smaller than I, and any set between
the prefix and I starts with that prefix. The measure
of each indecomposable along the chain is exactly the
indicated prefix by the upper bound and its length.

* If only finitely many types can occur at each prefix
  in these chains, the tree of finite lists of such types
  has an infinite branch by finite branching. Choose
  arbitrary embeddings along it. This covers finite fields
  and any Z for which sub Z has only finitely many
  indecomposables at each length. Here sub X⊆sub Z,
  and the marked extension can even be constructed in
  L(sub Z), since the same map assertion holds there.
  It then lies in every definable category with these
  prescribed finite submodules, in particular in Def Z.
* Suppose A finite-dimensional over an algebraically
  closed k of infinite transcendence degree. By finite
  branching choose consistent **dimension lists** over k,
  allowing the modules to vary. At each finite stage the
  conditions on matrices for the module actions, inclusions,
  indecomposability and the indicated measures are first
  order in the field. Indeed indecomposability excludes
  nontrivial idempotents. Length and all possible measures
  are tested using flags in the bounded vector dimensions,
  or by asking for matrices of embeddings of modules and
  testing simplicity or indecomposability. The conditions
  use just the finite list of structure constants. Compactness
  gives a solution over an elementary extension. The field
  generated by the entries and the structure constants has
  at most countable transcendence degree and embeds into k
  over the field of structure constants, which has finite
  transcendence degree. The same formulas still hold by
  quantifier elimination for algebraically closed fields.
  This gives the required chain over k. No claim of
  membership in Def Z is needed in this argument.

This proves the stated realization for every nonempty
measure. The same reasoning with the main property replaced
by monicity of maps works for monobricks.
