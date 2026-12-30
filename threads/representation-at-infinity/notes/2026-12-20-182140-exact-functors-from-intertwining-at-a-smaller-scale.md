# Exact functors from intertwining at a smaller scale

Date: 2026-12-20T18:21:40+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let h be a matrix profile of a finite-dimensional k-algebra A.
Write D_h for its category of coherent tests modulo zero size.
Let V be a split abelian k-linear category with a faithful
nonnegative finite additive size r on its objects. For a map write
r(f)=r(im f). The [matrix families modulo negligible dimension](2026-12-20-154933-ring-epimorphisms-and-faces-of-matrix-ranks.md)
are one choice. We use a sequence of A-objects M_n in V each
realizing h up to a positive factor. That is, an A-test of size
zero at h evaluates to zero already on each M_n, and all other
sizes are multiplied by r(M_n)>0.

Let B be another finite-dimensional k-algebra. Give M_n a
unital left B-action β_n as well. Suppose for some numbers s_n>0

    r([β_n(b),M_n(a)]) = o(s_n)           for all a∈A, b∈B.           (1)

One can test this on generators by the product identity. We allow
s_n/r(M_n)→0. This makes (1) stronger than commutation at the
original scale.

## 1. The construction

Let W be the Serre quotient of ∏_n V by sequences X with
r(X_n)/s_n→0. All short exact sequences split before passing
to the quotient. Consequently one can compute W by dividing maps
by those of zero image in the quotient, since every map with null
kernel and cokernel can be inverted there using a partial inverse.
Kernels and cokernels of representatives compute them in W.
Sequences can have unbounded size relative to s_n.

The category B-W of left B-objects in W is abelian, with exactness
checked in W. There is an exact functor

    T:D_h → B-W

taking the underlying test U to (M_n,β_n). Indeed in W the A-action
commutes with B by (1). This gives an exact functor on the free
abelian category of tests by the [rank note](2026-12-20-154933-ring-epimorphisms-and-faces-of-matrix-ranks.md). Forgetting
B, it agrees with the sequence of evaluation functors followed by
the quotient. It kills all h-null tests by the assumption on each
M_n. In particular we never divide the error in convergence of
arbitrary finite approximants by a smaller scale. One first takes
a realization of the exact point, then changes scale on sequences
of such realizations.

For C in W, Hom_W(C,−) takes B-W exactly to B-Mod, the category of
all left modules. Exactness uses splitting after forgetting the
action. Write R for the composite with T.

## 2. A criterion for recovering extensions

Suppose P∈add U carries a right B-action in D_h for which

    L : mod B → D_h,           Y ↦ P⊗_B Y

is exact on finite left modules. Tensor here can be computed by a
free presentation, or by the cokernel of the balancing relations.
Assume, as B-bimodule objects of W,

    T(P) ≃ (B⊗_k C) ⊕ Q,             C≠0,                             (2)

where B acts on both sides of its regular bimodule in the first
term. Then L is faithful and

    Ext^j_B(Y,Z) → Ext^j_{D_h}(LY,LZ)                                 (3)

is a split injection of k-spaces, natural in Y,Z, for every j≥0.
It preserves Yoneda products. More generally the map on all
morphism spaces of bounded derived categories is split injective.

Indeed R L(Y) contains Y⊗_k End_W(C) as a natural summand, by (2)
and compatibility of exact functors with the finite presentations.
The line of the identity has a k-linear projection in End_W(C).
Thus the ordinary inclusion mod B→B-Mod is a direct summand of R L
as a functor. The inclusion is fully faithful also on bounded
derived categories: use resolutions with finite projectives and
then finite cohomological filtrations. Applying R and composing
with the natural inclusion on the source and projection on the
target gives the claimed linear left inverse. The forward maps
preserve composition by functoriality. No multiplicativity is
required of the left inverse on the larger spaces.

Suppose in addition that T(U) is a free left B-object B⊗_k Z in W.
Then R(U) is free over B. Write thick(U) in Dᵇ(D_h) for the smallest
triangulated subcategory containing U and closed under summands.
L and R induce triangle functors

    D_sg(B) → Dᵇ(D_h)/thick(U) → Dᵇ(B-Mod)/thick(Proj B).              (4)

Here D_sg(B) uses finite modules and kills bounded finite projectives.
Indeed L(B)=P∈add U. As above the first arrow is split injective
on all morphism spaces.

For completeness the ordinary functor from the small singularity
category to the last quotient of (4) is fully faithful. For finite
modules X,Y use the denominators Y→ΩⁿY[n] from finite projective
resolutions. In either quotient and for any integer j the Hom
from X to Y[j] is the colimit of the derived Hom spaces from X to
ΩⁿY[n+j]. To see cofinality in the right-fraction calculation, if
Y[j]→Y′ has cone P killed by the quotient, the denominator to
ΩⁿY[n+j] extends across it uniquely for n large. Both relevant
Hom spaces from shifts of P vanish there. This vanishing holds
for every shifted projective by degree, and is preserved by finite
cones and summands for all the objects in the indicated thick
subcategory. The same argument applied to later denominators
detects zero in the colimit. The derived Hom spaces in the two
calculations agree by finite resolutions term by term, proving
the comparison for modules, then for all bounded complexes by
cohomological filtrations. The natural maps splitting the composite
descend by naturality for denominators, proving the assertion.

This criterion concerns a specified thick subcategory. The quotient
in the middle has no presumed description as a singularity category
formed using projectives intrinsic to D_h.
