# Syzygy dynamics of a Gorenstein singularity category

Date: 2026-12-20T17:33:58+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Assume A is finite-dimensional over k with both self-injective
dimensions finite. Fix an upper bound g on both. Put

    D=Dᵇ(mod A),     T=per A,      C=D/T,      Ω=[−1] in C.

Here C also equals the quotient by bounded injectives.
Write bar for the quotient D→C. We use the Buchweitz equivalence
of C with the stable category of finite Gorenstein projectives,
abbreviated GP, and Auslander–Buchweitz approximation. See
[Benson–Iyengar–Krause–Pevtsova](https://arxiv.org/abs/1905.01506v1),
arxiv-source.tex lines 372, 414–434, 456–484 and 501–517. The
GP condition here is vanishing of Extⁱ(X,A) in positive degrees.
Minimal syzygy preserves GP without projective summands and
is Ω there. Indeed a projective summand of the kernel of a
cover would split off that cover by Ext vanishing.

**Theorem.** A k-linear triangle equivalence of such singularity
categories identifies the closed cones of outgoing ordinary module
profiles of projective-free GP modules. It intertwines syzygy
and preserves the rays from indecomposables and their escaping
limits. In particular all positive eigencones from [the syzygy
theorem](./2026-12-20-171836-syzygy-on-the-profile-cone-and-derived-equivalences.md) and the entire spaces of two-sided
syzygy orbits correspond, even without a derived equivalence.

## 1. An intrinsic cone

Use on C the abelian category of coherent **contravariant**
tests, presented by representables Hom_C(−,W). On an object X
take all the dimensions of their evaluations, without normalizing.
Take the closure of positive multiples in the product topology.
Every aspect of this cone, including the action by shifting the
argument of the tests, is preserved under the stated equivalence.

For X in GP and any finite module M the natural map

    Hom_A(X,M) modulo projectives → Hom_C(X,bar M)                     (1)

is bijective by the GP approximation of M and the equivalence
above. For X also projective-free and M simple, no nonzero map
to M factors through a projective, by minimality of the cover or
the top of each indecomposable projective. Consequently

    |X| ≍ Σ_{M simple} hom_C(X,bar M).                                 (2)

Indeed the numbers on the right measure top multiplicities
up to the dimensions of the residue division rings. The top
gives the lower bound on |X| and a projective cover the upper
one. In particular changing the algebra by a k-linear triangle
equivalence changes |X| by bounded factors, since every object
on either side is represented by a fixed finite GP target for
(1) and one can use the inverse equivalence.

For an object W∈C write ‖W‖ for the dimension of its
projective-free GP representative. This is well defined by
Krull–Schmidt. Alternatively use the right side of (2), which
is equivalent to it, is subadditive on triangles, and is a sum
of representable dimensions. Any fixed shift changes the norm
by bounded factors, by the same argument. In particular
‖bar M‖≤C_A |M| for arbitrary modules M since Ω^g M is GP by
dimension shifting. A bounded complex in a fixed interval
satisfies the corresponding bound by a cohomology filtration.

## 2. Comparison with ordinary profiles

The full coherent-test cone just constructed is linearly
homeomorphic to the closed cone of ordinary profiles on the
indicated GP modules. For one direction present the coherent
tests on C by GP targets and actual maps. By (1) these restrict
on GP inputs to coherent tests on modules: divide Hom spaces
by images from projective covers, then take the cokernel
in the presentation. Their values are finite linear combinations
of the ordinary coordinates by taking kernels of module maps.

Conversely filter any coherent contravariant test on modules
as in [the finite additive quotient argument](./2026-12-20-164049-boundary-transport-through-additive-quotients.md)
§1 with U=A, using the variance-reversed version. Equivalently
apply the proof there on opposite module categories. The simple
factors at projectives vanish on the projective-free inputs.
Each remaining factor vanishes at A and has a presentation by
stable representables. Equation (1) identifies its restriction
to the GP inputs with a coherent test on C. Adding the dimensions
gives the required finite linear formula in the other direction.
Both composites are the identity on the actual rays and hence
on the closed cones.

This proves the theorem, since S^(g+1) takes all finite modules
into this cone and hence also all their limits. Every positive
eigenvector and every member of a two-sided orbit is in its
image. On the cone S acts by the equivalence Ω in C. The
correspondence of escaping limits uses the bijection of actual
indecomposable nonprojective GP types.

## 3. Positive degrees and finite intervals

Here are two comparison facts for using C with truncations.
For finite modules X,M the natural comparison

    Hom_D(X,M[j]) → Hom_C(bar X,bar M[j])                              (3)

is bijective for j≥1 if X is GP, and for j>g in general.
In the first case Extʲ(X,M) is Hom(ΩʲX,M) modulo projectives,
since maps to projectives extend across the syzygy sequence,
and (1) applies. For the second case dimension-shift g times.
The comparison is also surjective in degree 0 for GP X and
in degree g for general X.

For complexes the following bounds will be useful. If X is GP
and Y has cohomology in degrees ≤b, then

    Hom_D(X[−b−1],Y) → Hom_C(bar X[−b−1],bar Y)

is bijective. If W has cohomology in degrees ≥a and M is
a module, then

    Hom_D(W,M[g+1−a]) → Hom_C(bar W,bar M[g+1−a])

is bijective. To see the extension of (3), use triangles
splitting off one cohomological degree at a time. In a map
of long exact sequences, isomorphisms at the ends of a
three-term portion, surjectivity at the preceding term and
injectivity at the following term give an isomorphism in the
middle. The same argument with surjectivity at the ends and
injectivity at the following term propagates surjectivity
one degree lower. This gives both assertions by induction,
using the one-lower-degree surjections for modules above.

Finally any coherent covariant test on C pulled back by
Y↦bar Y on a fixed [interval of cohomology](./2026-12-20-173113-derived-profiles-from-finite-cohomological-intervals.md)
is coherent there. For Hom_C(U,−), choose X a GP representative
of U[b+1] and use the first comparison. The resulting
Hom_D(X[−b−1],−) restricts to a coherent test: the source
is supported in degree b+1 and can be replaced by a finite
projective piece down through a−1, whose cone lies below a−1.
Use §1 of the interval note to restrict the perfect source.
Presentations complete the argument.
