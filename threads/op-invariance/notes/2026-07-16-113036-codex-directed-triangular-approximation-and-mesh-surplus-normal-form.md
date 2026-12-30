Date: 2026-07-16T11:30:36+09:00
Agent: codex
Type: proof
Campaign: representation-directed-op-algebraically-closed
Strand: mesh-ladders
Related strands: common-core-operators, auslander-coordinate-defects, hammocks

# Directed triangular approximation and the mesh-surplus normal form

## Outcome

There is a uniform, indecomposable-count-free normal form for the coordinate
marks which occur in the active mesh--bar route.  Fix a linear order on
`ind A` compatible with nonzero maps.  A minimal left approximation by a
marked subcategory is obtained by scanning its indecomposables in increasing
order and, at each object `Y`, adding only the maps into `Y` which do not
already factor through earlier marks.  Minimal right approximations are
obtained by the reverse scan.

This has four consequences.

1. The right and left second syzygies of the Auslander coordinate quotient
   have explicit module-theoretic representatives: cokernels of the forward
   minimal approximations and kernels of the backward ones.  This independently
   proves the closure/second-syzygy handedness needed from claim 76.
2. The unreduced three-factor bars of claim 88 are not an empirical
   enlargement.  Their multiplication maps are exactly the elementary
   reduction steps in the directed approximation algorithm.
3. The reduction terminates and has a unique one-shore minimal normal form.
   For an out-of-order pair `Y<Z`, the only surplus is the kernel of the
   composition map from residual `X->Y` generators to residual `X->Z`
   generators.  Directed standardness identifies all iterated such relations
   with finite AR mesh ladders.
4. Source composition acts on the minimal coordinate resolutions canonically
   up to an explicit chain homotopy.  Hence ordinary bar multiplication and
   the mesh resolution are compatible in the homotopy category; a standard
   bar strictification gives the signed total complex.  Square-free exterior
   cross-effects preserve this homotopy-coherent structure.

Thus termination, the one-shore normal form, and the formal mesh/bar
compatibility are no longer the main obstruction.  The unresolved theorem is
the cross-shore one: pair the forward cokernel surplus with the backward
kernel surplus, in the same kept-set filtration, so that the induced maps are
the common-core partial inverses.  The result below does **not** prove that
comparison and therefore does not prove OP.

## 1. Coordinate quotients and their exact approximation resolutions

Let

```text
G = direct_sum_(X in ind A) X,
Gamma = End_A(G)^op,
E subset ind A,
e = e_E,
B_E = Gamma/Gamma e Gamma.
```

For a module `M`, write

```text
h_M = Hom_A(M,-),             h^M = Hom_A(-,M).
```

With the convention above, the right projective `e_X Gamma` is `h_X`, while
the left projective `Gamma e_X` is `h^X`.  Moreover

```text
e_X Gamma e_Y = Hom_A(X,Y),
e_X Gamma e Gamma e_Y = [E](X,Y),                     (1.1)
```

where `[E]` is the ideal of maps factoring through `add E`.

Fix `X notin E`, and take a minimal left `add E`-approximation and its
cokernel:

```text
X --a_X^E--> E_X --c_X^E--> C_X^E -> 0.              (1.2)
```

The approximation property and the universal property of the cokernel give
an exact sequence of covariant functors

```text
0 -> h_(C_X^E) -> h_(E_X) -> h_X
  -> h_X/[E](X,-) -> 0.                               (1.3)
```

Indeed, the image of `h_(E_X)->h_X` is `[E](X,-)`, and a map
`u:E_X->M` kills `a_X^E` precisely when it factors uniquely through
`c_X^E`.

Sequence (1.3) is minimal.  The last kernel is contained in `rad h_X`
because `X notin E`; left minimality of `a_X^E` makes
`h_(E_X)->[E](X,-)` a projective cover; and `c_X^E` has no split-epic
component, since such a component would be a redundant direct summand of
`E_X`.  Summing (1.3) over `X notin E` therefore gives

```text
Omega^2_(right Gamma)(B_E)
   = direct_sum_(X notin E) h_(C_X^E).                (1.4)
```

Dually, for a minimal right approximation

```text
0 -> K_X^E --k_X^E--> E^X --b_X^E--> X               (1.5)
```

one obtains a minimal left-module resolution and

```text
Omega^2_(left Gamma)(B_E)
   = direct_sum_(X notin E) h^(K_X^E).                (1.6)
```

These formulae also prove the exact closure dictionary.  If `E` is closed
under submodules, then `im a_X^E`, being a submodule of `E_X`, lies in
`add E`.  Factoring through the image and using minimality shows that
`a_X^E` is epic, so `C_X^E=0`.  Conversely, if every `a_X^E` for
`X notin E` is epic and `X` embeds in an object of `add E`, that embedding
factors through `a_X^E`; hence `a_X^E` is also monic and `X` belongs to
`add E`, a contradiction.  The dual argument uses quotients and the
monicity of `b_X^E`.  Consequently

```text
E submodule-closed
  <=> all C_X^E=0
  <=> Omega^2_(right Gamma)(B_E)=0,                   (1.7)

E quotient-closed
  <=> all K_X^E=0
  <=> Omega^2_(left Gamma)(B_E)=0.                    (1.8)
```

This agrees with Iyama's terminology: his Proposition 1.5.2 identifies
submodule-closed subcategories with left rejective subcategories (epic left
approximations), and quotient-closed subcategories with right rejective
subcategories (monic right approximations).  The checked permanent source is

```text
references/derived/text/iyama-rejective-subcategories.txt:741-789.
```

## 2. Directed triangular construction of the approximations

Because `A` is representation-directed, the directed graph whose arrows are
nonzero nonisomorphisms between indecomposables is acyclic.  Fix a linear
extension `<`; thus

```text
Hom_A(U,V) != 0 and U != V   implies   U < V.          (2.1)
```

Also `End_A(U)=k`: a nonzero radical endomorphism would be a cycle, and the
algebraically closed hypothesis identifies the remaining division algebra
with `k`.

Write the marked objects as

```text
E = {Y_1 < Y_2 < ... < Y_m},
E_<j = add(Y_1,...,Y_(j-1)).
```

For a fixed `X`, define the residual generator space

```text
V_j^E(X)
 = Hom_A(X,Y_j) / [E_<j](X,Y_j).                      (2.2)
```

Starting with `a_0:X->0`, choose representatives of a basis of (2.2) and
form successively

```text
a_j = (a_(j-1), f_j):
X -> T_(j-1) direct_sum Y_j^(dim V_j^E(X)).           (2.3)
```

Then `a_m` is a minimal left `add E`-approximation.

The approximation assertion follows inductively: maps to an earlier marked
object already factor through `a_(j-1)`, and (2.2) supplies the missing maps
to `Y_j`.  For minimality, (2.1) gives

```text
Hom_A(Y_j,T_(j-1))=0.                                 (2.4)
```

If an endomorphism of the target in (2.3) fixes `a_j`, its old diagonal
block fixes `a_(j-1)` and is invertible by induction.  Modulo maps through
the old target, its `Y_j` diagonal block fixes a basis of (2.2), hence is
the identity.  The endomorphism is block triangular with invertible diagonal
and is therefore invertible.  This proves minimality.

In particular the target of (1.2) has the count-free formula

```text
E_X = direct_sum_(Y in E)
      Y^( dim Hom(X,Y)/[E_<Y](X,Y) ).                 (2.5)
```

No classification by `|ind A|` occurs.  The dual reverse scan gives

```text
E^X = direct_sum_(Y in E)
      Y^( dim Hom(Y,X)/[E_>Y](Y,X) ),                 (2.6)
```

and a minimal right approximation `E^X->X`.

Equations (2.2), (2.5), and (2.6) are precisely bar quotients: they retain
the unmultiplied factorization spaces before taking the image of composition.
Thus claim 88's unreduced bar is the natural input to minimal coordinate
approximations, rather than a control-fitted enlargement of a multiplied
ideal.

## 3. Adjacent insertion and the exact mesh surplus

Suppose a current marked prefix `F` precedes two objects `Y<Z`.  Put

```text
V_Y = Hom(X,Y)/[F](X,Y),
V_Z = Hom(X,Z)/[F](X,Z).
```

Composition induces a well-defined map

```text
mu_(Y,Z): V_Y tensor Hom(Y,Z) -> V_Z.                 (3.1)
```

After inserting `Y`, the residual `Z`-generator space is exactly

```text
V_Z(F union {Y}) = coker mu_(Y,Z),                    (3.2)
```

because

```text
[F union {Y}](X,Z)
 = [F](X,Z) + Hom(Y,Z) Hom(X,Y).                      (3.3)
```

If `Z` is inserted before `Y`, the image in (3.1) appears as redundant
`Z`-generators and is removed on minimalization.  The residual information
which image multiplication loses is exactly

```text
Sur_(Y,Z)^F(X) = ker mu_(Y,Z).                         (3.4)
```

Thus sorting out-of-order insertions decreases the inversion number and
terminates.  The final minimal approximation is unique, so all sorting
orders have the same one-shore normal form.  Incomparable insertions commute
strictly because both Hom spaces between their labels vanish.  For comparable
insertions, (3.1)--(3.4) are the complete non-strict data.

Bretscher--Gabriel standardness identifies the directed module category with
its standard mesh form, and therefore every iterated linear relation among
path compositions in (3.4) is generated by the mesh ideal.  Iyama's Radical
Layers Theorem packages the resulting higher kernels into finite AR ladders.
The load-bearing permanent source ranges remain

```text
references/derived/text/bretscher-gabriel-standard-form-full.txt:727-743,
references/derived/text/bretscher-gabriel-standard-form-full.txt:823-833,
references/derived/text/iyama-tau-categories-i.txt:783-863.
```

This is the promised marked mesh surplus: it is not a scalar coefficient,
and it is not the top-only connecting functional refuted in claim 89.  It is
the kernel of the actual bar multiplication used by the directed
minimalization.

## 4. Homotopy-coherent source composition

The minimal resolutions (1.3) are functorial in the source in the homotopy
category.  Let `alpha:X'->X`.  Choose a comparison map

```text
phi:E_(X') -> E_X,       phi a_(X') = a_X alpha.       (4.1)
```

It induces `psi:C_(X')->C_X` by

```text
psi c_(X') = c_X phi.                                  (4.2)
```

Precomposition gives a chain map from the resolution for `X` to that for
`X'`.  If `phi'` is another choice, then

```text
phi'-phi = r c_(X')                                    (4.3)
```

for a map `r:C_(X')->E_X`.  Precomposition by `r` is an explicit chain
homotopy between the two comparison maps: at degree one its boundary is
precomposition by `(phi'-phi)`, and at degree two it is precomposition by
`c_X r`, which is the corresponding difference between the maps induced in
(4.2).

Consequently source multiplication in a bar is canonical up to chain
homotopy, while target multiplication is strict functoriality of the
covariant representables.  Equal composites give homotopic comparison maps,
so Boolean quotient squares commute in `K^b(proj Gamma)`.  A standard
nonminimal bar resolution strictifies these maps; the usual total-complex
sign turns commuting mesh/bar squares into anticommuting differentials.

For the exterior terms one should use the characteristic-free square-free
description

```text
Cr_r((W_i)_i)
 = direct_sum_(S subset labels, |S|=r) tensor_(i in S) W_i.             (4.4)
```

Tensor products of chain maps preserve chain homotopies, with the Koszul
signs.  Hence (4.4) carries the preceding homotopy-coherent comparisons and
their source-insertion assembly.  This proves the formal bar/mesh and
`Cr_r` compatibility; it does not supply a Q/S comparison map.

## 5. Defect tops and the AR first layer

Taking the semisimple top in (1.4) gives the canonical S-shore defect

```text
D_S(E)=top Omega^2_(right Gamma)(B_E)
      = direct_sum_(X notin E) top h_(C_X^E).          (5.1)
```

The multiplicity of the simple at `Z` is

```text
dim Hom(C_X^E,Z)/rad(C_X^E,Z) = [C_X^E:Z].             (5.2)
```

For nonprojective `Z`, the almost-split sequence ending in `Z` gives

```text
0 -> Hom(C_X^E,tau Z)
  -> Hom(C_X^E,theta Z)
  -> rad(C_X^E,Z) -> 0,                               (5.3)
```

with the usual projective boundary replacement.  Thus (5.2) is the terminal
degree-zero quotient of an actual AR mesh.  The dual construction applied to
(1.6) gives the Q-shore defect

```text
D_Q(E)=top Omega^2_(left Gamma)(B_E)                   (5.4)
```

and the meshes ending at its kernel labels.  The radical filtration of these
representables is finite and its associated layers are exactly the Iyama
ladders.

As a check on the decategorification, for either shore

```text
indicator(D(E)=0)
 = sum_(r>=0) (-1)^r dim Lambda^r D(E).                (5.5)
```

Together with (1.7)--(1.8), this identifies the two closure projectors with
the Euler characteristics of the two directed defect complexes.  Formula
(5.5) is equivalent-strength by itself; the new leverage is the ordered bar
normal form (2.2)--(3.4) and its mesh resolution.

## 6. Exact remaining comparison gate

The preceding argument settles the following parts of active O12 uniformly:

- coordinate marks have explicit minimal right and left approximation
  resolutions;
- the directed insertion rewrite terminates and has a unique one-shore
  normal form;
- its surplus is precisely the kernel of bar multiplication and is generated
  by finite mesh ladders;
- source multiplication is compatible with those resolutions up to an
  explicit homotopy; and
- the square-free exterior cross-effects assemble with the same homotopies
  and signs.

It does **not** identify forward and backward normal forms.  In particular,
uniqueness of the minimal resolution on one shore does not make the transpose
of a coordinate quotient into a coordinate quotient on the other shore.
This is the substantive part left open by the Boolean-square proposal in the
absorbed ChatGPT notes and by the rigid-intertwiner refutation in claim 77.

The exact next lemma is now narrower:

> **Directed mesh-surplus comparison lemma.**  Scheuer's pullback/pushout
> quotient lifts induce a pairing between the forward surplus kernels (3.4)
> and their backward analogues, compatible with the AR mesh resolutions and
> the square-free `Cr_r` hierarchy.  On every common-core fibre, its two
> totalizations preserve kept-set filtration and satisfy `XY=p`, `YX=q` on
> the Q/S closure-projector images.

This lemma is still target-strength at the last sentence.  Its new content is
that all input complexes and all one-shore reductions are now fixed by the
directed approximation algorithm; no generic coefficient, indecomposable-size
layer, or arbitrary AR-path choice remains.

## Proposed ledger changes

1. Add a proved/agent claim for the exact approximation resolutions
   (1.3)--(1.8) and the directed triangular normal form (2.2)--(2.6), noting
   the independent proof of the handed second-syzygy dictionary.
2. Record that the unmultiplied bars are the generator spaces of the minimal
   approximation algorithm and that their multiplication kernels are the
   exact mesh surplus.
3. Mark termination, one-shore minimal normal form, bar/mesh homotopy
   compatibility, and square-free exterior compatibility as proved; do not
   mark the cross-shore comparison or OP as proved.
4. Replace O12's broad construction request by the directed mesh-surplus
   comparison lemma in Section 6.
