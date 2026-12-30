# Exact realizations and splitting of finite complexes in rank

Date: 2026-12-21T23:59:45+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use the [completed matrix algebra R](2026-12-21-235652-one-differential-for-all-real-weights.md)
over k. We assume that k is algebraically closed and A is
finite-dimensional E-finite. Use the usual homological shift
notation here. For a finitely generated projective right R-module
U and an ordinary projective left A-module P, the term P⊗U is
over k, with commuting left A and right R actions. A presentation
Y is a two-term complex of finite sums of such terms. Its signed
multiplicity vector x uses R-dimensions instead of integers.

For X in D=Dᵇ(mod A) form the complex of A-linear and R-linear
maps from Y to X⊗R and take degree-zero cohomology. Denote the
result by E_Y(X), a finite projective left R-module through the
left action on the target coefficients. It is well defined on
D since the terms of Y are projective over A⊗Rᵒᵖ. Say that Y
is canonical if

    dim_R E_Y(M) = H_x(M) = max_{L⊆M} x[L]

on each ordinary test module M. The shifted value is then
B_x(M)=H_x(M)−x[M] by the two terms. A continuous multiplicity
on an ordinary complex P means a tensor P⊗U with U as above.

## Results

* Each real weight x admits a canonical presentation, and each
  such presentation gives a faithful exact functor from L_x to
  finitely generated projective left R-modules with dimension λ_x.
  In fact every size of L_x occurs as dimension of an exact
  functor to this same category.
* Suppose Y has disjoint term supports. Write
  x=Σ a_P g_P+r for the
  [finite and residual decomposition](2026-12-21-234111-finite-presilting-summands-and-the-quotient-without-simples.md).
  Then there is an isomorphism of **complexes**

      Y ≅ (⊕ P⊗U_P) ⊕ Y_r,               dim_R U_P=a_P,

  with Y_r canonical of weight r and without nonzero summands
  of the form C⊗U for an ordinary finite complex C. The indicated
  multiplicities are maximal for each P. In particular x lies in
  the ordinary support exactly when Y is a finite sum of ordinary
  complexes with continuous multiplicities. In that case its
  isomorphism class is unique.
* For arbitrary x the canonical presentations on the same terms
  form one class up to changes of bases and arbitrarily small rank
  error. They are exactly the presentations with zero external
  degree-one dimension, defined below. External dimensions for
  two such presentations are given by the real E-pairing.

The last statement concerns a rank calculation with two independent
copies of R. It does not claim internal tangent surjectivity over R.

## Evaluation

The [simultaneous construction](2026-12-21-235652-one-differential-for-all-real-weights.md)
gives existence. The functor E_Y is homological, so it extends
exactly to the abelian category ℱ of coherent contravariant functors
on D by taking cokernels of presentations. Denote this extension
by the same symbol. Under canonicity its dimension is λ_x by
the [amplitude and uniqueness argument](2026-12-21-234010-canonical-two-term-profiles-and-their-abelian-categories.md).
In particular its kernel is precisely ker λ_x since R-dimension
is faithful. The induced exact functor on L_x is faithful by
applying it to images. For any other size λ_z on L_x take a
canonical realization of z∈C_x. Its kernel contains ker λ_x,
so it factors through L_x as required. This includes the zero
size. It is important here that dimensions are allowed to be
real. The target can contain projectives of arbitrarily small
positive dimension.

## A splitting test

Fix an indecomposable ordinary two-term complex P of projectives
and use minimal representatives. Write K for the homotopy category
on the continuous projective terms. Put

    U=K(P⊗R,Y),        V=K(Y,P⊗R).

These are finite projective right and left R-modules respectively,
by the coefficient actions on P⊗R. The composition pairing
V×U→End_D(P)⊗R followed by reduction to R modulo the ordinary
radical is balanced with respect to left and right scalar
multiplication at the two outer ends. Let a denote the rank of
V→Hom_R(U,R).

This a equals dim_R E_Y(s_P) for the simple coherent functor
s_P=im(H_P→H_{νP}) of the
[finite summand test](2026-12-21-234111-finite-presilting-summands-and-the-quotient-without-simples.md#detecting-individual-complexes).
Indeed the map P→νP is given by the scalar quotient of End(P)
under finite projective duality. Termwise this duality gives

    K(Y,νP⊗R) ≅ Hom_R(K(P⊗R,Y),R).

To see the coefficient version, first take a term Q⊗R of Y.
The ordinary duality is tensored with R, with the two sides
using opposite module structures. It passes to projective
summands, then to the Hom complexes with reversed degrees, and
to cohomology because duality is exact on the finite projectives
over R. Naturality identifies the induced map from V with the
composition pairing just described. Its image computes the
value on s_P.

We spell out why a is an actual summand size. Split V as its
kernel and a complement V₀ for this map. The image is a direct
summand of the dual of U. Dualizing, choose a direct summand
U₀ of U which pairs perfectly with V₀, of dimension a. The
inclusions of U₀ and V₀ give morphisms

    P⊗U₀ → Y → P⊗U₀

whose composite is the identity modulo rad End_D(P) tensored
with End_R(U₀). Indeed for a finite free module this is the
ordinary matrix description of a list of morphisms, and taking
an idempotent gives the assertion for U₀ and its dual V₀.
The ideal is nilpotent. Hence the composite is invertible in
the homotopy category. It is also invertible on the level of
complexes. A null-homotopic endomorphism of P⊗U₀ has both
components in the ordinary projective radical with coefficients
in R, a nilpotent ideal since P is minimal. Thus a homotopy
inverse gives invertible composites already as chain maps.
We obtain an actual retraction.

Complements of such retractions still have terms of the prescribed
form. To check this, reduce an idempotent on a sum of projective
terms modulo the ordinary projective radical. The reduction
splits into idempotents on the right R multiplicity modules,
since k is algebraically closed. Their diagonal lift is conjugate
to the original idempotent. In fact for congruent idempotents e,f
the intertwiner fe+(1−f)(1−e) is a unit by nilpotence. This
justifies taking the complement termwise.

A summand P⊗U' contributes dim_R U' to this rank and contributes
zero for every other ordinary indecomposable. Hence the procedure
splits off the entire possible size at P. Under canonicity the
rank is λ_x(s_P). A positive rank forces finite evaluation at P
to kill ker λ_x, by the image argument for s_P. Its size then
lies in the canonical face and P is presilting by the finite
evaluation criterion. Over our field d_P=1, so the rank is
exactly a_P. These are finitely many and may be removed
successively without affecting one another. The remaining size
is λ_r by additivity, and disjoint term support rules out any
contractible summand. This proves the asserted splitting and
uniqueness when r=0, using comparison of R-projectives. For
arbitrary terms one can first split off the identity blocks
detected on the ordinary simple tests. Indeed the ranks modulo
the radical there for a canonical Y equal the smaller of the
two term multiplicities. Split the corresponding isomorphism
blocks and use elimination, lifting through the nilpotent
ordinary radical. This leaves disjoint term supports.

## External dimensions and approximation

Take a second completion S using M_N(k)⊗M_N(k)ᵒᵖ at each dyadic
stage, with rank divided by N². There are commuting copies of
R and Rᵒᵖ. Tensoring the two coefficient matrices is continuous
in rank on bounded matrix sizes by the ordinary product rank
formula. For two presentations Y,Z compute the two-term
degree-one quotient

    Hom(Y⁻,Z⁻) ⊕ Hom(Y⁰,Z⁰) → Hom(Y⁻,Z⁰),
                       (a,b) ↦ b d_Y − d_Z a.

Here use the **external** system of coefficients. A Hom block
for ordinary terms P⊗U, Q⊗V has ordinary factor Hom_A(P,Q).
If U=eR^l and V=fR^m its coefficient projective over S uses
the product projection f⊗eᵒᵖ, with the opposite matrix transposed
in the source indices. Left and right multiplication use the
two commuting copies. This description is independent of the
chosen idempotent coordinates by change of bases. Write eₑ(Y,Z)
for the S-dimension of the cokernel.

At a finite stage Y,Z correspond to ordinary maps y,z between
projectives on the finite multiplicity spaces. Then the formula
gives exactly e(y,z)/N². For general terms use finite matrices
approximating the projections by idempotents, and compress
approximating coefficient matrices by those idempotents.
Ranks of this external calculation, of terms and of every
fixed ordinary test converge by the rank inequalities.
The [fixed-test equivalence](2026-12-21-233610-testing-rigidity-in-the-limit-by-fixed-modules.md)
therefore shows Y canonical if and only if eₑ(Y,Y)=0. Here
one may divide by N instead of the number of projective copies
since the ratio tends to the total real multiplicity. Zero
multiplicity is trivial. For canonical Y,Z the
[mixed estimate](2026-12-21-233710-a-continuous-e-pairing-on-real-weights.md)
likewise gives eₑ(Y,Z)=E(x,y) at the two signed vectors x,y.

Finally identify the terms of two canonical presentations
of the same sizes with the very same interval projections
in matrices over R. Use identical dyadic approximations of
their terms. Their two finite differentials have normalized
self dimensions tending to zero. By the low-rank perturbation
in the fixed-test theorem each differs in rank o(N) from a
presilting differential. On identical finite terms these lie
in the same open orbit. Transporting by those changes of bases
preserves ordinary ranks of differences. Extend the changes
by identities on the small remainders, using dyadic projections
rounded inward. This gives changes of bases over R making the
two maps arbitrarily close in rank. Conversely all fixed test
dimensions are continuous and invariant under changes of bases.
On the disjoint terms of any weight the canonical locus is
therefore one orbit **closure** for the rank distance. No step
here identifies approximate equivalence with isomorphism for
a nonzero residual weight.
