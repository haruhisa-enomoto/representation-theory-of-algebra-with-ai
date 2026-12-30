Date: 2026-07-12 07:56 JST
Agent: codex
Type: handoff

# Exact surface/string literature import and the biclosed-set obstruction

## Outcome

The surface literature supplies a useful **local** transpose, but not an OP
theorem:

1. every gentle algebra in the campaign conventions has an oriented-tiling
   model;
2. every graph-map basis element is a coordinate partial identity between an
   anticlockwise-admissible source segment and a clockwise-admissible target
   segment;
3. consequently, quotient generation by direct sums is exactly Boolean
   coverage of **target peak occurrences**, while embedding into direct sums is
   exactly Boolean coverage of **source valley occurrences**;
4. reversing the orientation of the surface realizes the opposite algebra and
   transposes these two decorated incidence systems.

Thus a safe boundary-transfer state is not just a non-kissing facet or a set of
strings: it must retain selected-module bits and the covered/uncovered status of
exposed peak/valley **occurrences**. This is compatible with, and independently
recovers the string-specific content behind,
`2026-07-12-0752-codex-top-socle-component-factorization.md`.

Two tempting stronger imports are false or irrelevant:

- the non-kissing lattice is the support-tau-tilting/torsion lattice, not
  `L_Q`;
- the number of quotient-closed subcategories is **not** the number of
  biclosed sets of strings. On the 13-string gentle crossing algebra these
  numbers are respectively `504` and `516`.

The last statement is an exact 13-bit calculation below. It refutes the most
direct biclosed/torsion-shadow route to weak Gentle OP. It is not a
counterexample to OP: the crossing algebra is self-opposite and its Q/S
profiles match.

## 1. Exact source audit

### 1.1 Oriented tilings and string modules

Karin Baur and Raquel Coelho Simões, *A geometric model for the module category
of a gentle algebra*, International Mathematics Research Notices 2021, no. 15,
11357--11392, DOI `10.1093/imrn/rnz150`, use exactly the relevant convention:
an algebraically closed field, paths read left-to-right, and **right** modules:

- `references/items/arxiv/1803.05802v1/source/A-geometric-model-for-the-module-category-of-a-gentle-algebra-arxiv.tex:471-481`.

Their exact results needed here are:

- gentle algebras are precisely tiling algebras, lines `711-715`;
- permissible nontrivial arcs are in bijection with nonzero strings, and
  intersection vectors are dimension vectors, lines `829-878`;
- permissible closed curves meeting the tiling at least twice encode bands,
  and finite representation type is equivalent to the absence of such curves,
  lines `881-896`;
- for `Hom(M(w),M(v))`, the source overlap is anticlockwise admissible and the
  target overlap is clockwise admissible, lines `1029-1077`.

The 2023 corrigendum by the same authors, *Corrigendum: A geometric model for
the module category of a gentle algebra*, IMRN 2023, no. 7, 6291--6298, DOI
`10.1093/imrn/rnac368`, says explicitly that the oversight concerns band
overlaps and that the statements remain correct for string modules:

- `references/derived/text/baur-coelho-simoes-corrigendum-geometric-model.txt:35-50,62-74`.

The campaign is representation-finite, hence band-free, so this correction
does not alter the imported string-module statements.

### 1.2 The graph-map basis, not merely a Hom-dimension formula

The coordinate information comes from W. W. Crawley-Boevey, *Maps between
representations of zero-relation algebras*, Journal of Algebra 126 (1989),
259--263. Gentle algebras are zero-relation algebras, and their string modules
are the tree modules in that paper. The source works with finite-dimensional
**right** modules:

- `references/derived/text/crawley-boevey-maps-zero-relation-algebras.txt:18-35,68-91`.

The theorem says that `Hom(X,Y)` has a basis indexed by matched connected
source/target subquivers satisfying the factor/image boundary conditions. The
corresponding map is literally `1` on matched coordinate positions and `0`
elsewhere:

- same file, lines `130-153`.

This basis statement is stronger than knowing only `dim Hom`: it makes sums of
images and intersections of kernels into finite coverage problems.

## 2. Imported peak/valley coverage lemma

Let `A` be a representation-finite gentle algebra in the campaign conventions,
let `C subset ind A`, and let `Y=M(y)` be a string module. A *position* means a
vertex occurrence in the string word, so repeated visits to one quiver vertex
remain distinct.

For a Crawley-Boevey graph map, call its matched subquiver in the source its
*source overlap* and its matched subquiver in the target its *target overlap*.

### Lemma 2.1 (quotient/direct-sum coverage)

`Y in Fac(add C)` if and only if every peak occurrence of `y` belongs to the
target overlap of some graph map

```text
X -> Y,    X in C.                                               (2.1)
```

Equivalently on the tiling surface: each target peak is contained in a
clockwise-admissible segment of the arc of `Y` which is homotopic, with the
same tiling intersections, to an anticlockwise-admissible segment of the arc of
some selected `X`.

### Lemma 2.2 (submodule/direct-sum coverage)

`Y in Sub(add C)` if and only if every valley occurrence of `y` belongs to the
source overlap of some graph map

```text
Y -> X,    X in C.                                               (2.2)
```

Equivalently on the surface: each source valley is contained in an
anticlockwise-admissible segment of the arc of `Y` matched to a
clockwise-admissible segment of a selected target arc.

### Proof

Choose the graph-map basis in every Hom-space. The evaluation map from copies
of the selected modules to `Y` has image `Tr_C(Y)`. Hence

```text
Y in Fac(add C)  <=>  Tr_C(Y)=Y.
```

By Nakayama, this holds exactly when the image of the trace spans `top Y`.
The coordinate basis of `top Y` is indexed by peak occurrences. A graph map is
a coordinate partial identity, so its image contains the basis vector of a
peak precisely when its target overlap contains that peak. Since arbitrary
maps are linear combinations of graph maps, the sum of all images spans the
top exactly when every peak occurrence is covered. This proves Lemma 2.1 and,
in particular, retains quotients of arbitrary finite direct sums.

Dually, put all graph maps `Y -> X`, for all selected `X`, into the joint
evaluation map

```text
Y -> direct sum_(X in C) X^(basis Hom(Y,X)).
```

Its kernel is the intersection of the kernels of all maps from `Y` to selected
objects. A submodule of a finite-length module is zero exactly when its
intersection with the essential socle is zero. The coordinate basis of
`soc Y` is indexed by valley occurrences. On its source overlap a graph map is
a coordinate injection. Distinct source positions go to distinct target
coordinates, even when several occurrences lie over the same quiver vertex.
Thus a nonzero socle vector survives some graph map exactly when at least one
of its nonzero valley coordinates is covered; the joint kernel meets the
socle trivially exactly when every valley is covered. This proves Lemma 2.2.

## 3. The exact local transpose under opposite reversal

In the Baur--Coelho Simões tiling construction, a complete fan is ordered
clockwise and an arrow joins consecutive arcs in that order:

- `references/items/arxiv/1803.05802v1/source/A-geometric-model-for-the-module-category-of-a-gentle-algebra-arxiv.tex:578-598`.

Reverse the orientation of the same surface while retaining the same partial
triangulation. Clockwise order becomes its reverse, so every quiver arrow is
reversed. The local condition defining a length-two zero relation is unchanged
after reading the two arrows backward. Therefore, directly from the
definition,

```text
A_P(orientation-reversed S) is isomorphic to A_P(S)^op.          (3.1)
```

This is an elementary consequence of the published construction, rather than
a separately numbered theorem in that paper.

Palu--Pilaud--Plamondon make the corresponding string reversal explicit in
*Non-kissing complexes and tau-tilting for gentle algebras*, Memoirs AMS 274
(2021), no. 1343, arXiv:1707.07574v4:

- the reversed bound quiver is defined at
  `references/items/arxiv/1707.07574v4/source/nonKissingComplex.tex:523-526`;
- reversal preserves strings and their positions but swaps top and bottom,
  lines `762-810`;
- blossoming commutes with reversal, and bottom/top substrings of walks are
  exchanged, lines `1972-1982`;
- the non-kissing complex is unchanged as an unoriented complex, while its
  flip orientation reverses, lines `2116-2119,2552-2555`.

For a graph map `g:X -> Y`, vector-space duality gives the coordinate-transpose
graph map

```text
Dg: DY -> DX
```

on the orientation-reversed surface. Its old clockwise target segment is the
new anticlockwise source segment, and its old anticlockwise source segment is
the new clockwise target segment. A peak occurrence of `Y` becomes the
corresponding valley occurrence of `DY`.

If `H_Q^A(X;Y,p)` means that some graph map `X -> Y` covers target peak `p`,
and `H_S^A(X;Y,v)` means that some graph map `Y -> X` covers source valley
`v`, then the exact local transpose is

```text
H_Q^A(X;Y,p) = H_S^(A^op)(DX;DY,p).                              (3.2)
```

This is usable transfer data: direct sums combine hits by Boolean OR, while a
target module is forced by Boolean AND over all of its peak (or valley)
occurrences. A complete, safe cut state can therefore retain selected-module
bits and hit bits for exposed occurrences. It may later be compressed, but
forgetting occurrences at the outset loses the direct-sum-generation data.

Equation (3.2) alone proves only the familiar duality
`R_S(A)=R_Q(A^op)`. Gentle OP still requires a global state-sum identity under
orientation reversal. Treating that remaining contraction identity as
automatic would be a target-strength gap.

## 4. Why non-kissing, dual dissections, and torsion shadows do not finish it

### 4.1 Non-kissing controls torsion classes

The main non-kissing theorem identifies the non-kissing complex with the
support-tau-tilting complex, not with quotient-closed additive subcategories:

- `references/items/arxiv/1707.07574v4/source/nonKissingComplex.tex:282-300`.

Its oriented flip lattice is identified with the lattice of torsion classes:

- same file, lines `387-401`.

Torsion classes impose extension closure in addition to quotient closure.
Consequently their surface facets forget the entire interval fiber from an
arbitrary quotient-closed category to its extension closure. The existing
semibrick-fiber obstruction in the `op-invariance` thread is consistent with
this loss.

### 4.2 Swapping the dual dissections is Koszul duality, not `A^op`

In *Non-kissing and non-crossing complexes for locally gentle algebras*, Journal
of Combinatorial Algebra 3 (2019), 401--438, Palu--Pilaud--Plamondon construct
the bound quiver of a dissection from cyclic order and face relations:

- `references/items/arxiv/1807.04730v1/source/accordionComplexSurfaces.tex:741-753`.

They explicitly prove that swapping the two dual dissections produces the
**Koszul dual**: arrows reverse *and relations are exchanged with
nonrelations*:

- same file, lines `735-736,782-811,955-958`.

Therefore exchanging the green/red dissections is not the opposite-algebra
operation needed for OP. The relevant operation is orientation reversal while
keeping the chosen dissection.

### 4.3 Biclosed sets/torsion shadows are a different closure system

Garver--McConville--Mousavand, *A categorification of biclosed sets of
strings*, Journal of Algebra 546 (2020), 390--431, DOI
`10.1016/j.jalgebra.2019.10.041`, define a set of strings to be closed under
concatenation by one arrow, and biclosed when its complement has the same
property:

- `references/items/arxiv/1808.10346v1/source/main.tex:677-702`.

For every representation-finite gentle algebra these sets form a
congruence-uniform lattice, lines `715-719`. The complement involution and the
arrow-reversal invariance make this lattice highly attractive for weak OP.

Its categorification does not identify it with `L_Q(A)`. In its exact scope
(brick gentle algebras), it identifies biclosed sets with intersections of
torsion classes of a **doubled algebra** `Pi(A)` with a distinguished module
subcategory:

- same file, lines `215-235,911-930`.

These are torsion shadows, and the subcategories of `mod A` represented by
biclosed sets are weakly extension-biclosed (lines `677-703`), not arbitrary
quotient-closed subcategories.

## 5. Exact crossing obstruction to the biclosed-count route

Take the campaign crossing algebra

```text
a:1->0,  b:2->0,  c:0->3,  d:0->4,     ad=bc=0.
```

The quiver, relations, `n=13`, and quotient profile are recorded at
`archive/2026-07-11-structural-reset/agents/codex/2026-07-10-2100-crossing-counterexample.md:8-17`.

Up to inversion, its 13 strings are

```text
0,1,2,3,4;  a,b,c,d;  p=ab^{-1}, q=ac, r=bd, s=c^{-1}d.         (5.1)
```

There are no longer strings. For the concatenation closure defining `Bic(A)`,
all possible nontrivial generating rules are the following twelve unordered
antecedent rules:

```text
(1,0)->a   (2,0)->b   (0,3)->c   (0,4)->d
(1,b)->p   (a,2)->p
(1,c)->q   (a,3)->q
(2,d)->r   (b,4)->r
(3,d)->s   (c,4)->s.                                           (5.2)
```

Let `epsilon_x` be the membership bit of string `x`. Closedness of a set and
of its complement says, for every `(x,y)->z` in (5.2), exactly

```text
epsilon_x = epsilon_y  =>  epsilon_z = epsilon_x.               (5.3)
```

Thus the calculation is the exhaustive finite truth table

```text
P = [0]*14
for epsilon in {0,1}^13:
    if (5.3) holds for all twelve rules:
        P[sum(epsilon)] += 1
```

For an independently checkable compression of the 8192 rows, fix the five
vertex bits and count completions of the eight remaining bits. With leaf order
`(1,2,3,4)` the counts are:

| leaf bits | `epsilon_0=0` | `epsilon_0=1` |
|---|---:|---:|
| 0000 | 1 | 47 |
| 0001 | 5 | 25 |
| 0010 | 5 | 25 |
| 0011 | 10 | 10 |
| 0100 | 5 | 25 |
| 0101 | 10 | 10 |
| 0110 | 25 | 25 |
| 0111 | 25 | 5 |
| 1000 | 5 | 25 |
| 1001 | 25 | 25 |
| 1010 | 10 | 10 |
| 1011 | 25 | 5 |
| 1100 | 10 | 10 |
| 1101 | 25 | 5 |
| 1110 | 25 | 5 |
| 1111 | 47 | 1 |

Both columns sum to `258`. Refining by total Hamming weight gives

```text
R_Bic(q) = [1,5,14,30,51,71,86,86,71,51,30,14,5,1],
|Bic(A)| = 516.                                                  (5.4)
```

By contrast, the certified quotient profile is

```text
R_Q(q) = [1,5,14,30,51,71,83,82,69,49,29,14,5,1],
|L_Q(A)| = 504.                                                  (5.5)
```

The difference `516-504=12` refutes even an ungraded identification. The
systems are visibly different before counting: the set of strings

```text
{3, c, ac}
```

satisfies all rules (5.2), hence is biclosed, but it contains the uniserial
module `M(ac)` while omitting its quotients `M(a)` and `S_1`; it is not
quotient-closed. Biclosed closure records one-arrow concatenations and their
complements. Lemmas 2.1--2.2 record collective peak/valley coverage by graph
maps. These must not be conflated.

The crossing algebra has a tree as underlying graph, hence all its strings are
self-avoiding and it lies in the brick-gentle scope of the torsion-shadow
theorem (compare
`references/items/arxiv/1808.10346v1/source/main.tex:653-670`). Therefore the
same `516` also rules out replacing `L_Q` by the published torsion-shadow
lattice in this specimen.

## 6. Handoff

The literature-supported route worth retaining is the position-decorated
surface incidence tensor of Lemmas 2.1--2.2 and its exact local transpose
(3.2). It supplies a principled interface for the campaign's decorated
boundary transfer and keeps direct-sum generation visible.

What remains open is genuinely global: prove that the Boolean contraction of
this incidence tensor is invariant under reversing the orientation of every
band-free gentle tiling. Neither non-kissing facets, biclosed sets, torsion
shadows, nor swapping dual dissections establishes that contraction identity.

No exact literature theorem was found that classifies all additive
quotient-closed subcategories of a representation-finite gentle algebra or
proves their count/profile invariant under opposite reversal.

## Proposed ledger changes

- Add a literature/agent row: the oriented-tiling and graph-map-basis results
  give the exact peak/valley occurrence coverage criteria (Lemmas 2.1--2.2) and
  a local transpose under orientation reversal; published inputs are exact,
  while the assembled coverage statement is `proved/agent`.
- Refine the boundary-transfer frontier: a safe state retains selected-module
  bits plus hit bits for exposed peak/valley occurrences. Non-kissing facets
  alone discard this information.
- Add a dead end: `L_Q(A)` is not the biclosed-string/torsion-shadow lattice,
  even in cardinality. The gentle crossing algebra has `504` quotient-closed
  subcategories but `516` biclosed sets, by the explicit 13-bit table above.
- Add a convention warning: swapping dual surface dissections realizes Koszul
  duality, not the opposite algebra; OP uses orientation reversal with the
  dissection held fixed.
