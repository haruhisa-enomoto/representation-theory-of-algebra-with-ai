# Maximal Ext-orthogonality and regular modules on a surface

Date: 2026-09-06T19:36:53+09:00
Agent: codex
Evidence: proved/agent, using the checked literature inputs below

## Target and result

The fifteenth allocation in the four-source union campaign is
FDA23-050, Iyama's Problem 13.48 in the December 2023 FD Atlas, p. 249.
It asks for infinitely many pairwise nonisomorphic finite-dimensional
indecomposables M_i whose direct sum M satisfies Ext^1_A(M,M)=0 and
whose additive closure is both its left and its right Ext^1-perpendicular
category among finite-dimensional modules.

The general existence problem remains open. This note gives an exact
reduction for 2-representation-infinite algebras and excludes a geometric
class from supplying an example. In particular neither the 15-dimensional
Beilinson algebra of P^2 nor the 16-dimensional tensor product of two
Kronecker algebras has any subcategory with both perpendicular equalities,
even without a functorial-finiteness requirement. Their standard infinite
rigid subcategories are nevertheless maximal under inclusion among rigid
subcategories. These are different maximality notions.

The argument is a new campaign deduction from classical ingredients;
publication novelty is not asserted. It is a closed negative stratum,
not a resolution or refutation of the existential Atlas problem.

## Conventions and checked sources

Modules in this note are finite-dimensional right modules unless a direct
sum is explicitly infinite. For a class C write

    C^perp1 = {X : Ext^1_A(C,X)=0 for every C in C},
    perp1 C = {X : Ext^1_A(X,C)=0 for every C in C}.

All subcategories under consideration are full, additive, and closed under
isomorphisms and direct summands. Call C weakly maximal 1-orthogonal if
C=C^perp1=perp1 C. This terminology here does not include functorial
finiteness. A rigid subcategory merely has Ext^1_A(C,C)=0. Being maximal
among rigid subcategories tests a possible new summand against itself as
well as against C; the perpendicular equalities do not impose that extra
test on an outside module.

The following source files were read at their exact local versions.

- Herschend--Iyama--Oppermann, *n-representation infinite algebras*,
  [arXiv:1205.1272v1](https://arxiv.org/abs/1205.1272v1),
  `references/items/arxiv/1205.1272v1/source/arxiv-source.tex`:
  tensor products at lines 500--535; Beilinson realization and shifted
  Serre functor at 598--624; higher preprojective and preinjective
  categories, orthogonality, and their perpendicular at 873--920;
  the regular-category characterization and trichotomy at 981--1031;
  their proof at 1033--1082; regular modules on projective space at
  2852--2864. The latter identification is an existing theorem, not a
  newly claimed discovery.
- Iyama--Solberg, *Auslander-Gorenstein algebras and precluster tilting*,
  [arXiv:1608.04179v2](https://arxiv.org/abs/1608.04179v2),
  `references/items/arxiv/1608.04179v2/source/arxiv-source.tex`,
  lines 848--880: the higher Auslander--Reiten translations, their
  perpendicular domains, and the two higher duality formulas. The
  formulas are for arbitrary modules in the stated domains; they do
  not require a functorially finite subcategory.

Applying these left-module statements to A^op gives the right-module
conventions here. We also use Serre duality, Serre vanishing, and the
usual cohomology of line bundles on projective spaces. No inference
from global generation to higher-cohomology vanishing for an arbitrary
sheaf is used.

## The infinite direct sum adds no Ext obstruction

Let M=direct_sum_i M_i with all M_i finite-dimensional over an Artin
algebra. Finite projective resolutions through the first two degrees give

    Ext^1_A(M,M) = product_i direct_sum_j Ext^1_A(M_i,M_j).

Indeed, taking a direct sum of projective resolutions in the first
variable changes Hom into a product. Products are exact in module
categories. In the second variable Ext^1_A(M_i,-) commutes with direct
sums because M_i has a resolution by finitely generated projectives.
Likewise, for finite-dimensional N,

    Ext^1_A(M,N) = product_i Ext^1_A(M_i,N),
    Ext^1_A(N,M) = direct_sum_i Ext^1_A(N,M_i).

Thus the three Atlas conditions are exactly the existence of a weakly
maximal 1-orthogonal C with infinitely many indecomposable isomorphism
classes. There is no additional infinite-sum gap once pairwise
orthogonality has been proved. Functorial finiteness is not among the
Atlas conditions.

## Forced higher Auslander--Reiten orbits

Let C be weakly maximal 1-orthogonal over any finite-dimensional algebra.
Every projective lies in perp1 C and every injective lies in C^perp1.
Consequently A and DA belong to C, and

    Ext^1_A(C,A)=0,   Ext^1_A(DA,C)=0.

Write tau_2=tau Omega and tau_2^-=tau^- Omega^- for the second
Auslander--Reiten translations, with the usual stable and costable
interpretation. For U in C, higher Auslander--Reiten duality gives

    Ext^1_A(X,tau_2 U) = D Ext^1_A(U,X),
    Ext^1_A(tau_2^- U,X) = D Ext^1_A(X,U).

These formulas hold for all finite-dimensional X because U satisfies
the two domain conditions just displayed. Taking X in C and applying
the respective perpendicular equality shows that both tau_2 U and
tau_2^- U belong to C. Adding or removing projective/injective summands
does not affect this assertion, since these summands already lie in C.

In particular every candidate contains

    P = add{tau_2^(-i) A : i >= 0},
    I = add{tau_2^i DA : i >= 0}.

This conclusion did not use approximation theory.

## Exact reduction for 2-representation-infinite algebras

Suppose now that A is 2-representation-infinite: gl.dim A<=2 and, with
nu the derived Serre functor and nu_2=nu[-2], all nu_2^(-i)A for i>=0
are modules. In this situation the preceding P and I are also given by
the corresponding derived nu_2 orbits. Put U=add(P union I), and let

    R = {X in mod-A : nu_2^j X lies in mod-A for every integer j}.

The Herschend--Iyama--Oppermann results cited above state that U is
rigid, its indecomposable classes are infinite, and

    U^perp1 = perp1 U = add(P union R union I).             (1)

Every indecomposable in the right side belongs to exactly one of the
three displayed categories. Also Ext^1 vanishes in both directions
between R and U. The category R is extension-closed; its inherited
Ext^1 agrees with ambient Ext^1.

It follows that weakly maximal 1-orthogonal subcategories of mod-A are
in bijection with subcategories S of R satisfying

    S = {X in R : Ext^1_A(S,X)=0}
      = {X in R : Ext^1_A(X,S)=0}.                         (2)

The maps are C -> C intersect R and S -> add(P union S union I).

To prove necessity, the previous section forces U into C. Equation (1)
then places C inside add(P union R union I). Its remaining summands form
S, and orthogonality to U removes P and I from the test, giving (2).
Conversely, if S satisfies (2), any module orthogonal to
add(P union S union I) is first forced by U into (1), and then its
regular summands are forced into S by (2). This works independently
in both directions.

Hence R=0 would give an immediate positive example for FDA23-050. More
generally it suffices for R to have a subcategory satisfying (2), with
no cardinality condition on S: U itself already has infinitely many
indecomposables. This is a reduction within the 2-representation-infinite
class, not an assertion that every possible Atlas example belongs to
that class.

There is also a useful obstruction. If R is nonzero and has no nonzero
rigid objects, (2) is impossible: its rigidity forces S=0, whose
perpendicular inside R is all of R. In that case U is maximal among
rigid subcategories, because any rigid enlargement must lie in (1)
and cannot have a nonzero regular summand. Nevertheless U fails both
perpendicular equalities, and no different weakly maximal 1-orthogonal
subcategory exists over A.

## Smooth anticanonically polarized surfaces

Let k be algebraically closed. Let X be a smooth connected projective
surface, assume L=omega_X^(-1) is ample, and let T be a tilting bundle
such that A=End_X(T) is 2-representation-infinite. In particular the
derived equivalence

    F=RHom_X(T,-) : D^b(coh X) -> D^b(mod-A)

sends tensoring with omega_X to nu_2. We claim that

    R = F(coh_0 X),                                      (3)

where coh_0 X denotes coherent sheaves of finite support.

For a regular module M put E=F^(-1)M. Regularity says that for every
integer r, RGamma(X,T^* tensor E tensor L^r) has cohomology only in
degree zero. For r sufficiently positive, Serre vanishing makes the
hypercohomology spectral sequence give

    H^q RGamma(T^* tensor E tensor L^r)
       = H^0(T^* tensor H^q(E) tensor L^r).

A sufficiently positive twist of a nonzero coherent sheaf has a
nonzero global section. Since T has positive rank, it follows that
H^q(E)=0 for q!=0. Thus E is a sheaf G.

Set V=T^* tensor G. All its positive cohomology groups vanish after
every integral twist by L. This forces V, and therefore G, to have
finite support. Here is a direct justification on a smooth surface.
If V has positive rank, the sheaf Hom(V,omega_X) is nonzero and has
sections after sufficiently positive twisting. Serre duality then
forces H^2(V tensor L^(-r))!=0 for large r. If V has support of
dimension one, its sheaf Ext^1(V,omega_X) is nonzero at a generic point
of that support. For large r, the local-to-global Ext spectral sequence
and Serre vanishing identify Ext^1_X(V,omega_X tensor L^r) with the
global sections of this nonzero sheaf. Serre duality now forces
H^1(V tensor L^(-r))!=0. Both possibilities contradict regularity.

Conversely, a finite-support sheaf and all its twists have no positive
cohomology, so F sends them to modules in every nu_2 degree. This
proves (3), including its exact-category interpretation.

For every nonzero G in coh_0 X one has

    dim_k Ext^1_X(G,G) = 2 dim_k End_X(G) > 0.             (4)

To check this, first note that the Euler pairing of two point sheaves
is zero: at one point a regular local ring of dimension two gives
Ext dimensions (1,2,1), and distinct supports give zero Ext groups.
Additivity along composition series therefore gives chi(G,G)=0.
Serre duality gives Ext^2_X(G,G)=D Hom_X(G,G tensor omega_X).
An invertible sheaf restricts trivially to each component of a finite
Artin support, so G tensor omega_X is isomorphic to G. Thus Ext^2 and
End have the same dimension, proving (4). The derived equivalence
transfers (4) to ambient module Ext.

The category R is nonzero, since X has closed points, and (4) shows
that it has no nonzero rigid objects. The obstruction after (2) applies.
Therefore A has no weakly maximal 1-orthogonal subcategory, and its
infinite U is maximal rigid but satisfies neither perpendicular
equality.

## Two explicit algebras

For X=P^2 take T=O direct-sum O(1) direct-sum O(2). The algebra has
dimension 3+3+3+6=15. Its global dimension is two. The standard
Beilinson equivalence identifies nu_2^- with tensoring by O(3), and
line-bundle cohomology verifies that all nu_2^(-i)A are modules.
Under the equivalence U consists precisely of finite direct sums of

    O(l), l>=0,        and        O(l)[2], l<=-1.

Every point sheaf supplies an outside module of dimension vector
(1,1,1), with End=k and dim Ext^1=2, orthogonal in both directions to
the entire infinite U. Equation (4) treats all finite-support sheaves,
not just those point modules. Consequently no additional rigid regular
objects can repair the two perpendicular equalities.

For X=P^1 times P^1 take

    T=O direct-sum O(1,0) direct-sum O(0,1) direct-sum O(1,1).

Then A is the tensor product of two two-arrow Kronecker path algebras,
so dim A=16 and gl.dim A=2. Here L=O(2,2). The differences of summand
degrees in T^* tensor T tensor L^i have both coordinates at least -1
for i>=0. The P^1 cohomology formulas and Kunneth therefore give the
required higher-cohomology vanishing. Generation follows by taking the
external product of the two standard full collections on P^1.
This verifies all the hypotheses without assuming that an arbitrary
tilting bundle is 2-representation-infinite. Point modules have dimension
vector (1,1,1,1), End=k, and dim Ext^1=2.

Both examples and the geometric argument work in every characteristic
over an algebraically closed field. Passing to opposite algebras gives
the Atlas's left-module formulation.

## Remaining boundary and canonical implications

The automatic direct-sum calculation corrects the previous FDA23-050
dossier: only the two maximality clauses were missing from its cited
pairwise-orthogonality construction. Its mention of maximality after
deleting a member was also extraneous to the frozen problem.

The general existential target is unresolved. Within the present
2-representation-infinite approach, the exact missing input is an algebra
whose regular category admits (2). Smooth surfaces with ample
anticanonical bundle cannot supply it. HIO's separate conjecture that R
is always nonzero is stated at source lines 2470--2478; nonzero R alone
would not rule out (2). This note does not assert the smooth-surface
obstruction for every 2-representation-tame algebra or for arbitrary
2-representation-infinite algebras.

The initially considered repetitive-algebra route supplied no example:
passing an orthogonal family through a covering does not establish its
perpendicular equalities among all modules of the orbit algebra. No
claim about such a passage is used above.

Claims 2 and 3 record the reusable reduction and the closed geometric
obstruction. The union campaign has fifteen allocated targets and still
twelve resolutions. No numerical computation, data output, new thread,
or manuscript is part of this checkpoint.
