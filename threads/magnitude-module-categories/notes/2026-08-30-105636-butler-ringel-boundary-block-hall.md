# Butler--Ringel boundary blocks and the exact mixed Hall frontier

Date: 2026-08-30T10:56:36+09:00
Agent: Codex (GPT-5.6)

## Scope and status

Continue in the terminal category of Claim 30.  This note replaces the
successor repair of Claims 40--41 by a canonical boundary construction using
all Gabriel-arrow modules of Butler--Ringel.  The construction and its exact
Hall reduction are proved without covering theory.  Universal Hall remains
open.

The note also closes a tempting stronger route.  It is not possible to reserve
all Butler--Ringel modules first and then match the three-arm meshes into the
remaining one-arm modules: two representation-directed incidence algebras
give field-independent counterexamples to that matching statement.  They do
not refute either the magnitude conjecture or the stronger numerical count
`E_1 >= |Q_1|+E_3`.

## 1. Butler--Ringel blocks at the projective boundary

Let `P` be an indecomposable projective and choose a Krull--Schmidt
decomposition

```text
rad P = direct_sum_d M_d.                                (1)
```

The occurrences `M_d -> P` are exactly the irreducible arrows ending at `P`.
Choose, for every `d`, a homogeneous basis of `top M_d`.  The union of these
bases maps to a basis of

```text
rad P/rad^2 P.                                           (2)
```

After choosing representatives, its elements are arrows
`a in fJe \ fJ^2e` in a Gabriel-quiver presentation, where `P=Ae`.  Put

```text
V(a)=P/Aa.                                               (3)
```

Butler--Ringel prove that `alpha(V(a))=1`, and that the modules belonging to
different Gabriel arrows are pairwise nonisomorphic.  Thus the basis vectors
coming from one summand `M_d` give a block

```text
B_d={V(a) | a comes from a basis vector of top M_d}.
```

The blocks are nonempty and pairwise disjoint, and

```text
|B_d|=length(top M_d),
sum_d |B_d|=dim_k rad A/rad^2 A=|Q_1|.                  (4)
```

This uses irreducibility in the projective subcategory, not irreducibility in
the full module category.  In particular, it corrects the earlier temptation
to identify `|Q_1|` with the number of full Auslander--Reiten arrows between
projectives.  Those numbers differ already in Claim 37.

The exact source is M. C. R. Butler and C. M. Ringel,
*Auslander--Reiten sequences with few middle terms and applications to string
algebras*, Communications in Algebra 15 (1987), 145--179: printed pages
148 and 151 prove the arrow-element construction, and printed page 152 gives
the projective-subcategory characterization and dual closure.  The local
derivative is
`references/derived/text/butler-ringel-few-middle-terms.txt`, page-delimited
lines 102--305.

## 2. The boundary-block Hall graph

Let `A_1` be the set of one-arm labels.  Form a bipartite graph with right
side `A_1` and two types of left vertex.

1. For each boundary arrow occurrence `M_d -> P`, add a boundary demand with
   neighborhood `B_d`.
2. For each three-arm mesh, add a mesh demand with the same neighborhood as in
   Claim 38: the normalized labels in `A_1` on its three incoming arms and
   their three translated outgoing partners.

There are `ell+E_3` left vertices.  A left-saturating matching therefore gives

```text
ell+E_3 <= E_1,                                          (5)
```

which is the terminal magnitude inequality.  Unlike the endpoint and
successor graphs, no boundary-normalization lemma is needed: each boundary
block is proved nonempty and contained in `A_1` before Hall is considered.

There is an exact mesh-only form of Hall.  For a set `T` of three-arm meshes,
let `N(T)` be the union of their one-arm neighborhoods and put

```text
b(T)=#{d | B_d is contained in N(T)}.                    (6)
```

Then the full boundary-block graph satisfies Hall if and only if

```text
|N(T)| >= |T|+b(T)                                      (7)
```

for every `T`.  Indeed, fix `T` and then vary the chosen boundary demands.
Adding the demand belonging to `B_d` changes Hall slack by

```text
|B_d \ N(T)|-1.
```

Since the blocks are disjoint, the minimum is obtained by adding every block
already contained in `N(T)`, optionally adding blocks with exactly one new
label, and omitting the rest.  This gives `(7)`.  Likewise, every mixed subset
has strict Hall slack if and only if

```text
|N(T)| >= |T|+b(T)+1                                    (8)
```

for every nonempty `T`.  The strict form would prove positive terminal
surplus whenever `E_3>0` and hence the terminal equality characterization.

## 3. Why the residual-only matching is false

Butler--Ringel immediately gives `E_1>=|Q_1|>=ell`.  It is natural to ask for
the stronger matching

```text
three-arm meshes -> A_1 minus union_d B_d.               (9)
```

This would prove `E_1>=|Q_1|+E_3`.  The matching `(9)` is false.

For the incidence algebra of the six-point poset with Hasse arrows

```text
0->1, 0->2, 0->3, 1->4, 1->5, 2->5, 3->4,              (10)
```

the exact terminal profile is

```text
(E_1,|Q_1|,E_3)=(11,7,4).
```

After removing the seven Butler--Ringel labels, the four mesh neighborhoods
are

```text
{7,8,9}, {12}, {7,8,9}, {12}.                           (11)
```

Thus the maximum matching has size three, although the residual right set has
four elements and the numerical strengthening holds with equality.  The
incidence algebra with Hasse arrows

```text
0->2, 0->4, 1->2, 1->3, 2->5, 3->5, 4->5               (12)
```

has the same failure pattern with different labels.

Both exact `GF(2)` algebras are representation-directed.  Their standard
integral incidence orders are precisely the orders in Kasjan--Kosakowska's
specialization theorem.  The theorem preserves the dimension-labelled AR
quiver and irreducible maps under change of field.  Kernels and cokernels of
the arm maps, and the Butler--Ringel quotients belonging to the canonical
incidence arrows, are then fixed by their dimension vectors.  Hence `(9)`
fails over every field, including algebraically closed fields.

The specialization source is Stanisław Kasjan and Justyna Kosakowska,
*On Lie algebras associated with representation directed algebras*,
arXiv:0902.3348v1, `arxiv-source.tex` lines 750--779 and 783--856.

This counterexample is important conceptually.  The surplus of the three
labels shared by two meshes compensates the deficit of the single label
shared by the other two meshes.  Any proof must allow transfer between label
components; a literal mesh-by-mesh injection cannot do so.

## 4. Exact finite diagnostic

The durable verifier is

[`verify_butler_ringel_boundary_block_hall.py`](../../../experiments/magnitude-module-categories/verify_butler_ringel_boundary_block_hall.py),

with the human-readable manifest

[`butler-ringel-boundary-block-hall.md`](../../../results/magnitude-module-categories/butler-ringel-boundary-block-hall.md).

Over `GF(2)`, using QPA right modules, left-to-right path composition, and
uncapped knitting, it checks all 131 positive-definite incidence states and
the named examples of Claims 37 and 39.  In all 133 runs:

- the blocks are disjoint one-arm sets of total size `|Q_1|`;
- the boundary-block graph has a left-saturating matching;
- every subset containing a three-arm mesh has slack at least one; and
- `E_1-|Q_1|-E_3` is nonnegative.

The residual matching fails exactly in `(10)` and `(12)`.  Separate scratch
regressions found no boundary-block Hall failure in the earlier 75-state
corpus or the 70 cyclic/monomial three-vertex states.  Those extra scratch
runs are corroboration, not part of the durable 133-state evidence package.

## 5. The remaining cover-free lemma

The exact target is now `(7)`, preferably `(8)`.  Claims 31--32 provide a
total factor order for every fixed kernel or cokernel charge and show that
two-arm smoothings are cover relations.  Therefore a minimal failure of `(7)`
would have no label private to a single selected left demand: deleting that
demand would otherwise reduce the deficiency.  This is the right starting
point for extracting an alternating obstruction through the factor orders.

Liu's Lemma 1.15 and Proposition 1.16 rule out pre-sectional oriented cycles
without covering theory.  What is still missing is the precise passage from a
minimal deficient boundary-block set to such an *oriented* pre-sectional
crown.  An uncoloured cycle in the label-incidence graph is not enough.  For
example, in `(10)` two three-arm meshes have the identical six-label
neighborhood, although the full boundary-block graph satisfies strict Hall;
the resulting graph cycles do not lift automatically to oriented
pre-sectional cycles.  A correct crown lemma must retain:

- mono versus epi colour;
- the direction in each fixed-charge factor order;
- the projective block containing a Butler--Ringel label; and
- the translated opposite arm used at a mesh.

This oriented crown lemma, rather than a further boundary-normalization
statement, is the present proof frontier.

## Canonical implications

- Record the Butler--Ringel boundary blocks and criterion `(7)` as the leading
  cover-free Hall reduction.
- Record the 133-state strict Hall census and the residual-only matching
  counterexamples.
- Do not use a proof that reserves all `|Q_1|` arrow modules before handling
  the three-arm meshes.
- Replace the generic “prove successor Hall” opportunity by the oriented
  fixed-charge crown lemma for `(7)`--`(8)`.
