# Hochschild traces with one-sided projective coefficients

Date: 2026-12-12T21:33:46+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional split basic over k, of finite global dimension.
Use S for a split vertex algebra, J for the radical, Sᵢ for the simple
left module at eᵢ and Cᵢⱼ=dim eᵢAeⱼ. For an S-bimodule write Tr X for
the sum of its diagonal corners. All bimodules here are finite-dimensional
unless a parameter ring is specified.

## A trace between the socle and the top

Let M be an A-bimodule projective on the right. Put X=M/MJ, as an
A-S-bimodule, and take the socle and top of X on the left. Then

    HHᵢ(A,M) = 0   (i>0),          dim HH₀(A,M) = dim Tr X.       (1)

There are natural maps

    Tr soc X  —s→  HH₀(A,M)  —p→  Tr top X                     (2)

with s injective and p surjective. In particular, suppose that for each i

    X eᵢ ≅ Sᵢ^{uᵢ} ⊕ Yᵢ,                    eᵢYᵢ=0.              (3)

Both maps in (2) are then isomorphisms. Identify the two outside spaces
with Tr X by the canonical inclusion and quotient. The endomorphism
p s of Tr X is invertible, even when the Yᵢ are far from semisimple.

The two maps come from the same trace used for twisted coefficients.
Compare the [automorphism case](../../cartan-determinant-counterexample/notes/2026-11-20-030631-twisted-hochschild-homology-of-a-smooth-proper-connective-algebra.md)
and the [twisted projective trace](../../cartan-determinant-counterexample/notes/2026-12-03-073428-exchange-twisted-traces-of-the-two-private-arrow-coefficients.md).
Here the functor M ⊗_A − need only be exact. The proof below gives
the maps and the vanishing directly.

## A resolution built from the simples

Use cohomological grading. Take finite projective resolutions Pᵢ of Sᵢ,
P their sum, P∨=Hom_A(P,A) and E=End_A(P)^{op} with the graded opposite
product. This makes P an A-E-bimodule and P∨ an E-A-bimodule. In E the
projectors on the Pᵢ give a copy of S. The cohomology of E is supported
in degrees ≥0 with H⁰(E)=S. Put E'=E/S as a complex of S-bimodules.
Thus H*(E') is supported in degrees ≥1.

Resolve A by the normalized two-sided bar complex

    P ⊗_S (E'[1])^{⊗_S n} ⊗_S P∨,                    n≥0,       (4)

summed over n, with internal differentials and bar differential, and
evaluation on length zero. To see that evaluation is a quasi-isomorphism,
apply Hom_A(P,−). The result is the normalized bar augmentation for
E ⊗_E P∨, which is a quasi-isomorphism by the extra degeneracy inserting
the unit at the free end. Here Hom_A(P,−) commutes with the direct sums
and is computed without a further resolution. Its acyclicity on the cone
implies acyclicity of the cone, since shifts, cones and finite direct
sums of the Pᵢ generate A up to quasi-isomorphism and summands, by a
composition series. The filtration by lengths ≤n has successive quotients
bounded complexes of projective bimodules, so (4) computes derived
tensor products. Indeed tensoring with an acyclic complex on the other
side gives an acyclic complex at each finite stage and hence on the
union.

Take the Hochschild trace, tensoring (4) over the enveloping algebra
with M. At fixed length the two end factors now combine into

    P∨ ⊗_A M ⊗_A P ≅ Hom_A(P,M ⊗_A P).

This has cohomology in degrees ≥0 since M is right projective, so the
second argument resolves M ⊗_A (A/J). Every length quotient of the
traced bar filtration therefore has cohomology in degrees ≥0. There is
no convergence issue. By induction each finite stage has this property,
and the map on H⁰ from one stage to the next is injective. Take the
union. Since ordinary Hochschild chains have cohomology in degrees ≤0,
this proves the vanishing in (1), and the length-zero injection is

    ⊕ᵢ Hom_A(Sᵢ,M ⊗_A Sᵢ) → HH₀(A,M).

This is s in (2). Explicitly lift each map to a chain map
Pᵢ→M ⊗_A Pᵢ and sum its diagonal entries in M/[A,M], with alternating
sign by degree. This is the evaluation of (4), with the Koszul sign
for rotating the dual past the original factor. The map p is induced
by the quotient M→M/(JM+MJ) and passage to diagonal corners, which
is surjective and kills commutators.

For the dimension assertion use a finite projective bimodule resolution
of A with terms A ⊗_S Uⱼ ⊗_S A. Such a resolution exists because the
simple bimodules are external tensor products of perfect simples.
The alternating matrix of dimensions of the Uⱼ is C⁻¹, by taking
dimensions of the resolution in all corners. If D records the dimensions
of X, the matrix of M is D C by right projectivity. The Euler
characteristic after tracing is tr(C⁻¹ D C)=tr D as required.

## The Cartan matrix as a change of trace

Under (3) put L(M)=p s. It is natural in M. For M=A one has

    L(A) = C⁻¹   over k.                                        (5)

Indeed A eᵢ has trace eᵢ, and each simple has trace given by s on the
corresponding diagonal basis vector. Additivity on a composition series
gives L(A) C=1. For the same right module with the left action through
A→S, one has L=1.

More generally suppose J M ⊂ M J. Write M≅X ⊗_S A using a choice of
right generators respecting S on both sides. Left multiplication defines

    ρ : J ⊗_S X → X ⊗_S J.

Define T on Tr X as the identity plus the following partial trace. For
x∈eᵢXeᵢ its component at j in the added term is obtained from

    eⱼJeᵢ → eⱼXeⱼ ⊗ₖ eⱼJeᵢ,       a ↦ ρ(a⊗x) projected there,

by tracing the input against the last factor. Then

    L(M) T = 1.                                                  (6)

For this, represent x by the map A eᵢ→M ⊗_A A eᵢ taking eᵢ to its
chosen lift. The trace maps by p to x. Filter A eᵢ by radical powers.
The given map respects the filtration into its image under the exact
functor M ⊗_A −, since Jʳ M ⊂ M Jʳ. The trace on the filtration
quotients is s applied to the sum of their ordinary diagonal
coefficients. That sum is T x by a basis adapted to radical powers.

For clarity, trace additivity here follows by the projective horseshoe
construction on a short exact sequence preserved by a map to its image
under the functor. Lift on the subresolution first, then lift on the
middle complex using the projective quotient terms and exactness of
the target resolution. The induced map on the quotient resolution
lifts the given map on the quotient. The alternating traces add by
block triangularity. The trace of a null-homotopy vanishes by moving
each ordinary differential cyclically past the homotopy in M/[A,M].
This proves independence of the lifts and also gives the ordinary
projective trace when computing with a resolution. In particular (6)
is independent of the generators.

## Deformations

The scalar det L(M) is multiplicative on short exact sequences of
right-projective bimodules satisfying (3) termwise. Taking X is exact
on these sequences, and under (3) both outside terms in (2) are
canonically Tr X. Naturality gives the assertion.

It is constant in polynomial families of such objects, assuming (3)
over every geometric point. Here one may fix X as an S-bimodule
and the right module X ⊗_S A, varying the left action over k[t].
The traces of length zero in (4) and HH₀ are computed by finite
matrices in each relevant degree, the latter using a finite bimodule
resolution or the ordinary commutator quotient. They have constant
ranks on geometric fibers by (1) and (3). In more detail the length-zero
cohomology is computed by replacing M ⊗_A P by X, a quasi-isomorphism,
and is the kernel of the first map in a complex supported in
nonnegative degrees. Its identification with Tr X is the same on
every fiber. The evaluation defining s can equally be made on
Hom_A(P,M ⊗_A P), since the kernel of the comparison to Hom_A(P,X)
is an exact bounded complex of finite free k[t]-modules, split as a
complex over k[t]. The cokernel defining HH₀ is locally free and
commutes with taking fibers, by the constant rank of the commutator
matrix. Thus p s is a polynomial matrix invertible over every
geometric point, and its determinant is a nonzero constant.

Consequently in characteristic different from two a chain of such
families from the regular bimodule to the same right module with
semisimple left action proves det C=1. One may add common summands,
or replace terms by split sums along the exact sequences above.
The existence of a chain in general remains open. Condition (3) is
weaker than requiring the left radical to act by zero on the entire
right top, a distinction which can matter for intermediate bimodules.

## Canonical implications

The one-sided vanishing and the socle-to-top comparison supply a
deformation criterion for the sign that allows nondiagonal constituents
of the right top to be nonsimple left modules.
