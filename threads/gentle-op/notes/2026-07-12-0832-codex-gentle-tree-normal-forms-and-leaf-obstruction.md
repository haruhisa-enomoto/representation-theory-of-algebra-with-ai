Date: 2026-07-12 08:32 JST
Agent: codex
Type: handoff

# Gentle-tree normal forms and the limits of leaf reduction

## Outcome

There is a precise named class sitting naturally inside the campaign:

```text
gentle tree algebras
 = iterated/repeatedly tilted algebras of type A_n
 < representation-directed gentle algebras
 < representation-finite gentle algebras.
```

The first equality is a theorem of Assem--Happel, in the modern gentle-tree
language recorded by Qiu.  Here **tree means that the underlying undirected
ordinary quiver is a tree**; it does not mean that the quiver is a line of
Dynkin shape `A_n`.  Thus this is a named and reasonably broad class, not a
single quiver-shape laboratory.

Two standard inductive structures exist in the literature:

1. Assem--Happel start at a leaf/simple sink, move to the nearest zero
   relation, and perform reflections followed by a separating tilt that
   removes exactly one zero relation.
2. Qiu deletes a sink leaf inside an induction proving connectivity of graded
   gentle trees under simple-heart mutation.

Neither is a leaf recurrence for quotient-closed subcategories.  This failure
is concrete already on three vertices: the radical-square-zero line and the
hereditary line are iterated tilted of the same type, but their quotient-closed
rank polynomials are respectively

```text
[3]^2[2] = 1+3q+5q^2+5q^3+3q^4+q^5

[4][3][2] = 1+3q+5q^2+6q^3+5q^4+3q^5+q^6.
```

Moreover, neither the two-colour normal form for gentle trees nor the
no-double-zero normal form for the smaller class of tilted `A_n` algebras
isolates the crossings.  Explicit gentle-tree examples below have adjacent
crossings; an explicit **tilted** `A_n` example has two crossings coupled
through a source-turn string.

The literature therefore supplies useful coordinates, but not the required
`(Z,K)` assembly theorem.  A viable new theorem would have to be a genuine
one-point-extension boundary formula for quotient-closed systems, retaining
the attaching string's full boundary response.

## 1. Exact class and exact normal forms

Let `A=kQ/I` be gentle.  Qiu records the standard definition: `A` is a
**gentle tree algebra** when `Q`, regarded as an undirected graph, is a tree.
He then states

```text
A is iterated tilted of type A_n  <=>  (Q,I) is a gentle tree.
```

The precise local normal form is a two-colouring of the arrows such that each
vertex has at most one incoming and at most one outgoing arrow of each colour.
After choosing one of the two complementary colour conventions, `I` is
generated either by all monochromatic length-two paths or by all alternating
length-two paths.  The colouring is unique up to swapping the colours.

Primary local source:

- Yu Qiu, *Ext-quivers of hearts of A-type and the orientation of
  associahedron*, arXiv:1202.6325v2, published in J. Algebra 393 (2013),
  60--70.  The definition and iterated-tilted equivalence are in
  `references/items/arxiv/1202.6325v2/source/Associahedron.tex:306-339`; the
  two-colour characterization is at `:341-379`.

The original Assem--Happel theorem gives the same local conditions before the
term gentle tree was standard: the graph is a tree, every relation has length
two, vertices have degree at most four, and the degree-three/four incidences
have the gentle zero-relation pattern.  Their paper works with finite-
dimensional right modules over an arbitrary field.

- Ibrahim Assem and Dieter Happel, *Generalized tilted algebras of type
  A_n*, Comm. Algebra 9 (1981), no. 20, 2101--2125.  Bibliographic identity
  and conventions are in
  `references/derived/text/assem-happel-generalized-tilted-algebras-type-An.txt:1-11`;
  the classification is stated at `:40-112` and restated at `:913-951`.

Two useful consequences are exact.

- Every gentle tree is representation-finite and representation-directed.
  Besides the original Auslander--Reiten description, this follows by
  combining Qiu's equivalence with Fu's explicit observation that an algebra
  derived equivalent to a representation-finite hereditary algebra is
  representation-directed.  Fu defines the term and states the implication
  at
  `references/items/arxiv/1404.4260v3/source/cvectoroftautilting.tex:579-593`
  (Changjian Fu, *c-vectors via tau-tilting theory*, J. Algebra 473 (2017),
  194--220).  Assem's original type-`A_n` paper also states that the
  Auslander--Reiten graph of an iterated tilted `A_n` algebra has no oriented
  cycles at
  `references/derived/text/assem-tilted-algebras-type-An.txt:228-252`.
- In the recent surface treatment, indecomposable modules over a gentle tree
  are characterized by their vertex supports and every Hom-space between
  indecomposables has dimension at most one.  See Benjamin Dequene and
  Michael Schoonheere, *Resolving subcategories for gentle algebras III*,
  arXiv:2606.21424v1,
  `references/items/arxiv/2606.21424v1/source/Setting.tex:664-667`.

The second point removes self-overlap and multiplicity difficulties from the
maximal-string inverse limit of the 08:10 note.  It does not remove the
multi-string peak-cover rules.

## 2. What the standard leaf inductions actually do

### 2.1 Assem--Happel relation removal

For a gentle tree satisfying their local conditions, Assem--Happel choose,
up to passage to the opposite, a simple sink `i_0` (a leaf), take the shortest
undirected path from `i_0` to the midpoint of a zero relation, and use
reflection functors to put that path in standard orientation.  They then
construct a separating tilting module `T` such that

```text
End(T) again satisfies the gentle-tree conditions
and has exactly one fewer zero relation.
```

The selection of the leaf/path and the four asserted properties of `T` are
at
`references/derived/text/assem-happel-generalized-tilted-algebras-type-An.txt:953-1008`;
the induction to a relation-free `A_n` algebra is at `:1012-1014`; exact
removal of one relation is checked at `:1215-1228`.

This keeps the number of vertices fixed.  It is a tilting-series reduction,
not deletion of the leaf algebra and not a decomposition of `mod A` into two
independent module categories.

### 2.2 Qiu's sink-leaf mutation induction

Qiu proves that graded gentle trees with `n` vertices are connected under
forward/backward mutation.  In the induction he chooses a sink leaf `V`,
deletes it to obtain a subtree `G'`, raises the degree on the connecting edge
by mutations at `V`, performs the induction on `G'` without changing it, and
then mutates `V` back.  The exact argument is at
`references/items/arxiv/1202.6325v2/source/Associahedron.tex:496-520`.

Again, deletion appears only inside a proof about mutation of hearts.  The
algebra before and after mutation has `n` vertices.  No statement identifies
their quotient-closed subcategories or their rank polynomials.

### 2.3 Literal leaf deletion

There is also an elementary algebra decomposition.  If `ell` is a leaf and
`e=e_ell`, then

```text
B=(1-e)A(1-e)
```

is again a gentle tree algebra, and `A` is a triangular one-point extension
or coextension of `B`.  The attaching `B`-module is the string followed from
the unique incident arrow along its unique permitted continuation.  It need
not be simple; it can run through an arbitrarily long permitted thread.

Thus an `A`-module is not merely a `B`-module plus a Boolean choice at the
leaf.  It contains a vector space at the new vertex and a structure map
against the attaching string.  Quotients of direct sums can mix these maps.
The ordinary recollement/one-point-extension formalism therefore does not,
by itself, close on the two scalars `(Z,K)`.

I searched the primary gentle-tree literature, including the 1981/1982
classification papers and the 2025--2026 resolving-subcategory trilogy.  The
latter gives a global surface/poset algorithm for resolving closure, not a
leaf decomposition; its overview is at
`references/items/arxiv/2509.10120v1/source/Intro.tex:12-28`.  I found no
published leaf formula for quotient-closed additive subcategories, nor a
formula transporting their rank polynomial through a one-point extension.

## 3. Tilting reduction does not transport the campaign invariant

Take

```text
A_0 = k(1 --a--> 2 --b--> 3)/(ab),
A_1 = k(1 --a--> 2 --b--> 3).
```

Both are gentle trees, hence both are iterated tilted of type `A_3`.  Their
quotient-closed profiles differ by a hand calculation valid over every
field.

For `A_0`, the indecomposables are the three simples and the two arrow
modules.  Each arrow module forces its simple top, and no other rule occurs:
all indecomposables have one-dimensional simple top, so if a sum maps onto
one of them then one component already hits the top and is surjective by
Nakayama.  Hence

```text
R_Q(A_0;q)=(1+q+q^2)^2(1+q)=[3]^2[2]
          =1+3q+5q^2+5q^3+3q^4+q^5.
```

For `A_1`, the six interval modules split, for quotient closure, into a
three-element quotient chain, a two-element quotient chain, and one isolated
simple.  The same simple-top argument rules out hidden direct-sum premises.
Thus

```text
R_Q(A_1;q)=[4][3][2]
          =1+3q+5q^2+6q^3+5q^4+3q^5+q^6.
```

This is the smallest exact obstruction to using either Assem--Happel's
relation-erasing tilts or Qiu's mutations as a rank-preserving transfer.  It
also agrees with the independent finite-field calculation already stored in
`data/op-invariance/defect_window_probe_v1.json:107-226`, but the proof above
does not depend on that computation or on the field.

## 4. The normal forms do not isolate crossings

### 4.1 Adjacent crossings occur in gentle trees

Consider the tree

```text
x --a--> v <--b-- y
          |c       |e
          v        v
          p        w <--d-- t
                   |g     |h
                   v      v
                   r      s
```

where the vertical/diagonal display means `c:v->p`, `e:v->w`, `g:w->r`,
and `h:w->s`.  Impose

```text
ac=0,  be=0,  eh=0,  dg=0,
```

and no other relations.  The live flows are `ae,bc` at `v` and `eg,dh` at
`w`.  This satisfies the gentle axioms and its undirected quiver is a tree,
so it is a gentle tree algebra.  The degree-four crossing vertices `v,w` are
adjacent.  In Qiu's colour convention one may colour `a,c,d,g` red and
`b,e,h` blue (with the evident completion), so the published two-colour
normal form visibly allows the example.

It has the double-zero `beh`, so it need not be a one-step tilted algebra.
It is nevertheless in the full named class of iterated tilted `A_n`
algebras.

### 4.2 Even tilted `A_n` does not split into isolated crossings

The one-step tilted subclass has another exact characterization.  A gentle
tree is tilted of type `A` precisely when it has no **double-zero**, namely a
reduced walk joining two zero relations.  The definition and theorem are
recorded in Ibrahim Assem, Thomas Brustle, Gabrielle Charbonneau-Jodoin and
Pierre-Guy Plamondon, *Gentle algebras arising from surface triangulations*,
Algebra & Number Theory 4 (2010), at
`references/derived/text/assem-bruestle-charbonneaujodoin-plamondon-gentle-surface.txt:905-945`.
The original species-theoretic classification is in Assem,
*Tilted algebras of type A_n*, Comm. Algebra 10 (1982), 2121--2139,
`references/derived/text/assem-tilted-algebras-type-An.txt:38-88,327-345`.

No-double-zero separates directly adjacent crossings, but it does not make
the crossing responses independent.  Let

```text
                 x --a--> v <--e-- u --f--> w <--b-- y
                          / \                 / \
                         c   d               g   h
                         |   |               |   |
                         p   q               r   s
```

with `c,d` directed out of `v`, `g,h` directed out of `w`, and relations

```text
ed=0,  ac=0,  fh=0,  bg=0.
```

All four zero relations terminate on leaf arms, so no two can form a
double-zero.  Hence this is tilted of type `A`.  Nevertheless the two
crossings are coupled by the source-turn string `e^{-1}f` through `u`.
Consequently this algebra is not a product or a gluing of two copies of the
isolated `A_{m,n}` crossing whose quotient response can be multiplied
independently.

This is exactly the composition case left open by the 08:16 `(Z,K)` note.

## 5. Broader named classes

### 5.1 Representation-directed gentle is strictly broader

All gentle trees are representation-directed, but the converse fails.  Let

```text
Q: 0 -> 1 -> 2,    0 -> 3 -> 2,
A = kQ/J^2.
```

This is gentle and its undirected quiver is a four-cycle, so it is not a
gentle tree.  Its strings give exactly ten indecomposables: four simples,
four arrow modules, the source-turn projective `P_0`, and the sink-turn
injective `I_2`.  In the usual left-representation drawing, every nonzero
nonisomorphism goes forward through the levels

```text
S_2 -> {M_12,M_32} -> I_2 -> {S_1,S_3}
    -> P_0 -> {M_01,M_03} -> S_0.
```

Thus there is no module cycle.  Vector-space duality reverses this order for
the campaign's right-module convention, so representation-directedness is
unchanged.  This gives a direct strictness witness without invoking a
classification of all representation-directed gentle algebras.

I found no primary normal-form theorem for this broader intersection that
reduces it to isolated crossings.

### 5.2 Representation-finite gentle is broader again

For example, the radical-square-zero cyclic Nakayama algebra

```text
k C_m/J^2
```

is gentle and representation-finite, with only simples and length-two
projectives, but it is not representation-directed: the maps

```text
S_{i+1} -> P_i -> S_i
```

concatenate around the cycle to a module cycle.

The exact established normal form for all gentle algebras is instead a
surface model.  Baur--Coelho Simoes prove that every gentle algebra is a
tiling algebra at
`references/items/arxiv/1803.05802v1/source/A-geometric-model-for-the-module-category-of-a-gentle-algebra-arxiv.tex:711-715`.
Finite representation type is equivalent to every permissible simple closed
curve meeting the partial triangulation at most once, at `:881-896`.  Their
introduction explicitly includes oriented radical-square-zero cycles and
annular derived-discrete examples at `:441-463`, and the annular family is
discussed at `:898-911`.

This is a meaningful global characterization, but it is not a local
normal form by isolated crossings.  It allows cyclic and annular pieces that
are absent from gentle trees.

## 6. Consequence for the `(Z,K)` campaign

The literature audit identifies one promising structural target and rules
out two shortcuts.

- **Ruled out:** transport the identity along iterated tilts/mutations.  The
  `A_3` calculation shows that even the total quotient profile changes.
- **Ruled out:** assume the two-colour tree or no-double-zero normal form
  makes crossings disjoint.  The examples in Section 4 show adjacent and
  source-coupled crossings.
- **Still plausible:** literal leaf deletion as a one-point extension, but
  only with a boundary tensor that remembers the attaching string.  At a
  minimum it must distinguish the ordinary `Z` channel from the coupled `K`
  channel and must pass the adjacent/source-separated two-crossing examples.

A sharp next lemma would be:

> For a source- or sink-leaf extension of a gentle tree, express the exact
> quotient and submodule boundary tensors of the enlarged algebra from the
> tensors of the smaller tree and the factor/submodule incidence of the
> attaching string, and prove that the two operations transpose under
> reversal.

The 08:10 full-overlap-state theorem guarantees that such a formula exists
with a large state.  The research question is whether gentle-tree support
uniqueness and the two-colour incidence reduce that state to a fixed finite
collection closed under both the one-axis and two-axis crossing operators.

## Proposed ledger changes

- Add the exact structural identity `gentle tree = iterated tilted A_n`, with
  the two-colour normal form and primary locators above.
- Record the exact obstruction that tilting/mutation does not preserve the
  quotient profile, witnessed by `kA_3/(ab)` versus `kA_3`.
- Record that both adjacent crossings in gentle trees and coupled separated
  crossings in tilted `A_n` occur; hence isolated-crossing multiplication is
  not a class-level normal form.
- Record literal leaf one-point extension with the attaching string's full
  boundary response as the remaining structural route.  No claim of OP or
  weak OP is proved here.
