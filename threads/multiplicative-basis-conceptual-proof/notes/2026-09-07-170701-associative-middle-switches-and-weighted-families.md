Date: 2026-09-07T17:07:01+09:00
Agent: Codex
Status: proved/agent; surjectivity onto all characteristic-two markings remains open

# Associative middle switches and weighted multiplicative families

## 1. The construction problem

Let A be a basic representation-finite algebra over algebraically closed
k, in any characteristic. Put P=ray(A), A0=kP, and let g be the
categorical grading on its projective companion. Let C be the graded
indecomposable-module category. The preceding
[positive-deformation theorem](2026-09-07-163622-positive-deformations-and-a-multiplicative-candidate.md)
constructs the algebra S(P) with basis the nonzero endpoint subbimodules
U_r of A0 and multiplication given by their span products. It is
representation-finite, with the same P and C. Its basis is normed and
adapted to every ordinary radical power.

Write r*s=t when U_r U_s=U_t, and r*s=0 otherwise. Thus * is
associative and agrees with the ray product whenever that product is
nonzero. It can have additional nonzero products.

This note constructs more multiplicative forms. At each object y one
may try to retain, or set to zero, all additional products whose middle
object is y. The exact associativity conditions for these switches are
implications between pairs of objects. Consequently the allowed sets
are the upward-closed subsets of a finite preorder. Every allowed set
gives a representation-finite algebra with a normed ray basis and
associated graded module category C.

We also give polynomial families associated with weights and determine
how their intrinsic characteristic-two markings specialize. Neither
construction is claimed to realize every marking yet.

## 2. A product is determined by the first surviving middle power

For an object y with nontrivial radical endomorphisms, write rho_y for
the generator of the endomorphism monoid of P. In A0 its representatives
give A0(y,y)=k[rho_y]/(rho_y^N). If this corner is k, only the power
rho_y^0=1_y will be used; any expression n h(rho_y) is then read
as zero, since every finite n through that object is zero.

For composable nonzero rays r:x→y and s:y→z, define

```text
n(r,s) = min{j≥0 : r rho_y^j s is nonzero in P},         (1)
```

and put n(r,s)=infinity if the set is empty. Then

```text
r*s=0                         if n(r,s)=infinity,
r*s=r rho_y^n(r,s) s           otherwise.              (2)
```

Indeed, expanding the middle corner gives

```text
U_r U_s = sum_j A0(x,x) (r rho_y^j s) A0(z,z).          (3)
```

Its nonzero summands are endpoint subbimodules and hence form a chain.
If r rho_y^j s is nonzero, its categorical degree is

```text
g(r)+j g(rho_y)+g(s).                                  (4)
```

These degrees strictly increase with j. Since degrees strictly increase
down the endpoint chain, the first nonzero term in (3) is the largest
subbimodule and contains all subsequent terms. This proves (2).
In particular n(r,s)=0 exactly when rs is nonzero in P.

Call y active if there is a composable pair through y with
0<n(r,s)<infinity. The active set V is finite. Formula (2) is
independent of a choice of generators in the original algebra A:
rho_y is the generator in the ray monoid, and all products in (1)
are ray products in P.

## 3. All associative choices of middle switches

For epsilon=(epsilon_y)_(y in V) in {0,1}^V define a product on the
basis symbols e_r by

```text
e_r e_s = 0                       if r*s=0,
e_r e_s = e_(rs)                   if rs≠0 in P,
e_r e_s = epsilon_y e_(r*s)        otherwise,            (5)
```

where y is the middle object. Identities are retained. There is no
condition to check when a triple has zero product under *: both
bracketings of (5) are then zero. For a triple r:x→y, s:y→z,
t:z→w with nonzero * product, put

```text
a=n(r,s),           b=n(r*s,t),
c=n(s,t),           d=n(r,s*t).                        (6)
```

These are finite nonnegative integers. Associativity of (5) is exactly

```text
epsilon_y^a epsilon_z^b
       = epsilon_y^d epsilon_z^c,                      (7)
```

using epsilon^0=1, including when epsilon=0. Positive exponents can
be replaced by one in this Boolean equation.

Every condition (7) is an identity, an equality of two switches, or
an implication from one switch to another. To verify this assertion,
apply (4) to the two bracketings of the common nonzero * product:

```text
a g(rho_y)+b g(rho_z)
       =d g(rho_y)+c g(rho_z).                         (8)
```

A summand with positive exponent uses a nonidentity rho, of strictly
positive g-degree. Thus one side of (7) is the constant one exactly
when the other side is also one. All remaining monomials are among
epsilon_y, epsilon_z, and epsilon_y epsilon_z. Their pairwise
equalities have the asserted forms. If y=z, both sides are already
identical: by (8) either both have positive exponent or both have zero
exponent. This covers repeated objects as well as distinct ones.

Define y≼z whenever one of these conditions says that retaining y
requires retaining z. An equality adds both implications. Take the
reflexive transitive closure. Then (5) is associative if and only if

```text
Y={y : epsilon_y=1}
is upward-closed under ≼.                              (9)
```

This is a finite preorder; identifying mutually comparable objects gives
a partial order. Its construction uses all composable nonzero triples,
through the same rule, with no list of local quiver configurations.
No bound on the size of the ray category is imposed.

Let S_Y(P) be the algebra defined by (5) for such a Y. Both the
empty set and V are allowed, giving A0 and S(P), respectively.
The other upward-closed sets give further explicitly multiplicative
forms; some can be isomorphic, and no injectivity assertion is made.

## 4. Finite representation type and the full basis conclusion for these forms

Filter each S_Y(P) by the spans of e_r with g(r) at least the
filtration index. All nonzero ray products are unchanged. Every
retained additional product has strictly larger g-degree than the
sum of the input degrees, by (4) with n>0. Therefore

```text
gr_g S_Y(P)=A0.                                       (10)
```

The positive-deformation theorem applies. It proves that S_Y(P) is
representation-finite and its indecomposable category has associated
grading C, with the same projective labels. Its projective-corner
filtration is exactly the filtration in (10). The projective-ray
comparison identifies e_r with the ray corresponding to r in P.
Consequently the displayed basis has all of the following properties:

- it contains the primitive identities;
- it has exactly one representative of every nonzero ray;
- every product is zero or one displayed basis element, with coefficient one;
- its intersection with every ordinary radical power is a basis of that power.

The last property follows from the endpoint-chain theorem: any ray
transversal in a representation-finite algebra is adapted to its
two-sided ideals. This argument proves it for the ordinary radical,
not just the auxiliary g-filtration.

This is a theorem about the explicitly constructed S_Y(P). It does
not identify a given A with one of them. In characteristic two the
already proved normal-form classification assigns each S_Y(P) an
intrinsic marking M_Y in the residual components of C. The map

```text
{upward-closed subsets of (V,≼)} -> {subsets of I},
Y |-> M_Y,                                            (11)
```

where I is the residual-component set, has not been proved surjective.

## 5. Weighted polynomial families

An integer weight h assigns h(1_x)=0 to identities and satisfies

```text
h(rs)=h(r)+h(s) whenever rs≠0 in P.                    (12)
```

For nonzero r*s put delta_h(r,s)=h(r*s)−h(r)−h(s).
Equations (1)–(2) imply

```text
delta_h(r,s)=n(r,s) h(rho_y).                          (13)
```

Thus delta_h is nonnegative on every nonzero * product if and only
if h(rho_y)≥0 at every active y. There is no requirement that h
be nonnegative on every ray. Such weights form a rational polyhedral
cone inside the space of weights satisfying (12). Both h=0 and
h=g are in it; g is strictly positive on every active rho_y.

Choose any finite list h_1,...,h_m in this cone and put
R=k[T_1,...,T_m]. On the free R-module with basis e_r define

```text
e_r e_s = (product_i T_i^delta_(h_i)(r,s)) e_(r*s)
                                                   if r*s≠0,
e_r e_s = 0                                         otherwise. (14)
```

This product is associative over R. For a nonzero triple, each
delta_h satisfies the cocycle equality

```text
delta_h(r,s)+delta_h(r*s,t)
  =delta_h(s,t)+delta_h(r,s*t),                         (15)
```

by its definition as the difference of weights of the same total
product. A zero triple again gives zero on both sides. Identities
have exponent zero. The family is free over R and its g-associated
grading is A0 tensor_k R.

Every fibre is therefore representation-finite with graded module
category C, by positive deformation lifting. At parameters in
{0,1}^m its displayed basis is normed. If Z is the set of zero
parameters, that fibre is precisely S_Y(P), where

```text
Y={y in V : h_i(rho_y)=0 for every i in Z}.             (16)
```

In particular these Y are upward-closed, as also follows from
associativity. When all parameters are nonzero, the change

```text
e_r |-> (product_i T_i^(−h_i(r))) e_r
```

identifies the fibre with S(P). Negative weights cause no difficulty
on this parameter torus. Not every upward-closed Y has been shown
to arise from weights in this cone.

## 6. Markings along the weighted families

Assume char k=2. Normalize C's scalar meshes and fix its residual
representatives p_Gamma as in the existing global normal form.
For the family (14), one can choose module lifts, lifted Hom bases,
and a mesh presentation over R with parameters

```text
lambda_Gamma(T) in R.                                 (17)
```

Here is the base-ring check. The module-lifting and Hom-lifting
arguments solve linear equations in fixed graded bar complexes over
k. Choose their k-linear splittings once and tensor them with R.
Their extension vanishings persist, so each successive correction is
polynomial in T. Finite g-support makes all inductions finite.
Leading-term comparison shows that the lifted Hom spaces are free
over R with the prescribed graded Hom bases: lift each leading
coefficient and subtract it, descending through the finite filtration.
Composition then gives a category E_R with associated grading
C tensor_k R, specializing to the full indecomposable category in
every fibre. Finally apply the finite mesh-correction induction using
k-linear splittings of the correction maps. It retains exactly the
polynomials (17), with no divisions by parameter polynomials.

The labels of the indecomposables and periodic components are preserved
over the nonzero parameter torus. Indeed (12) gives a torus action by
graded automorphisms on A0. Its action on the finite set of underlying
indecomposable isomorphism classes is trivial: (k*)^m is divisible,
whereas its abelian image in a finite permutation group is finite and
has no nontrivial divisible subgroup. Twisting preserves the g-graded
dimension vector as well. The uniqueness-of-grading argument in
Section 2 of the positive-deformation note therefore fixes the
normalized grading, rather than merely its ungraded isomorphism class
up to shift. Uniqueness of filtered lifts then identifies the module
labels under the displayed torus isomorphism with S(P).

Let M_* be the marking of S(P). The intrinsic-marking theorem gives

```text
lambda_Gamma(t)≠0 on the whole parameter torus
                                      if Gamma is in M_*,
lambda_Gamma(t)=0 on that whole torus  otherwise.       (18)
```

Because k is algebraically closed and infinite, a polynomial zero on
the torus is zero. A polynomial with no zero on the torus must be a
scalar monomial. Indeed, if it has at least two terms, choose integers
v_i so that substitution T_i=t^v_i gives distinct powers for all its
terms. Multiply the resulting Laurent polynomial by the inverse of
its lowest power. It is a nonconstant polynomial with nonzero constant
term, so it has a nonzero root. That root gives a torus zero of the
original polynomial, a contradiction. Thus

```text
lambda_Gamma(T)=0                  for Gamma outside M_*,
lambda_Gamma(T)=c_Gamma product_i T_i^e_(Gamma,i)
                                  for Gamma in M_*,     (19)
```

where c_Gamma≠0 and all e_(Gamma,i) are nonnegative integers.
At a zero/one specialization, the marking is therefore

```text
{Gamma in M_* : e_(Gamma,i)=0 whenever T_i=0}.          (20)
```

In particular every weighted specialization has marking contained
in M_*. The statement does not assert that the exponents separate
its components.

For the one weight h=g, these exponents are exactly 2s_Gamma.
To check this normalization, use the finite filtered modules for
S(P) from the positive-deformation theorem and form their Rees
modules. Their endomorphism category is the corresponding Rees
category of E=ind(mod S(P)). Put E into its exact mesh normal
form r_v−sum lambda_Gamma p_Gamma before taking Rees. Each mesh
has degree two and p_Gamma has degree 2s_Gamma+2. The Rees
relation is consequently

```text
r_v−sum_Gamma c_Gamma T^(2s_Gamma) (p_Gamma)_v.         (21)
```

The projective corner is exactly (14) for h=g. This proves the
exponent assertion and recovers the degeneration S(P) to A0.

## 7. What would finish the basis goal by this route

Surjectivity of (11) would suffice. Given its proof, choose Y with
M_Y=M(ind(mod A)). The established intrinsic-support classification
would identify A with S_Y(P), allowing the prescribed projective
labels. Transport its displayed basis to A. Algebra isomorphisms
preserve rays and all radical powers, so Section 4 supplies the full
normed conclusion. The split nonbasic case would then follow by the
usual matrix units with the original block sizes.

For the weighted subfamily, two sufficient statements are more
specific: S(P) has every residual component marked, and weights in
the cone make the exponent supports in (19) separate those components
independently. Neither statement is proved here. The preorder
construction is broader and does not require these two particular
statements if surjectivity can be established another way.

No claim is made that an arbitrary multiplicative basis with ray
category P follows the middle-switch policy (5). Its nonzero extra
products might require other representatives or rules. Thus failure
of surjectivity for this family would refute this candidate route,
not the original multiplicative-basis theorem.

## 8. Comparison source and independence

Klaus Bongartz, *On representation-finite algebras and beyond*,
arXiv:1301.4088v2, source file
`references/items/arxiv/1301.4088v2/source/arxiv-source.tex`,
lines 215–224 defines the classical stem category by products of
endpoint subbimodules. Lines 748–767 describe mixtures of ray and
stem multiplication in characteristic two, using its earlier
penny-farthing structure theorem and isolation information. These
passages were read as comparison and construction ideas. Their
finite-type, isolation, marked-form, and standardness assertions are
not used as inputs here.

Formula (2) follows directly from the already established endpoint
chains and categorical degree. Associativity in Sections 3 and 5
is checked uniformly on triples. Finite representation type follows
from the separately proved positive-deformation theorem. Identification
of their markings remains the new argument's own responsibility.
No cleaving diagram, finite case certificate, or computer algebra
calculation enters this note.

## Canonical implications

The single algebra S(P) extends to an explicit family indexed by
upward-closed subsets of a finite preorder on its active middle
objects. Every member has the full normed basis properties and the
same P and C. Weighted polynomial subfamilies have monomial local
marking parameters, and their zero/one fibres can only delete marks
from S(P). The active goal remains to realize the original algebra's
arbitrary marking. Surjectivity of the middle-switch marking map,
or the two stated weighted-family conditions, remains open.
