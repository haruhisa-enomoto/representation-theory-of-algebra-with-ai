# Circle local systems, finite presentation and the periodic count

Date: 2026-12-16T13:22:34+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Work over any field k, with the [graph P and the larger algebra D](2026-12-16-132111-where-the-graph-alone-determines-the-modules-and-all-derived-maps.md)
of the embedding. Here E is the weight-zero subalgebra of D and
J=rad E. Use left modules. Write Ω_t for the infinite graph paths
visiting the sink t of A infinitely often. Recall the two relations

* equality of tails at the **same** index, giving a set I of tail
  classes in Ω_t and one simple E-module M_i per class [as here](2026-12-16-131001-infinite-bricks-on-a-full-measure-set-of-backwards-itineraries.md),
* equality of tails after possibly different numbers of steps,
  giving the orbits of the permutation of I induced by F. Its
  inverse deletes the first edge.

**Theorem.** Consider the full subcategory of D-modules whose
restriction to E is a sum of the M_i. It is the product over
the orbits in I of

    k-vector spaces                         for each infinite orbit,
    modules over k[u,u⁻¹]                   for each finite orbit.

In finite multiplicity the second category is that of finite-rank
local systems on a circle. The objects that are simple in this
subcategory are simple in the entire module category. They are also
simple over D/JD and over the usual graph algebra P by restriction.
No completeness assertion about other simple modules is made.

For any two of these simples X,Y, the projective dimension of X
is one over each of these three rings, and

    dimₖ Ext¹(X,Y) = ℵ₀             if the orbit of X is finite,
                     |k|^{ℵ₀}       if the orbit of X is infinite.

In particular X is finitely presented exactly in the first case.
For all targets in this family the source alone decides which
of the two cardinalities occurs.

Let a_m be the number of elements of I fixed by Fᵐ. Put T'=T₀ with
row and column t removed. Then

    a_m = tr(T₀ᵐ) − tr((T')ᵐ),
    exp(Σ_{m≥1} a_m zᵐ/m) = det(I−zT') / det(I−zT₀).               (1)

In particular the number of circle factors of least period m is
asymptotic to λᵐ/m. For the [punctured torus](2026-12-16-122322-a-punctured-torus-for-the-entire-multiplicity-matrix.md) with t
the outer sink of multiplicity one, write g_s for the matrix
[[1,1],[s,s+1]]. Then

    a_m = 1 + #Fix(g_σᵐ) − #Fix(g_{σ−1}ᵐ)                          (2)

on the two-torus. This is a count of the graph orbits with the
stated recurrence condition, not a bijection with the entire
fixed set on the torus.

## 1. Return isomorphisms

An ordinary D-module is an A-module X together with an A-linear
isomorphism C⊗_A X→X for C=F A. Indeed the map is the action of
the c's and the inverse is x↦Σ_e c_e⊗q_e x. Linearity and the
two inverse identities are exactly the relations. Thus X belongs
to every im Fᵐ. By the [epimorphism A→E](2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md) it has a unique
E-module structure and its A-linear maps to any such object are
E-linear. The permutation of the M_i under this autoequivalence
is the one stated above.

Each M_i is cyclic, has endomorphisms k, and admits no nonzero
maps to a different one. Thus an arbitrary direct sum of these
simples is described by its multiplicity spaces. Choose once an
isomorphism F M_i≃M_{F i} at each class by the path basis.
The return isomorphism is exactly a vector space isomorphism
along each arrow of the permutation of classes. On an infinite
orbit identify every space with the one at a chosen index by
finite transport. On a finite orbit the remaining datum is the
invertible map around it. Morphisms are precisely intertwiners.
This proves the description, including arbitrary multiplicities.
A D-submodule is an E-submodule and is again a sum of these
simples, so the indicated simple objects are simple already
among all D-modules.

More explicitly put a copy of the multiplicity space at each
individual path in the orbit and take their direct sum. The c's
prepend an edge when allowed and q's erase a matching edge,
applying the chosen transport and its inverse, respectively.
This P-module satisfies (2) of the [graph comparison](2026-12-16-132111-where-the-graph-alone-determines-the-modules-and-all-derived-maps.md).
It extends uniquely to D and D/JD. Its restriction to E is
the indicated sum of the M_i: in each weight-zero matrix one
can extend along each basis path until a scalar column is reached,
and the transport cancels in equal lengths. This realizes the
chosen isomorphisms of the previous paragraph. Any P-submodule
satisfies the same support condition so is stable under D as
well. Irreducible monodromy is given by k[u]/p for a monic
nonconstant irreducible p with nonzero constant term.

These graph representations and their homological properties
have classical precedents. See [Chen](https://arxiv.org/abs/1108.3726v2)
(arxiv-source.tex lines 312–325) for the path simples, [Loc and
Van](https://arxiv.org/abs/2006.09931v2) (lines 552–560, 670–678,
848 ff.) for isotropy and induction, [Ara and Rangaswamy](https://arxiv.org/abs/1311.4332v1)
(lines 191–196, 791 ff.) on finite presentation, [Abrams, Mantese
and Tonolo](https://arxiv.org/abs/1408.3580v2) (lines 557 ff.,
684 ff.) on resolutions and extensions and [Mantese and Tonolo](https://arxiv.org/abs/2604.11241v2)
(Chen2026NEW-AFMarch30.tex lines 338–346, 401 ff. and 451–491)
for polynomial twists and extensions. We give the arguments here
for the positive graph with arbitrary monodromy over k and transfer
them to the nonsemisimple coefficient algebra of the embedding.

## 2. Periodic source

Rotate a primitive closed word w of length m to start at t. In
the path representation choose the monodromy u to be the action
of c_w on the fibre at the path w^∞. Let p(u) be as above.
Over P there is a projective resolution

    0 → P e_t ─(−)p(c_w)→ P e_t → X → 0,                         (3)

using e_t for the constant term. Right multiplication here is
injective by the lowest nonzero weight of any input and the
nonzero constant term. Send e_t to a cyclic vector on w^∞.
Prefix deletion and addition generate all fibres. To check
the kernel, in the cokernel of the first arrow right multiplication
by c_w acts invertibly with inverse a polynomial in c_w. This
holds since the indicated left submodule is stable under that
right action. Thus a finite sum of words may first be multiplied
on the right by a high power of c_w and then by its polynomial
inverse. The first operation cancels all q's or gives zero,
so the cokernel is spanned by c-paths ending at t.

Remove all terminal copies of w from such paths. The remaining
prefixes δ followed by w^∞ give pairwise distinct paths.
Indeed two prefixes yielding equality would differ by a period
of w^∞, hence by an integral power of w since w is primitive.
All paths in the orbit arise this way. For each δ the span
of c_δ c_w^j modulo the relation has dimension at most deg p,
and its image is the entire fibre of that dimension. This
proves (3).

The first extension space to Y is therefore

    e_t Y / p(c_w) e_t Y.

Outside the possible fibre on w^∞, group paths starting at t
into chains by removing maximal initial powers of w. Each
chain gives a free k[u]-module on the first fibre, with u=c_w,
by transporting the fibre along successive prefixes. There are
countably infinitely many chains. For example start with a
different first edge from w and take finite arbitrary detours
before attaching the prescribed tail for Y. Strict positivity
on at least two labels gives unboundedly many choices even
with a fixed last vertex. Each fibre is nonzero finite-dimensional
for simple Y. Hence the quotient has dimension ℵ₀.

## 3. Aperiodic source

For an aperiodic path ω let b_l=c_γ q_γ for its prefix γ of
length l, and b₀=e_{i₀}. The simple X is the colimit

    P b₀ → P b₁ → ⋯,               x ↦ x b_{l+1}.

Send the distinguished generator to ω. This spans the whole
orbit. Given any finite sum of words, multiply by b_l for l
sufficiently large to remove the q's against the specified
prefix. The resulting expression has the form Σ a_δ c_δ q_γ
with a_δ scalars. Distinct δ here give distinct paths upon
appending the remaining tail, since equality for different
lengths would imply eventual periodicity. This proves injectivity.
The telescope resolution by the two direct sums of the P b_l
has length one.

On applying Hom to Y, the first extension group is the cokernel
of the difference on ∏ b_l Y. Put H_l=(b_l−b_{l+1})Y. As in
the [calculation for the bricks](2026-12-16-131001-infinite-bricks-on-a-full-measure-set-of-backwards-itineraries.md#2-the-extension-space)
one obtains

    Ext¹_P(X,Y) ≃ (∏ H_l)/(⊕ H_l).

Indeed b_l Y is the direct sum of H_j for j≥l and a possible
persistent fibre. The latter gives zero cokernel. For the others,
take the j-component of the partial sum through j, modulo finite
support. This identifies the cokernel with the displayed space
by telescoping. Each H_l has countably infinite dimension by
the same detours after the next differing edge. The cardinal
argument in that calculation, using one line per H_l for the
lower bound, gives |k|^{ℵ₀}.

Both resolutions extend to D and D/JD by flatness and the
unit isomorphism. All the Ext spaces are unchanged, giving
projective dimension exactly one. A finitely presented source
would give Ext¹ of at most countable dimension into a countable
dimensional target, by mapping its finitely generated relations
into the target. Thus the second type cannot be finitely presented.

## 4. Counting circle factors

A tail class fixed under deletion of m edges has an eventually
m-periodic representative. It contains exactly one sequence
periodic from index zero with that alignment. These are exactly
based closed walks of length m meeting t, so subtracting the walks
in the deleted graph proves (1) by the formal logarithm over ℚ.
The number of orbits of least period m is
Σ_{j|m} μ(m/j) a_j / m, with μ the Möbius function. Positivity
makes the spectral radius of T' strictly less than λ. The other
eigenvalues of T₀ have strictly smaller modulus too, proving the
asymptotic.

In the five-level graph the deleted matrix has the same form with
one fewer non-source vertex and σ decreased by one. The actions
on the kernels of the two projections to two coordinates are the
identity, in ranks n−2 and n−3. Finally the fixed-point count for
g_sᵐ is tr(g_sᵐ)−2, by its determinant one and positive hyperbolic
eigenvalues. Subtracting proves (2). Compare the [Cartan torsion
of the iterates](2026-12-16-111717-periodic-points-torsion-linking-and-entropy-in-the-ordinary-cartan-group.md) which, in the normalized even-shift
family, uses the whole fixed-point count.
