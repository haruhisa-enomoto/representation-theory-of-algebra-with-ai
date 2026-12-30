# String closure, overlap extensions, and a two-summand recognition test

Date: 2026-10-02T21:42:28+09:00
Agent: /root
Status: proved/agent for the deductions and explicit examples; identified literature inputs below. Not independently audited or owner-checked.

## Question and conventions

The owner requested a bounded investigation of direct string-combinatorial
recognition of extension-closed subcategories for representation-finite
string, gentle, and special biserial algebras, including the relationship
with Chan–Demonet's work.

Subcategories are full, additive, isomorphism- and summand-closed. A set S
of strings is taken modulo inversion, and C(S)=add{M(s):s∈S}.
Use right modules, equivalently quiver representations with maps in the
arrow direction, and write words in traversal order in the explicit
examples. Except where stated otherwise, k is algebraically closed and
A=kQ/I is finite-dimensional. The source formulas use their own word
orders; the construction below is invariant under reversing that notation.

Three conclusions should be separated:

1. Closure under arrow concatenation alone is insufficient, already for
   linearly oriented A₃.
2. For gentle trees, closure under arrow extensions and every summand of
   admissible overlap extensions is equivalent to extension closure.
3. For every representation-finite string algebra there is a complete
   finite test using dimension vectors and graph-map counts, considering
   only candidate middles with one or two indecomposable summands.

Conclusion 3 does not settle whether the two local moves in conclusion 2
are sufficient for all representation-finite gentle algebras.

## 1. Arrow concatenation is too weak

Let A=k(1→2→3), and let I[i,j] be the interval representation with k at
vertices i,…,j, identity maps between them, and zero elsewhere. Put

    S={I[1,2], I[2,3]}.

No two strings in S, allowing repetition and inversion, can be joined by
an extra arrow to form a string: both have one letter, a concatenation
would have three, and every string for this quiver has at most two.
Thus S is closed under the concatenation rule.

Nevertheless there is a nonsplit exact sequence

    0 → I[2,3] → I[1,3] ⊕ I[2,2] → I[1,2] → 0.

At vertex 2 the injection is x↦(x,x) and the projection is
(x,y)↦x−y; at vertex 3 the injection is the identity, and at vertex 1
the projection is the identity. These maps commute with the arrows and
are exact at each vertex. The middle has a nonzero map along the length-two
path, whereas I[1,2]⊕I[2,3] has zero map there, so it is nonsplit.
Both middle summands are missing from C(S). This argument works over every
field and is a direct mathematical counterexample, not a computational one.

The missing operation is overlap exchange: the two intervals overlap at
vertex 2, and the exchange produces their union and their intersection.

## 2. The two local gentle operations

An arrow extension joins two strings across one arrow when the resulting
word is a valid string. Its middle is that single string module.

An overlap extension uses two occurrences of a common substring, with the
factor/submodule boundary orientations required by the extension formula.
Exchanging the two outer portions gives two middle strings. Require both
middle strings to belong to S, with all orientations and all occurrences
considered. Arbitrary substring overlap is not enough: the boundary
conditions matter, and an overlap of length zero also has relation
conditions. A length-zero string is a simple module, not the zero module.

Çanakçı–Pauksztello–Schroll prove that these arrow and overlap extensions
form a k-basis of Ext¹ between string modules over a gentle algebra.
Brüstle–Douville–Mousavand–Thomas–Yıldırım give another proof and work
over an arbitrary field. This is a statement about a basis of extension
classes, not a classification of middle objects of every linear combination.

### Local criterion for gentle trees

Assume the underlying undirected graph of Q is a tree and A is gentle.
Then C(S) is extension-closed if and only if S is closed under both local
operations above.

Proof. Necessity follows from the displayed local exact sequences and
summand closure. For sufficiency, Dequêne–Schoonheere's gentle-tree result
gives dim Ext¹(U,V)≤1 for every pair of indecomposables U,V. If the space
is nonzero, its arrow or overlap basis has one member. Every nonsplit
extension is a nonzero scalar multiple of that member and has isomorphic
middle object, by changing an endpoint by a scalar automorphism. Local
closure therefore contains the middle of every extension between
indecomposables in C(S). The thread's binary detection theorem, Claim 4,
then gives closure under arbitrary extensions. The split case is automatic.

The same argument applies to an individual support S in any gentle algebra
if Ext¹(U,V) has dimension at most one for all ordered pairs of its selected
string modules. Thus the one-dimensional condition can be checked on S
rather than imposed on the whole algebra. This is sufficient, not claimed
necessary.

For a gentle tree, listing the finitely many strings, making the two local
rules, and taking closed subsets gives all extension-closed additive
subcategories. Repeated application gives the closure of a given support.

For linearly oriented Aₙ this becomes an especially simple interval rule:
whenever I[i,j] and I[p,q] are selected and

    i < p ≤ j+1 ≤ q,

include I[i,q] and also I[p,j] if p≤j. When p=j+1 only the union interval
occurs. These are all nonsplit indecomposable-endpoint extensions, since
the projective resolution of I[i,j] is 0→P_(j+1)→P_i→I[i,j]→0 (with
P_(n+1)=0). Applying Hom(−,I[p,q]) gives precisely this nonvanishing
condition and dimension one; the middle is I[i,q]⊕I[p,j], with the empty
interval omitted. Thus the rule is exact over every field. In particular,
overlapping intervals require both union and intersection, whereas adjacent
intervals require their union.

### Why representation finiteness alone does not give that proof

Consider a loop a:1→1, an arrow b:1→2, and the relation a²=0. This is a
gentle algebra. Up to inversion its strings are

    e₁, e₂, a, b, ab, a⁻¹b, b⁻¹ab.

To see completeness, a string can cross b at most twice; between two
crossings it must traverse a or a⁻¹ exactly once, and it cannot continue
after returning to the leaf 2. Without b it uses a at most once.
There are no bands, so this is representation-finite.

Let U=M(a), of dimension vector (2,0). Its projective cover P₁ has
dimension vector (2,2), with kernel S₂²: a basis of P₁ consists of
e₁,a,b,ab and the kernel is spanned by b,ab. Since Hom(P₁,S₂)=0,
applying Hom(−,S₂) yields

    Ext¹(U,S₂) ≅ Hom(S₂²,S₂) ≅ k².

Thus the gentle-tree one-dimensional argument genuinely needs an extra
hypothesis. This is not a counterexample to sufficiency of the two moves
in the representation-finite gentle case. A disposable QPA probe suggested
this example; the complete argument above is the durable evidence.

## 3. An exact test for every representation-finite string algebra

List its indecomposable strings as X₁,…,Xₙ. Let d_X be the dimension
vector of X and put h_X(T)=dim_k Hom(T,X), for all indecomposable T.
Compute these integers by counting the admissible graph maps: choose a
factor-string occurrence in T and an isomorphic submodule-string occurrence
in X, identifying a string with its inverse in the standard convention.
These maps form the Crawley-Boevey basis. Occurrences, not just common
unlabelled substrings, must be counted.

For each unordered pair U,V, allowing U=V, consider only candidates

    E=X, or E=X⊕Y,

where X,Y range through the list and X=Y is allowed. Retain precisely
the candidates satisfying

    d_E = d_U + d_V,
    h_E(T) ≤ h_U(T)+h_V(T) for every indecomposable T.

Make the implication {U,V}→ind(E) for every retained candidate.

**Theorem.** These implications present exactly the extension-and-summand
closure operator. In particular C(S) is extension-closed if and only if
every retained candidate for a pair U,V∈S has all its summands in S.

Proof of validity. Equal dimension vectors give equal ordinary K₀ class.
The Hom-order argument in Claim 4 says that every extension- and
summand-closed subcategory containing U⊕V contains E whenever the stated
inequalities hold. Thus every rule is valid. It does not have to represent
one short exact sequence with endpoints U,V.

Proof of completeness. Suárez-Álvarez proves that every middle of an
extension between indecomposables over a representation-finite string
algebra has at most two indecomposable summands, counted with multiplicity.
Every actual middle therefore occurs among our candidate forms; Hom
exactness shows that it passes the tests. A support satisfying all rules
contains all middles with indecomposable endpoints, and Claim 4 gives
extension closure.

In fact the unrestricted candidate set in Claim 4 already has this
two-summand bound. Here is the mesh argument, which also explains the
special simplification. For any admitted E set δ=h_U+h_V−h_E. Then
δ≥0 and δ(P)=0 at projectives. In split Grothendieck coordinates,

    [U]+[V]−[E] = Σ_(T nonprojective) δ(T)([τT]+[T]−[E_T]).

Let ν count indecomposable summands with multiplicity. Every AR middle
E_T of a string algebra has ν(E_T)≤2, so

    2−ν(E) = Σ_T δ(T)(2−ν(E_T)) ≥ 0.

This is the counting mechanism in Suárez-Álvarez's proof, applied directly
to the finite Hom-mesh identity used in this repository.

There are n+n(n+1)/2 candidates per pair. Once the strings, dimension
vectors and Hom table are supplied, building all rules uses O(n⁵) integer
coordinate comparisons: O(n²) endpoint pairs, O(n²) candidate middles,
and O(n) Hom/projective coordinates. This is a bound in the size of the
listed indecomposable catalog, not in the size of the bound quiver. It
excludes preprocessing of the strings/Hom table and is not a bit-complexity
claim. There can still be exponentially many closed supports to enumerate.

This is a specialization and deduction from existing theorems, not a claim
of literature novelty or an implemented new enumerator. It replaces the
unbounded-in-summand-count multiplicity search of the general algorithm
with comparisons involving at most four strings U,V,X,Y.

## 4. Literature checked and scope

The local catalog was searched before public discovery. These locators refer
to the unmodified, versioned TeX sources under references/items/arxiv/.

- **Chan–Demonet**, *Classifying torsion classes of gentle algebras*,
  [arXiv:2009.10266v1](https://arxiv.org/abs/2009.10266v1).
  `source/gentleTorLattice_arxiv.tex:1582–1597` defines string extension
  by arrow concatenation and a torsion set by factors **and** extensions;
  `2701–2708` gives the complete lattice classification of torsion classes
  by parametrized maximal non-crossing strings. This matches the owner's
  recollection. It does not assert the desired equivalence after dropping
  factor closure. Bands and their parameters matter in the infinite case.
- **Garver–McConville–Mousavand**, *A categorification of biclosed sets of
  strings*, [arXiv:1808.10346v1](https://arxiv.org/abs/1808.10346v1).
  `source/main.tex:683–703` distinguishes weak extension closure (all
  three terms indecomposable) from ordinary extension closure, and defines
  combinatorial closed sets by concatenation. The biclosed-set terminology
  must not be read as a theorem about all extension-closed subcategories.
- **Çanakçı–Pauksztello–Schroll**, *On extensions for gentle algebras*,
  [arXiv:1707.06934v3](https://arxiv.org/abs/1707.06934v3).
  `source/arxiv-source.tex:275–283` states the field hypothesis and basis
  theorem; `1480–1505` gives arrow/overlap formulas and boundary conditions,
  including the length-zero overlap correction. The general basis theorem
  is used only as a basis theorem.
- **Brüstle–Douville–Mousavand–Thomas–Yıldırım**, *On the combinatorics of
  gentle algebras*, [arXiv:1707.07665v2](https://arxiv.org/abs/1707.07665v2).
  `source/arxiv-source.tex:205` permits any field; `617–632` states the
  graph-map basis in string-algebra scope; `1915–1947` constructs and states
  the arrow/two-sided-overlap Ext basis in gentle scope. We do not extend
  its Ext basis theorem to arbitrary string algebras.
- **Dequêne–Schoonheere**, *Resolving subcategories for gentle algebras I:
  Monogeneous resolving subcategories for gentle trees*,
  [arXiv:2502.20994v3](https://arxiv.org/abs/2502.20994v3).
  `source/TreePart1_2.tex:74–116` gives the Hom and Ext bounds for gentle
  trees and the resulting arrow/overlap description. The nonsplit-sequence
  assertion there is used for indecomposable endpoints, as indicated by
  the surrounding text; it is not used for arbitrary decomposable endpoints.
  We combine this with this thread's binary theorem. Their principal subject
  is resolving subcategories, with additional projective/kernel conditions.
- **Suárez-Álvarez**, *A simple homological characterization of string
  algebras of finite representation type*,
  [arXiv:2105.02948v1](https://arxiv.org/abs/2105.02948v1).
  `source/arxiv-source.tex:202–238` states algebraically closed scope,
  Theorems A/B; `623–710` gives summand-count monotonicity and Corollary 4.
  The catalog currently displays an unrelated Bongartz DOI for this item;
  use the verified arXiv identity, not that extracted DOI. The proof and
  statement, not merely the abstract, were read for the application above.

These are targeted source/statement checks, not independent audits of the
papers in their entirety. No exhaustive literature search or novelty claim
is made.

## 5. Remaining boundaries

For arbitrary representation-finite gentle algebras, it remains unresolved
in this investigation whether repeated arrow/overlap closure alone always
equals categorical extension-and-summand closure. The exact missing step
is to show that middles of arbitrary linear combinations of elementary
extensions add no new summand beyond the iterated local closure. The
two-summand graph-map criterion is an exact comparison test for this question,
not a proof that the two systems coincide.

For general string algebras, retain the relation-dependent distinctions:
the gentle Ext basis theorem is not automatically available, whereas the
graph-map Hom theorem and the finite-type two-summand bound are available.

For special biserial algebras that are not string algebras, non-string
indecomposable projective-injective modules must also be accounted for.
Moreover the universal two-summand bound cannot simply be transferred:
Suárez-Álvarez's finite-type characterization identifies that property with
being a string algebra. No general local criterion for the non-string
special biserial case was established here.

## Canonical implications

Add the local gentle-tree criterion and the two-summand graph-map criterion
as independently useful recognition results. Preserve the general AR
algorithm, CE results, and prescribed-middle problem in their existing
scopes. Record the new bounded owner question without starting a campaign.
