# Uniform bounds on tensor images and faithfulness on finite diagrams

Date: 2026-12-15T23:20:25+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [simple target of Claim 95](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
for the minimum-rank and minimum-dimension model B, over algebraically
closed k. Use left modules, k-duality D, the cut (t,f) and the finite
heart h=f[1]*t. As in [Claim 103](2026-12-13-024816-projectively-trivial-maps-in-the-finite-tilted-heart-and-the-interval-limit.md),
write 𝒫 for projectively trivial maps in h and ℐ for injectively
trivial ones. The stage algebras in this note are subalgebras of F,
not the original interval algebras. No escape assumption is made.

## Statement

Fix any stage C strictly containing B. There is one finite stage A
containing C with the following property. For **all** T∈t, U∈f, every
B-bimodule map

    α: T⊗ₖD U → F/B

has image in A/B as soon as **one** of the following holds.

* T or U admits a C-action.
* D T on the right or U on the left embeds into a finite power of F.
  In particular this includes every positive label T and every
  negative label U.
* T belongs to L^⊥ or U belongs to V, for fixed lower and upper
  chamber classes L⊂t⊂V sufficiently close to the cut. One can
  prescribe the classes first, sufficiently close, and then take A.

Here the last assertion uses chambers approaching from strictly
below and above coordinatewise, after scaling. In fact, for any
fixed nonzero Z∈h we can add the tests

    𝒫(T,Z) = 0       or       ℐ(Z,U[1]) = 0.                       (1)

A can be enlarged for finitely many such Z simultaneously.

Assume in addition that k is uncountable, for instance k=ℂ. If
there is a sequence of maps αᵢ as above whose images eventually
escape every fixed stage modulo B, then for any fixed positive
integer d the functors on h

    𝒫(Tᵢ,−),                  ℐ(−,Uᵢ[1])

are eventually faithful on the whole full subcategory of objects Z
with |H⁰Z|+|H⁻¹Z|≤d. Here |−| is k-dimension, and faithfulness
concerns maps in this subcategory, even when their endpoints vary
with i. In particular each fixed X∈t is eventually an ordinary
quotient of copies of Tᵢ by a row of maps in 𝒫. Each fixed Y∈f
eventually embeds into copies of Uᵢ by maps whose shifts are in ℐ.
In the assertion for X alone the uncountability assumption is
unnecessary.

By the [tensor image criterion](2026-12-12-224121-the-image-of-the-interval-limit-and-maps-between-tilting-generators.md)
such escaping sequences exist exactly in the escape alternative of
Claim 94. The uniform finite bound with no tests on either input
would give stabilization.

## A subquotient test in the finite heart

For fixed T, vanishing of 𝒫(T,−) passes to finite sums, subobjects
and quotients. For quotients this uses surjectivity on epimorphisms
by the minimum dimension argument of Claim 103. For any map a in h,

    𝒫(T,a) = 0    ⇔    𝒫(T,im a) = 0.                             (2)

The epi–mono factorization gives this directly. Likewise ℐ(−,U[1])
is tested on images.

Every fixed nonzero Z∈h admits an epimorphism in h from a sum of
copies of Z onto A[1] for every sufficiently late stage A. This is
the [generation theorem](2026-12-13-054512-testing-maps-by-the-regular-module-and-generating-all-late-modules-after-tilting.md)
on applying it to the identity. To recall its short proof,
[Claim 96](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md)
gives a nonzero map Z→F[1] in the large heart. Its image is a shifted
nonzero left ideal by the [subobject theorem](2026-12-12-235028-subobjects-quotients-and-two-lengths-in-the-tilted-heart.md).
Finitely many right translates generate F since F is simple.
The row thus obtained descends to a finite stage by finite
presentation. Its cokernels at later stages form an epimorphic
system with zero colimit, hence vanish eventually by finite
presentation of the first cokernel. The statement also holds
in the opposite heart, identified by Z↦(D Z)[1] with the heart at
(D f,D t). In particular D(A_A) embeds into a sum of copies of Z
in h for every sufficiently late A.

All U'[1] with U'∈f admitting an A-action are quotients in h of
sums of A[1], by an ordinary free cover over A. Every T'∈t with
an A-action is a subobject in h of some K[1] of this kind, by
taking the ordinary kernel K of an A-free cover of T'. Consequently

    𝒫(T,Z)=0  ⇒  𝒫(T,A[1])=0                                      (3)

for all sufficiently late A depending on Z alone, and the same
vanishing holds into every such T' or U'[1]. There is a dual
assertion with ℐ.

## Detecting a tensor by a projectively trivial map

Recall the [two connecting descriptions](2026-12-12-215101-elementary-extensions-and-the-loss-of-labels-in-the-simple-target.md#obtaining-a-tensor-at-any-stage)
of α. For λ∈D U, the connecting class of its slice T→F/B in
Ext¹_B(T,B) is the image of λ under the corresponding map from
D U. In the inclusion Ext¹_B(T,B)⊆D τT this is dual to a map
τT→U. Thus the class belongs to D(fτT). Inside Ext¹_B(T,B)
this is exactly 𝒫(T,B[1]), by the
[source formula](2026-12-15-224401-vanishing-of-projectively-trivial-maps-out-of-an-object-and-a-change-of-heart.md)
at B[1]. If 𝒫(T,A[1])=0, all these classes push to zero over A.
Hence every slice lifts to A/B, by the exact sequence with terms
B,A,A/B and uniqueness of a map to F/B with given connecting
class since Hom_B(T,F)=0.

Conversely if all maps with first input T and arbitrary second
input are contained in A/B, take the universal projection τT→fτT.
Its tensor realizes all of 𝒫(T,B[1]). The surjection from this
space to 𝒫(T,A[1]) comes from the epimorphism B[1]→A[1] in h.
Thus 𝒫(T,A[1]) vanishes. The opposite test uses ℐ(D(A_A),U[1]).
This proves the tensor criterion with (1).

## One stage for all modules in each test

Here is a useful way to choose Z. Let p:W→W' be nonzero in h,
and put Z=im p. If p kills all maps from T to W, then (2) applies,
so the first test in (1) holds. In fact it suffices that p kill
𝒫(T,W). We use the opposite formulation first.

For the C-action test take the nonzero inclusion p:C/B→B[1] in h
from the sequence with terms B,C,C/B. Every map B[1]→U[1] with
U an f-module over C kills p, since it extends across C[1] by the
action. Hence ℐ(im p,U[1])=0 by the opposite of (2).

The same p also works if U embeds into a finite power of F. To see
this, take A so late that there is a row of maps u:(C/B)^m→A[1]
epic in h. If a:A[1]→U[1] belongs to ℐ, then a u extends across
the monomorphism p^m into B[1]^m. Compose this extension with the
given embedding into copies of F shifted by one. All maps B→F
extend across C, so the composite with p^m is zero. It follows
that A[1]→U[1]→F[1]^r is zero. This last composite is the shift
of an ordinary module map, so a=0. Every f-module over A gives a
quotient of a sum of A[1] as before, and the t-modules are also
subquotients. In particular ℐ(D(A_A),U[1])=0 as required.
This argument uses no monicity of U[1]→F[1]^r in the heart.

For the last chamber test choose W∈t with fτW≠0 and take any
nonzero p∈𝒫(W,B[1]). Such W exists by the nonzero tensor at B
in Claim 92, or by the source formula on a lower tilting generator.
If Hom_B(U,fτW)=0 then 𝒫(W,U[1])=0 by that formula. Hence all
maps B[1]→U[1] kill p. This applies to every U in V for a fixed
upper chamber sufficiently close to the cut, by the strict
submodule signs of fτW. The same proof over the opposite algebra
gives all three tests involving T. Take a common later stage for
the finitely many choices, using the sum of stages.

## Faithfulness on bounded objects

For each integer b there is a finite list of nonzero objects of h
such that every nonzero object of total cohomology dimension ≤b
has a subquotient on the list. Indeed it suffices to take ordinary
relative-simple factors of the two cohomologies, shifting those
from f. The positive labels are finite in bounded dimensions, as
are the negative ones in K, by [the orthogonality test](2026-11-18-185049-opposite-relative-simples-in-a-brick-infinite-perpendicular-with-finite-orthogonal-sets.md).
There is a small issue for exterior negative labels.

Here use the uncountable field assumption. For each fixed dimension
the negative labels form a constructible set in the ordinary
representation variety. Both the strict submodule test and the
proper quotient condition are finite dimension-vector tests using
the separator, with existence of a submodule of a given vector
closed by the projective incidence variety. Choose a sequence E_j
of negative labels of strictly increasing dimensions in K. Every
negative label U of dimension at most b has a nonzero map to some
E_j by Claim 95. Each condition Hom_B(U,E_j)≠0 is closed in the
variable module U, by the matrix rank test. Finitely many of these
closed sets cover the constructible set. Indeed a nonempty open of
an irreducible variety over an uncountable algebraically closed
field cannot be a countable union of proper closed subsets. Reduce
by an affine open and Noether normalization to affine space, where
one can take coordinates algebraically independent over the countable
field generated by the coefficients of the countable list of proper
equations. Apply this to the finitely many irreducible locally
closed pieces. A nonzero U→E_j is injective since its image belongs
to f, and its cokernel belongs to t. Thus U[1] has E_j[1] as a
quotient in h. This proves the finite list assertion.

For a morphism a between objects of the stated bound d, its image
in h also has bounded cohomology dimensions in terms of d. Indeed
the ordinary cohomologies of the derived cone are bounded by 2d
in total. Its degree −1 cohomology for h is the heart kernel and
is an extension of pieces of the ordinary cohomologies in degrees
−2 and −1, with the appropriate shifts. Its total dimension is
therefore at most 2d. Now use the sequence from this kernel to
the source to the image to obtain the bound 3d.

Apply (1) simultaneously to the nonzero objects of the finite list
for 3d. For all sufficiently late members of an escaping sequence
neither functor can vanish on any of these objects. By subquotient
closure of vanishing and (2) this proves faithfulness. For X∈t,
if the images of 𝒫(Tᵢ,X) do not span X in the ordinary module
category, a nonzero ordinary map X→DB kills them. Both endpoints
belong to h. This contradicts faithfulness for large i. The images
in h of such maps X→DB are themselves objects of t of bounded size,
since they are quotients of X by the torsion radicals of the
ordinary kernels. Only positive labels are needed for this test.
Use the opposite heart for Y∈f. Finite bases give the required rows
and columns.

## Canonical implications

This strengthens Claims 98 and 103. The test of bounded diagrams
does not give a single index testing every object. In particular
the input modules to the tensor criterion can themselves vary
outside every fixed dimension bound. No conclusion on escape or
stabilization is made.
