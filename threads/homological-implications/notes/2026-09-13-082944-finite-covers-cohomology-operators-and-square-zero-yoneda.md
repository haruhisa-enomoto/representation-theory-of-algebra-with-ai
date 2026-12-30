# Finite covers, cohomology operators and the square-zero Yoneda obstruction

Date: 2026-09-13T08:29:44+09:00
Agent: /root
Status: proved/agent, using the source-matched complete-intersection
operator theorem below. Checked by the constructing agent, not independently
or by the owner. Publication novelty has not been assessed.

## 1. Conclusions

The disconnected permutation in a finite cover need not prevent self-Ext
detection. For covers of suitable twists of commutative complete
intersections, powers of the cohomology operators return to the original
grading component and give an explicit finite test. This includes all
finite abelian covers of quantum complete intersections, over every field
and with arbitrary nonzero quantum parameters.

There is also a ring-level restriction on the original universal target.
For a full ARC input X over Gamma, the induced module
Y=T(Gamma) tensor_Gamma X over the symmetric trivial extension has
square-zero positive Yoneda ideal. Its positive self-Ext groups need not
vanish; their pairwise products do vanish. This is not a proof of
projectivity or a construction of a counterexample.

Use finite ordinary LEFT modules throughout. All group gradings below are
direct-sum gradings. The cohomological degree and the group degree are
different gradings.

## 2. Covers and the group grading on Ext

Let G be a finite abelian group, written additively, and let A be a
finite-dimensional G-graded algebra. Define its cover B by

    e_h B e_g = A_(h-g),                g,h in G,

with matrix multiplication using multiplication in A. A B-module is
equivalently a G-graded A-module N=direct_sum_g N_g: an element of
A_h sends N_g to N_(g+h). Maps preserve G degree.

For finite G-graded A-modules N and V, ordinary A-linear Hom decomposes
by G degree. A map of degree h sends N_g into V_(g+h). A graded
projective resolution gives

    Ext_B^n(N,V) = Ext_A^n(N,V)_0,                n>=0.          (1)

Here and below a module on the left is identified with its graded
representative on the right. The right side is the degree-zero component
in the GROUP grading, not the cohomological grading. Forgetting G sends
graded projectives to ordinary projectives and computes the full ordinary
Ext by summing the group-degree components. Homogeneous comparison maps
show that Yoneda products add G degrees as well as cohomological degrees.

Projectivity is reflected by forgetting G. Indeed, split a finite graded
free epimorphism onto an ordinary projective N and take the degree-zero
component of an ordinary section. This is a graded section. This argument
does not divide by |G| and is valid in modular characteristic.

**Nilpotence lemma.** If a finite B-module N is self-orthogonal in every
positive cohomological degree, then, after forgetting G, the ideal

    J=direct_sum_(n>0) Ext_A^n(N,N)

of its ordinary Yoneda algebra satisfies

    J^(|G|)=0.                                                 (2)

To prove this, (1) says that J has no group-degree-zero component.
Consider a product of |G| elements homogeneous in both gradings and list
the |G|+1 partial sums of their group degrees, including the empty sum.
Two are equal. The intervening consecutive subproduct has group degree
zero and strictly positive cohomological degree, hence is zero. The
original product is zero. Expand arbitrary products into homogeneous
ones to obtain (2). Nothing here implies J=0 when |G|>1.

## 3. An even-degree test for commutative complete-intersection covers

Let

    Q=k[x_1,...,x_s],       C=Q/(f_1,...,f_s),

where f_1,...,f_s is a regular sequence of homogeneous polynomials of
positive ordinary degrees, and C is finite-dimensional. Thus C is a
commutative Artinian local complete intersection with residue field k.
Give Q a G grading with homogeneous variables and suppose each f_j is
G-homogeneous, of degree delta_j. Let B_0 be the G-cover of C.

Choose a positive integer d with

    d delta_j=0 in G for every j.                              (3)

**Proposition.** For every finite B_0-module N,

    Ext_(B_0)^(2d)(N,N)=0  implies  N is projective.             (4)

No rigidity or additional integer grading on N is required.
More strongly, if N is nonprojective, its Yoneda algebra contains
a nonnilpotent element of cohomological degree 2d.

Here is the operator argument, with the two uses of finite generation
and of the grading separated. Complete-intersection cohomology supplies
operators chi_1,...,chi_s of cohomological degree two. For a G-graded
module N their characteristic classes are homogeneous:

    xi_N(chi_j) in Ext_C^2(N,N)_(-delta_j).                     (5)

They act on Ext_C^*(N,k) by Yoneda composition with these classes. The
module Ext_C^*(N,k) is finitely generated over k[chi_1,...,chi_s].
These are the classical operator and finite-generation assertions
identified in section 7.

For the degree assertion, choose a G-graded free C-resolution and lift
its matrices homogeneously to Q. Express the square of the lifted
differential as sum_j f_j t_j, choosing every coefficient homogeneously.
The reduced maps t_j have homological degree -2 and G degree -delta_j;
they represent the usual operators. This proves (5), and also shows
that the operator construction is compatible with the G grading even
when char k divides |G|. The source in section 7 gives a second,
explicitly color-graded construction of these same degrees.

By (3), xi_N(chi_j^d) lies in Ext_C^(2d)(N,N)_0. Hypothesis (4)
and (1) make it zero for every j. The composition description of the
operator action implies that chi_j^d annihilates Ext_C^*(N,k) for
every j. This Ext module is consequently finite over

    k[chi_1,...,chi_s]/(chi_1^d,...,chi_s^d),

a finite-dimensional k-algebra. It has finite total dimension, so
Ext_C^n(N,k)=0 for all sufficiently large n. A minimal free resolution
over the Artinian local ring C then terminates. Since C is self-injective,
finite projective dimension means projectivity. The projectivity
reflection in section 2 proves projectivity over B_0.

For the stronger statement, if all xi_N(chi_j) were nilpotent, choose
an annihilating power separately for each j. The same finite-generation
argument would make N projective. Thus a nonprojective N has at least
one nonnilpotent xi_N(chi_j). Its d-th power lies in the group-degree-zero
subalgebra Ext_(B_0)^*(N,N) and remains nonnilpotent. In particular the
self-Ext in degree 2d is nonzero for EVERY positive d satisfying (3),
not just for one unspecified degree.

## 4. Free-abelian twists and arbitrary modules over the cover

Suppose in addition that Q, the f_j, and C carry a compatible grading
by F=Z^r, with each variable homogeneous. No compatibility equation
between its F degree and its G degree is imposed; the two gradings
are retained together. Let c:F x F -> k^times be a bicharacter, and
put A=C^c, with product

    a_u * b_v = c(u,v) a_u b_v.

The G grading survives this twist. Give its G-cover B the F grading
inherited on every block; the idempotents e_g have F degree zero.
Then

    B = (B_0)^c                                                (6)

as F-graded algebras, since the block multiplication receives the same
factor c(u,v) on both sides.

**Theorem.** With d as in (3), every finite B-module M satisfies

    Ext_B^1(M,M)=Ext_B^(2d)(M,M)=0  implies  M is projective.    (7)

If M already has a compatible F grading as a B-module, the first
vanishing in (7) is unnecessary. In particular B satisfies ordinary
ARC and Tachikawa II.
More strongly, every nonprojective rigid M has a nonnilpotent element
in Ext_B^(2d)(M,M). The same assertion holds without rigidity when M
already admits an F grading, and without any such grading when c=1.

For the proof, rigidity supplies a compatible F grading on M over its
original field, by the all-field grading result in the evidence for
claim 164. Because this is a grading on the B-module, it preserves each
vertex space e_g M and hence retains its G-graded interpretation.
Untwist to an F-graded B_0-module N. The ordinary Ext comparison for
bicharacter twisting gives

    Ext_B^n(M,M) isomorphic to Ext_(B_0)^n(N,N)

as vector spaces, for every n. To recall the comparison rather than
assume that a graded equivalence commutes with all shifts: for a map
f:P->N of F degree v, the corresponding twisted map on p_u is
c(u,v)f(p_u). The bicharacter identity makes it module-linear, and
degree-zero differentials commute with this rescaling. Apply this to
a termwise finite graded free resolution and sum the internal degrees.
This statement is about vector spaces; it does not identify the
ordinary Yoneda products.

The stronger assertion only requires tracking powers of one homogeneous
element. The operator argument can retain the F grading as well as G,
so its nonnilpotent class eta over B_0 is F-homogeneous. If f and g
are homogeneous comparison maps of F degrees u and v respectively,
the rescaling T from the preceding paragraph satisfies

    T_v(g) T_u(f) = c(u,v) T_(u+v)(g f).                       (8)

Indeed both sides, evaluated on a homogeneous element p_t, have
scalar factor c(t,u)c(t+u,v). This applies to homogeneous comparison
maps between the shifted projective resolutions defining Yoneda
composition. All the factors c(u,v) are nonzero. Consequently twisting
cannot kill a nonzero power of eta, and its image is the asserted
nonnilpotent class over B. No isomorphism of the untwisted ordinary
Yoneda algebras is inferred.

Section 3 makes N projective from its vanishing in degree 2d. Twisting
preserves graded projectivity, and ordinary projectivity of a graded
module is equivalent to graded projectivity by the homogeneous-section
argument. Thus M is projective, proving (7).

For clarity these covers are self-injective. The socle of C is
one-dimensional and homogeneous in both gradings. A socle coefficient
functional is Frobenius. Twisting multiplies its pairing on complementary
F-homogeneous pieces by nonzero scalars, so A is graded Frobenius too.
The G-graded indecomposable free modules A shifted through G are
injective: forgetting the grading gives an injective module, and the
degree-zero component of its Hom functor remains exact. These are
exactly the cover's indecomposable projectives. Thus B is self-injective,
so its regular-Ext condition in ARC is automatic.

## 5. Quantum complete intersections and a cyclic boundary check

For the quantum complete intersection

    A=k<x_1,...,x_s>/(x_i^(a_i), x_i x_j-q_ij x_j x_i for i<j),

take C=k[x_1,...,x_s]/(x_i^(a_i)), F=Z^s, and
c(u,v)=product_(i<j) q_ij^(u_i v_j). Assign arbitrary degrees
g_i in a finite abelian group G to the generators and form B as in
section 2. Set

    D=lcm_(i=1,...,s) ord_G(a_i g_i),

with ord_G(0)=1. Then every ordinary B-module is projective if

    Ext_B^1(M,M)=Ext_B^(2D)(M,M)=0.                             (9)

Every nonprojective rigid B-module has a nonnilpotent self-extension
of degree 2D, and hence nonzero self-Ext in each degree 2mD, m>=1.
All fields, all nonzero parameters, all exponents a_i>=2,
and all finite abelian grading groups are allowed. The bound does not
depend on the parameter orders or module dimension.

This covers disconnected grading translations, unlike claim 169's
induced-module classification. It does not assert that all rigid cover
modules are projective. For example, take one variable with a=2 and
G=Z/rZ, r>=2, with its generator in degree one. The cover is the
radical-square-zero oriented r-cycle. Its simples are rigid and
nonprojective, with first positive self-Ext in degree r. Formula (9)
uses 2D=2r/gcd(2,r), a positive multiple of r, as required. There can
therefore be no first-degree classification independent of the cover,
nor an upper bound on the first detecting degree independent of r.

The elementary rank-one example checks the location of the returning
operator. The result itself is the all-module, all-parameter family
theorem (7), not a calculation on that example.

## 6. The original two-fold target has square-zero positive products

Return to an arbitrary finite-dimensional Gamma and a finite left
module X satisfying

    Ext_Gamma^n(X,X direct_sum Gamma)=0 for every n>0.

Let C=T(Gamma)=Gamma direct_sum D Gamma, with its Z/2 grading given
by degrees zero and one respectively. Its cover is

    Lambda=T_2(Gamma)=[Gamma,D Gamma;D Gamma,Gamma],

with both products of off-diagonal entries zero. The module
M=Lambda e tensor_Gamma X is self-orthogonal by claim 27. Under the
graded-module description of section 2, forgetting Z/2 gives

    Y=C tensor_Gamma X.

Consequently (2) gives the new ring-level assertion

    Ext_C^p(Y,Y) Ext_C^q(Y,Y)=0 for all p,q>0.                 (10)

Equivalently the entire positive Yoneda ideal is square-zero. The
vector-space calculation in claim 128 still gives

    Ext_C^n(Y,Y) isomorphic to D Tor_n^Gamma(X*,X), n>0,
    X*=Hom_Gamma(X,Gamma).

Thus (10) does NOT say that these Tor groups vanish. It says that all
their corresponding positive Yoneda products vanish. If X is
nonprojective, so is Y: projectivity after forgetting Z/2 would give
a graded splitting, make M projective over Lambda, and then make X
projective by the stable full faithfulness in claim 27.

The operator proof in section 3 rules out such nonprojective nilpotent
Yoneda configurations over the complete-intersection bases because
it supplies both natural operators and finite generation. Neither input
is available here for an arbitrary T(Gamma). In particular, (10) must
not be used as if vanishing of products meant vanishing of groups.
This is the remaining obstruction for this route to the universal goal.

## 7. Checked sources and scope of the evidence

Luchezar L. Avramov and Ragnar-Olaf Buchweitz, *Support varieties and
cohomology over complete intersections*, Inventiones Mathematicae 142
(2000), 285-318, DOI 10.1007/s002220000090:

- Section 1.1.2, printed page 289, gives the characteristic algebra
  maps xi_N and identifies the operator action with Yoneda composition.
- Section 1.1.3, on the same page, gives finite generation over the
  operator ring when Ext over the ambient ring Q is finite over C.
  Here Q is a polynomial ring of finite global dimension and the
  modules are finite-dimensional, so that hypothesis holds. Taking
  the target k reduces the coefficient ring to k.

The existing local text is
`references/derived/text/avramov-buchweitz-support-varieties-complete-intersections.txt`,
lines 260-288. Both assertions were visually checked against PDF page
5, printed page 289, of the Benson original. The rendering command was

    uv run python tools/render_pdf_pages.py --pdf [local literature archive: an/avramov-buchweitz/support-varieties-and-cohomology-over-complete-intersections.pdf] --pages 5 --out-dir references/derived/pages/avramov-buchweitz-cohomology-operators

The image is the file ending `_p5.png` in that output directory.
`uv run python tools/reference_metadata.py --item external:avramov-buchweitz-support-varieties-complete-intersections`
was run after rendering. No source original was modified.

Luigi Ferraro, W. Frank Moore and Josh Pollitz, *Support varieties over
skew complete intersections via derived braided Hochschild cohomology*,
arXiv:2101.12287v1, provides a compatible graded formulation:

- `references/items/arxiv/2101.12287v1/source/SupportVariety.tex`,
  lines 742-748, specifies cohomological degree two and inverse relation
  color for the operators;
- lines 882-896 identifies the chain-level and composition actions;
- lines 939-970 constructs the action and proves finite generation.

Only the COMMUTATIVE specialization is used as an additional check
here. No root-of-unity support theorem is applied to the arbitrary
quantum parameters in (9); those parameters are removed by the
free-abelian twist comparison before section 3 is used. The public
arXiv record was checked and still lists v1. These citations certify
the ingredients, not priority for (7) or (10).

## Canonical implications

Claim 170 records the finite-cover test, including its general
complete-intersection statement and quantum specialization. Claim 128
now records the square-zero positive Yoneda ideal of the actual
symmetric induced module. Claim 169's first-degree classification is
unchanged and still needs its connected-twist hypothesis.

The universal equivalence class in claim 27 remains open. No new
campaign resolution is counted. There was no QPA calculation, new
data/ output, manuscript edit or independent-agent review in this work.
