# Full exact embeddings and the size of endomorphism rings

Date: 2026-12-20T15:25:04+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over a field k. Use finite left
modules. Write |X| and hom for k-dimensions and use the
[compactification by Hom tests](./2026-12-20-145434-translation-on-limits-of-hom-dimensions.md).
Thus C(A) is the closure of h_X=hom(−,X)/|X| for all X≠0, and
B(A) is the closed convex hull of the indecomposable boundary.
Equivalently B(A) is the face of C(A) on which all finite summand
multiplicities are zero. All limits may use nets.

Write F(A) for finitely presented covariant k-linear functors on
mod A. For h in C(A), the size h[G] of G in F(A) is the continuous
affine extension of dim G(X)/|X|, obtained from a representable
resolution. It is nonnegative and additive on short exact sequences.
Put

    N_h = {G : h[G]=0},          D_h = F(A)/N_h.

This is a Serre quotient with a faithful additive size. It is the
category seen at the scale of |X|. The abelian quotient construction
belongs to the theory of coherent functors and pp-pairs, compare
[Barbieri-Viale and Prest](https://arxiv.org/abs/1604.00153v2),
arxiv-source.tex lines 165–211 and 230–246.

## 1. A single test for a face

**Theorem.** Let L from mod A to mod R be a fully faithful exact
k-linear functor between finite-dimensional algebras over k. Its
action h_X ↦ h_{LX} extends to a projective homeomorphism j from
C(A) onto an exposed face of C(R), cut out by one nonnegative
coherent test. It takes B(A) onto the intersection with B(R).
At each point, restriction of tests induces an equivalence

    D_{j(h)} ≃ D_h.

Under this equivalence sizes at j(h) are sizes at h divided by
c(h), the continuous extension of |LX|/|X|. When c is constant,
j and its inverse on the face are affine. The equivalence also
works for the common null category of any set of points.

**Proof.** L is tensor by its value on A, finite projective on
the input side by exactness. This follows from finite free
presentations and the flatness criterion over a finite-dimensional
algebra. Thus L has a left adjoint G, given by tensor with the
input-side dual of this bimodule. We have GL≅1. Both functors are
bounded in dimension by a constant times input size, so c is
bounded above and away from zero. It equals h(GR). In general

    j(h)(M) = h(GM)/c(h).

Full faithfulness recovers h(X)=j(h)(LX)/j(h)(LA).
These formulas give the homeomorphism onto the image.

Precomposition with either L or G takes coherent tests to coherent
tests. Indeed the underlying space of a finite tensor functor has
a finite presentation by sums of the underlying-space functor.
Hom out of a fixed module after such a tensor is a kernel between
finite sums of these functors, and one then takes cokernels.
Precomposition is exact.

Let η_Y:Y→LGY be the unit. Use as test W the direct sum of the
underlying spaces of ker η and coker η. This is coherent by the
preceding observation. Its size is zero on the image. Suppose
h_{Y_i} tends to g with g[W]=0. The maps η have kernel and
cokernel of dimension o(|Y_i|). Hence |LGY_i|/|Y_i|→1 and
the profiles of LGY_i have the same limit. To see the latter
assertion, for any fixed test M the change in hom(M,−) across
a map with kernel and cokernel of total dimension e is at most
C_R |M|e. Factor through the image and use the Hom sequence and
the bound on Ext¹(M,ker) from a free cover. A cluster point of
the profiles of GY_i now maps to g. Thus the image is exactly
the zero face of W, even on limits. The function j and its
inverse are linear in homogeneous coordinates. The face assertion
for B follows since L preserves and distinguishes indecomposables,
so for each finite indecomposable the multiplicity in LX is either
zero or the corresponding multiplicity in X. Pass to the limit
using the almost split tests.

For the categories, restriction L* takes N_{j(h)} into N_h by the
size formula. Restriction G* takes N_h into N_{j(h)} since GL≅1.
The composite L*G* is naturally the identity. For every R-test V
the unit induces V→G*L*V. Its kernel and cokernel vanish on all LX
and hence in the quotient at j(h). This proves the equivalence
including morphisms. The argument is simultaneous for any set
of h.

## 2. A numerical invariant with moving tests

Define

    e_A(X) = hom(X,X)/|X|²,
    e_A(h) = min {r : (h,r) is in the closure of (h_X,e_A(X)), X≠0}.

The latter is a lower semicontinuous function by compactness. It
measures the least limiting fraction of the full matrix space
occupied by endomorphisms. Its zero set will be denoted by Z(A).
No continuity of the endomorphism dimension in h is presumed.
Every point of Z(A) belongs to B(A), since m copies of an
indecomposable summand contribute at least m² endomorphisms
in dimension.

**Theorem.** For the preceding embedding,

    e_R(j(h)) = e_A(h)/c(h)².

In fact the entire sets of cluster values correspond by this
scaling. One inclusion uses full faithfulness on LX. For the other
use Y_i→LGY_i as above. The same estimate holds with a moving
test, also for outgoing Hom by duality. Changing each argument of
hom(Y_i,Y_i) in turn therefore costs o(|Y_i|²). The profiles of
GY_i tend to h by compactness and injectivity, proving the result.

For algebraically closed k the limits of bricks escaping finite lists
all belong to Z(A). For bricks of unbounded dimension take a subnet
growing in dimension and use End(X)=k. At bounded dimension every
neighborhood of the limiting profile contains infinitely many
pairwise nonisomorphic bricks of a common size b, after restricting
to that size. There are arbitrarily large pairwise Hom-orthogonal
finite subsets in the neighborhood. Indeed in the representation
variety of size b the condition of a nonzero singular intertwiner
in a given direction is closed, by projectivizing the intertwiners.
It misses the diagonal at every brick. Take exactly one representative
per isoclass. Their closure has a positive-dimensional irreducible
component. Those representatives on it and off all other components
form an infinite dense subset of this component. On its
m-fold product the simultaneous avoidance conditions are nonempty
open (use a diagonal tuple). The pairwise nonisomorphism condition
can be met there too, since tuples of distinct representatives
are dense by successively deleting finitely many choices. The sum
of m such bricks has e_A=1/(mb²). Work with convex basic
neighborhoods and let m grow. This proves the assertion in both
cases.

## 3. Cutting out a small space of maps

Here k need only be infinite. If E⊂Hom_k(V,W) has dimension e,
there exist U⊂V and K⊂W with

    dim U + codim K ≤ 2⌈√e⌉,
    f in E, f(U)=0, im f⊂K   ⇒   f=0.                              (1)

For e=0 this is immediate. Put r=⌈√e⌉. While some vector has
evaluation rank greater than r on the remaining space, add it to
U and retain only maps killing it. This takes at most r steps.
On the remaining space E' take a vector x of maximal evaluation
rank s≤r and put C=E'x. Every f in E' killing x has image in C.
Indeed, choose f₁,…,f_s with f_i x a basis of C. The wedge of their
values and f's value at x+t y vanishes for every t. Its linear
coefficient gives f y in C for every y. Add x to the probes and
take K complementary to C. To keep the bound, when s>0 the initial
steps number at most r−1 since each removed more than r dimensions.
When s=0 no further probe is needed. This proves (1).

Applied to Hom_A(X,Y), (1) gives submodules L⊂X, J⊂Y with

    Hom_A(X/L,J)=0,        |L|+|Y/J| ≤ 2 dim(A) ⌈√hom(X,Y)⌉.

Take L=AU and J the largest submodule contained in K, the kernel of
the map Y→Hom_k(A,Y/K) given by the action modulo K. Conversely
hom(X,Y)≤|L||Y|+|X||Y/J| for any such pair, by restriction and
projection.

In particular **h belongs to Z(A) exactly when there are finite
inclusions J_i⊂X_i with Hom_A(X_i,J_i)=0, |J_i|/|X_i|→1 and
h_{X_i}→h.** For the forward implication apply the construction
to End(X) with e_A(X)→0. In J take a submodule J' of codimension
at most dim(A)|L| meeting L trivially, using the largest submodule
in a vector-space complement of J∩L. Then J' embeds in X/L and
Hom(X/L,J')=0. Replace X by X/L, which has the same limiting
profile. For the reverse implication End(X_i) injects into
Hom(X_i,X_i/J_i).

This gives a quantitative version of moving across a torsion pair.
For the torsion class generated by X_i its torsion-free class contains
J_i. Almost all of X_i can simultaneously lie in such a submodule.
The cut may depend on i. Compare the [uniform Hom bounds](../../brick-semibrick-bicompact/notes/2026-11-18-122129-uniform-hom-bounds-characterize-brick-finiteness.md)
for the global brick-finiteness question. The point here is the
criterion at each particular limiting profile.
