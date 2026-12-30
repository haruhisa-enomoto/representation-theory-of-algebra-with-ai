# Wide and torsion consequences of the infinite rigid semibrick

Date: 2026-09-06T12:41:45+09:00
Agent: codex
Status: proved/agent

## Setting

Let k be algebraically closed of characteristic zero, and let A and
the finite-dimensional left modules B_n, n>=0, be the construction in
[Claim 4](../CLAIMS.md#4-an-infinite-ext-orthogonal-rigid-semibrick-in-global-dimension-two).
The [construction proof](2026-09-06-112707-infinite-ext-orthogonal-rigid-semibrick.md)
establishes

```text
dim_k A = 21,     number of simple A-modules = 3,     gl.dim A = 2,
dimvec B_n = (n+1,n+1,n+1),
Hom_A(B_m,B_n) = k if m=n, and 0 otherwise,
Ext^1_A(B_m,B_n) = 0 for all m,n,
dim_k Ext^2_A(B_m,B_n) = (m+1)(n+1)-delta_(m,n).
```

The owner asked what this implies for wide subcategories, torsion
classes, and possible pathologies. The following consequences are
proved directly from those statements. This is a bounded follow-up
to the ninth union-campaign result, not a new target allocation.

Write N={0,1,2,...}. For I contained in N define

```text
W_I = add{B_i : i in I},
T_I = the smallest torsion class containing all B_i with i in I,
F_I = the smallest torsion-free class containing all B_i with i in I.
```

Here add permits finite direct sums and their direct summands. Set
W=W_N. All subcategories are full and closed under isomorphism.
A wide subcategory is closed under kernels, cokernels, and extensions.
Notice that F_I is a torsion-free closure of the same generators;
it is not the torsion-free partner T_I^perp.

## An infinite semisimple wide subcategory

The Hom calculation identifies W_I with the category of families of
finite-dimensional k-vector spaces indexed by I, with only finitely
many nonzero entries. The equivalence sends (V_i) to
the finite sum of V_i tensor_k B_i. Morphisms are independent matrices
at each index. Kernels and cokernels therefore remain in W_I.
Additivity of Ext-one shows that every extension between two objects
of W_I splits in mod A. Thus W_I is a semisimple wide subcategory.

For infinite I it has infinitely many simple objects, all projective
and injective within W_I, but no single generator or cogenerator.
Every object involves only finitely many of the simple types. In
particular it cannot be equivalent to mod R for a finite-dimensional
algebra R. Nevertheless each object has finite length and its own
subobject theory inside W_I is ordinary semisimple linear algebra.

For finite I, W_I is equivalent to mod k^{|I|} and is functorially
finite in mod A. Explicitly, a basis of Hom_A(X,B_i) supplies a left
W_I-approximation of X into a finite sum of the B_i. Bases of
Hom_A(B_i,X) give a right approximation.

For infinite I there is no left W_I-approximation of the regular
module A. Any proposed target uses a finite set J of B_i types.
For r in I minus J, every map from that target to B_r is zero,
whereas Hom_A(A,B_r) is nonzero. Thus the required factorization fails.
Dually, there is no right W_I-approximation of DA, because
Hom_A(B_r,DA) is nonzero and maps from B_r to a target with other
simple types vanish. Consequently W_I is neither covariantly nor
contravariantly finite when I is infinite.

This yields, inside one fixed rank-three algebra, functorially finite
semisimple wide subcategories of every finite rank, whose increasing
union is not functorially finite.

## A Boolean interval of wide subcategories

Every wide subcategory V contained in W is W_I for a unique I.
Indeed, closure under kernels and cokernels implies closure under
images of idempotents, hence under direct summands. Every object of
V therefore contributes each of its B_i summands to V. Conversely,
the presence of those summands determines all finite sums of them.

It follows that the interval of wide subcategories between 0 and W
is isomorphic to the complete Boolean lattice P(N). Within that
interval, intersections correspond to intersection of subsets and
wide joins correspond to unions. In particular A has at least
2^{aleph_0} distinct wide subcategories, all of the ones in this
interval semisimple.

The top of this interval is W, not mod A. Thus the assertion is
about a Boolean interval in the wide-subcategory lattice; it does
not identify the whole lattice with a Boolean lattice.

## Distinct torsion classes and failure of compactness

For a module Y, the full subcategory

```text
{}^perp Y = {X : Hom_A(X,Y)=0}
```

is a torsion class. It is closed under quotients because a map from
a quotient to Y pulls back injectively, and under extensions by
the left exact sequence for Hom(-,Y).

If r is not in I, all B_i with i in I lie in {}^perp B_r. Thus
T_I is contained in {}^perp B_r, and B_r is not in T_I. Therefore

```text
B_r belongs to T_I  if and only if  r belongs to I,
T_I intersection W = W_I.
```

Consequently I maps to T_I as an order embedding of P(N) into tors A.
It also preserves arbitrary joins, because both sides are obtained
by taking torsion closure of the union of the same generators.
This gives at least 2^{aleph_0} distinct torsion classes.

For any I one has

```text
T_I = union of T_J over the finite subsets J of I.
```

To see this without any categorical compactness theorem, the union
on the right is directed and is itself a torsion class: a quotient
stays in the class already containing its source, and two end terms
of an extension occur together in some finite-index class. This
union contains every B_i with i in I and is contained in T_I.

Suppose I is infinite and T_I=T(M) for a finite-dimensional module
M, where T(M) denotes its torsion closure. The displayed union puts
M in T_J for some finite J contained in I. Then T_I=T(M) is contained
in T_J, contradicting B_r in T_I but not in T_J for r in I minus J.
Hence T_I is not compact in Asai's terminology. For finite I it is
compact, generated by the finite sum of the corresponding B_i.

For infinite I, T_I is also not covariantly finite. A left
T_I-approximation A->M would express every X in T_I as a quotient
of a finite sum of copies of M: factor a surjection A^r->X through
the r-fold sum of the approximation. This would imply
T_I=Fac M=T(M), contrary to noncompactness. As usual, a torsion
class in mod A is contravariantly finite: the largest torsion
submodule of each module gives its right approximation.

The torsion-free statements are dual. The subcategory
`B_r^perp={X : Hom_A(B_r,X)=0}` is closed under submodules and
extensions. Thus F_I intersection W=W_I, the classes F_I are
distinct, and F_I is generated as a torsion-free class by one finite
module if and only if I is finite.

The torsion order embedding is not a lattice embedding. Every B_i
has the ambient simple S_1 at vertex 1 as a quotient, so

```text
S_1 belongs to T_{i} intersection T_{j}    even when i!=j,
T_empty = 0.
```

Here T_{i} denotes the torsion class indexed by the singleton {i}.
Thus the Boolean interval assertion for wide subcategories must not
be transferred to these torsion classes.

## Grothendieck groups and derived categories

The exact Grothendieck group K_0(W) is free on the infinitely many
simple classes [B_n]. Under the map induced by inclusion into mod A,

```text
[B_n] maps to (n+1)([S_1]+[S_2]+[S_3]).
```

Its image has rank one. Its kernel is freely generated by
`[B_n]-(n+1)[B_0]`, n>=1. Thus exact wide inclusion need not induce
an injective Grothendieck-group map; here infinitely many independent
simple classes become collinear. The finite subcategory
W_{0,...,r-1} already gives a rank-r group with rank-one image.

Semisimplicity makes all positive intrinsic Yoneda Ext groups in W
zero. However, Claim 4 gives, for example,

```text
Ext^2_W(B_0,B_1)=0,
dim_k Ext^2_A(B_0,B_1)=2.
```

Thus the exact inclusion induces a functor D^b(W)->D^b(mod A) that
is not full. An extension-closed image preserves Ext-one, but the
intermediate terms of an ambient two-extension may leave that image.
The discrepancy is already visible in global dimension two. In fact
all B_n have ambient projective dimension two, although every B_n
is projective and injective in W.

This phenomenon is impossible for hereditary algebras. For a finite
Ext-one-orthogonal semibrick X_1,...,X_r over an algebraically closed
field, the hereditary Euler form satisfies
`chi([X_i],[X_j])=delta_(i,j)`. Pairing a linear relation among their
classes with each X_j shows that those classes are independent.
Thus r is bounded by the number of ambient simple modules, excluding
an infinite such semibrick. The nonzero Ext-two groups in our example
are exactly what removes this Euler-form obstruction.

## Relation to the finiteness conjectures

Asai's compactness definitions and conjecture occur at TeX lines
242–262 of *Bicompact torsion classes and conjectures on brick infinite
algebras*, [arXiv:2604.04505v1](https://arxiv.org/abs/2604.04505v1),
`bicompact_tors1_arXiv1.tex`.
The local source was checked before use, and its arXiv landing page
was checked on 2026-09-06.

The classes T_I for infinite I are not counterexamples to Asai:
they already fail compactness, one of the two hypotheses of
bicompactness. Nor does the non-functorial finiteness of W by itself
produce a bicompact torsion class. The finite T_I are compact, but
this note establishes no cocompactness or functorial-finiteness verdict
for them. Also, non-finite generation of F_I must not be read as a
statement about the different torsion-free partner T_I^perp.

The genuinely distinctive package is an infinite semisimple wide
subcategory, unbounded finite functorially finite semisimple ranks,
and total first-Ext vanishing, all inside one small finite-dimensional
algebra. Infinite semibricks, large torsion lattices, and noncompact
torsion classes by themselves also occur in familiar examples; those
features alone do not distinguish this construction.

## Canonical implications

- Claim 5 records these consequences of Claim 4 at `proved/agent`.
- The wide interval below W is Boolean, while the associated torsion
  classes give a join-preserving order embedding that fails to
  preserve meets.
- Infinite-index T_I are noncompact and hence outside the bicompact
  hypothesis of Asai's conjecture. No additional conjecture closure
  is asserted.

All arguments were checked by the authoring agent against Claim 4's
explicit modules and Ext formula. There was no independent or owner
check, and no computation or data output was produced.
