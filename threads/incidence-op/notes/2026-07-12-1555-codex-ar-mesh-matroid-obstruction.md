Date: 2026-07-12 15:55 JST
Agent: codex
Type: counterexample

# Mesh exactness is an exact projectivity test, but its restrictions are factor-through blocks rather than matroid coordinates

## Outcome

Let `A` be representation finite, let `G` be an additive generator, and put

```text
Gamma=End_A(G).
```

For `C subset ind A`, write `e_C` for the corresponding idempotent and

```text
J_C=Gamma e_C Gamma.                                       (0.1)
```

There is an exact Auslander--Reiten mesh criterion:

```text
C quotient closed
 iff every left-simple mesh resolution stays exact after J_C tensor_Gamma -;

C submodule closed
 iff every right-simple mesh resolution stays exact after - tensor_Gamma J_C.
                                                                    (0.2)
```

Thus the proposed mesh mechanism is correct as a **criterion**.

It does not become a fixed boundary matrix whose columns are the
indecomposable coordinates.  The tensor terms are

```text
J_C e_Y = direct-sum_Z [C](Y,Z),                            (0.3)
```

where `[C](Y,Z)` denotes all morphisms `Y->Z` factoring through `add C`.
These spaces propagate to pairs `Y,Z` outside `C`, overlap under mesh
relations, and change nonlinearly with `C`.  They are not obtained by deleting
the columns indexed outside `C` from one scalar mesh matrix.

The hereditary `A3` fork gives the minimal exact obstruction.  At its central
mesh, the two middle indecomposables are simultaneously:

- parallel in one factor-through component, because the two mesh composites
  span the same line; and
- independent after quotienting their common image, because both are needed
  to generate the target.

No single linear matroid on the indecomposable ground set can encode both
rank behaviours.  Flattening all module maps gives a matrix only after
replacing each indecomposable by a varying block of scalar columns; ordinary
Tutte duality then grades scalar columns, not the desired number `|C|` of
indecomposable blocks.

The identical obstruction occurs as an actual AR mesh in the commutative
diamond incidence algebra.  Therefore the proposed complementary-mesh/Tutte
route does not yield an aggregate Q/S identity in its stated form.  This is a
route obstruction, not an OP or weak-OP counterexample.

## 1. Rejective and coordinate-ideal conventions

For an additive category, `[C]` denotes the ideal of morphisms factoring
through `add C`.  This is the convention in Jordan Tsukamoto,
*Strongly quasi-hereditary algebras and rejective subcategories*, at

```text
references/items/papers/tsukamoto-strongly-qh-algebras-and-rejective-subcategories/source/main.tex:639-643.
```

The same source proves:

```text
right rejective in mod A  iff quotient closed;
left rejective in mod A   iff submodule closed              (1.1)
```

at lines `703-723`, and

```text
add(e Gamma) right rejective in proj Gamma
 iff Gamma e Gamma is right projective,                     (1.2)
```

with the left-handed dual, at lines `750-779`.

Under the Auslander equivalence between `mod A` and `proj Gamma` (up to the
fixed harmless opposite convention), (1.1)--(1.2) give

```text
C quotient closed  iff J_C is projective as a right Gamma-module;
C submodule closed iff J_C is projective as a left Gamma-module.    (1.3)
```

This is precisely the coordinate-ideal formulation used in the campaign.

## 2. Exact mesh--Tor criterion

Let `S^X` be the simple **left** `Gamma`-module associated with an
indecomposable `A`-module `X`.  For an internal AR sequence starting at `X`,

```text
0 -> X -> E -> tau^(-1)X -> 0,                              (2.1)
```

applying `Hom_A(-,G)` gives the standard projective resolution

```text
0 -> Hom_A(tau^(-1)X,G)
  -> Hom_A(E,G)
  -> Hom_A(X,G)
  -> S^X -> 0.                                              (2.2)
```

The cokernel is simple because the first map out of `X` in (2.1) is minimal
left almost split.  At the injective boundary one uses the usual shorter
minimal projective presentation.  These resolutions, one for every `X`, are
the left-simple mesh resolutions of the Auslander algebra.

Tensoring (2.2) with the right module `J_C` gives

```text
J_C e_(tau^(-1)X) -> J_C e_E -> J_C e_X.                   (2.3)
```

Its homology in degree one is

```text
Tor_1^Gamma(J_C,S^X).                                      (2.4)
```

A finite module over an artin algebra is projective exactly when its
`Tor_1` with every simple module vanishes: vanishing for simples extends by
induction along a composition series to every finite-length module, hence
gives flatness, and finite flat modules are projective.  Consequently:

### Theorem 2.1

`C` is quotient closed if and only if every complex (2.3), including the
boundary versions, is exact at its middle term.

Applying the same argument to the right-simple mesh resolutions, equivalently
to `Gamma^op`, proves the submodule-closed half of (0.2).

This theorem is exact and includes collective quotients from arbitrary direct
sums.  The obstruction begins only when one tries to turn (2.3) into a fixed
coordinate matrix.

## 3. What the tensor terms really are

For indecomposables `Y,Z`, matrix idempotents give

```text
e_Z J_C e_Y
 = sum_(U in C) e_Z Gamma e_U Gamma e_Y
 = [C](Y,Z).                                                (3.1)
```

Therefore

```text
J_C e_Y = direct-sum_(Z in ind A) [C](Y,Z),                 (3.2)
e_Y J_C = direct-sum_(Z in ind A) [C](Z,Y).                 (3.3)
```

Equations (3.2)--(3.3) are the load-bearing correction to the proposed
matrix picture.  The operation `C -> [C](Y,Z)` is a sum of images of
composition maps.  It is not the coordinate span of basis vectors labelled
by members of `C`; in particular:

1. it can be nonzero when neither endpoint `Y,Z` lies in `C`;
2. different members of `C` can generate the same line because of a mesh
   relation;
3. the dimension contribution of one selected module can exceed one and
   depends on the endpoint pair.

Thus (2.3) must be recomputed from factor-through subspaces for every `C`.
There is no fixed scalar boundary matrix on the ground set `ind A` whose
ordinary column restrictions are (2.3).

## 4. Hereditary A3 fork: parallel in the mesh, independent in the trace

Use representations of

```text
1 -> 2 <- 3.
```

Write

```text
b=S_2,
x=(k -> k <- 0),
y=(0 -> k <- k),
t=(k -> k <- k),                                           (4.1)
```

with every displayed nonzero arrow equal to the identity.  The central AR
sequence is

```text
0 -> b --(i_x,-i_y)--> x direct-sum y
  --(p_x,p_y)--> t -> 0.                                   (4.2)
```

This follows either from the standard `A3` AR quiver or by inspecting its six
indecomposables.  The two branch composites are both nonzero and the mesh
relation is

```text
p_x i_x = p_y i_y,
equivalently p_x i_x-p_y i_y=0.                             (4.3)
```

Take first `C={x}`.  Although `b,t` are both outside `C`, (4.3) gives

```text
[x](b,t)=Hom_A(b,t)=k.                                     (4.4)
```

The same is true for `C={y}` and `C={x,y}`:

```text
dim [x](b,t)=dim [y](b,t)=dim [x,y](b,t)=1.                (4.5)
```

Hence the two module coordinates are parallel in the `(b,t)` component of
the mesh restriction.

On the other hand, view `x` and `y` as submodules of `t`.  Their images
satisfy

```text
x intersection y=b,
x+y=t.                                                      (4.6)
```

Thus the trace-rank function measured in total vector-space dimension is

```text
rho({x})=2,   rho({y})=2,   rho({x,y})=3.                  (4.7)
```

After dividing by the common line `b`, the two branch directions are
independent and both are required to generate `t`.  This is exactly the
collective quotient implication

```text
{x,y} -> t.                                                 (4.8)
```

No ordinary matroid on the two indecomposable elements `x,y` can regard them
as parallel as required by (4.5) and independent as required by (4.6)--(4.8)
at the same time.  A scalar flattening can record both only by assigning
several columns to each module and retaining the homological degrees of the
mesh complex.  Selecting an indecomposable then selects a whole block, while
the profile variable still contributes only one power of `q`.

There is also no same-ground-set transpose pairing.  Directly from (4.1),

```text
dim Hom_A(b,t)=1,
dim Hom_A(t,b)=0.                                           (4.9)
```

AR duality pairs the first space with an Ext space after translation, not
with the reverse Hom space.  Consequently the right and left mesh matrices
are not linear duals obtained by transposing one fixed coordinate matrix.

## 5. The same mesh inside the commutative diamond

Let `A` be the incidence algebra of

```text
        3
       / \
      1   2
       \ /
        0
```

with the two paths from `0` to `3` identified.  Use right-module diagrams in
the displayed arrow orientation and put

```text
b=S_3                         with vector 0001,
x=P_1                         with vector 0101,
y=P_2                         with vector 0011,
t=U                           with vector 0111,              (5.1)
```

where the maps `1->3` and `2->3` in `t` are identities.  Then

```text
0 -> b -> x direct-sum y -> t -> 0                          (5.2)
```

uses the same diagonal kernel and sum map as (4.2).

Sequence (5.2) is an AR sequence in the full diamond category.  Indeed, among
the six indecomposables supported on `{1,2,3}` it is the hereditary fork mesh.
Every remaining indecomposable has a nonzero space at vertex `0`; the arrow
equations force every map from such a module to `t` to vanish, so no
additional irreducible predecessor occurs.  Thus the fork right-almost-split
map remains right almost split in `mod A`.

Consequently the diamond has exactly the same identities

```text
[x](b,t)=[y](b,t)=[x,y](b,t)=Hom_A(b,t)=k,                 (5.3)
x intersection y=b,       x+y=t,                            (5.4)
Hom_A(t,b)=0.                                                (5.5)
```

This is a nonhereditary representation-finite incidence-algebra test, not
merely a hereditary control.  Its mesh restrictions are again factor-through
blocks, not complementary scalar columns, and its right/left boundary spaces
are not transposes.

## 6. Precise limit of the route

The mesh formulation (0.2) is worthwhile: it converts coordinate ideal
projectivity into finitely many exactness tests and localizes every failure
to AR data.  What fails is the proposed automatic aggregate step.

Ordinary matroid/Tutte duality applies to restrictions and contractions of a
single scalar matrix with one ground-set element per column.  Here:

```text
C -> {J_C e_Y}_Y
```

is a nonlinear family of factor-through subspaces; one selected module
contributes endpoint-dependent blocks of scalar columns, and mesh relations
identify parts of different blocks.  Complementing `C` does not take linear
orthogonal complements of these spaces, and the opposite-side mesh uses AR
translation and boundary corrections rather than the transpose of the same
complex.

Therefore no Tutte or linear-duality equality follows from Theorem 2.1.
A future aggregate route would require a genuinely new duality for these
object-block factorization complexes, with weights by the number of selected
blocks.  Standard linear matroid duality does not provide it.

## Proposed ledger changes

- Add `proved/agent`: Theorem 2.1, the exact mesh--Tor criterion for Q/S
  closure, with boundary projective resolutions included.
- Add `refuted`: `J_C`-tensor mesh complexes are obtained by complementary
  coordinate restrictions of a fixed scalar mesh boundary matrix on
  `ind A`; cite (3.1)--(3.3) and the fork witness (4.4).
- Add the hereditary fork and commutative-diamond AR meshes as exact
  obstructions to an ordinary matroid/Tutte aggregate, without claiming to
  exclude more elaborate block-polymatroid or derived mechanisms.
- Do not change the incidence OP target; this closes only the stated
  complementary mesh-matrix route.
