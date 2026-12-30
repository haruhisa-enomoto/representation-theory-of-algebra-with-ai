# Bicharacter twists and Tachikawa II for quantum complete intersections

Date: 2026-09-13T00:04:57+09:00
Agent: /root
Status: proved/agent

All modules below are finite-dimensional left modules over a field k,
unless an auxiliary infinite module is explicitly introduced. Gradings
are internal direct-sum gradings, not cohomological gradings. No
algebraic-closure, characteristic, or root-of-unity assumption is made.
The proofs have been checked by their author, not by an independent
agent or the owner. Publication novelty is not established.

## Statements

Let r>=1, let a_i>=2 be integers, and choose q_ij in k^times for i<j.
The quantum complete intersection under consideration is

    A = k<x_1,...,x_r> / (x_i^(a_i), x_i x_j-q_ij x_j x_i for i<j).

**Theorem 1.** For every A-module M and every d>=1,

    Ext_A^1(M,M)=0 and Ext_A^(2d)(M,M)=0  =>  M is projective.

In particular, degrees one and two suffice. Thus Tachikawa II, and
equivalently ARC for this self-injective algebra, hold for every such A.
More precisely, every nonprojective rigid A-module has a nonzero
self-extension in every positive even degree. Here rigid means
Ext_A^1(M,M)=0.

There is a general transport statement behind the theorem. For a
Z^r-graded finite-dimensional algebra B and a bicharacter
c:Z^r x Z^r -> k^times, write B^c for the same graded vector space with
product b_s * b_t = c(s,t)b_s b_t. A bicharacter is multiplicative in
each additive argument.

**Theorem 2.** ARC(B) holds if and only if ARC(B^c) holds. Here ARC(B)
means that every M satisfying Ext_B^n(M,M direct_sum B)=0 for all n>0
is projective. This is a fixed-pair assertion, not just a universal
equivalence obtained by changing an unspecified algebra.

The two ingredients proved below are useful separately:

1. A rigid finite module over a finite-dimensional Z^r-graded algebra
   admits a compatible Z^r grading over its original field.
2. Bicharacter twisting preserves the vector spaces of ordinary Ext,
   degree by degree, between finite graded modules. This statement does
   not identify their ordinary Yoneda products.

The universal classical equivalence class remains unresolved. Not every
finite-dimensional algebra is a bicharacter twist of a commutative
complete intersection. Theorem 1 is a family theorem, not a proof of
universal Tachikawa II or of claim 27's equivalent conjectures.

## 1. A finite graded summand lemma

Let E be a finite-dimensional Z-graded algebra. Every complete set of
orthogonal primitive idempotents of E_0 remains primitive in E.

It is enough to show that E is local if E_0 is local; apply this to each
corner eEe for e primitive in E_0. In that case put

    J = rad(E_0) direct_sum (direct_sum_(n!=0) E_n).

If x in E_n, y in E_-n and n!=0, then xy belongs to rad(E_0).
Otherwise xy is a unit in E_0, so x has a right inverse in E and hence,
by finite-dimensionality, is a unit. A homogeneous unit of nonzero
integer degree has nonzero powers of arbitrarily large absolute degree,
contradicting finite graded support. This also proves J is a two-sided
ideal and E/J is a division algebra.

For completeness, J is nilpotent. Choose s with rad(E_0)^s=0, and let
D be the number of degrees in the support of E. In a nonzero product
of Ds homogeneous factors of J, each prefix, including the empty one,
is nonzero. Its degree must lie in that D-element support. Among the
Ds+1 prefix degrees, one repeats at least s+1 times. The s intervening
subproducts have degree zero and lie in J, hence in rad(E_0). Their
product is zero, a contradiction. Thus J^(Ds)=0 and E is local.

Consequently, if Y is a finite module with an additional integer grading,
every summand of Y after forgetting that grading is gradable. The same
assertion holds while preserving a previously specified H grading:
apply the lemma to E=End_(Gr^H B)(Y), graded by the additional integer
degree. Its homogeneous degree-zero primitive idempotents split in
Gr^(H x Z) B and stay primitive after forgetting the last coordinate.
Krull--Schmidt uniqueness then gives a graded representative of each
summand in Gr^H B. All the endomorphism spaces used here are finite.

This is the elementary summand argument underlying the corresponding
Camillo--Fuller theorem, also stated in Dugas [D, source lines 248--255
and 270--273]. The proof here is included to make the field scope and
the compatibility with earlier gradings explicit.

## 2. Rigidity supplies compatible gradings

We prove a relative statement. Suppose B has an H x Z grading, M is
an H-graded finite B-module, and

    Ext^1_(Gr^H B)(M,M)=0,

where all maps preserve H degree. Then M admits an additional integer
grading compatible with both B and the given H grading.

Put R=k[z,z^-1] and introduce the infinite module Q=R tensor_k M.
For b of H degree h and last coordinate w, define its left action by

    b (z^n tensor m) = z^(n+w) tensor bm.

Give z^n tensor m its original H degree and last degree n. Multiplication
by z is B-linear and H-degree preserving. Evaluation at z=1 gives an
exact sequence in the category of all H-graded B-modules:

    0 -> Q --(z-1)--> Q --epsilon--> M -> 0.             (2.1)

The vector space M has finite dimension, and Q is finite free over R.
Choose an H-graded projective resolution of M whose terms are finite
direct sums of shifts of B; finite homogeneous generating sets provide
such a resolution. Each degree-zero Hom module from a term of this
resolution to Q is a finite R-module. Since R is Noetherian,

    V = Ext^1_(Gr^H B)(M,Q)

is a finite R-module. Only the first three resolution terms are needed
for this assertion; M is not assumed perfect or of finite projective
dimension.

The long exact sequence of (2.1) contains

    Hom(M,Q) -> End(M) -> V --(z-1)--> V -> Ext^1(M,M)=0.

Thus multiplication by z-1 is a surjective endomorphism of the
Noetherian R-module V, hence is injective. One elementary justification
is that the ascending kernels of its powers stabilize; lifting through
a sufficiently high power of a surjection then forces its kernel to
vanish. Exactness now lifts id_M through Hom(M,Q). Therefore epsilon
has an H-graded B-linear section.

The image of this section is finite-dimensional. Take the finitely many
H x Z homogeneous components of the images of an H-homogeneous basis
of M, and let Y be the B-submodule they generate. It is H x Z graded
and finite-dimensional because B is finite-dimensional. Restricting
epsilon shows that M is an H-graded summand of Y. Section 1 supplies
the required additional grading.

Now let B be Z^r graded and let M be an ordinary rigid B-module.
First apply the relative assertion with H=0 and the first coordinate.
Suppose the first j coordinates have already been put on M. Every
short exact sequence of such graded modules which splits ungraded
also splits by a degree-zero map: take the zero homogeneous component
of an ungraded section. Hence its degree-preserving Ext^1 is zero,
because ordinary Ext^1_B(M,M)=0. Apply the relative assertion to add
coordinate j+1 while preserving the preceding coordinates. This proves
compatible Z^r gradability by induction.

The argument uses Laurent polynomials and finite endomorphism rings;
it makes no choice of infinitely many scalars in k and uses no descent
from an algebraic closure. It therefore includes finite fields.

For comparison, Darpö--Iyama [DI, source lines 1783--1840] state the
integer-graded rigidity result attributed to Amiot--Oppermann and prove
the free-abelian covering version over algebraically closed fields.
Section 2 gives the all-field finite-dimensional version needed here
without invoking their algebraic-closure hypothesis.

## 3. All ordinary Ext degrees survive bicharacter twisting

Let G=Z^r, let B be finite-dimensional and G graded, and fix a
bicharacter c. For a graded left module M define M^c on the same
graded vector space by

    b_s * m_t = c(s,t)b_s m_t.

The bicharacter identity makes this a B^c-module. Keeping degree-zero
maps unchanged gives an exact equivalence of graded module categories,
with inverse twisting by c^-1. It preserves finite graded free modules
and hence projectives. Indeed a shifted free summand still has its
homogeneous generator, and multiplication from B^c to that summand
only rescales each homogeneous component by a nonzero scalar.

The passage from graded Ext to ordinary Ext needs a check. For a
homogeneous B-linear map f:P->N of internal degree g, define

    T_g(f)(p_t) = c(t,g) f(p_t).                        (3.1)

This is B^c-linear of internal degree g. For b_s and p_t, the two
required scalar factors are

    c(s,t)c(s+t,g)  and  c(t,g)c(s,t+g),

which are equal. Rescaling by c(t,g)^-1 is the inverse. Notice that
(3.1) is not just the degree-zero categorical equivalence.

Take a finite-termwise graded free resolution P_• of M with
degree-zero differentials. Equation (3.1) commutes with precomposition
by those differentials. It therefore gives an isomorphism of Hom
complexes in each internal degree g, and hence

    Ext_B^n(M,N)_g ~= Ext_(B^c)^n(M^c,N^c)_g            (3.2)

as k-vector spaces, for every n>=0 and g in G. For each fixed n the
ordinary Hom complex term Hom_B(P_n,N) is a finite direct sum of its
homogeneous components. Its differential preserves internal degree.
Taking cohomology and summing (3.2) gives

    Ext_B^n(M,N) ~= Ext_(B^c)^n(M^c,N^c)               (3.3)

as k-vector spaces. These identifications depend on the chosen gradings.
No ordinary Yoneda-algebra isomorphism is asserted; composition of
homogeneous maps picks up bicharacter factors.

Ordinary projectivity is preserved and reflected for finite graded
modules. An ordinary projective graded module is graded projective:
split a graded free surjection and take the degree-zero component of
the section. The graded equivalence and the description of twisted
free modules now prove the assertion in both directions.

## 4. ARC is invariant under the twist

Suppose ARC(B^c) holds, and let M satisfy
Ext_B^n(M,M direct_sum B)=0 for all n>0. In particular M is rigid, so
Section 2 supplies a G grading. The regular module B is already graded,
and its twist is the regular B^c-module. By (3.3),

    Ext_(B^c)^n(M^c,M^c direct_sum B^c)=0  for every n>0.

Thus M^c is projective by ARC(B^c), and M is projective by Section 3.
This proves ARC(B). Applying the same argument with c^-1 proves the
converse. No self-injectivity hypothesis was used for Theorem 2.

## 5. Quantum complete intersections and the even-degree self-test

Give the commutative algebra

    B = k[x_1,...,x_r]/(x_1^(a_1),...,x_r^(a_r))

its fine G=Z^r grading deg(x_i)=e_i. Define

    c(s,t) = product_(i<j) q_ij^(s_i t_j).

In B^c one has x_i*x_j=q_ij x_j*x_i for i<j, and each x_i has the
same truncation exponent as before. These generators generate B^c.
Conversely the defining relations of A span A by the ordered monomials
with exponents 0<=b_i<a_i. Their number equals dim B^c, so the natural
surjection A->B^c is an isomorphism. Thus A=B^c as graded algebras.

Let M satisfy the assumptions of Theorem 1. Rigidity supplies its fine
grading. Untwist it to a graded B-module N. Equation (3.3) gives

    Ext_B^(2d)(N,N)=0.

The ring B is a commutative Artinian local complete intersection over
k: it is also the quotient of k[[x_1,...,x_r]] by the indicated regular
sequence of powers. Every finite B-module has finite CI-dimension.
Avramov--Buchweitz [AB, Theorem 4.2, p. 302] states that a finite
module of finite CI-dimension has finite projective dimension if one
of its positive even self-extension groups vanishes. It follows that
N has finite projective dimension over B. Since B is Artinian
Gorenstein and self-injective, N is projective. Section 3 then makes
M projective over A. This proves Theorem 1.

The same argument shows, without a rigidity assumption, that any
module already admitting the fine Z^r grading is projective if one
positive even ordinary self-extension group vanishes. Rigidity is
used only to obtain that grading for an arbitrary module.

For clarity, A is Frobenius even when its parameters have infinite
order. The coefficient functional of the top ordered monomial
x_1^(a_1-1)...x_r^(a_r-1) gives a nondegenerate associative pairing:
each ordered monomial pairs nontrivially with its unique complementary
monomial, with a nonzero product of the q_ij as coefficient. Hence A
is self-injective, and Ext_A^n(M,A)=0 for n>0 for every M. Theorem 1
therefore proves both the ordinary Tachikawa-II statement and ARC for A.
It does not prove the generalized eventual-vanishing assertion for
arbitrary ungraded modules.

## 6. Source checks and limits of the conclusion

The load-bearing literature input in Section 5 is [AB], not a
root-of-unity support theorem. Its Theorem 4.2 was read in the published
source and its exact even-degree statement checked against the image
of PDF page 18, printed page 302. The other main steps have full proofs
above. [DI] and [D] locate the established grading mechanisms, not a
claim of novelty for those ingredients.

Ferraro--Moore--Pollitz [FMP, source lines 1193--1257] prove eventual
self-Ext detection of finite projective dimension and GARC for color
modules under a finite-color-group hypothesis. Their last remark says
the infinite-color analogue is unknown and distinguishes Schulz's
ungraded counterexample from color modules. Our theorem concerns
ordinary finite modules over quantum complete intersections, using
rigidity to lift to their specific fine free-abelian grading. It neither
settles their general skew-complete-intersection question nor asserts
GARC for arbitrary ungraded modules.

Focused searches checked the quantum-complete-intersection, grading,
bicharacter-twist, ARC, and Tachikawa literature. A forward-citation
query for arXiv:2101.12287v1 completed on both enabled providers and
returned one distinct citing work, Pollitz's *Cohomological supports
over derived complete intersections and local rings*. Completion means
provider pagination completed, not comprehensive coverage of the
literature; that citing paper was identified but not used or audited
here. These checks did not identify the exact all-parameter ordinary
module theorem above. This is not sufficient to certify novelty.

No bounded computation supports the proof or replaces its all-degree
arguments. Two exploratory QPA probes were confined to ignored scratch
files; neither is promoted to a claim or a computational certificate.
No data/ output or manuscript was produced by this checkpoint.

### References and reproducible locators

- [AB] Luchezar L. Avramov and Ragnar-Olaf Buchweitz, *Support varieties
  and cohomology over complete intersections*, Inventiones Mathematicae
  142 (2000), 285--318, [DOI 10.1007/s002220000090](https://doi.org/10.1007/s002220000090).
  Exact input: Theorem 4.2, printed p. 302, PDF p. 18. Source: Benson
  `maths-papers/an/avramov-buchweitz/support-varieties-and-cohomology-over-complete-intersections.pdf`.
  Registered derivatives:
  `references/derived/text/avramov-buchweitz-support-varieties-complete-intersections.txt`
  (PDF pp. 1--5),
  `references/derived/text/avramov-buchweitz-support-varieties-complete-intersections-section4.txt`
  (PDF pp. 15--19), and the verification image
  `references/derived/pages/avramov-buchweitz-self-test/support-varieties-and-cohomology-over-complete-intersections_p18.png`.
- [DI] Erik Darpö and Osamu Iyama, *d-representation-finite self-injective
  algebras*, [arXiv:1702.01866v3](https://arxiv.org/abs/1702.01866v3),
  local `source/arxiv-source.tex`, lines 1783--1840. The field is
  explicitly algebraically closed in the cited gradability statements.
- [D] Alex Dugas, *Gradable modules over artinian rings*,
  [arXiv:1808.01375v1](https://arxiv.org/abs/1808.01375v1), local
  `source/arxiv-source.tex`, lines 248--255 and 270--273, for the
  Camillo--Fuller summand and indecomposability statements.
- [FMP] Luigi Ferraro, W. Frank Moore and Josh Pollitz, *Support varieties
  over skew complete intersections via derived braided Hochschild
  cohomology*, Journal of Algebra 596 (2022), 89--127,
  [arXiv:2101.12287v1](https://arxiv.org/abs/2101.12287v1),
  [DOI 10.1016/j.jalgebra.2021.12.034](https://doi.org/10.1016/j.jalgebra.2021.12.034).
  Local `source/SupportVariety.tex`, lines 1193--1257. The arXiv page
  had only v1 at the source check on 12--13 September 2026.

## Canonical implications

The classical conjecture attack now has a proof for all quantum complete
intersections over every field, with arbitrary nonzero parameters and
arbitrary truncation exponents. The stronger finite test uses Ext^1 and
one positive even self-Ext degree. Bicharacter-twist invariance of ARC
is also available for finite-dimensional free-abelian graded algebras.

These are proved/agent results. They are not owner-checked or
independently audited, do not change claim 27's universal scope, and
do not increase the campaign's full-resolution counts. A counterexample
to classical Tachikawa II cannot lie in the displayed quantum complete
intersection family. Beyond the twist class of a known ARC algebra,
the projectivity argument still needs an additional input.
