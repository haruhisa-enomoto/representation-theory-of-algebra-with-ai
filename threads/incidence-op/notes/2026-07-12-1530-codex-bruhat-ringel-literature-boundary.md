Date: 2026-07-12 15:30 JST
Agent: codex
Type: handoff

# Literature boundary: the one nonhereditary Young-product theorem, and why Ringel duality does not enumerate all coordinate ideals

## Outcome

The checked literature contains one exact named-class enumeration beyond
hereditary algebras, but no extension of the ORT Coxeter theorem to the
representation-directed, tilted, l-hereditary, or incidence classes.

The positive result is Apolonia Gottwald's theorem for algebras of **colocal
type**.  Over an algebraically closed field it identifies the full lattice of
submodule-closed additive subcategories with a product of rectangular Young
lattices.  In the notation explained below,

```text
L_S(A) is isomorphic to product_(m in Q_0) Y^(k_m+1,l_m+1),             (0.1)

R_S(A;q) = product_(m in Q_0)
           Gaussian(k_m+l_m+2,k_m+1).                                 (0.2)
```

Dualizing gives the corresponding quotient-closed theorem for algebras of
**local type**.  Through the Auslander coordinate-ideal dictionary, (0.1)
therefore is an exact one-sided projective-coordinate-ideal enumeration.
Each Young factor is the Bruhat poset of a Grassmannian parabolic quotient,
not generally a principal interval in the full Bruhat order.

This is a genuine nonhereditary theorem, but it is not a new route for the
incidence campaign:

- Gottwald characterizes colocal-type algebras as a one-sided branching
  subclass of string algebras;
- an incidence algebra in this subclass has no diamond and no undirected
  Hasse cycle, so its bound quiver has no commutativity relation and is
  hereditary;
- the theorem controls only one of `L_Q(A)` and `L_S(A)` unless `A` is both
  local and colocal, whose basic connected examples are Nakayama-type and
  already belong to the earlier string/Nakayama scope.

For the requested canonical classes, the exact literature boundary is thus:

```text
ORT / Gottwald Weyl-group enumeration: hereditary module categories only;
Armstrong / PDS: pure Coxeter combinatorics until an algebraic realization is proved;
Iyama / Tsukamoto: all-coordinate projectivity tests, but no enumeration;
Ringel duality: a chosen highest-weight structure and usually a different algebra,
                not all coordinate idempotent ideals of one Auslander algebra.
```

No exact theorem was found that identifies all quotient-closed additive
subcategories of a nonhereditary representation-directed, tilted,
l-hereditary, or incidence algebra with a Bruhat interval, sorted subwords, or
positive distinguished subexpressions.  This is a scoped search result, not a
claim that no such theorem can exist anywhere.

## 1. Exact nonhereditary hit: algebras of colocal/local type

Gottwald defines an object to be colocal when its socle is simple, and a
category/algebra to be of colocal type when every indecomposable is colocal:

```text
references/items/papers/
  gottwald-the-lattice-of-subobject-closed-subcategories-and-colocal-type/
  source/The Lattice of Subobject Closed Subcategories and Colocal Type.tex:
  328-340.
```

For a basic algebra `A=kQ/I` of colocal type, she proves the equivalent quiver
description

```text
A is a string algebra and no vertex of Q starts more than one arrow;          (1.1)
```

see lines `1670-1682`.  In particular every indecomposable is one of the
explicit two-arm string modules described at lines `1728-1760`.

For a vertex `m`, let the at most two maximal nonzero paths ending at `m` have
lengths `k_m` and `l_m`, with the paper's convention `l_m=0` in the one-path
case (`1764-1772`).  The modules with simple socle at `m` form a rectangular
grid, and the global submodule-closed lattice splits over the vertices.  The
exact theorem is:

```text
L_S(A) = S(mod A) isomorphic to product_(m in Q_0) Y^(k_m+1,l_m+1),           (1.2)
```

where `Y^(a,b)` is the lattice of Young diagrams in an `a`-by-`b` rectangle.
The product decomposition, definition of the Young factors, theorem, and
rank-visible proof are at lines `1789-1803`, `1828-1858`, and `1860-1915`.

The isomorphism is grade preserving.  Locally a closed subcategory is sent to
the partition

```text
lambda_C=(j_0+1,...,j_alpha+1),                             (1.3)
```

at lines `1882-1904`; its boxes are exactly the selected grid modules.  Since

```text
sum_(lambda subset a-by-b rectangle) q^|lambda| = Gaussian(a+b,a),           (1.4)
```

(0.2) follows with `a=k_m+1`, `b=l_m+1`.

Applying the theorem to the opposite category gives the dual statement:
if every indecomposable module is local (simple top), then its
quotient-closed lattice is the corresponding product of Young rectangles.
With the campaign convention

```text
Gamma=End_A(direct-sum ind A),   I_C=Gamma e_C Gamma,
```

this is equivalently a product formula for the right-projective coordinate
ideals in the local-type case, while (1.2) gives the left-projective formula
in the colocal-type case.

### 1.1 Exact Coxeter interpretation and its limitation

`Y^(a,b)` is the parabolic Bruhat poset of Grassmannian minimal coset
representatives for

```text
S_(a+b) / (S_a x S_b),                                      (1.5)
```

with Coxeter length equal to the number of boxes.  Thus Gottwald's formula is
a product of Grassmannian/parabolic Bruhat enumerators.

It is important not to strengthen this to a principal Bruhat-interval theorem.
For example, `Y^(1,2)` has three elements, whereas the full lower Bruhat
interval below a reduced length-two word `s_1s_2` has four elements
`e,s_1,s_2,s_1s_2`.  The correct object in (1.5) is the parabolic quotient.

### 1.2 Why it gives no nonhereditary incidence case

For an incidence algebra, all relations identify parallel saturated paths.
Condition (1.1) forbids branching on the relevant side.  A diamond requires
such branching, and every acyclic orientation of an undirected Hasse cycle
has a source on the cycle with two outgoing Hasse arrows.  Hence an incidence
algebra satisfying (1.1) has a forest Hasse quiver and no relations: it is a
hereditary path algebra.  The dual local-type condition gives the same
conclusion with the arrows reversed.

Thus the only exact nonhereditary enumeration located in this search does not
enlarge the incidence target beyond the already-settled hereditary part.

## 2. Exact scope of the Weyl, sorting, and PDS theorems

### 2.1 Oppermann--Reiten--Thomas

ORT assume a finite acyclic quiver `Q`, an algebraically closed field, and the
category of finite-dimensional **right modules over the path algebra `kQ`**:

```text
references/items/papers/
  oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/
  source/arxiv_2014-01-10.tex:249-267, 400-420.
```

Their theorem gives a bijection

```text
W_Q <-> cofinite additive quotient-closed subcategories of mod kQ.           (2.1)
```

The explicit leftmost-subword description is at lines `453-500`, and the
preprojective-ideal realization `C(I_w)` is at `502-527`.  Crucially,

```text
ell(w) = number of missing indecomposable preprojective modules,             (2.2)
```

at lines `1729-1747`.  If `Q` is Dynkin, every module is preprojective and
every subcategory is cofinite, so (2.1)--(2.2) give the full graded theorem.
For non-Dynkin hereditary algebras they enumerate only cofinite subcategories,
not a finite representation-finite class beyond Dynkin.

ORT themselves keep the algebra hereditary throughout.  Their later
submodule statement is again for `mod kQ`; in finite type it uses duality and
preprojective ideals (`2583-2600`).  Their PDS discussion is the type-A
Grassmannian interpretation of leftmost reduced subwords (`3102-3159`), not a
theorem for tilted hearts.

### 2.2 Gottwald's Weyl theorem

Gottwald extends the **field scope**, not the algebra scope.  Her exact
hypothesis is a hereditary Artin algebra over an arbitrary field:

```text
references/items/papers/
  gottwald-cofinite-submodule-closed-categories-and-the-weyl-group/
  source/gottwald_1705.04280.tex:45-76.
```

The complement of the leftmost word is defined at lines `501-518`, and the
bijection with cofinite submodule-closed subcategories is stated at
`532-549`.  No tilted, representation-directed, or l-hereditary extension is
asserted.

### 2.3 Armstrong supplies the combinatorial target, not its realization

For any Coxeter system and word `omega`, Armstrong takes the lexicographically
first reduced subword for each represented group element.  The sorted supports
form a supersolvable antimatroid:

```text
references/items/papers/armstrong-the-sorting-order-on-a-coxeter-group/
  source/sorting_JCTA.tex:62-89, 595-634.
```

After replacing `omega` by the reduced union of its sorted supports, the
underlying group set is the lower Bruhat interval
`[e,<omega>]_Bruhat` (`636-647`).  This theorem is purely Coxeter-theoretic.
It says that a reduced word defines a candidate convex geometry; it does not
say that the quotient-closed geometry of a tilted or incidence algebra is that
candidate.  Positive distinguished subexpressions are another canonical
description of the same lexicographic representatives, not an independent
module-theoretic realization theorem.

### 2.4 Nearby reduced-word representation theory is still not the target

Amiot--Iyama--Reiten--Todorov prove that `c`-sortable words yield finite
torsion-free classes of the hereditary category `mod kQ`:

```text
references/items/arxiv/1002.4131/source/csortable5.tex:
  116-154, especially 138-140.
```

These classes are extension closed in addition to being submodule closed;
they are not all additive submodule/quotient-closed subcategories, and the
ambient algebra remains `kQ`.

Iyama--Reiten's reduced-word endomorphism algebras are a different nearby
result.  For a standard cluster-tilting object in `Sub Lambda_w`, the algebra

```text
Gamma_w=End_(Lambda_w)(M_w)
```

is a **2-Auslander algebra**, strongly quasi-hereditary and `Delta`-serial;
its Ringel dual is `End_(Lambda_w)(tilde-Omega M_w)`:

```text
references/items/arxiv/1002.3247/source/2AUS_ALGEBRA.tex:
  145-193, 247-315.
```

The simple-summand lemma at `212-227` makes the ideals in one chosen deletion
chain projective on both sides.  It does not classify arbitrary coordinate
subsets.  Moreover these are relative 2-Auslander algebras, not the ordinary
Auslander algebras whose coordinate ideals encode `L_Q(A)` and `L_S(A)`.
The smallest failure of the tempting identification is recorded in
`2026-07-12-1450-codex-2auslander-cut-obstruction.md`.

## 3. Exact Ringel/quasihereditary boundary

### 3.1 What is all-coordinate

Iyama's theorem really is all-coordinate.  In campaign right-module
conventions, for every `C subset ind A`,

```text
C quotient closed  iff  (Gamma e_C Gamma)_Gamma is projective,
C submodule closed iff  _Gamma(Gamma e_C Gamma) is projective.               (3.1)
```

The direct proof and corrected source lines are in
`2026-07-12-1500-codex-iyama-coordinate-ideal-reformulation.md` and
`2026-07-12-1510-codex-coordinate-ideal-audit-correction.md`.  Tsukamoto's
modern statement is also explicit:

```text
references/items/papers/tsukamoto-strongly-qh-algebras-and-rejective-subcategories/
  source/main.tex:750-780.
```

Neither Iyama nor Tsukamoto enumerates the idempotents satisfying either side
of (3.1).

### 3.2 Quasiheredity selects chains, not all safe coordinates

For any artin algebra of global dimension at most two, Tsukamoto constructs a
complete total right rejective chain and, separately, a complete total left
rejective chain (`1132-1158`).  These are selected nested sequences of
coordinate ideals.  The theorem neither pairs the two chains nor covers all
right/left projective coordinate ideals.

The distinction is strict.  The Auslander algebra of the hereditary fork
`1<-2->3` has global dimension two but no common strongly heredity chain
(`1241-1256`).  More generally, for a representation-finite algebra `A`, its
Auslander algebra admits a two-sided strongly quasi-hereditary structure
exactly when `A` is Nakayama (`1298-1316`).  Thus ordinary Auslander-algebra
quasiheredity cannot supply a common left/right coordinate shelling outside
the already-understood Nakayama class.

### 3.3 Ringel duality is order-dependent and changes the algebra

For a **chosen** quasi-hereditary order, the characteristic tilting module
`T` defines

```text
R(Gamma)=End_Gamma(T)^op,
```

which is quasi-hereditary for the opposite order; see Tsukamoto
`1261-1268`.  Ringel self-duality is introduced as an additional property at
`1270-1275`.  The precise one-sided statement is that the Ringel dual of a
right-strong structure is left-strong (`1294-1296`; also
`ringel-iyama-finiteness-via-strongly-qh-algebras/source/main.tex:671-684`).

This has three load-bearing consequences.

1. `T` depends on the selected highest-weight order, while the sums in (3.1)
   range over every coordinate subset independently of an order.
2. Ringel duality lands in `R(Gamma)`, not generally in `Gamma` or
   `Gamma^op`.
3. Even after an accidental self-dual identification, the theorem concerns
   the chosen standard/costandard filtrations.  It does not state that
   `Gamma e_C Gamma` is sent to a coordinate ideal generated by a subset of
   primitive idempotents.

The canonical Auslander tilting--cotilting module which simultaneously
detects the two homological sides is also not automatically the
characteristic tilting module of a quasi-hereditary order.  The exact
Nakayama obstruction is proved from Ringel and Tsukamoto in
`threads/op-invariance/notes/2026-07-12-0030-characteristic-ringel-coordinate-no-go.md`.

Hence Ringel duality gives no published aggregate identity

```text
sum_(C: I_C right projective) q^|C|
 = sum_(C: I_C left projective) q^|C|.                    (3.2)
```

An internal primitive-coordinate permutation is already impossible for the
hereditary `A_3` fork, whose quotient and submodule singleton-closure size
multisets are different.  A non-coordinate aggregate Ringel construction is
not logically excluded, but proving that it has the rank fibers in (3.2)
would be new target-strength content, not a consequence stated in the checked
duality theorems.

## 4. Search scope and verdict

I searched the canonical local source corpus under the exact terms

```text
quotient/factor/submodule/subobject closed,
representation-directed, tilted, l-hereditary, incidence,
Weyl, Bruhat, sorting, reduced word, PDS,
rejective, projective idempotent ideal, Ringel dual, Auslander algebra.
```

Only the two Gottwald papers and ORT contain the exact additive
quotient/submodule-closed terminology together with Weyl/sorting enumeration.
I then checked their cited reduced-word neighbors (AIRT and Iyama--Reiten), the
Iyama--Tsukamoto rejective sources, Ringel's strongly quasi-hereditary source,
and the local paper on quasi-hereditary structures.  Targeted web searches for
the same conjunctions returned these sources and papers on torsion classes or
Auslander--Dlab--Ringel algebras, not an all-additive-subcategory theorem for
the requested classes.

The resulting precise literature no-go is:

> The published Coxeter realization is tied to the hereditary path algebra and
> its preprojective ideals.  General rejective/quasihereditary theory translates
> every coordinate test but only constructs chosen chains.  Ringel duality
> reverses a chosen highest-weight structure over a generally different
> algebra.  None of these theorems supplies the missing realization or the
> aggregate left/right coordinate-ideal enumerator for representation-finite
> tilted, l-hereditary, or incidence algebras.

## Proposed ledger changes

- Record the exact positive neighboring theorem: for colocal-type algebras,
  `L_S` is the product (1.2), with Gaussian profile (0.2); dually, local-type
  algebras have the quotient-closed formula.  Note that these are products of
  Grassmannian parabolic Bruhat posets, not principal full Bruhat intervals.
- Record the incidence limitation: the local/colocal-type overlap in incidence
  algebras is hereditary, so this adds no nonhereditary campaign case.
- Under the literature route boundary, record that ORT/Gottwald Weyl theorems
  remain hereditary, while Iyama--Tsukamoto and Ringel give respectively
  all-coordinate tests and chosen-chain duality, with no all-coordinate
  enumerator symmetry.
