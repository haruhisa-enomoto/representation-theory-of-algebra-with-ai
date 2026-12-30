Date: 2026-09-19T22:10:13+09:00
Agent: Codex (GPT-6)
Status: proved/agent; author-side proof checks, without an independent audit

# Scalar normalization by projective supports and free generators

The scalar-normalization stage of the multiplicative-basis proof admits
an elementary replacement. Thin projective modules construct a
multiplicative basis on the universal mesh-walk cover. Scalar
automorphisms and the mesh relations then show that its changes under
deck transformations come from values at objects. Finally, equations
along the free generators make the basis invariant and allow it to
descend.

This replaces the nonzero-product chain complexes, their homology
calculations, the auxiliary integer-grading argument, and the comparison
of free resolutions used for descent. The initial universal mesh-walk
cover and its evaluation equivalence remain. The argument works over
any algebraically closed field once these inputs are available. In
characteristic different from two, it completes the
[rigid quotient proof](2026-09-19-213834-rigid-quotients-remove-realization-away-from-two.md)
with fewer prerequisites. Section 6 also consolidates the ordinary
exceptional trace bounds.

The subsequent [integral and weight extension](2026-09-19-222513-integral-weights-and-mesh-gradings-from-object-values.md)
also removes homology and auxiliary module-gradability from the common
integral and fine-weight stages. It strengthens the replacement scope
recorded in Section 5 below; the present scalar proof is unchanged.

The later [selected-evaluation proof](2026-09-20-071836-scalar-normalization-without-covering-density.md)
weakens the input to Section 3: homogeneous projection gives local finite
type, and evaluation need only be fully faithful on the known lifted
modules. Its height argument also fixes actual arrows and removes the
last-radical-layer step. The stronger evaluation equivalence used in
the original proof below remains valid but is no longer needed.

We use right modules and compose paths from left to right. A thin
k-category has morphism spaces of dimension at most one and endomorphism
rings k. A directed category admits no oriented cycle of nonidentity
morphisms. A scalar weight assigns an element of an abelian group to
each nonzero morphism line, assigns one to identities, and satisfies

```text
w(x,y) w(y,z)=w(x,z) whenever the indicated composition is nonzero.
```

A weight comes from object values if w(x,y)=a_y/a_x. Connectivity below
means connectivity of the undirected graph of nonzero morphism spaces.
Only ordinary finite-dimensional representation theory, scalar
equations, and the retained elementary walk-cover construction are used.

## 1. Scalar weights on finite-type incidence posets

**Lemma 1.** Let P be a finite poset whose incidence algebra is
representation-finite over an infinite field. Every scalar weight on
P with values in any abelian group comes from object values.

**Proof.** Induct on the number of vertices. Choose a minimal vertex s,
put P'=P\{s}, and let U={y:s<y}. Full subposets have
representation-finite incidence algebras: induction from a full corner
is fully faithful and preserves indecomposability. Thus the induction
hypothesis applies to P'.

We first show that different connected components of U lie in different
connected components of P'. Otherwise choose two components U₁,U₂
inside the same component of P'. Put k at every vertex, let all
comparable maps in P' act by one, and let the maps s→y act by λ on
U₁ and by one on every other component of U, where λ∈k*. This is
a representation: if s<y<z, then y,z lie in the same component of U.
An isomorphism between two such representations has a constant vertex
scalar on each connected component of P'. Comparing its equations at
s→U₁ and s→U₂ forces the two parameters λ to agree. Infinitely
many modules of one fixed dimension contradict representation-finiteness.

Now take a weight with values in the stated abelian group. By induction,
rescale its object values so that its restriction to P' is one. Its
values on s→y are constant on each component of U. Since those
components lie in different components of P', a further constant
rescaling on each such component removes these values without changing
any weight in P'. Set the value at s to one. This proves the assertion.
∎

In particular, with one value fixed in each connected component, the
object values can be recovered as products of weights and their inverses
along fixed undirected walks. This recovery is a group homomorphism in
the weights. No homology or grading assertion is needed.

## 2. Adding an extremal vertex

Let T be a finite directed thin representation-finite k-category, and
let s be a source. Put T'=T\{s}. The radical of the right projective
T(s,−) has dimension at most one at each vertex. Its faithful quotient
of T' is the incidence category of a finite poset P.

Indeed, a surviving morphism acts nontrivially between one-dimensional
spaces. Two composable surviving morphisms have nonzero composite, since
their actions do. Choosing a vector in each nonzero module space
normalizes these actions and identifies the surviving category with
an incidence category. Directedness makes its order antisymmetric.
This is a quotient of T', so its incidence algebra is
representation-finite.

**Lemma 2.** A multiplicative basis of T' containing its identities
extends to such a basis of T. Moreover, if D(T) denotes the abelian
group of k*-valued scalar weights on T, restriction to T' is a split
surjection with kernel a product of copies of k*, one for each
connected component of P. The analogous statements hold for a sink.

**Proof.** For every y with T(s,y)≠0 choose a vector f_y. Write
b_yz for an old basis vector. On the surviving morphisms of P define
μ_yz by

```text
f_y b_yz=μ_yz f_z.
```

Associativity and multiplicativity of the old basis give
μ_yz μ_zw=μ_yw on P. Lemma 1 gives μ_yz=t_z/t_y. Replace f_y
by t_y f_y. Every nonzero product with an old basis vector now has
coefficient one. These and the identity at s are all the new products.

For the group assertion, restrict an old weight w to P. Lemma 1
gives values u_y, with one prescribed root value equal to one in each
component, such that w(y,z)=u_z/u_y. The new weights are exactly

```text
w(s,y)=c_D u_y,    y in the component D of P,
```

with one freely chosen c_D∈k* per component. Recovering u_y along
fixed walks makes this a group splitting. Reversing all morphisms proves
the sink case. ∎

The assertion includes an empty support: an isolated new vertex adds
only its identity and no scalar parameter.

**Corollary 3.** Suppose L is countable, locally bounded, directed and
thin, every finite full subcategory is representation-finite, and L
has an exhaustion by finite full subcategories in which each step adds
a source or a sink. Then L has a multiplicative basis containing all
identities. The group D(L) is a product of copies of k*, and hence is
divisible when k is algebraically closed.

**Proof.** Extend the bases successively by Lemma 2 and take their union.
Every composition belongs to a finite stage. The splittings in that
lemma identify a compatible sequence of weights with one independent
k* parameter for each successive kernel factor. This is a product,
since a weight has no finite-support requirement. Every element has an
nth root for every positive integer n, coordinate by coordinate. ∎

The required exhaustion exists for the category on the mesh-walk cover.
Its height and finite valency make the convex hull of a finite vertex
set finite. Enumerate the vertices and take increasing finite convex
hulls. Between two such hulls, add a maximal missing vertex below the
current set, or a minimal missing vertex above it; if neither exists,
add an incomparable vertex. Convexity excludes a missing vertex both
below and above the current set. Each addition preserves convexity and
adds a source, a sink, or an isolated vertex.

## 3. Scalar automorphisms on the mesh-walk cover

Retain the following inputs from
[scalar removal from normalized modules](2026-09-07-120830-scalar-removal-from-normalized-modules.md),
Sections 1–3. They precede its homology argument.

- The augmented mesh-walk complex K has free fundamental group G.
  Its universal cover K̃ carries the lifted scalar mesh category C̃.
  Every irreducible space is one-dimensional, and the categorical
  radical J of C̃ has a uniform nilpotence bound.
- The opposite full category on the lifted projectives is a category
  L as in Corollary 3. Evaluation identifies C̃ with ind(mod L).
- The group G acts freely on objects. Every homogeneous ray line of
  the original graded algebra has a unique lift from each prescribed
  starting object. These lifts constitute the nonzero morphism lines
  of L.

In the characteristic-different-from-two route, the original module
category has already been normalized before these inputs are used. The
evaluation argument therefore uses the original modules and does not
need a separate graded realization theorem.

**Proposition 4.** Every k*-valued scalar weight on L comes from
object values.

**Proof.** Multiplying each morphism line by its weight gives an
automorphism of L fixing its objects. The full group D(L) is abelian
and divisible by Corollary 3. It acts by transport of structure on
L-modules and preserves their supports. There are only finitely many
indecomposable isomorphism classes with a given finite support: restrict
to the corresponding finite full subcategory, which is
representation-finite. The image of D(L) in a permutation group on
these classes is finite, abelian and divisible, hence trivial.
Consequently every scalar automorphism fixes every indecomposable
isomorphism class.

Fix a weight λ and its scalar automorphism α. Choose isomorphisms of
the transported indecomposables with the original ones. They give an
object-fixing automorphism Φ of C̃. At projectives use the canonical
identifications, so that Φ restricts to α on their opposite category.
The automorphism acts on each irreducible line by a scalar w(a).

It preserves J and J² and acts on the quadratic relation kernel from
the tensor square of J/J² to J²/J³. At each mesh this kernel has one
relation line, with a nonzero coefficient at every mate pair. Therefore

```text
w(σa) w(a)=ν_X
```

is independent of the arrow a ending at X. Assign ν_X to the extra
walk edge t_X:τX→X. The weights respect every triangle of K̃.
Since K̃ is simply connected, products along walks give values q_X
on its objects such that w(a)=q_target(a)/q_source(a).

Conjugate Φ by these scalar object values to obtain Φ', with

```text
Φ'(f:X→Y)=(q_X/q_Y) Φ(f).
```

It acts as the identity on J/J². Since the radical grading is generated
by its arrows, it acts as the identity on every Jⁿ/Jⁿ⁺¹.

Now restrict to projectives. A nonzero space C̃(P_y,P_x) is
one-dimensional. Choose its largest radical degree n; uniform
nilpotence guarantees that it exists. Then
Jⁿ(P_y,P_x)=C̃(P_y,P_x) and Jⁿ⁺¹(P_y,P_x)=0. Hence Φ' acts
as the identity on this entire space. For the corresponding morphism
r:x→y of L this says

```text
(q_(P_y)/q_(P_x)) λ(r)=1.
```

Put a_x=q_(P_x)^(-1). We obtain λ(r)=a_y/a_x, as required. ∎

Only the action on the associated radical grading was normalized in
this proof. No assertion that Φ' fixes every morphism of C̃ is needed:
the one-dimensional projective spaces remove its possible higher-radical
terms exactly where the argument uses it. Likewise, arbitrary choices
of isomorphisms of transported modules suffice; they are not required
to give a coherent action of D(L) on the chosen module representatives.

## 4. Making the basis invariant

**Proposition 5.** Suppose a free group G acts by k-linear
automorphisms on a thin category L, freely on its objects. Assume that
L has a multiplicative basis and that every k*-valued scalar weight
on L comes from object values. Then L has a G-invariant multiplicative
basis.

**Proof.** Write b_xy for the chosen vector in a nonzero morphism line,
and choose free generators of G. For a generator g define d_g by

```text
g(b_xy)=d_g(x,y) b_(gx,gy).
```

Multiplicativity of the basis implies that d_g is a scalar weight.
Choose object values a_g(x) with d_g(x,y)=a_g(y)/a_g(x).
We seek nonzero object scalars f(x) satisfying

```text
f(gx)=a_g(x) f(x)                                      (4.1)
```

for every free generator g and every x. Each object orbit is a copy
of G. Its graph with edges x→gx is a Cayley tree, so choose f at
one root and extend along its edges using (4.1). Reverse traversal uses
the reciprocal of the same edge value. There are no further consistency
conditions.

Set b'_xy=(f(y)/f(x))b_xy. Object rescaling preserves every normalized
nonzero product. Moreover

```text
g(b'_xy)
 = (f(y)/f(x)) (a_g(y)/a_g(x)) b_(gx,gy)
 = (f(gy)/f(gx)) b_(gx,gy)
 = b'_(gx,gy).
```

Thus the basis is invariant under every generator and hence under G. ∎

Apply Corollary 3, Proposition 4 and Proposition 5 to the projective
category L on the mesh-walk cover. The resulting invariant basis
descends to exactly one vector in each homogeneous ray line of the
original algebra. Products lift uniquely, and hence downstairs are
zero or a selected basis vector. Identities remain fixed throughout.
The earlier endpoint-chain argument identifies these products with ray
products and gives adaptation to radical powers. This proves the
required normed multiplicative basis and ray linearization. Matrix
enlargement gives the nonbasic case as before.

## 5. Replacement scope and proof checks

For the characteristic-different-from-two branch, the proof is now

```text
graded mesh identification
  → finite presentation rigidity and rigid forbidden quotients
  → normalization of the original module category
  → homogeneous ray lines
  → universal mesh-walk cover and projective evaluation
  → projective-support basis extension
  → scalar automorphisms and free-generator descent.
```

Sections 1–4 replace Sections 4–6 of the original scalar-removal note.
They also remove the need to substitute the integer-grading argument
of the later [direct grading note](2026-09-19-171534-direct-grading-descent-and-deformation-density.md)
into that proof. The compatible-grading lemma itself remains useful
for later weight arguments in characteristic two. The present argument
does not assert all-coefficient cohomology vanishing or replace the
separate integral consequences used in that branch.

The new proof avoids higher homology, the proof that first homology is
free and then zero, module gradings obtained from roots of unity, and
equivariant free resolutions. It retains the initial cover, the proof
that its deck group is free, and projective evaluation. It therefore
does not remove covering techniques altogether.

The author-side checks cover the following mathematical points. The
projective-support category is a faithful quotient, so its finite
representation type and its nonzero-composition rule both hold. Basis
extension and weight extension use the same support but are distinct
assertions. The infinite weight group is an actual product of divisible
groups, not an unexamined inverse limit. The finite permutation image
is trivial because it is abelian and divisible; no rational action or
lifting of a torus action is assumed. Mesh weights come from the
quadratic radical relation kernel, so no exact preservation of chosen
quadratic representatives is assumed. One-dimensional projective Homs
eliminate the remaining higher-radical errors. Finally, equation (4.1)
uses freeness both of the group and of its object action; the displayed
calculation verifies the direction of the rescaling.

These are author-side checks of a new proof, not an independent audit.
No live manuscript edit or new computation is part of the result.

## 6. One ordinary calculation for all three exceptional trees

There is also a small consolidation of the retained calculation input.
Let

```text
R_m=k⟨x,y⟩/(x^m,y³,(x+y)²),
T_m=R_m/([R_m,R_m]+span{x^q,y^q,(x+y)^q:q≥1}).
```

The quotient defining T_m is a quotient of vector spaces. The arm
reduction identifies T_m as a source of upper bounds for positive
ordinary traces in E₆,E₇,E₈ when m=3,4,5 respectively. Word degree
is half the path degree. The same arm argument applies in all three
cases: move a return to the center, and kill powers of an individual
arm by moving them to its leaf.

The [existing cyclic-word calculation](2026-09-07-113234-elementary-exceptional-mesh-calculations.md),
Sections 1–3, gives, when 2 is invertible,

```text
(T_5)_+=span{[yx²], [yx⁴], [(yx³)(yx⁴)]},
3[yx²]=5[yx⁴]=3[(yx³)(yx⁴)]=0.
```

The quotient maps R₅→R₄ and R₅→R₃ induce surjections on T.
In both targets the last two displayed generators vanish because they
contain x⁴. Thus both E₆ and E₇ have only the possible ordinary trace
class in path degree six, annihilated by three. A separate ordinary E₆
trace calculation can be omitted. The reflected E₆ twisted trace still
needs its existing short argument; this quotient observation does not
address twisted traces. No new nonvanishing claim or finite computation
is used.

## Canonical implications

The normed-basis theorem outside characteristic two has a scalar
normalization proof using projective supports, scalar automorphisms and
free-generator equations, without homology or cohomology in that stage.
The preceding rigid-quotient simplification remains in force. Ordinary
exceptional trace bounds can all be deduced from the single E₈ cyclic-word
calculation, with the E₆ reflection treated separately. The theorem's
scope and its proved/agent status are unchanged.
