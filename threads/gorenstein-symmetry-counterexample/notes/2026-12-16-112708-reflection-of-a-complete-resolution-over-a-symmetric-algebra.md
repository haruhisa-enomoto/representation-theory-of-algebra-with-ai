# Reflection of a complete resolution over a symmetric algebra

Date: 2026-12-16T11:27:08+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Let R be any nonzero finite-dimensional algebra over a field k. Use
right modules. Put E=R⋉DR with R in internal degree zero and the
square-zero ideal DR in internal degree one. This is a symmetric
algebra, by the form given by evaluation at 1 on the dual summand.
Regard R itself as a graded E-module in degree zero. Use a minimal
complete graded projective resolution with syzygies Ω^m R for m∈ℤ,
so negative powers give cosyzygies and Ω⁰ R=R. For m≥0 let

    l_m = min supp Ω^m R,             u_m = max supp Ω^m R
    l_{−m} = min supp Ω^{−m} R,      u_{−m} = max supp Ω^{−m} R

in the internal grading. These are extrema. We make no assumption of
connected support between them. Write l'_m,u'_m for the calculation
over Rᵒᵖ. All these syzygies are nonzero, since an inflated nonzero
module has no projective summand and E is self-injective.

**Reflection theorem.** For every m≥0,

    l_{−m} = 1−u_{m+1}.                                              (1)

The following are equivalent.

1. R satisfies Gorenstein symmetry, allowing both dimensions infinite.
2. For every m≥0 one also has u_{−m}=1−l_{m+1}.
3. The limits of l_m/m and −u_{−m}/m as m tends to infinity are equal.

Both limits always exist. In the counterexample direction
n=id(_R R)<∞ and id(R_R)=∞ one has, for all m≥1,

    u_{−m}=0,                l_m ≥ 1 + floor((m−1)/(n+1)).             (2)

The first failure of the second reflection is at m=n+1. Thus even
the position of that failure reads the finite dimension. There is also
a formula for the exact limiting speeds. Put ν=−⊗ᴸ_R DR. When n is
finite, ν is the fully faithful right Serre functor on per right R.
With

    s₊ = lim_{j→∞} (−inf H*(ν^j R))/j,
    s₋ = lim_{j→∞} (−sup H*(ν^j R))/j

one has 0≤s₋≤s₊≤n and

    lim l_m/m = 1/(1+s₊),              lim u_m/m = 1/(1+s₋).         (3)

Thus a failure has positive-side support extrema asymptotic to
[αm,βm] and negative-side extrema asymptotic to [−βm,0], where α and
β are respectively the two positive numbers in (3). In the finite
symmetric case the two intervals are reflections through zero to
first order. The numbers s₊,s₋ are the upper and lower Serre dimensions
in the cohomological convention extended to the fully faithful
one-sided functor.

## 1. The degree of a projective generator

Write X⟨i⟩ for the grading shift placing degree zero in degree i and
J_i for inflation of a complex of R-modules concentrated in internal
degree i. Let S=R/rad R. For j≥0 the multiplicities in the minimal
graded projective resolution of R are detected by

    Ext^m_{gr E}(J₀ R,J_j S)
         ≃ Hom_{D(R)}(ν^j R, S[m−j]).                               (4)

The resolution is in the ordinary category of graded modules, with
degree-preserving maps. This calculation is the unaccompanied graded
step behind the [circle calculation for a trivial extension](../../auslander-reiten-counterexample/notes/2026-12-14-040601-which-characters-of-a-trivial-extension-circle-represent-the-same-singular-object.md).
Here is a proof. For a bounded-above complex Y of finite R-modules,

    J_{i+1}(νY) → (Y ⊗ᴸ_R E)⟨i⟩ → J_i Y → J_{i+1}(νY)[1]             (5)

comes from the square-zero extension by resolving Y over R. The
middle object has no graded maps to J_j S in any shift if j>i.
For j=i only the middle object contributes, since a graded projective
resolution of the first has all generators in degrees ≥i+1. This
bound follows by choosing projective covers in the bottom degree and
above, or by resolving a bounded-above complex by descending cohomological
degree with all generator weights in the stated range. Applying Hom
and iterating proves (4). No perfectness assumption is needed here.

Define

    c_j = −sup H*(ν^j R),       a_j = sup{q : Hom(ν^j R,S[q])≠0}.

Put c_j=+∞ and a_j=−∞ for a zero power object, and a_j=+∞ for an
unbounded set of degrees. The first possible q in the set is c_j
for a nonzero object. Use t-orthogonality and the projection to a
simple quotient of the highest cohomology. Everything is locally
finite and bounded above by resolving with finite projectives.
Thus the first and last positions of generators of weight j in the
resolution are j+c_j and j+a_j, respectively, in the extended sense.

## 2. Passing from generators to syzygies

Every indecomposable graded projective with generator in weight r has
its simple socle in weight r+1 and is concentrated in those two weights.
The lowest weight of Ω^m R equals the smallest generator weight of its
projective cover. The largest weight of Ω^{m+1} R is **one more**
than the largest generator weight of this cover. Indeed the restriction
of a cover to any indecomposable projective summand has a nonzero
kernel, since an injection of this summand would split by self-injectivity.
Its kernel contains the simple socle.

In particular l_m is nondecreasing. The same is true of u_m, which
increases by at most one at a time: the maximum generator weight for
Ω^m R lies between u_m−1 and u_m. From (4) it follows that

    u_{m+1} = 1 + max{j≥0 : j+c_j ≤ m},
    l_m     = min{j≥0 : j+a_j ≥ m}.                                (6)

For the first formula use monotonicity of the largest generator weight,
and for the second monotonicity of the smallest. The occurrence of
a weight at some time ≥m suffices for the second formula. Gaps in other
weights of the same resolution cause no problem.

The derived tensor power of the bimodule DR has the same underlying
complex up to isomorphism for the two opposite conventions, by reversing
the order of its equal factors and exchanging sides. Thus c'_j=c_j
even if the objects are unbounded. Hence u'_m=u_m. On the other hand

    D(Ω^{−m}_E R) ≃ Ω^m_{Eᵒᵖ}(DR)
                    ≃ (Ω^{m+1}_{Eᵒᵖ} R)⟨−1⟩.

Here in the middle DR is placed in internal degree zero. Indeed the
first syzygy of R is DR in degree one over either trivial extension.
Graded vector-space duality reverses weights and exchanges minimal
covers and envelopes. Consequently

    l_{−m} = 1−u'_{m+1},           u_{−m} = 1−l'_{m+1}.              (7)

This proves (1).

## 3. The two limits

If n=pd(DR_R) is infinite then a₁=+∞ by the minimal projective
resolution over R. Thus l_m=1 for every m≥1, by (6) and a₀=0.

Suppose now n<∞. The image of ν on perfect right complexes consists
of the bounded injective complexes and is perfect. The Nakayama pairing
gives full faithfulness and

    a_j = max{q : Hom(ν^j R,R[q])≠0} = −inf H*(ν^{j+1}R).           (8)

For the first equality use a minimal bounded projective model. Its
lowest nonzero term gives both the last nonzero test by S and a map
to the corresponding shift of R which cannot be null-homotopic,
by minimality and a split inclusion of an indecomposable summand.
The second equality is Serre duality. In particular all powers are
nonzero. One has 0≤c_j≤a_j≤jn. In fact ν takes projectives to
complexes of projectives in degrees [−n,0]. Likewise ν^j takes
projectives into [−a_j,0]. Applying this to successive terms of a
projective model gives subadditivity a_{i+j}≤a_i+a_j. The upper
cohomological bound on a derived tensor product gives c_{i+j}≥c_i+c_j.
Thus a_j/j and c_j/j have limits, precisely s₊ and s₋ by (8) and
their definitions. This is the [upper Serre calculation of
serre_proof](../../gorenstein-symmetry-proof/notes/2026-12-04-205747-the-upper-serre-dimension-of-a-connected-one-sided-failure.md)
with the lower bound added explicitly.

Taking inverse growth rates in (6) proves (3). For example j+a_j
lies between (1+s₊−ε)j and (1+s₊+ε)j for all large j. These give
upper and lower bounds for the least j crossing m, and likewise for
the largest j with j+c_j≤m. Also l_m≥ceil(m/(n+1)) and l_m=1 exactly
for 1≤m≤1+n, since a₁=n. Even with no finite side the common outer
speed exists. The same superadditivity for c_j gives a possibly
infinite limiting ratio, with all later objects zero if a power
vanishes. Interpret the outer speed as zero for infinite ratio.

If both sides are finite, (8) gives a'_j=a_j by the same reversal of
tensor powers. Hence l'_m=l_m. If both are infinite both are 1 for
positive m. If just one is finite the two sequences first differ at
its dimension plus two, and their limiting speeds differ by (3).
Equation (7) now proves all the reflection statements.

## 4. What the nonmoving endpoint represents

Assume n<∞. Work in the stable category of finite graded E-modules.
Let 𝒲 be its subcategory of modules with all R-components of finite
projective dimension. This is thick. Graded E-projectives have that
property by the hypothesis on DR, so it is invariant under stable
isomorphism, shifts, triangles and summands. Let

    𝒰_i = thick(J_i R).

By the [graded Happel embedding](https://arxiv.org/abs/1811.08036v3)
each 𝒰_i is per right R. In (5) for a perfect Y, the middle term is
graded perfect, so

    J_i Y ≃ J_{i+1}(νY)[1]      in the stable category.             (9)

Consequently 𝒰_i⊂𝒰_{i+1}, and

    𝒲 = ⋃_{i∈ℤ} 𝒰_i,         𝒰_{i+1}/𝒰_i ≃ (per right R)/thick(DR_R).

For the union filter by internal degree. Each successive piece is
a perfect R-module at its own weight. For the quotient use (9).
All inclusions are strict precisely in the asymmetric case. Indeed
the right side vanishes precisely when the right regular module
has a finite injective resolution. Thus 𝒲 has a classical generator
exactly when R is Gorenstein. Even in the asymmetric case 𝒲 has
finite-total Hom between each pair, by moving to a common stage.

There is a precise support description of this filtration:

    X∈𝒰_i   ⇔   max supp Ω^{−m}X ≤ i for all sufficiently large m,     (10)

for X∈𝒲 with the empty support allowed for zero, using representatives
without projective summands. The property on the right is thick.
The maximum does not increase under cosyzygies, since the injective
envelope is determined by the socle and an injective of socle
weight j lives in weights j−1,j. For extension closure shift a triangle
sufficiently far by cosyzygies, then represent it by a short exact
sequence with the prescribed minimal end terms, using the Frobenius
description of extensions. Removing projective summands from the middle
cannot increase the support. This proves thickness and the implication
from the left since J_i R has the stated bound. Conversely decompose a
sufficiently late cosyzygy by its internal-degree filtration to obtain
membership in 𝒰_i.

For a representative concentrated in weights ≤i its class in
𝒰_i/𝒰_{i−1} is represented simply by its layer at i. This layer
disappears exactly if it has finite right injective dimension. Equivalently
it disappears after finitely many cosyzygies: on the top weight the
injective envelope over E restricts to the usual injective envelope over
R, since that entire weight is annihilated by the dual ideal. Thus the
stationary endpoint in (2) has a categorical value, the image of R_R
in the quotient by bounded injectives. For the explicit GSC examples
[the tensor algebra calculation](2026-12-16-105550-recovering-the-quotient-by-injectives-from-the-tensor-algebra.md) identifies the
opposite of each such quotient with the same kernel on per T.

## 5. The two realizations of one ascending union

The Serre equivalence on 𝒲 is Ω⟨−1⟩. For example, for a complete
resolution P of X, dualize maps from P to Y term by term. For
graded projectives the dual maps are from Y into P⟨−1⟩, since DE is
E⟨−1⟩ as graded bimodules. If X is the cokernel of P₁→P₀,
taking degree zero in the dual complex gives maps to
ker(P₀→P_{−1})⟨−1⟩=ΩX⟨−1⟩ modulo projective factors. This is
the stable pairing, natural by comparison of complete resolutions.
Equation (9) says that on any stage it acts by ν. Thus 𝒲 is a
concrete way to make this one-sided Serre functor invertible.

In the GSC examples the opposite of 𝒲 is exactly
[the other ascending union 𝒰_∞ in the smooth proper ambient category](2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md#5-a-second-increasing-union-in-the-same-ambient-category).
Indeed identify per right R with 𝒰ᵒᵖ by projective duality, so ν
corresponds to ambient inverse Serre Λ on 𝒰. Use the parametrization
Y↦J_i Y[i] of stage i in 𝒲. The transition in these coordinates
is ν by (9). On the opposite side parametrize the stages S^i 𝒰 by
applying the ambient Serre power S^i. The transition there is Λ.
The equivalences therefore agree on the overlaps, and all maps are
computed at a common finite stage. In particular the subcategory of
the graded stable category just described has a geometric realization
by taking duals of complexes on the iterated projective bundle.
The construction uses the full collection of stages. A single bounded
range of weights cannot generate it in the asymmetric case.

## Sources and conventions

* For the ordinary graded trivial extension and the full embedding see
  [Minamoto–Yamaura](https://arxiv.org/abs/1811.08036v3), local TeX
  lines 1071–1094, or [Happel–Keller–Reiten](https://arxiv.org/abs/math/0702302v1),
  lines 321–368, for the repetitive algebra. In (9) one can work just
  with perfect complexes, where the embedding follows already by
  checking J_i R. It has no nonzero self-maps at positive shifts by
  (4), or at negative shifts by the lower support bound one step
  above i. Its stable endomorphisms are the ordinary endomorphisms,
  since maps into a graded projective from this stalk land in the
  upper weight of the projective, which maps to zero under any map
  back to the stalk.
* Compare [Kikuta, Ouchi and Takahashi](https://arxiv.org/abs/1907.10981v3),
  local TeX lines 356–404 for the extremal-degree convention for
  Serre dimensions in the equivalence setting. The limits here were
  proved directly, without assuming a Serre equivalence on per R.
* Local TeX paths are references/items/arxiv/ followed by the versioned
  identifier with old-style slash replaced by hyphen and then
  /source/arxiv-source.tex.

## Canonical implications

A failure of Gorenstein symmetry is equivalent to a specific failure
of reflection in one graded complete resolution over a symmetric
algebra. The equality on the other pair of extrema is universal.
For the constructed examples the successive quotients of the
filtration (10) are the same categories obtained geometrically
from the inverse dualizing functor.
