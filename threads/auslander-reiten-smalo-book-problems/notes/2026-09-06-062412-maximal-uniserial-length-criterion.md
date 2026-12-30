# A finite criterion for the maximal-uniserial length property

Date: 2026-09-06T06:24:12+09:00
Agent: codex
Evidence: proved/agent; authoring-agent proof audit completed below

## Result and scope

Let A be a nonzero finite-dimensional algebra over an algebraically closed
field k, and let L be its Loewy length. There is a finite algorithm, specified
below by polynomial matrices and ideal membership, deciding whether every
maximal uniserial left A-module has composition length L.

Here maximal has the meaning in ARS Problem (4), printed page 411: the module
is neither a proper submodule nor a proper quotient of another uniserial
module. All modules considered are finite-dimensional. The criterion handles
arbitrary relations and arbitrary representation type, including infinitely
many isomorphism classes of uniserials.

The answer is a classification by finitely many explicitly constructed
unit-ideal conditions on a presentation of A. It does not require a list of
uniserial isomorphism classes or a test over an unspecified infinite family.
Gröbner ideal membership gives a terminating implementation. As usual for
exact algebraic algorithms, the input coefficients must support exact field
arithmetic and equality. For a presentation over a computable subfield of C,
all ideal tests can be performed over that subfield.

This resolves P4 in the selected algebraically closed field scope. The
arbitrary-Artin-ring classification is not claimed. No owner checking or
publication novelty is asserted.

## 1. One-step extensions detect maximality

Every nonzero uniserial module U has simple successive radical layers.
Consequently its composition length equals its Loewy length and is at most L.
Its submodules are exactly its radical powers.

Suppose U is a proper submodule of a uniserial module V. The next larger
submodule of V is a uniserial module of length length(U)+1 containing U,
with simple quotient. Suppose instead that U is a proper quotient of V.
Factoring out the next smaller submodule of its kernel gives a uniserial
module of length length(U)+1 surjecting onto U, with simple kernel.
Conversely, either such one-step extension witnesses nonmaximality.

Thus U is maximal if and only if neither of the following exists for any
simple S:

```text
0 -> S -> E -> U -> 0,   E uniserial;
0 -> U -> E -> S -> 0,   E uniserial.
```

In particular, the property in P4 holds precisely when there is no
uniserial module of length d<L for which all these one-step tests fail.

## 2. Finitely many affine charts without an isomorphism quotient

First take A basic, so A=kQ/I for a finite quiver Q and an admissible ideal I.
Fix finitely many uniform relation generators R of I. Products use
categorical order: for arrows a followed by b, the action of the path ba
on column vectors is X_b X_a. Relation terms of different lengths are allowed.
The integer L is computable from the finite algebra by forming successive
powers of its radical until zero; it is not an additional decision oracle.

For each 1<=d<L and each directed path

```text
p: v_0 --a_0--> v_1 --a_1--> ... --a_(d-2)--> v_(d-1),
```

make the following affine chart. A path of length zero is a vertex. In the
ordered basis e_0,...,e_(d-1), the idempotent at v acts as the diagonal
projection onto the indices i with v_i=v. For each arrow a:s(a)->t(a),
its d-by-d matrix X_a has variables only in positions (j,i) with

```text
j>i,  v_i=s(a),  v_j=t(a).
```

All other entries are zero. Set (X_(a_i))_(i+1,i)=1 for each i; the
remaining permitted entries are independent variables x. Let F_p be the
finite collection of entries of r(X), for r in R, and let V_p=V(F_p).

Every point of V_p defines a uniserial A-module of length d. Indeed,
arrows strictly increase the basis index, so
J^r U is contained in span(e_r,...,e_(d-1)). For each j>=r, the product
of the r designated consecutive arrows starting at index j-r sends
e_(j-r) to e_j plus higher-index terms. These vectors form a triangular
basis of span(e_r,...,e_(d-1)). Hence

```text
J^r U = span(e_r,...,e_(d-1)).
```

These radical layers are simple. To check that this implies uniseriality,
take a nonzero submodule N and the largest r with N contained in J^r U.
Then N maps onto the simple top of J^r U, so
N+J^(r+1)U=J^r U. Nakayama applied to J^r U/N gives N=J^r U.

Conversely, choose a basis of any length-d uniserial U adapted to its
radical series and to the vertex idempotents. Arrow matrices have the
specified triangular shape. For each i, some arrow from v_i to v_(i+1)
has a nonzero adjacent coefficient: J generates the radical action and
J^2 acts trivially between two consecutive layers. Choose such an a_i.
Rescaling the basis vectors successively makes all these chosen
coefficients 1. This places U in V_p.

There are finitely many paths of the required bounded lengths. Different
points or charts may represent isomorphic modules. That redundancy is
irrelevant: existence of an obstructed point is the question being decided.

## 3. Explicit polynomial matrices for both ends

Fix a chart and a vertex w. The simple at w is denoted S_w. For an
extension with simple kernel, put its basis vector last. Its arrow matrices
have block form

```text
Y_a = [ X_a  0 ]
      [ z_a  0 ].
```

The row z_a has a variable in position i only when v_i=s(a) and w=t(a).
Let z be the column of all these new variables. For a path
a_m ... a_1, its bottom-left block is

```text
z_(a_m) X_(a_(m-1)) ... X_(a_1).
```

Thus the new entries of all relations are homogeneous linear forms in z
with polynomial coefficients in x. Collect them into B_(w,bottom)(x) z=0.
Let D_(w,bottom) select the coordinates z_(a,d-1), over arrows a from
v_(d-1) to w. The enlarged module is uniserial precisely when
D_(w,bottom) z is nonzero: this is exactly the missing adjacent radical
layer connection.

For an extension with simple quotient, put the new basis vector first.
The matrices are

```text
Y_a = [ 0    0  ]
      [ z_a  X_a ].
```

Now the column z_a has a variable in position j only when w=s(a) and
v_j=t(a). The new block of a path relation is obtained from terms

```text
X_(a_m) ... X_(a_2) z_(a_1).
```

These give B_(w,top)(x) z=0. The selector D_(w,top) extracts z_(a,0)
for arrows a from w to v_0. Again the enlarged module is uniserial
precisely when this selector is nonzero.

These block descriptions lose no extensions. Split the underlying vector
spaces at each vertex and choose lifts of the fixed quotient basis.
The simple layer is annihilated by every arrow, and the fixed submodule
or quotient has matrices X_a, giving exactly the displayed forms.
Checking the chosen relation generators suffices to obtain an A-module.
For the simple-kernel form, a nonzero last adjacent connection together
with those of U gives a full uniserial radical chain; the same argument
applies at the first connection for the simple-quotient form.

Write h for a pair (w,end), and set C_h=[B_h;D_h], the vertical stack.
At a point x in V_p the corresponding extension exists if and only if
ker B_h(x) is not contained in ker D_h. Elementary row-space duality gives

```text
extension exists  <=>  rank C_h(x) > rank B_h(x).
```

The simultaneous obstruction is therefore rank C_h(x)=rank B_h(x)
for every one of the 2|Q_0| choices h. Empty matrices and empty selectors
have rank zero, as required when no arrow can attach a layer.

## 4. The finite ideal criterion

Here is the promised test using only the presentation and commutative
polynomial arithmetic. For every chart p, perform all the following
finitely many choices.

For each h choose an integer
0<=r_h<=min(number of rows of B_h, number of columns of B_h),
and choose an r_h-by-r_h minor Delta_h of B_h. For r_h=0 take
Delta_h=1. Identically zero choices can be discarded. Let

```text
Delta = product_h Delta_h.
H_(p,r,Delta) =
  ( F_p,
    all (r_h+1)-by-(r_h+1) minors of C_h, for every h,
    t Delta - 1 )  in k[x,t].
```

If the indicated minor size exceeds a matrix dimension, it contributes no
equations. Then:

**The maximal-uniserial length property holds if and only if every ideal
H_(p,r,Delta) constructed above contains 1.**

To prove this, suppose a point satisfies the generators of one H.
The last equation makes every Delta_h nonzero, so rank B_h>=r_h.
The larger-minor equations give rank C_h<=r_h. Since B_h is a
submatrix of C_h, both ranks equal r_h. The point represents a short
maximal uniserial by Sections 1--3.

Conversely, for any short maximal uniserial choose a chart point x and
put r_h=rank B_h(x)=rank C_h(x). Choose a nonzero r_h-minor of each
B_h(x) and set t=Delta(x)^(-1). This is a common zero of H.

Over an algebraically closed field a finite polynomial system has a common
zero exactly when its ideal is proper, by the weak Nullstellensatz.
This proves the criterion. There are finitely many lengths, paths, matrix
ranks, and minors, and Gröbner ideal membership terminates. The criterion
therefore removes the infinite module quantifier completely.

If all input coefficients lie in a subfield K of k, use the same ideals
in K[x,t]. An ideal contains 1 before scalar extension if and only if it
does afterward: field extension is faithfully flat. Equivalently, any
proper finite-type K-algebra has a point over an algebraic closure of K,
which embeds in k. Thus the computational field need not itself be
algebraically closed. The conclusion concerns modules over k.

## 5. Morita invariance and algebra scope

For arbitrary finite-dimensional A over k, take its basic algebra B.
A Morita equivalence preserves submodule lattices, simple factors, radical
filtrations, and exact sequences, so it preserves length, uniseriality,
and the two forms of maximality.

The Loewy length of an algebra is the maximum Loewy length of its
indecomposable projectives. The equivalence matches those projectives;
their multiplicities in the regular module do not change the maximum.
Thus A and B have the same Loewy length and the same property in P4.
Applying the criterion to B proves the assertion for every A in the
selected field scope. The zero algebra, if included, has no nonzero
uniserial modules and is handled by the vacuous case.

## 6. Examples and checks

For the algebra on two loops x,y with all length-three paths zero,
L=3 and every uniserial of length below 3 can be extended: choose any
nonzero adjacent new coefficient. All the cubic relations vanish on
the resulting matrices of size at most 3. The property holds despite
the infinitely many length-two uniserials over an infinite field.

For the exterior algebra on two generators,
A=k<x,y>/(x^2,y^2,xy+yx), the basis is 1,x,y,xy and L=3.
No uniserial of length 3 exists. Indeed let (a,b) and (c,d) be the two
nonzero adjacent coefficient pairs for x,y in such a module. The
relations give ac=0, bd=0, bc+ad=0. If a and b are both nonzero,
then c=d=0. If exactly one is nonzero, the remaining equations again
force c=d=0. Both contradict the second adjacent connection.
Every length-two uniserial is consequently maximal; the property fails.
This argument works in every characteristic, including the sign change
implicit in characteristic 2.

For the acyclic quiver 0->1->2 with an additional arrow 0->3, the
length-two module on 0->3 is maximal while L=3. The criterion detects
this chart as obstructed and the other short charts as unobstructed.
For the line 0->1->2 every short uniserial extends and the property
holds. A semisimple algebra has L=1, so the list of obstruction ideals
is empty and the criterion returns true.

The [experiment](../../../experiments/auslander-reiten-smalo-book-problems/maximal_uniserial_loci.py)
constructs all the ideals for these five examples over QQ. It separately
checks every point of their normalized short-uniserial charts and every
assignment to the two extension blocks over F_3. QPA independently checks
whether each assignment defines a module and whether its radical layers
are simple. There are 26 chart points and 2,118 extension assignments;
1,254 define modules and 924 are uniserial. All comparisons pass.
See the [computation record](../../../results/auslander-reiten-smalo-book-problems/maximal-uniserial-loci.md).
These finite checks support the formulas; Sections 1--5 supply the
unrestricted theorem.

The authoring-agent proof audit checked both directions of maximality,
coverage of all radical bases, normalization with repeated vertices,
both extension orientations, nonhomogeneous relations, zero-sized
matrices, simultaneous rank strata, the use of algebraic closure, and
the Morita invariance of the comparison length L.

## 7. Source and selection audit

The exact target is the source-checked
[ARS P4](../QUESTIONS.md#p4-lengths-of-maximal-uniserial-modules).
The book supplies a commutative-local/infinite-field solved case. That
case is not used as an ingredient here.

Huisgen-Zimmermann, *The geometry of uniserial representations of finite
dimensional algebras I*, J. Pure Appl. Algebra 127 (1998), 39--72,
arXiv:1407.2384v1, motivates the nearby geometric approach.
Its source, `references/items/arxiv/1407.2384v1/source/arxiv-source.tex`,
lines 83--145, states the P1/P2 program and introduces masts and geometric
parametrizations. The simpler redundant charts needed here are proved
directly in Section 2; no isomorphism-fiber theorem is used.

Local catalog and repository note searches, and current exact-statement
public searches, found no general P4 criterion. The forward-citation command
`uv run python tools/reference_citations.py arxiv:1407.2384v1 --json`
exhausted OpenAlex's 22 results. Semantic Scholar returned HTTP 429, so
the combined graph check was incomplete. Its possible follow-up leads
included Boldt--Mojiri, *On uniserial modules in the Auslander--Reiten
quiver*, DOI 10.1016/j.jalgebra.2007.11.026, and Mojiri,
*Presentations of Monomial Algebras and Uniserial Modules*,
DOI 10.1080/00927870600875872. Their primary abstracts concern
irreducible maps and monomial characterizations, respectively, rather
than the general P4 criterion. This is a limited novelty search, not
evidence that the criterion has never appeared.

## Canonical implications

Add Claim 2 and mark P4 resolved at `proved/agent` for finite-dimensional
algebras over algebraically closed fields, explicitly retaining the general
Artin scope as unresolved. The second union-campaign target is resolved
at its allocated scope by the finite criterion above.
