Date: 2026-09-19T21:38:34+09:00
Agent: Codex (GPT-6)
Status: proved/agent; the new finite-presentation argument and its application have author-side checks, not an independent audit

# Multiplicative bases outside characteristic two via rigid quotients

The later [radical-layer proof](2026-09-20-090525-radical-layers-from-stable-monomorphisms.md)
now supplies the graded mesh identification and strictness directly from
ordinary almost split maps. The general τ-category theorem retained in
the original proof below is therefore no longer a prerequisite for the
current research route.

Let A be a finite-dimensional representation-finite algebra over an
algebraically closed field k with char k≠2. The proof that A has a normed
multiplicative basis can omit the separate theorem realizing the radical
grading of its module category as another module category. The graded
mesh-identification theorem remains an input.

The replacement is a finite presentation argument. Each small homogeneous
mesh category used to exclude an exceptional period is itself rigid under
higher-degree changes of its relations. Consequently, if such a category
were an object quotient of the graded mesh category, it would also occur,
up to isomorphism, as an object quotient of the original module category.
The latter always has a brick. The forbidden homogeneous quotients have
none, giving the needed contradiction directly.

We use right modules and compose paths from left to right. The opposite
of the category on the indecomposable projectives recovers the basic
algebra. The elementary finite-presentation lemmas below work over any
field. The remainder assumes the field and representation-type hypotheses
above, with A basic until the final matrix enlargement in Section 4.
The standing inputs are ordinary Auslander–Reiten theory, the
graded mesh-identification theorem, and the existing periodic mesh and
scalar-normalization arguments identified below.

The later [projective-support proof](2026-09-19-221013-scalar-normalization-by-projective-supports-and-free-generators.md)
replaces the scalar-normalization part of Section 4 by basis extension,
scalar automorphisms and free-generator equations. It retains the initial
cover but omits the homology, integer-grading and cohomological-descent
arguments recorded below. Its Section 6 also consolidates the ordinary
exceptional trace bounds. The present proof remains valid as written.

The later [direct arrow and ideal-generation proof](2026-09-20-084339-direct-arrow-normalization-and-almost-split-vanishing.md)
shortens Lemma 1 for the independent quadratic relations occurring in
all its mesh applications. Correct arrows inside the quotient, then use
one final Nakayama argument to identify the ideal. Equality of associated
gradings is still not assumed. This replaces the successive relation-row
changes below; their proof remains available for general relation lists.
For the final normalization of E with known associated grading, even the
final ideal-generation step is unnecessary.

## 1. Finite presentation rigidity

Let Q be a finite quiver, let m be its arrow ideal, and let

```text
C=kQ/(r_1,…,r_t)
```

be a finite-dimensional category with homogeneous quadratic relations.
Each relation has specified source and target. For n≥3, substitution of
parallel paths of degree n−1 into the arrows defines

```text
D_(n−1): ⊕_(arrows a) C_(n−1)(source a,target a)
          → ⊕_i C_n(source r_i,target r_i).
```

For example, the derivative of a quadratic term ab is f_a b+a f_b.
Choose N such that C_d=0 for d≥N, and write F_N=kQ/m^N.

**Lemma 1.** Suppose every displayed D_(n−1), 3≤n<N, is surjective.
For arbitrary u_i∈m³F_N with the same endpoints as r_i, the category

```text
B=F_N/(r_i+u_i:1≤i≤t)
```

is isomorphic to C by an isomorphism fixing the objects and inducing the
identity on the arrows modulo their squares. No equality gr B=C is an
assumption.

**Proof.** Work entirely in the finite-dimensional truncated path algebra
F_N. Suppose the current relation generators are

```text
R_i=r_i+terms of degree at least n,                     (1.1)
```

initially with n=3. Write u_(i,n) for their degree-n errors. Surjectivity
of D_(n−1) gives parallel degree-(n−1) arrow corrections f_a such that

```text
u_(i,n)−(D_(n−1)f)_i ∈ (r_1,…,r_t)_n.                (1.2)
```

Choose path representatives of the f_a. The substitution a↦a−f_a is
an automorphism of F_N: as a linear map it is the identity plus a map
strictly increasing positive path degree, and its inverse is finite.
After this substitution, the degree-n error in row i is the left side
of (1.2), computed with literal paths. Two corrections in a quadratic
relation have degree 2n−2>n; substitution into the old higher terms also
affects only larger degrees.

Express the remaining error as a sum of contextual quadratic relations,

```text
h_i=Σ_(j,p,q) c_(i,j,p,q) p r_j q,
|p|+|q|=n−2.
```

Replace the current generator R_i by

```text
R_i−Σ_(j,p,q) c_(i,j,p,q) p R_j q.                    (1.3)
```

These simultaneous changes preserve the generated ideal. Indeed, on
tuples of elements of F_N they have the form 1−T, where T increases
path degree by n−2≥1. The inverse is the finite sum 1+T+T²+⋯.
Both the transformation and its inverse use only linear combinations
of left and right multiples of the relation generators. All terms in
(1.3) other than the desired h_i have degree greater than n.

The new generators therefore satisfy (1.1) with n+1. Repeat through
n=N−1. The final generators are exactly the r_i. The resulting arrow
automorphism identifies the original ideal with the quadratic ideal,
and F_N/(r_i)=C because C_d=0 for d≥N. ∎

The changes of relation generators are essential. Surjectivity of D is
computed in C, so an arrow correction removes a defect only modulo the
quadratic ideal. Formula (1.3) removes that remaining part. This is also
why the lemma applies before flatness of the perturbed presentation has
been established. All inverses used in the proof are finite geometric
sums; no completion or division by integers is needed.

**Lemma 2.** Let E be a finite-dimensional basic category with radical J
and a specified object-preserving graded identification gr_J E=C.
For N with J^N=0, there are higher-degree terms u_i such that

```text
E ≅ F_N/(r_i+u_i),      u_i∈m³F_N.                    (1.4)
```

**Proof.** Lift the arrows to E. Their images generate J, and the value
of every r_i lies in J³. Express its negative as a linear combination
of paths of length at least three, obtaining u_i. The resulting
presentation maps onto E. Its associated grading is a quotient of C,
so its dimension is at most dim C=dim E. The surjection is consequently
an isomorphism. All spaces are finite because the presentation uses
F_N. ∎

For a set W of retained objects, quotient (1.4) by the other identity
maps. This gives the same truncated presentation on Q|W, with every
path through a deleted object set to zero. In particular, suppose W is
a union of translation orbits in a stable mesh component, and every
retained mesh has at least one retained middle vertex. The remaining
quadratic relations are exactly the scalar meshes of Q|W. If their
derivatives are surjective, Lemma 1 proves

```text
E/[objects outside W] ≅ C/[objects outside W].         (1.5)
```

This conclusion uses rigidity of this particular quotient. It does not
assert that taking associated grading commutes with arbitrary object
deletion. The condition on retained meshes also prevents an omitted
empty quadratic row from leaving an additional higher relation.

## 2. The module category and its graded mesh presentation

Choose one representative of each indecomposable right A-module and
let E be their full category. Its radical J is nilpotent. The
irreducible spaces are one-dimensional when nonzero, and there are no
irreducible endomorphisms, by the usual almost-split length argument.

The retained grading theorem identifies

```text
C=gr_J E ≅ kQ/(r_X),
r_X=Σ_(a:Y→X) c_(X,a)(σa)a,       c_(X,a)∈k*.
```

Here Q is the Auslander–Reiten quiver, X ranges over its nonprojective
vertices, and σa:τX→Y is the mesh mate. This is the content of Iyama,
*τ-Categories I*, Theorems 5.2 and 9.2 with 9.2.1, in the scope already
checked in the graded mesh source.
Only the mesh identification is used here. No assertion that add C is
abelian or equivalent to a module category is used at this stage.

Every nonempty object-deletion quotient of E has a brick, meaning an
object with endomorphism ring k. Choose a surviving indecomposable X
of least original module length. Every radical endomorphism of X
factors through its proper image. The indecomposable summands of that
image have smaller length and therefore have been deleted. Thus the
radical of End(X) vanishes in the quotient. The identity survives by
Krull–Schmidt, proving the assertion.

By (1.5), a homogeneous quotient of C which is both rigid and brickless
cannot occur. This transfers precisely the forbidden-quotient argument
needed below to E, where its module-theoretic hypothesis is immediate.

## 3. The only forbidden quotients needed

We recall the existing calculations at their weaker, away-from-two
scope. They do not use a module-category realization.

Periodic localization identifies the positive mesh-correction cokernel
with that of the quotient on the translation-periodic vertices. Each
component is a cyclic repetition of a finite Dynkin tree, or an odd
fold of even type A. Write a rooted tree model as

```text
C_s(Δ,ρ)=k(ℤΔ/〈τ^sρ〉),
```

allowing arbitrary nonzero scalar mesh coefficients. Those coefficients
can be normalized by arrow and relation rescalings. A defect of path
degree d≥3 in a rooted model must have d=2j with s dividing j−1; its
rotation quotient is a quotient of the trace with twist
ρ^((1−j)/s). Types A and D, their diagram twists, and the odd folds have
zero positive correction cokernel whenever two is invertible.

For the exceptional trees, only the following possibilities remain:

| Tree and action | Field characteristic | Possible path degree d | Possible period s |
|---|---:|---:|---|
| E₆, identity | 3 | 6 | 1, 2 |
| E₆, reflection | 3 | 6 | 1 |
| E₇, identity | 3 | 6 | 1, 2 |
| E₈, identity | 3 | 6 or 18 | respectively 1, 2 or 1, 2, 4, 8 |
| E₈, identity | 5 | 10 | 1, 2, 4 |

This is an upper bound, sufficient for vanishing. No residual-line
classification or choice of deformation coordinates is needed.
The elementary proofs are in
[the twisted A/D/E₆ calculation](2026-09-07-104547-dynkin-orbit-mesh-vanishing.md),
Sections 2–7, and
[the E₇/E₈ calculation](2026-09-07-113234-elementary-exceptional-mesh-calculations.md),
Sections 1–3. The latter reduces the ordinary positive traces to word
degrees 3 for E₇ and 3,5,9 for E₈, annihilated respectively by 3 and
by 3,5,3. The reflected E₆ trace vanishes when two is invertible;
its degree-six ordinary sector has period one. The
[integral exceptional certificate](../../../results/multiplicative-basis-conceptual-proof/exceptional-trace-certificate-2026-09-19.md)
is an alternative for these finite trace bounds.

If char k is different from 2, 3 and 5, the table is empty. In those
characteristics the mesh derivative is already surjective for every
finite-dimensional scalar mesh category on a finite square-free
translation quiver. The following forbidden-quotient argument is needed
only in characteristics three and five.

There are just five homogeneous quotients to exclude:

```text
C_1(D₄,id), C_2(D₄,id), C_1(D₄,swap),
C_4(E₇,id), C_8(E₇,id).                               (3.1)
```

Each category in (3.1) is rigid outside characteristic two. For D₄
this is the uniform type-D calculation, including the branch
interchange. For E₇ its only possible positive trace degree is six
in characteristic three; the sheet condition would require s to
divide two. Thus s=4,8 have zero correction cokernel in every
characteristic different from two. This verification precedes any
use of the brick condition and is independent of the general
normalization theorem.

Each category in (3.1) is also brickless. The explicit D₄ calculation
gives a nonzero length-four return at every vertex of its preprojective
category. It has sheet displacement two, so lifts to an endomorphism
at every object for pure periods one and two. For the branch
interchange at period one, its square is the identity, giving the
same assertion. For E₇ there is a nonzero length-sixteen return at
every vertex, with sheet displacement eight. It gives nonzero
endomorphisms for periods four and eight. All these positive-degree
endomorphisms are radical.

The return assertions use only the degree-four D₄ relations and the
integer adjacency recurrence

```text
U_0=I,    U_1=M,    U_(d+1)=M U_d−U_(d−1),
```

with its elementary lower bound on path dimensions. For E₇ the
matrices through degree sixteen are nonnegative and U_16=I.
The [return proofs](2026-09-07-113234-elementary-exceptional-mesh-calculations.md),
Sections 4–6, and the certificate above establish these facts over
every field. No socle classification or realization theorem is used.

Now every tree E₆,E₇,E₈ has the central D₄ subtree. Its pure periods
one and two therefore give the first two quotients in (3.1).
Reflected E₆ at period one gives the third. Deleting the outermost
long-arm vertex of E₈ gives E₇, so periods four and eight give the
last two. Retain every sheet of the indicated subtree and delete
all other objects of Q. The retained set is translation-stable and
every retained vertex has a neighbor. Hence it has exactly the
presentation required for (1.5), even when the original periodic
component is embedded in a larger, nonstable Auslander–Reiten quiver.

If any period in the exceptional table occurred, Lemma 1 would
identify an object quotient of E with one of the rigid, brickless
categories (3.1). Section 2 gives a brick in that quotient, a
contradiction. All exceptional positive correction spaces vanish.
Periodic localization now gives surjectivity of every D_m(C), m≥2.

## 4. Normalization first, rays afterwards

Apply Lemma 2 to E and then Lemma 1 to its whole presentation.
This gives an object-preserving filtered isomorphism

```text
E ≅ C.                                                (4.1)
```

In particular, add C is now a module category because E already was
one. Its projective labels and projective evaluation are transported
from E. There is no independent reconstruction problem left to solve.

Restrict (4.1) to the original indecomposable projectives and take
opposites. It equips the basic algebra A with a positive grading,
whose degree-zero part consists of its primitive identities. The
endpoint-chain argument applies directly to A: each corner e_xAe_x
is a truncated polynomial algebra, and the endpoint subbimodules
of e_xAe_y form a chain with one-dimensional factors. These chains
are homogeneous, since grading automorphisms preserve their dimensions.
Their successive nonzero homogeneous degrees strictly increase.
Choose a homogeneous representative b_r of every nonzero ray.

The b_r form a basis adapted to every two-sided ideal, and their
products are zero or scalar multiples of another b_r. For homogeneous
inputs f∈e_xAe_y and g∈e_yAe_z, all terms in

```text
(e_xAe_x) f rad(e_yAe_y) g (e_zAe_z)
```

have degree strictly greater than deg f+deg g. Thus the product of
their rays is zero exactly when fg=0. The scalar multiplication
constants form a multiplicative two-cocycle.

The scalar-normalization proof now applies with the already normalized
module category E. It constructs the universal mesh-walk cover and
its directed thin projective category L. Projective evaluation uses
the original A-modules, transported through (4.1). The thin-category
homology argument gives H_n(L;Z)=0 for n≥2 and free H_1. The direct
integer-grading argument makes H_1 zero. The free deck group then
gives vanishing of invariant degree-two cohomology with coefficients
k*, so the scalar cocycle is a coboundary. Rescaling the b_r makes
all nonzero products have coefficient one.

The precise retained proof is
[scalar removal from normalized modules](2026-09-07-120830-scalar-removal-from-normalized-modules.md),
Sections 1–4 and 6, with its Section 5 replaced by
[direct grading descent](2026-09-19-171534-direct-grading-descent-and-deformation-density.md),
Sections 1–2. The first source explicitly starts with E already
isomorphic to its mesh category; it needs no separate graded
realization theorem. The integral freeness consequence used for
characteristic-two coefficient lifting is unnecessary here.

We have obtained A≅k ray(A), with a normed multiplicative basis
adapted to every two-sided ideal. For a nonbasic algebra, replace
each basis element in a basic corner by its single-entry matrices
with the original projective multiplicities. The matrix-unit product
rule gives the required normed basis of the original algebra.

## 5. Dependency consequences and remaining work

The new route uses the graded mesh-identification theorem but omits
Iyama's separate realization theorem, *The relationship between
homological properties and representation theoretic realization of
Artin algebras*, Theorem 3.3. Additive length defects and the proof
that the graded category is abelian are no longer prerequisites for
normalization. Only object quotients of the original module category
need the elementary brick argument.

Proving normalization before introducing rays also omits the layered
mesh-zero path lifting and the separate comparison ray(A)≅ray(A₀).
That order was already available in the older away-from-two proof;
the removal of the initial realization theorem is the new reduction.
Module lifts, Hochschild comparison, fine weights and integral
coefficient lifting do not enter this branch.

The Dynkin mesh calculations and the initial universal mesh-walk
cover remain. This proof has not replaced the exceptional trace
calculation by a uniform argument. Ordinary traces of radical
endomorphisms do vanish in module-category quotients, but mesh
defects have endpoints τX and X, so that ordinary-trace statement
alone does not kill them. The rigid-quotient argument reduces the
realization burden while keeping the necessary twisted calculations.

The finite-presentation proof was checked with particular attention
to the distinction between errors modulo the quadratic ideal and
literal relation errors, invertibility of simultaneous row changes,
truncation, retained relation rows after deletion, and the absence
of a circular appeal to general mesh normalization for (3.1).
The five rigidity checks and the scalar-normalization interface
were checked against their indicated proofs. This is author-side
verification of the replacement route, not an extension of the
earlier independent audits. No live manuscript edit, new certificate,
or new data output is part of this result.

## Canonical implications

Outside characteristic two, the basis theorem now has a proof using
graded mesh identification and rigid forbidden quotients, without
the initial graded module-category realization theorem. The
all-characteristic proof retains that theorem in its common route.
The mathematical conclusion and its proved/agent status are unchanged.
Finite presentation rigidity is a stronger normalization tool than
the previous criterion which assumed gr B=C for the category being
normalized.
