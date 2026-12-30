# The global lattice property of a reflexive class

Date: 2026-09-24T21:01:32+09:00
Agent: /root
Status: proved/agent; classical approximation inputs checked separately

## The global question

The owner clarifies that the target is a condition on an algebra or category
ensuring that its entire representative poset is a lattice. The previous
pairwise intersection criterion is not an intrinsic classification of these
algebras or categories.

Categories and representatives use the Hom-finite k-linear Krull–Schmidt
conventions of the [preceding note](2026-09-24-203925-criteria-for-joins-and-meets.md).
P(E) is the poset of compatible embedded representatives in a fixed
completion E=ref_fp C, including infinite representatives. The results here
are:

1. For finite-dimensional B, P(mod B) is a lattice exactly when B is
   representation-finite, over any field.
2. If E is two-sided coherent, has left and right almost split morphisms
   at every indecomposable, and has a least representative L, then P(E)
   is a lattice exactly when every additive summand-closed intermediate
   category L⊆U⊆E represents E. In that case P(E) is the complete Boolean
   lattice on ind E\ind L.
3. Infinite Hom-finite KS completions can have a nontrivial complete
   Boolean representative lattice. Bounded complexes of finite-dimensional
   vector spaces give an example with P(E)≅2^ℤ.

For a general finite-dimensional A whose ref A is not known to be a module
category, necessity of finite reflexive type is not proved here. The general
Hom-finite global classification is also not established.

## A decomposition lemma using almost split morphisms

Let E be Hom-finite, additive, idempotent complete and essentially small.
Assume that each indecomposable has both a left and a right almost split
morphism. The zero-domain or zero-codomain cases are allowed. Choose
minimal versions. Form the undirected graph on indecomposable isomorphism
classes with an edge whenever there is an irreducible morphism in either
direction; loops do not affect the construction.

This graph is locally finite. The source of a minimal right almost split
morphism at X lists all possible indecomposable sources of irreducible
morphisms ending at X. The target of its left analogue lists all possible
targets of irreducible morphisms starting at X. Each is a finite direct sum.

**Lemma.** Every full replete additive summand-closed U⊆E can be expressed
as C∩D with C,D functorially finite in E and containing U.

**Proof.** Choose a root in each connected component of the graph. Colour
its vertices by parity of their finite graph distance from the root.
Each distance sphere is finite, since the graph is locally finite. An edge
between vertices of the same colour joins vertices at the same distance:
adjacent distances differ by at most one. Thus each connected component
of either monochromatic induced subgraph is finite.

Set

    C=add(U∪{even-coloured indecomposables}),
    D=add(U∪{odd-coloured indecomposables}).

Krull–Schmidt gives C∩D=U. We prove that C is functorially finite;
the argument for D is identical. Every connected component W of the
graph induced on indecomposables omitted from C is finite.

Fix X∈W, and put M_W=⊕_{Y∈W}Y. The radical of the finite-dimensional
algebra End_E(M_W) is nilpotent; choose N with its Nth power zero.
For each Y∈W, fix a minimal right almost split morphism R_Y→Y and
decompose R_Y into indecomposables. Each summand is either in W or in C:
its component map is irreducible, so an omitted summand must be in the
same omitted graph component W.

Given any T∈C and f:T→X, f is not a retraction, since otherwise X
would be a summand of T. Factor it through R_X→X. Recursively factor
each resulting map from T into an omitted summand through the chosen
right almost split morphism there. Stop a branch when its intermediate
object belongs to C. Any remaining branch with N morphisms wholly
between objects of W is zero by radical nilpotence. There are finitely
many branches up to this depth, since every chosen middle object is a
finite direct sum. The sum of all resulting boundary morphisms C_j→X
is therefore a right C-approximation of X.

The construction depends on X and the fixed almost split morphisms,
not on f or T. Objects of C use identity approximations, and finite
direct sums handle arbitrary objects of E. The left almost split
morphisms give left approximations by the same finite branching argument.
Thus C and D are functorially finite. ∎

The proof does not require the infinite radical of E to vanish. It only
uses nilpotence within each finite omitted component. Almost split
morphisms need not occur in exact sequences for this argument.

## Consequence for coherent completions with a least representative

Assume E is a completion with weak kernels and weak cokernels, has the
almost split morphisms above, and L is its least representative. The
previous note proves, for every L⊆U⊆E,

    U∈P(E) ⇔ U is functorially finite in E.

**Theorem.** P(E) is a lattice if and only if every such U belongs to
P(E). In that case

    P(E)≅2^(ind E\ind L),

with arbitrary unions and intersections, and in particular it is a
complete Boolean lattice.

**Proof.** Suppose P(E) is a lattice and take any intermediate U. The
lemma gives C,D⊇U which are functorially finite and therefore represent
E, since both contain L. Their meet exists. The intersection theorem
forces that meet to be C∩D=U, so U is a representative. The converse
and the Boolean description follow immediately from Krull–Schmidt. ∎

This is a restriction on possible lattice shapes under the stated
hypotheses. The condition involving all U is not by itself an effective
test on an arbitrary input algebra.

Without these hypotheses, any representative poset which is a lattice
is still distributive: indecomposable labels turn binary joins and meets
into unions and intersections. Completeness and Booleanity are not asserted
in that generality.

## Complete classification when E=mod B

Let B be a finite-dimensional algebra over any field, let D_k be vector
space duality and set G=B⊕D_k B. The previous module-category theorem says

    C∈P(mod B) ⇔ C contains add G and is functorially finite.

In particular add G is least. The category mod B has both kinds of almost
split morphisms and is abelian, so the preceding theorem applies.

**Theorem.** The following are equivalent:

1. P(mod B) is a lattice.
2. Every additive summand-closed subcategory containing add G is
   functorially finite.
3. B is representation-finite.

When these conditions hold, P(mod B) is the finite Boolean lattice whose
optional labels are the indecomposables that are neither projective nor
injective.

**Proof.** The preceding theorem gives (1)⇔(2). If (2) holds and X
is any additive summand-closed subcategory, then Y=add(X∪{G}) is
functorially finite. Removing the finitely many indecomposable labels of
G not belonging to X recovers X. Finite deletion preserves covariant
finiteness in mod B, by Auslander–Reiten, Proposition 2.7 in the source
below; its dual preserves contravariant finiteness. Thus every X is
functorially finite. Auslander–Reiten, Proposition 1.2 in the other
source below, implies that B is representation-finite. Conversely,
every additive subcategory of a representation-finite module category is
functorially finite by Hom-finiteness. This proves (3)⇒(2) and the
Boolean description. ∎

If B is representation-infinite, choose a non-functorially-finite X.
The finite-deletion statement implies U=add(X∪{G}) is still not
functorially finite. The decomposition lemma expresses U as the
intersection of two representatives without a meet. The finite
representatives add(G∪F), for finite sets F of indecomposables of U,
form a directed family with union U and no join: a join would have to
lie between U and that same intersection U. Thus failure of upward
closure, failure of directed-union closure, and absence of some directed
joins hold for every representation-infinite B, not only the earlier
Kronecker example.

This applies to every finite-dimensional A with ref A≃mod B for some
finite-dimensional B. In particular, for a self-injective A,

    P(ref A) is a lattice ⇔ A is representation-finite.

For arbitrary A, finite reflexive type remains a sufficient condition
by the earlier finite Boolean classification. The converse outside the
module-category case is not established here.
The representation type of the input A is not the right general condition:
a representation-infinite finite-dimensional hereditary A still satisfies
ref A=proj A, so its completion has finite additive type and its
representative poset is a finite Boolean lattice.

## An infinite connected categorical example with a Boolean lattice

Let E be the abelian category of bounded cochain complexes of
finite-dimensional k-vector spaces, with chain maps. Write S_i for k
concentrated in degree i and D_i for k --1→ k in degrees i,i+1.
Splitting cycles and boundaries over a field shows that the
indecomposables are exactly S_i,D_i, i∈ℤ.

The D_i are precisely the indecomposable projectives and injectives:

    Hom_E(D_i,X)≅X^i,
    Hom_E(X,D_i)≅Hom_k(X^{i+1},k),

and these functors are exact. Evaluation maps give enough projectives
and injectives. Let L=add{D_i : i∈ℤ}. For any T⊆ℤ put

    U_T=add({D_i : i∈ℤ}∪{S_i : i∈T}).

Every U_T is functorially finite. For a fixed indecomposable X only
finitely many indecomposable Y have Hom(Y,X)≠0 or Hom(X,Y)≠0;
finite bases of these spaces therefore give both approximations for any
full additive subcategory. This also handles finite sums.

The proof of the module-category representative criterion applies to any
Hom-finite abelian category with enough projectives and injectives:
a functorially finite subcategory containing them gives finite presentations
of both restricted Hom functors by approximating kernels and cokernels;
the projectives and injectives give full faithfulness on both sides;
and every finitely presented reflexive functor is the kernel of a map
between representables, hence is represented by the corresponding kernel
in the abelian category. Necessity of containing the projectives and
injectives follows from the same splitting argument as before.

Apply this proof to E and U_T. Restricted Yoneda gives E≃ref_fp U_T
for every T, including T=∅. Conversely every compatible representative
contains all D_i, so must be some U_T. Consequently

    P(E)≅2^ℤ,       least representative L.

This completion has infinitely many indecomposables and its additive
category is connected: the nonzero maps S_{i+1}→D_i→S_i connect all
its indecomposable labels. Thus the example is not dependent on splitting
E as an orthogonal sum of finite categories. Its least representative
has infinitely many indecomposables, so this class has no finite-dimensional
algebra representative by claim 81.

## Classical inputs and source checks

1. Maurice Auslander and Idun Reiten, *Applications of Contravariantly
   Finite Subcategories*, Advances in Mathematics 86 (1991), 111–152,
   DOI [10.1016/0001-8708(91)90037-8](https://doi.org/10.1016/0001-8708(91)90037-8).
   Proposition 1.2, printed p. 114, gives representation-finiteness iff
   every subcategory is covariantly finite, equivalently contravariantly
   finite, for artin algebras. The hypothesis and all three conditions
   were visually checked on physical page 4 of the original.
   Local derivative:
   `references/derived/text/auslander-reiten-applications-contravariantly-finite-1991.txt`,
   lines 429–464. Source original:
   `[local literature archive: an/auslander-reiten/applications-of-contravariantly-finite-subcategories.pdf]`.
2. Maurice Auslander and Idun Reiten, *Homologically finite subcategories*,
   in *Representations of Algebras and Related Topics*, LMS Lecture Note
   Series 168 (1992), 1–42. The local preprint has 43 pages; its Proposition
   2.7 on p. 15 proves preservation of covariant finiteness under finite
   deletion, and Proposition 2.8 on p. 16 records almost split morphisms
   in covariantly finite subcategories. Both pages were visually checked;
   the opposite statements give the contravariant versions. These are
   locators in the preprint, not assertions about published pagination.
   Local original:
   `references/items/papers/benson-auslander-reiten-homologically-finite-subcategories/original/homologically-finite-subcategories.pdf`.
   Text derivative:
   `references/derived/text/benson-auslander-reiten-homologically-finite-subcategories.txt`,
   lines 491–513. The published chapter identity was checked against
   the [publisher contents](https://www.cambridge.org/core/books/representations-of-algebras-and-related-topics/A2A8F7138681D4154B28C720718CF1A6).

Page images produced using the repository renderer are
`references/derived/pages/applications-of-contravariantly-finite-subcategories_p4.png`
and `references/derived/pages/homologically-finite-subcategories_p15.png`,
`references/derived/pages/homologically-finite-subcategories_p16.png`.
No source originals were modified and no computation or data output was
used. The graph decomposition and resulting lattice theorems are agent
deductions; no publication-novelty claim is made.

## Canonical implications

Claim 94 is strengthened from one explicit module-category counterexample
to the exact global representation-finiteness criterion. Claim 95 records
the general Booleanity theorem under coherence, almost split morphisms
and existence of a least representative, together with the infinite
connected positive example. The ledger records the owner's corrected
global scope and the remaining unrestricted boundary.
