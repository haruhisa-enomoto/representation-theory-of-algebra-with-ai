# Representation-finite algebras have Cartan determinant one over an algebraically closed field

Date: 2026-08-18T20:43:37+09:00

Agent: codex; the proof synthesis was independently audited by internal agents
`boundary_countermodel` and `pure_chain_toeplitz`

## Status

The theorem below is proved/agent.  Its standardness, ordinary no-loop,
mesh-category, and graded-Cartan inputs are proved/literature with the exact
locators recorded below.  I did not locate the combined Cartan-determinant
statement as a theorem in the searched literature.  The closest classical
antecedent, the determinant-one theorem for the full Hom matrix, is separated
from the present result below.

The algebraically closed hypothesis is genuine for this proof: the cited
ray-category standardness theory is stated over an algebraically closed field.
No selfinjectivity assumption is used.

## Theorem

Let `A` be a finite-dimensional representation-finite algebra over an
algebraically closed field.  If `A` has finite global dimension, then

```text
det C(A)=1.
```

## Proof

Cartan matrices, representation type, and global dimension are invariant under
passage to a basic Morita-equivalent algebra.  Connected components give block
diagonal Cartan matrices.  It is therefore enough to suppose that `A` is basic
and connected.

### 1. Representation-finite forces distributive

Bongartz works throughout over an algebraically closed field with basic
connected algebras.  His quoted theorem of Ringel says that a
non-distributive algebra has an accessible indecomposable module in every
positive dimension.  Such an algebra is representation-infinite.  Hence our
representation-finite `A` is distributive.

Let `P=vec(A)` be its ray-category.  For a finite distributive category,
Bongartz proves that `A` is representation-finite if and only if `P` is
representation-finite.  Thus `P` is representation-finite, and in particular
mild.

Sources: Bongartz, *On representation-finite algebras and beyond*,
arXiv:1301.4088v2, source lines 89--98, 166--209, and 786--797.

### 2. Finite global dimension forces standardness

If `char k != 2`, Bongartz's multiplicative-basis theorem says directly that
a distributive category with mild ray-category is standard:

```text
A ~= kP.
```

Suppose `char k=2`.  Bongartz's characteristic-two classification says that
every distributive category with ray-category `P` is a form `kP_N`, indexed by
a subset `N` of the troublesome penny-farthings, and that a nonempty `N`
gives a nonstandard form.  Every such penny-farthing contains the arrow `rho`,
an ordinary-quiver loop.  More precisely, a contour is defined by two paths
in the ordinary quiver `Q_A`, and the penny-farthing contour has
`w=rho^2` with the same start and end; hence `rho` is an arrow
`x_0->x_0` of `Q_A`.  This does not rely on the generally false assertion
that the quiver of the auxiliary full ray subcategory `P(C)` is a subquiver
of `Q_A`.  The characteristic-two forms have the same ordinary quiver as the
ray-category.

On the other hand, finite global dimension forces the ordinary quiver of `A`
to be loopless by the classical no-loop theorem.  The characteristic-two
exceptional set is therefore empty, so `A` is standard in characteristic two
as well.  The stronger local conclusion that a simple at a loop has infinite
projective dimension is not needed here.

Sources:

- Bongartz, arXiv:1301.4088v2, source lines 315--325 for characteristic not
  two; lines 337--340, 445--489, and 750--766 for the common quiver,
  penny-farthing loop, and characteristic-two forms.
- Happel--Zacharia, *Algebras of finite global dimension*, Theorem 2.2,
  Abel Symposia 8 (2013), 95--113; arXiv:1209.2093v1, source lines 94--96
  and 498--523.  Their Theorem 2.3 records the stronger local version.

### 3. A standard representation-finite algebra has a positive grading

Let `Gamma` be the Auslander--Reiten quiver of the standard form `kP`.
Bongartz's projective-corner theorem identifies `kP` with the full subcategory
of the mesh category `k(Gamma)` on the projective vertices.

The mesh category is the path category of `Gamma` modulo the mesh relations,
and every mesh relation is a sum of paths of length two.  Consequently path
length defines an `N`-grading on `k(Gamma)` and restricts to the full
projective subcategory.  Transporting it across the standard-form
isomorphism gives

```text
A=direct_sum_(d>=0) A_d,       A_0~=k^n.
```

Put `A_+=direct_sum_(d>0) A_d`.  This is an ideal.  Since `A` is finite
dimensional, only finitely many degrees occur and `A_+` is nilpotent.  Since
`A/A_+ ~= k^n` is semisimple, it follows that

```text
rad A=A_+.
```

The grading here is the mesh-path grading on the projective corner.  It need
not be the ordinary path-length grading of a ray-category presentation, and
the projective corner need not be generated in degree one or be a quadratic
algebra.

Sources: Bongartz, arXiv:1301.4088v2, source lines 938--944 for the homogeneous
mesh relations and 1044--1055 for the projective-corner theorem.

### 4. Apply the graded Cartan theorem

Wilson's graded Cartan theorem, equivalently Saorin's Corollary 1.9, says that
if a left Artinian ring has a positive `N`-grading whose positive part is its
Jacobson radical, then finite global dimension forces its Cartan determinant
to be one.  The grading constructed in Step 3 has exactly these properties.
Therefore `det C(A)=1`.

Source: Manuel Saorin, *Monoid gradings on algebras and the Cartan determinant
conjecture*, Proc. Edinburgh Math. Soc. 41 (1998), 539--551, Corollary 1.9;
local page-delimited derivative
`references/derived/text/saorin-monoid-gradings-cartan.txt`, lines 253--257.

## Stronger standard-host corollary

Let `H` be any standard representation-finite algebra over an algebraically
closed field, let `N` be a basic finite direct sum of indecomposable
`H`-modules, and put

```text
B=End_H(N)^op.
```

If `B` has finite global dimension, then `det C(B)=1`.

Indeed, the classical standardness statement is an equivalence
`ind H ~= k(Gamma_H)`.  The summands of `N` select a full vertex subcategory
of this mesh category, and its category algebra is `B` up to the harmless
opposite convention.  This is the full subcategory, retaining morphisms
represented by paths through unselected vertices; it is not the mesh category
of the induced subquiver.  It inherits the ambient mesh-path grading, has
degree zero `k^s`, and has radical equal to its positive-degree part.
Saorin's corollary applies again.

For the equivalence between the ray and mesh versions of standardness, see
Bongartz, arXiv:1301.4088v2, source lines 983--984 and 1044--1053.  The
classical formulation `ind H ~= k(Gamma_H)` is also stated explicitly in
arXiv:2006.14289v1, source line 278.

Consequently, over an algebraically closed field of characteristic different
from two, no partial-Auslander algebra built from a representation-finite
host can be a finite-global-dimension Cartan counterexample: every such host
is standard.  In characteristic two, the only unresolved hosts for this
stronger corollary are the nonstandard penny-farthing forms.  The main theorem
above still covers the host algebra itself, because its own finite global
dimension excludes those forms.

## Relation to the classical full Hom-matrix theorem

The stronger standard-host corollary should be distinguished from a classical
determinant-one theorem for the *full* Hom matrix.  If `H` is
representation-finite and

```text
M_all=direct_sum_(X in ind H) X,
```

then Wilson's Proposition 2.4 records, under his standing split-basic
assumption, that

```text
D=(dim_k Hom_H(X,Y))_(X,Y in ind H)
```

has determinant one.  Up to transpose and opposite conventions, `D` is the
Cartan matrix of the full Auslander algebra `End_H(M_all)`.  Igusa--Todorov,
Corollary 7.9, prove the corresponding Artin-algebra result with the appropriate
division-ring lengths and no ground-field assumption.  Wilson's independent
argument is the algebraically closed case; his arbitrary-field discussion
already invokes the Igusa--Todorov result.

This antecedent does not prove the main theorem above: `C(H)` is only the
projective--projective principal submatrix of `D`, and `det D=1` does not
control the determinant of that principal submatrix.  Nor does it subsume the
standard-host corollary for an arbitrary partial sum `N`.  The classical
result has the complete additive generator and requires no finite-global-
dimension hypothesis on `H`; the corollary above allows arbitrary `N` whose
endomorphism algebra has finite global dimension, but requires `H` to be
standard.

Sources:

- George V. Wilson, *The Cartan Map on Categories of Graded Modules*,
  J. Algebra 85 (1983), 390--398, Proposition 2.4; local derivative lines
  579--647.
- Kiyoshi Igusa and Gordana Todorov, *Radical Layers of Representable
  Functors*, J. Algebra 89 (1984), 105--147, Corollary 7.9; local derivative
  lines 2852--2990.

## Relation to the tau-category pivot

Iyama's finite tau-category results justify the owner's proposed
combinatorial reduction: the valued Auslander--Reiten quiver recursively
determines all radical layers and hence the Hom and Cartan matrices, and his
recognition theorem characterizes the finite valued translation quivers that
occur as module-category AR quivers.  Exact locators are
`references/items/arxiv/math0307392v1/source/TAU4new.tex`, lines 399--445,
679--705, and 882--957.

That reconstruction is not, by itself, a determinant-sign argument: the same
source does not read finite global dimension off the valued translation
quiver.  A separate rejective-chain shortcut also fails in general because a
singleton is two-sided rejectable only at a projective-injective vertex; see
arXiv:math/0311281v1, source lines 587--615 and 668--675.  The proof above
uses the stronger global payoff of the representation-finite hypothesis.
Standardness turns the whole algebra into a projective corner of one
homogeneous mesh category, after which the graded Cartan theorem settles the
sign at once.

## Canonical implications

- The Cartan determinant conjecture holds for every representation-finite
  finite-dimensional algebra of finite global dimension over an algebraically
  closed field, in every characteristic.
- Any counterexample over an algebraically closed field must be
  representation-infinite.
- A partial-Auslander construction using a representation-finite host is not
  excluded only when the host is a characteristic-two nonstandard form.
  Standard representation-finite hosts cannot produce a determinant-negative
  finite-global-dimension endomorphism algebra from any basic module.
- The field-descent problem is separate: this proof makes no assertion for a
  representation-finite algebra over a non-algebraically-closed field whose
  scalar extension need not remain representation-finite.
