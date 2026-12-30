# Countable approximation categories and geometric limits

Date: 2026-09-11T23:45:08+09:00
Agent: /root

Evidence: proved/agent. The arguments below extend the available
field-change methods and exclude a class of possible infinite
relative-projective limits. They do not establish relative finiteness.

Let k be an uncountable algebraically closed field, A a
finite-dimensional k-algebra, and K/k any field extension. Modules
are right modules. Subcategories of mod A are full, additive and
closed under summands and isomorphisms. Write

```
A_K = K⊗_k A,             X_K = K⊗_k X,
R_K = add{X_K : X∈R}.
```

Countable means at most countably many indecomposable isomorphism
classes. It does not mean countably many morphisms.

## Arbitrary scalar extension of countable subcategories

**Theorem 1.** Suppose R is countable. Then R_K is contravariantly
finite if and only if R is, and R_K is covariantly finite if and
only if R is. Also R_K is extension-closed if and only if R is.
The assignment X↦X_K is a bijection on indecomposable isomorphism
classes between R and R_K.

In particular, if C is countable and satisfies the AUS-036
hypotheses, so does C_K, and

```
P(C_K) = add{P_K : P∈P(C)},
I(C_K) = add{I_K : I∈I(C)}.
```

Each relative count is preserved exactly, whether finite or infinite.

### Scalar extension and summands

For finite A-modules X,Y, Hom and Ext¹ commute with field extension.
If X is indecomposable, End_A(X) is a finite-dimensional local
k-algebra with residue field k. Tensoring its radical with K gives
a nilpotent ideal with quotient K in End_{A_K}(X_K). This is its
radical, so X_K remains indecomposable.

We will also use reflection of additive membership over any field
extension L/F. For finite modules U,V over a finite-dimensional
F-algebra, U∈add V is equivalent to the identity of U belonging to
the image of the composition pairing

```
Hom(V,U) ⊗_F Hom(U,V) → End(U).
```

This is a linear-image condition and is reflected by faithful flatness.
Thus U_L∈add V_L implies U∈add V. Applying this to indecomposables,
and then using Krull–Schmidt, proves the asserted bijection. It also
shows that every object of R_K is isomorphic to X_K for some X∈R.
The same statements hold without the countability or uncountability
assumptions, provided k is algebraically closed.

### Approximation at a generic point

Enumerate the indecomposables of R as R₁,R₂,… and put
Q_n=R₁⊕⋯⊕R_n. A finite list can be repeated; R=0 is immediate.
For a finite module N over a field extension F/k, an evaluation map
from a finite sum of copies of (Q_n)_F is a right R_F-approximation
exactly when, for every i, the pairing

```
Hom((R_i)_F,(Q_n)_F) ⊗_F Hom((Q_n)_F,N)
                    → Hom((R_i)_F,N)                       (1)
```

is surjective. Here the evaluation map uses an F-basis of
Hom((Q_n)_F,N). Surjectivity for the enumerated indecomposables
also gives factorization for their sums and summands.

Fix an irreducible closed subvariety V of the affine variety of
m-dimensional A-modules, with tautological family N_v. For each
i,n let U_ni be the constructible locus on V where (1) is
surjective. To see constructibility over every residue field,
write the relevant Hom spaces as kernels of matrices with regular
entries. A finite rank stratification makes these kernels vector
bundles. Composition then becomes a map of vector bundles, whose
surjectivity is a determinantal open condition on each stratum.

Let U_n be the subset of V(k) on which all the conditions U_ni
hold. It need not be constructible. If R is contravariantly
finite, then

```
V(k) = ⋃_{n≥1} U_n.                                      (2)
```

Indeed, a right approximation of N_v has its domain in add Q_n
for some n. Replacing it by the evaluation map gives (1).

An irreducible variety over an uncountable algebraically closed
field is not a countable union of proper closed subsets on its
k-points. For completeness, reduce by finite Noether normalization
to affine space. Images of proper closed subsets remain proper
closed subsets there. Choose a countable subfield containing the
coefficients of all their defining equations. An uncountable
algebraically closed field has enough algebraically independent
elements over that subfield to give a point outside all the
subsets. The zero-dimensional case is immediate.

Consequently some U_n in (2) is dense. For each i its containing
constructible set U_ni is then dense, so it contains the generic
point η of V. Pairing (1) is therefore surjective over k(V) for
all i, with this one n. The evaluation map supplies a right
R_{k(V)}-approximation of N_η.

Now let N be any finite A_K-module. Choose its matrix coordinates
and let V be their irreducible closure over k in the relevant
module variety. The coordinates induce an embedding k(V)→K,
and N is the scalar extension of its generic-point module.
Surjectivity of every pairing (1) survives this field extension.
This proves contravariant finiteness of R_K.

Applying the argument to the finite duals D_k R over A^op proves
covariant finiteness. Finite-dimensional duality commutes with
field extension here.

### Reflection of approximations

For completeness, reflection needs neither countability nor any
restriction on the field extension. Let N∈mod A and suppose N_K
has a right R_K-approximation. Its domain is a summand of Q_K
for some Q∈R. Precomposing with a split projection gives a right
approximation Q_K→N_K. This map factors through the scalar
extension of the evaluation map

```
g: Q^{dim_k Hom_A(Q,N)} → N.
```

Therefore Hom_{A_K}(X_K,g_K) is surjective for every X∈R.
Faithful flatness makes Hom_A(X,g) surjective. Thus g is a
right R-approximation. Duality gives the other assertion.

### Extension closure

Suppose R is extension-closed and X,Y∈R. Realize extensions of
X by Y using block matrices on the fixed vector space Y⊕X.
The off-diagonal entries form the finite-dimensional vector space
Z¹ of cocycles satisfying the representation identities. Its
formation commutes with field extension. Every extension of X_K
by Y_K is represented by a K-point z of Z¹.

Let V be the irreducible closure of z over k. Enumerate the
objects of R of dimension dim X+dim Y as M₁,M₂,…; there are
at most countably many because each is a finite sum of
indecomposables from a countable list. For each j, the locus in
V where the middle term is geometrically isomorphic to M_j is
constructible: it is the inverse image of a general-linear-group
orbit under the regular block-matrix family. These loci cover
V(k), since every extension over k has its middle in R.

Some such locus is dense, by the same countable-cover argument.
It contains the generic point, so the generic middle term becomes
isomorphic to (M_j) after extending to an algebraic closure of
k(V). Reflection of additive membership puts it in add(M_j)_{k(V)}.
Extending to K shows that the middle represented by z lies in
R_K. Every object of R_K is a scalar extension of an object of
R, so this covers all extensions in R_K.

Conversely, tensor an extension of X,Y∈R with K. If R_K is
extension-closed, its middle term belongs to add Q_K for some
Q∈R. Reflection of additive membership puts the original middle
in R. This proves reflection of extension closure.

Finally, flat Ext¹ base change and the bijection on indecomposables
identify the relative projective and injective families. ∎

## Rigidity supplies countability

A rigid module X satisfies Ext¹_A(X,X)=0. For each fixed dimension,
there are only finitely many isomorphism classes of rigid modules
over an algebraically closed field.

Here is the usual tangent-space argument in the form needed here.
The tangent space to the representation scheme at X consists of
matrix cocycles; the tangent space to its change-of-basis orbit
consists of coboundaries. Their quotient is Ext¹_A(X,X).
The stabilizer is the group of units of End_A(X), a smooth open
subset of that finite-dimensional vector space. Thus for rigid X
the tangent dimension equals the orbit dimension. Local dimension
is at least the orbit dimension and at most the tangent dimension,
so the point is regular and its orbit is open in its unique
irreducible component. Each of the finitely many components has
at most one dense orbit. Summing over the dimensions gives
countably many rigid isomorphism classes.

Consequently Theorem 1 applies to any rigid subcategory R for
its available approximation properties. For the original AUS-036
category C, P(C) is rigid and contravariantly finite: compose a
right C-approximation with a relative projective deflation, whose
kernel belongs to C. Ext¹(P(C),C)=0 supplies the required lifts.
The existence of such deflations was checked in the
[Beilinson note](2026-09-11-213816-beilinson-rigid-approximations-and-unbounded-finite-counts.md).
The dual applies to I(C).

The [subsequent approximation theorem](2026-09-12-002624-relative-families-are-functorially-finite.md)
proves both approximation properties of both relative families,
identifies their definable and filtered-colimit closures, and removes
the A∈R hypothesis from Theorem 2 below. The statements and limitations
in this note describe the preceding checkpoint.

Thus, over the present fields, P(C)_K is contravariantly finite
and I(C)_K is covariantly finite for every K/k. This does not
assert that P(C) is covariantly finite, nor that C is countable.

## Finite modules over extension fields in a filtered-colimit closure

Write lim R for the full subcategory of Mod A consisting of
filtered colimits of objects of R. Write Add R for summands of
arbitrary direct sums of objects of R.

**Theorem 2.** Suppose R is countable, contravariantly finite and
contains A. If N is a finite-dimensional A_K-module whose
restriction to A belongs to lim R, then N≅Q_K for some Q∈R.
In particular its restriction belongs to Add R. If [K:k] is
infinite and N≠0, that restriction is not indecomposable.

**Proof.** Use the small k-linear additive category with objects
the finite sums of the representatives R_i. Its scalar extension
has the same objects and Hom spaces tensored with K, and is
equivalent to R_K by the summand argument above. Denote these
categories by R and R_K in the functor calculations as well.

Consider the contravariant R_K-module

```
H = Hom_{A_K}(−,N)|_{R_K}.
```

It is finitely presented. Indeed, Theorem 1 supplies a right
R_K-approximation of N, and a right approximation of its ambient
kernel supplies a presentation by two representables. The same
argument gives weak kernels in R_K, so its category of finitely
presented functors is abelian.

As a contravariant R-module, restriction of H is
Hom_A(−,N)|_R. By hypothesis N=colim_j X_j as an A-module,
where X_j∈R. Finite presentation of each R_i as an A-module
gives

```
Res H = colim_j Hom_A(−,X_j)|_R.
```

It is therefore a flat R-module, a filtered colimit of projectives.

For each indecomposable R_i let

```
S_i = R(R_i,−)/rad_R(R_i,−)
```

be the corresponding simple covariant R-module. The categorical
radical commutes with scalar extension: between distinct
indecomposables it is the full Hom space, and on an indecomposable
it is the radical of its local endomorphism algebra, described
above. Consequently (S_i)_K are all the simple covariant
R_K-modules.

A projective resolution of S_i remains projective and exact after
tensoring with K. The tensor adjunction identifies the resulting
complex after tensoring with H with its original complex tensored
with Res H. Hence

```
Tor₁^{R_K}((S_i)_K,H) = Tor₁^R(S_i,Res H) = 0             (3)
```

for every i.

We spell out why these tests imply projectivity of H. A finitely
generated functor on a Hom-finite Krull–Schmidt category has a
projective cover by a finite representable sum: remove redundant
summands from a projective epimorphism, using Fitting decomposition
in its finite-dimensional endomorphism algebra. The resulting
right minimal epimorphism is a projective cover. Weak kernels
ensure that kernels stay finitely presented, so this constructs
a minimal projective resolution of H with finite representable
terms. All its differentials have entries in the categorical
radical. Tensoring with any simple covariant functor kills these
differentials. If H were not projective, its degree-one term
would contain a nonzero indecomposable representable; tensoring
with the matching (S_i)_K would give a nonzero Tor₁, contrary
to (3). Therefore H is projective.

It follows that H≅R_K(−,Q_K) for some Q∈R. Yoneda realizes
this isomorphism by a module map Q_K→N. Evaluating at A_K,
which belongs to R_K by hypothesis, shows that this map is an
isomorphism of A_K-modules. Finally, choosing a k-basis of K
identifies the restricted module Q_K with a direct sum of
[K:k] copies of Q. ∎

The projective-cover fact used here can also be checked directly:
if p:P→H is right minimal and L+ker p=P, projectivity lifts p
through the epimorphism L→H. The resulting endomorphism of P
over p is invertible, so L=P. Thus ker p is superfluous, as
required. Existence of a right minimal epimorphism follows by
discarding the nilpotent summand in the Fitting decomposition of
any noninvertible endomorphism u with pu=p; its discarding
strictly decreases the finite number of representable summands.

## Application and exact remaining gap

The [self-injective reduction](2026-09-11-225853-relative-finiteness-reduces-to-self-injective-algebras.md)
allows an AUS-036 counterexample to be sought with A self-injective
and C containing proj A. Then R=P(C) contains A and satisfies
Theorem 2. It follows that lim P(C) has no infinite-dimensional
indecomposable A-module that is finite-dimensional over a
commutative field extension of k acting A-linearly.

This is an obstruction to a counterexample, not a proof of its
nonexistence. The missing assertion would be that an infinite
relative-projective family under the full hypotheses necessarily
produces such a module in lim P(C). We have not proved it.
In particular, membership in the definable closure of P(C)
cannot replace membership in lim P(C) in Theorem 2. Nor is
an arbitrary endofinite module automatically finite over a
commutative extension field. No automatic splitting of all
filtered colimits follows from these arguments.

The countability condition on C in Theorem 1 also cannot simply
be omitted. Let A be the Kronecker algebra over k, C=mod A,
and K=k(t). The category C_K consists of scalar extensions of
finite modules over k. The representation with spaces K,K and
arrow maps 1,t is indecomposable and is not such a scalar
extension: among representations of dimension vector (1,1) with
first arrow invertible, the second-to-first arrow ratio is an
isomorphism invariant, and a module over k has ratio in k.
Nevertheless it is an extension of the two scalar-extended
vertex simples. Thus C_K is not extension-closed, although C
is extension-closed and functorially finite. Arbitrary
transcendental transport of the original hypotheses is false.

## Comparison with Krause's generic-existence theorem

Source check: 2026-09-11T23:59:23+09:00 by /root.

Henning Krause, *Generic modules over Artin algebras*, Proc. London
Math. Soc. (3) 76 (1998), 276–306,
[DOI 10.1112/S0024611598000094](https://doi.org/10.1112/S0024611598000094),
Theorem 5.6 on printed page 289 (PDF page 14), gives two sufficient
conditions for a generic module over a right dualizing ring:

- a nonzero module with no finitely presented indecomposable
  endofinite summand and no dense chain of subgroups of finite
  definition;
- infinitely many finitely presented indecomposables with one
  common finite bound on their endolengths.

The theorem and its proof were checked against the source image.
The first proof constructs a module in the Ziegler closure of the
given module; the second uses the compact locus of bounded
endolength. Neither hypothesis has been established for a
hypothetical infinite P(C). Individual finite endolengths do not
give a common bound, and this source does not place the resulting
generic in lim P(C). It therefore does not close the existence
step in the preceding section.

The Benson original is
`[local literature archive: kl/krause_h/generic-modules-over-Artin-algebras.pdf]`.
Its existing native-text derivative has a disordered mathematical
text layer. A reusable OCR derivative was prepared with

```text
uv run python tools/prepare_reference.py [local literature archive: kl/krause_h/generic-modules-over-Artin-algebras.pdf] --slug krause-generic-modules-artin-algebras-existence --pages 12-16 --mode ocr
uv run python tools/reference_metadata.py
```

The text and preparation metadata are respectively
`references/derived/text/krause-generic-modules-artin-algebras-existence.ocr.txt`
and the adjacent `.ocr.metadata.json`; the searchable PDF is
`references/derived/ocr/krause-generic-modules-artin-algebras-existence.ocr.pdf`.
They preserve original page numbers and are cataloged against the
Benson source; the original source is unchanged.

## Canonical implications

The results supply a new uncountable-field transport and limit
obstruction, at proved/agent. They supplement the separable
algebraic transport theorem, whose source field need not be
algebraically closed or uncountable and whose category need
not be countable. Neither transport theorem subsumes the other.
AUS-036 and the active full-resolution goal remain unresolved.
No numerical computation, data output, manuscript edit or
independent proof review is part of this checkpoint.
