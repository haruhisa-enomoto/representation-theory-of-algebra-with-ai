Date: 2026-08-30T11:48:58+09:00
Agent: Claude
Type: theory

# Fold supports, bridge paths and one fold per path from the separated graph

## Scope

Replaces parent Prop. 6.3(1), (3), (4) (sources T21--T23, about 200 lines)
by one uniform argument.  Tool: for the corner algebra `B` on a finite set
of objects, `B/rad^2B` is representation-finite iff its separated graph
(vertices `x^+,x^-`; one edge `x^+—y^-` per relative arrow `x→y`) is a
disjoint union of Dynkin graphs (textbook; the parent cites ASS VII.5.10).
A loop arrow at `x` gives the edge `x^+—x^-`.  Corners and quotients of a
representation-finite algebra are representation-finite, and a graph
containing a Euclidean graph as a subgraph is not Dynkin.

## Result

Let `x` be an arrow-loop object with loop `γ`.  "Fold" and "bridge" are
the parent's local forms; two folds at `x` are distinct if their second
sides `u,u'` are in different interlacing classes.

1. **One fold per object.**  Distinct folds `(γ^2,u)`, `(γ^2,u')` at `x`
   have distinct first arrows and distinct last arrows (a common first
   arrow cancels and interlaces `u,u'`).  The separated graph then has the
   adjacent vertices `x^+` (neighbours `x^-`, `p_1^-`, `p_1'^-`) and `x^-`
   (neighbours `x^+`, `p_k^+`, `p_k'^+`), an `H`-shaped `D̃_5`.
2. **Bridge graph has maximal degree two.**  Three bridge arrows at `x`
   to arrow-loop objects `x',x'',x'''`: if all three leave `x`, `x^+` has
   degree four (a four-star); if two leave and one enters, `x^+` has the
   three legs `x'^-—x'^+`, `x''^-—x''^+`, `x^-—x'''^+—x'''^-` of length
   two, an `Ẽ_6`; the other orientations are dual.
3. **No ring of bridges.**  A closed chain `x_1—x_2—…—x_n—x_1` of bridges
   between arrow-loop objects gives the closed walk
   `x_1^+ x_2^- x_2^+ x_3^- … x_n^+ x_1^- x_1^+` (bridge edges alternate with
   loop edges), a cycle.  So bridge components are paths.
4. **One fold per path.**  Folds at two objects `x_i,x_j` of a bridge path:
   the path between them in the separated graph runs through `x_i^±` and
   `x_j^±`; the fold at `x_i` attaches `p^-` to `x_i^+` and `p_k^+` to
   `x_i^-`, so the end of the path at `x_i` has a vertex of degree three
   with legs of length one and two (or degree four); likewise at `x_j`.
   The graph contains `D̃_m` (two branch vertices joined by a path, two
   pendant legs each).
5. **Consequence for the elimination.**  Items 1--4 give exactly the
   chain structure used in stage (iii) of the general-case note
   (bridge forms of rank `n−1` on a path of `n` loop unknowns, one fold
   form `2c_σ`), with no tree source.  What is *not* obtained this way:
   fold order two and bridge exponent one (Prop. 6.2 Steps 1--3), the
   exclusion of composite bridges (Prop. 6.2 Step 4, Prop. 6.3(2)), and
   the diamond sharing structure (Props. 6.4, 7.1), because composite
   loops contribute no edge `x^+—x^-`.
6. **Check against allowed configurations.**  A fold and a bridge at
   `x`: `x^+` has legs `p^-`, `x'^-—x'^+`, `x^-—p_k^+`: a `D`-type tree,
   allowed (this is the one-fold chain).  A single diamond: two `A_4`
   components, allowed.  Two diamonds sharing an arc arrow without the
   reverse arrows of Prop. 6.4: `E_6` or `D_5`, not excluded, which is
   why the diamond case still needs Prop. 6.4.

## Evidence

Separated graphs computed by hand from the arrow lists of each
configuration; Euclidean subgraphs identified as `D̃_5` (H shape), `Ẽ_6`
(three legs of length two), `D̃_m` (two branch vertices with two pendants
each), the four-star, and cycles.  Distinctness of the outer vertices in
item 1: `p_1^-` and `p_k^+` carry different signs; `p_1^-≠p_1'^-` and
`p_k^+≠p_k'^+` by distinct first and last arrows.

## Canonical implications

Kept exclusions lose T21--T23; Prop. 6.3(1),(3),(4) are replaced by this
note.  The remaining imported sharing facts are Prop. 6.2 Step 4 with
Prop. 6.3(2), and the diamond privacy from Props. 6.4, 7.1(1)--(2).
