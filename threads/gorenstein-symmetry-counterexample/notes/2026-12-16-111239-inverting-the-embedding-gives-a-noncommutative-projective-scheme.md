# Inverting the embedding gives a noncommutative projective scheme

Date: 2026-12-16T11:12:39+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

The multiplicities of the large matrices define a small directed graph
with many parallel edges. In the construction there are two kinds of
data. The graph determines a positive rank on objects. The action of
the arrows of A on those multiplicity spaces keeps Hom finite. Both
can be seen in one category of coherent sheaves.

Use the [five levels](2026-12-12-gorenstein-symmetry-simplified-proof.md)
over a field k, with ordinary directed algebra A, fully faithful exact
embedding F of finite left A-modules, and derived lift f on a smooth
connective dg algebra L with H⁰L=A. Write

    C = F(A),              B = T_A(C) = A ⊕ C ⊕ C² ⊕ ⋯,

using the right action by endomorphisms of the left regular module
and ordinary tensor powers over A. Put C in **internal** degree one.
We will use graded left modules, with M(1)_i=M_{i+1}. Write qgr for
the quotient of finitely presented graded modules by finite-dimensional
ones. This B is an ordinary graded algebra. The
[tensor algebra T of the Serre calculation](2026-12-16-104618-a-tensor-algebra-for-a-fully-faithful-functor-and-the-conormal-of-a-flag.md) is a dg algebra.

**Theorem.** B is graded left coherent and has finite left global
dimension. There is an exact fully faithful functor

    A-mod → qgr B,          X ↦ B ⊗_A X,

taking F to the twist (1). The whole category is the increasing union
of copies of A-mod obtained by twisting this image by (−m), m≥0.
Every finite diagram belongs to a single copy, with all its maps. Put
𝓗=qgr B. Then

* 𝓗 is Hom-finite, has no simple objects, no nonzero projectives or
  injectives, and no proper nonzero Serre subcategory. Each nonzero
  object has both infinite ascending and infinite descending chains of
  subobjects. The objects B(−m) are an ample sequence in the sense
  explained below.
* 𝓗 occurs as a bounded heart in a full triangulated subcategory
  𝒱 of the perfect complexes on an iterated projective bundle over k.
  The Serre functor of 𝒱 is the twist (1) followed by [d], with d a sufficiently large
  shift parameter in the GSC gluing. Here (1) extends to the triangulated
  category. Each pair of objects of 𝒱 has finite-total graded Hom.
  There is no classical generator. For large d the bounded derived
  category of 𝓗 cannot realize this heart with all its higher maps.
* For n vertices K₀(𝓗)=ℤⁿ. In the coordinates below the positive classes
  are zero and the open half-space
  `(1−1/λ)x_p + Σ_{i≠p} x_i > 0`. This functional is the unique
  nonzero positive real rank up to scale. The twist multiplies it by
  a quadratic unit λ>1. On quotienting by the kernel of rank, the
  ordered group with its automorphism is precisely the degree and rank
  lattice of an irrational tilt of an elliptic curve with a specified
  autoequivalence. This last comparison is numerical.

## 1. From an exact functor to a homogeneous coordinate algebra

The first calculation works for any finite-dimensional A and fully
faithful exact k-linear F on A-mod. The natural map C⊗_A X→F X is an
isomorphism by taking a finite free presentation of X. Exactness makes C
right-projective. Indeed tensoring is exact on finite modules, hence on
arbitrary modules by filtered colimits, and C is finitely presented.
In particular B is right-flat over A.

A graded B-module is a sequence of left A-modules with maps

    C ⊗_A X_i → X_{i+1}.                                          (1)

It is finitely presented exactly when it is bounded below, has finite
components, and these maps are isomorphisms for all sufficiently large i.
The condition holds for shifts of B and is preserved by cokernels. In
the other direction the tail starting at a sufficiently large i is
induced from the finite module X_i placed in degree i, hence finitely
presented. The remaining quotient has only finitely many nonzero finite
components. Each single component is finitely presented as a graded
B-module by taking its induced module and removing the tail starting
one step later. Use its finite filtration and closure under extensions.
Since (1) is compatible with kernels by exactness, this proves graded
left coherence as well.

The same relative resolution as for any tensor algebra gives

    B ⊗_A C ⊗_A X → B ⊗_A X → X

with the first map the difference of the actions. It is short exact
with zero at both ends by eliminating the highest word length, also
for ungraded modules. Right flatness gives left global dimension at
most 1+gl.dim A, finite for the directed A in the theorem.

In the quotient every object is thus an induced module placed at
some m≥0. Maps are given by agreeing on a sufficiently long tail.
Indeed, in any roof with finite-dimensional error the backward map
is invertible in all sufficiently large degrees, also as a map on
the tails. Conversely any map on tails gives a roof by their inclusions,
and one equal to zero eventually is zero in the quotient. Hence the
maps between modules induced at m from X and at r from Y are

    colim_{s≥m,r} Hom_A(F^{s−m} X, F^{s−r} Y).                     (2)

The transition maps are isomorphisms by full faithfulness. This proves
the union assertion including exactness and Hom finiteness. Increasing
m by one replaces X by F X. In degree zero the twist (1) thus acts by F.
Also B(−m) represents the regular module at stage m. For any fixed
epimorphism, maps from B(−m) lift for every sufficiently large m.
Each object is a quotient of a finite sum of copies of B(−m) for
every sufficiently large m. This is the ampleness property.

The ring itself can be read from the category. With O the image of B,
Hom(O,O(m)) is C^m for m≥0. The product sending a pair of degrees m,r
to the first map followed by the second twisted by m gives the
ordinary tensor concatenation of their elements. Indeed a left-linear
map out of B acts by right multiplication. Thus the order of the two
factors here is the order in which the maps are applied.

## 2. Forgetting the matrices

Let S be the product of vertex fields. Use the multiplicity matrix
with input labels in columns, writing l for the ones column of length
n−1 and z for the common multiplicities away from the source p. Thus

    T₀ = [ 1     lᵗ   ],       z=(1,1,1,a,…,a)ᵗ,      σ=lᵗz.
         [ z  I+zlᵗ   ]

For the original presentation a=m²⁶ with m sufficiently large. Let Q
have (T₀)_{ij} arrows from j to i, and let V be their S-bimodule.
By the matrix prescription C=V ⊗_S A as S–A bimodules. Under this
identification the elements v⊗1 give a graded algebra map kQ→B, and
multiplication gives

    kQ ⊗_S A  ≃  B                  as graded kQ–A bimodules.

Indeed tensoring one more C on the left gives one more V on the left
in this formula. In particular the map is injective. Passing an
element of A through one path letter uses precisely the prescribed
matrix substitution A→End_{right A}(C). This describes all products.

Restriction therefore gives an exact faithful functor

    𝓗 → qgr kQ

inducing an isomorphism on ordered K₀. To see this in detail the same
tail calculation works for the functor V⊗_S− on S-mod, now with
transition maps on Hom that need not be surjective. Forgetting A at
each stage gives the functor. It detects vanishing of objects, hence is
faithful by exactness. For each category the ordered Grothendieck group
is the direct limit of ℤⁿ with its usual positive cone under T₀, since
every object, isomorphism and exact sequence is represented at some
finite stage. For the path algebra every short exact sequence already
splits at a finite stage. In 𝓗 the nonsplit sequences of A-mod stay
nonsplit by (2). For example A has nonzero radical, by the nonzero
matrix units on distinct levels.

The embedding of each A-mod is wide. It is also extension closed here
since f induces the isomorphism on first extensions given by full
faithfulness on D_fd(L) and the heart formula for Ext¹. Every nonzero
object at stage m has all simples of stage m+1 as composition factors
there, by positivity of T₀. The same holds at every later stage.
It follows at once that a Serre subcategory containing this object
is all of 𝓗. Every object of positive length can be refined at the
next stage, giving no simples. Repeated refinement of a proper nonzero
subobject or of the quotient gives the two infinite chains.

For projectives, any projective object of 𝓗 would be projective in
every stage containing it. At stage m+1 its p-dimension is a positive
integer b and its t-dimension is between b and 2b, since t has common
multiplicity one and one extra coordinate. Between p and t there are
at least three linearly independent paths in A, as seen by the
independent label units evaluated on all the F-images of simples.
Only the vertex projective at p contributes at p, and each copy of
it already contributes at least three at t. This excludes projectivity.
Dually the injective at t contributes at least three at p, excluding
injectivity. Two nonzero objects even have a common nonzero subobject
and a common nonzero quotient up to isomorphism, by using the sink
simple and the source simple at the next common stage.

## 3. The rank and the irrational half-plane

At stage m the class of a dimension vector x is T₀^{-m}x in ℤⁿ,
since T₀ is unimodular. Put

    π(x)=(x_p, Σ_{i≠p}x_i),      g = [ 1     1  ],      πT₀=gπ,
                                      [ σ   1+σ  ]
    τ=σ+2,       λ=(τ+√(τ²−4))/2,       ρ(x)=(1−1/λ)x_p+Σ_{i≠p}x_i.

The functional ρ satisfies ρT₀=λρ. It is positive on nonzero dimension
vectors. Conversely if ρ(x)>0 then T₀^m x is strictly positive for all
large m. For example T₀ is identity on ker π, and on the complementary
real plane spanned by the source and the vector z it has eigenvalues
λ,λ⁻¹. The λ-eigenvector has all coordinates positive, and its
coefficient in x has the sign of ρ(x). This proves the cone formula.
Any other nonnegative linear functional on these integral points is a
nonnegative multiple of ρ, by density of rational directions in the open
half-space. The image is ℤ+λℤ, using λ+λ⁻¹=τ, and the kernel is ker π
by irrationality. Hence *every* positive number in ℤ+λℤ is a rank
of some object, and these ranks are dense. The twist scales rank by λ.

Subobjects see this density too. For any fixed X refine a composition
series at the next stage by taking composition series of the images of
its factors. Repeat, retaining all earlier cuts as subobjects of X.
At stage m the rank of a simple is ≤λ^{-m}. Thus there is a nested
chain of subobjects of X whose ranks are dense in [0,ρ(X)]. This
assertion does not require that each point of the interval be attained.

On the two-coordinate quotient the positive condition is
x₁−θ x₂>0, with θ=−1/(1−1/λ). For a complex elliptic curve, this is
exactly the set of nonzero degree and rank vectors in the heart
obtained by tilting at slope θ. The automorphism g lies in SL₂(ℤ) and
acts on that heart by a lift to an autoequivalence. Indeed it preserves
the half-plane and hence its boundary slope. A lift acts on the tilted
heart up to shift, and that shift must be even by positivity, so can be
removed without changing g. For the original lift of F to L, the Euler
pairing of D_fd(L) on this quotient is

    N [ 0  −1 ]                          (N a positive integer),
      [ 1   0 ]

by the [count for the original parameters](2026-12-16-103736-prescribing-the-euler-form-and-the-ordinary-cartan-group.md#3-original-parameters).
After dividing by N this is the elliptic Euler pairing in the
(degree,rank) convention. It concerns L before tensor completion.
The [freedom in that lift](2026-12-16-103736-prescribing-the-euler-form-and-the-ordinary-cartan-group.md) includes changing this very
pairing to zero while retaining 𝓗, its rank and the twist.

## 4. A bounded heart with Serre duality

Let 𝒟 be the smooth proper ambient category at the end of the ordinary
construction, S_𝒟 its Serre equivalence and Λ its inverse. Take 𝒰=per
left R in 𝒟. By the [calculation of its quotient](2026-12-16-105550-recovering-the-quotient-by-injectives-from-the-tensor-algebra.md),
inside 𝒟 one has

    𝒱₀=(Λ𝒰)^⊥ ≃ D_fd(T),        S_𝒟|𝒱₀ ≃ v[d].

Indeed the large right orthogonal is D(T). Intersecting with perfect
objects of the ambient category gives exactly D_fd(T), and (4) of
the cited calculation identifies S_𝒟 there. For d large the standard
t-structure of D_fd(T) is bounded with heart A-mod. The functor v is
t-exact and acts by F on the heart since after restriction it acts by
the dg matrix substitution and the higher tensor generators are
strictly negative. It misses every simple.

Set Φ=S_𝒟[−d]. The full subcategory

    𝒱 = ⋃_{m≥0} Φ^{−m} 𝒱₀

is an increasing union of thick subcategories. It is thick, closed
under the Serre equivalence in both directions, and the Serre pairing
restricts. Transport the t-structure to each stage by Φ^{−m}. They
agree on overlaps by t-exactness. Truncate a given object at any
stage containing it. Orthogonality can likewise be checked at a common
stage, giving a bounded t-structure on 𝒱. By (2) its heart is precisely
𝓗, with Φ acting by the twist. On objects of 𝒱 the Serre functor is
therefore Φ[d]. Any finite collection lies in one stage, and its
thick closure stays there. Thus 𝒱 has no classical generator.

The distinction between the heart and the enhanced category is
essential. For i>gl.dim A, Yoneda Extⁱ in 𝓗 vanishes. Every exact
sequence representing a class already lives in some copy of A-mod,
where the class is zero. For d>gl.dim A on the other hand any nonzero
heart object X has

    Hom_𝒱(X,ΦX[d]) ≃ D End_𝓗(X) ≠ 0.

In particular no equivalence from Dᵇ(𝓗) taking that heart onto this
one is possible.

The ambient 𝒟 has a full exceptional collection. The directed window
has one by its ordered representables. Two such collections concatenate
in the triangular gluing, and the later exceptional gluings extend it.
By Orlov's realization theorem the dg category embeds into perfect
complexes on a tower of projective bundles over k, with the finite
collection sent to line bundles. Thus the whole 𝒱 embeds as asserted.
The Serre functor here is the one of the ambient exceptional subcategory
restricted to 𝒱. No claim about restriction of the canonical bundle of
the whole variety follows from that embedding.

## 5. A second increasing union in the same ambient category

The finite algebra and the projective construction go in opposite
directions under S_𝒟. Define

    𝒰_∞ = ⋃_{m≥0} S_𝒟^m 𝒰.

This is also thick and Serre invariant. It too has no classical
generator, since Λ𝒰 is strictly contained in 𝒰. The two increasing
unions can be recovered from one another as follows, with vanishing
in all cohomological degrees:

    X∈𝒰_∞  ⇔  for every Y∈𝒱, RHom(X,S_𝒟^m Y)=0 for all m≫0,
    Y∈𝒱   ⇔  for every X∈𝒰_∞, RHom(X,S_𝒟^m Y)=0 for all m≫0.

In fact 𝒰^⊥=S_𝒟 𝒱₀ and the left orthogonal to 𝒱₀ equals Λ𝒰.
For the latter, if qX≠0 in the quotient by Λ𝒰, this is a nonzero
perfect T-module. It maps to a shift of a simple by taking the top
cohomology and a simple quotient. The top exists and is finite by
connectivity and degreewise finiteness of T. The latter follows from
the same properties of L, the finite diagonal and the strictly
decreasing bounds on tensor powers. Adjunction gives a nonzero map
from X to an object of 𝒱₀. This proves the two orthogonalities.
The stated tests follow by transporting them by S_𝒟 and testing one
generator of 𝒱₀ or of 𝒰 for the reverse implications.

In particular 𝒰_∞ has both orthogonals zero *inside 𝒟*. For the
right orthogonal one would have to belong to all S_𝒟^m 𝒱₀, m≥1.
There the unshifted action is v, whose every forward step multiplies
total cohomology dimension by at least n. The intersection has only
zero, and the left orthogonal vanishes by Serre duality. Thus this
is a proper thick subcategory detecting all objects in the smooth
proper ambient category. Its failure to generate is already visible
from the strict inclusions and finite generation of 𝒟.

## Precedents and scope

* The [ample sequence theorem of Polishchuk](https://arxiv.org/abs/math/0212182v4),
  local source lines 591–605, gives the general framework for recovering
  an abelian category by coherent modules. We calculated the tails
  directly, retaining the whole finite-dimensional ring A in degree
  zero. The path algebra version and splitting of the finite presentation
  category are in [Smith](https://arxiv.org/abs/1107.3511v3), local
  lines 1528–1563.
* [Polishchuk on real multiplication](https://arxiv.org/abs/math/0212306v1),
  lines 395–414, 623–644, 669–679 and 1093–1117, gives the lattice
  conventions and tilted heart assertions of §3, and lines 1381–1415
  the ampleness terminology. The comparison concerns ordered vectors,
  the specified matrix, and the normalized Euler form before completion.
  For example the tilted elliptic heart has a bounded derived category
  with a classical generator. In Dᵇ(𝓗) any finite list has cohomologies
  in one wide extension-closed stage, so its thick closure stays there.
* [Orlov on full exceptional collections](https://arxiv.org/abs/1402.7364v5),
  lines 2913–2932, gives the realization in §4. Local TeX paths in this
  section are references/items/arxiv/ followed by the versioned identifier
  with old-style slash replaced by hyphen, then /source/arxiv-source.tex.

## Canonical implications

Formal inversion of the original strict embedding realizes an explicit
coherent projective category. Its twist, rank and full Serre pairing
are present inside the same smooth proper category as the ordinary R.
The embedding into perfect complexes on an iterated projective bundle
is an application of a literature theorem. It does not assert that 𝓗
is a category of ordinary coherent sheaves on that bundle.
