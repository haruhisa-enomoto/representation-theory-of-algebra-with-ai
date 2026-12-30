# Stability weights after a two-sided socle cut

Date: 2026-11-18T12:54:42+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Use the [socle reconstruction](2026-11-18-124844-bricks-as-subobjects-after-a-two-sided-socle-cut.md).
Here A is basic over an algebraically closed field, a∈eⱼ(rad A)eᵢ
spans a two-sided socle ideal, and the quotient B=A/ka has a
functorially finite torsion pair (t,f) with Sᵢ∈t and Sⱼ∈f. In its
tilted heart H=f*t[−1], the coefficient E sits in the short exact sequence

    0 → J₀=Sⱼ → E → Sᵢ[−1] → 0.

Let K⊆E⊗V be admissible. The corresponding A-module M has N=M[a]∈f
and Y=M/aM∈t, with K=Y[−1] and (E⊗V)/K=N. Use the identifications
K₀(H)=K₀(Dᵇ(mod B))=K₀(mod B)=K₀(mod A); the last uses the same
ordinary simples. Choose a real functional w strictly positive on
every simple of H and set θ=−w in the ordinary coordinates. Thus θ
is strictly positive on nonzero modules in t and strictly negative on
nonzero modules in f. For each vector subspace U⊆V put

    K_U = K ∩ (E⊗U),       p(U) = w([K_U]) − (dim U) w([J₀]).

The intersection is taken in the finite module category H. The maximum
weight of an ordinary A-submodule of M is given exactly by

    max_{L⊆M} θ[L] = max_{U⊆V} p(U).                                (1)

Also θ[M]=p(V). When this value is zero, M is θ-stable exactly when
p(U)<0 for every nonzero proper subspace U⊂V. For semistability use
p(U)≤0. In particular, these are tests for ordinary A-stability
including all submodules in mod A.

## Bounding the weight of a submodule

Let L⊆M and identify U=aL with a subspace of V via the fixed socle
generator. Then N_L=L[a] lies in f because it is a submodule of N.
Lifting a basis for L/N_L defines a heart map π_L:E⊗U→N_L by the
projective calculation in the reconstruction. This map exists for
arbitrary L. Its composite to N equals the restriction of the heart
epimorphism E⊗V→N. Hence ker_H π_L⊆K_U. The exact image and
cokernel sequences in H give

    w([N_L]) ≥ (dim U) w([E]) − w([K_U]).

Since [L]=[N_L]+(dim U)[Sᵢ] and [E]=[J₀]−[Sᵢ], this proves
θ[L]≤p(U). For L=M both the kernel and quotient are exactly the
prescribed objects, giving the equality θ[M]=p(V).

## Realizing the maximum

Fix U. Its intersection K_U is in t[−1], the subobject-closed
torsion-free class inside H. Write K_U=Y_U[−1]. Projection to
Sᵢ⊗U[−1] gives an ordinary B-map Y_U→Sᵢ⊗U after shifting. Since
Sᵢ is simple, the image is Sᵢ⊗W for a unique W⊆U.

If W=U, ordinary cohomology of 0→K_U→E⊗U→Z_U→0 makes H¹(Z_U)=0.
Consequently Z_U∈f and K_U is admissible on U. The associated
A-module maps into M by the scalar inclusion of U in V. On its
annihilator the map is Z_U→N, monic in H by the definition of K_U.
This is an ordinary monomorphism between f-modules by the cohomology
sequence. The A-map itself is monic since its kernel lies in this
annihilator. Its image has weight p(U).

If W⊊U, project K_U into E⊗(U/W). The kernel is K_W, and the image
lies in J₀⊗(U/W): composition with Sᵢ⊗(U/W)[−1] vanishes by the
definition of W. Therefore

    w([K_U]) − w([K_W]) ≤ dim(U/W) w([J₀]),       p(U)≤p(W).

Descend by dimension until the first case holds, allowing W=0.
Each value p(U) is thus bounded above by the weight of an actual
submodule. All the maxima exist, since only finitely many composition
vectors are possible at fixed V. This proves (1).

For the strict stability test, a descent step from a nonzero U
directly to W=0 gives a *strictly* negative p(U). Otherwise positivity
of w would make K_U=J₀⊗U, impossible since the former belongs to
t[−1] and the latter is a nonzero member of f. A nonnegative p(U)
at a nonzero proper U therefore descends to a nonzero proper
admissible W and gives a destabilizing submodule. Conversely, an
ordinary nonzero submodule with aL=0 belongs to f and has negative
weight. If aL=aM and L is proper, M/L is a nonzero quotient of Y
in t and has positive weight, so θ[L]<0 at θ[M]=0. For intermediate
rank use the bound θ[L]≤p(U). Replacing nonnegative violation by
strictly positive violation proves the semistability statement.

## A stable family from four incomparable vertices

Suppose E is thin. The support of J₀ is an upset and its complement is
the downset of the other endpoint. If there are two vertices in each
of these sets forming one four-element antichain, the infinite semibrick
in the reconstruction is stable for one integral weight on A. Recall
that V=k², four distinct lines are assigned to these vertices, and
all other spaces of K are the sums of the assigned lines below them.
The four vertex dimensions and all other dimensions stay constant in
the parameter.

First give the four chosen heart coordinates weight one and all
others weight zero. The full space has p(V)=4−2·2=0. For a line U⊂V,
at most one of the four assigned lines contributes to K_U. Hence
p(U)≤1−2=−1, uniformly in the parameter. Make all other weights
small positive rationals. On one chosen downset vertex the coefficient
in p(V) is one, so adjust its weight to restore p(V)=0. For sufficiently
small perturbation all weights are positive. The strict line bound
persists uniformly, since each coordinate of K_U is either zero or one.
Clear denominators and apply the stability test. In rank one there are
no intermediate subspaces at all: any positive integral heart weights
satisfying w([K])=w([J₀]) make the associated module stable.

## Choosing the quotient chamber under all-wide approximation

If all wide subcategories of mod A are functorially finite and B is
brick-finite, every finite A-brick M with aM≠0 admits an integral
stability weight in the interior of a B-chamber. Consequently the test
above describes a stability weight for each such brick in a possible
all-wide counterexample.

For completeness, let m=[M] and consider the finitely many classes of
nonzero proper quotients Q and submodules L of M. Every Hom(Q,L),
Hom(Q,M) and Hom(M,L) is zero: a nonzero map would give an endomorphism
of M of smaller positive rank. Under the [equal-class characterization](2026-11-18-120607-equal-composition-classes-characterize-all-wide-approximation.md)
there are rational weights in m⊥ strictly positive on those Q and
strictly negative on those L. Indeed, failure of strict separation in
m⊥ gives, by the theorem of alternatives for this rational matrix, a
relation [Q′]−[L′]+s m=0 for sums of the listed objects with at least
one nonzero summand, with integral multiplicities and s∈ℤ. For s≥0
we get equal nonzero classes of Q′⊕Mˢ and L′ with zero Hom to L′.
For s<0 use Q′ and L′⊕M^(−s) with zero Hom from Q′. Both contradict
the characterization. The strict weights form a relatively open set
and make M stable.

Choose a rational weight in this set outside the hyperplanes of all
B-brick classes not proportional to m, and clear denominators. If B
had a nonzero semistable module at the resulting θ, it would have a
stable one D. Its class is proportional to m by the finite hyperplane
avoidance. The two distinct θ-stable A-bricks D and M are Hom-orthogonal
(inflation preserves stability), and some powers have equal nonzero
classes. This too contradicts the all-wide condition. The complete
finite silting fan of the brick-finite B now puts θ in a chamber
interior, since its non-chamber faces have nonzero semistable category.
N belongs to the negative side and Y to the positive side: their
nonzero submodules and quotients, respectively, are proper in M.
This yields the specified configuration and positive w on the heart.

## Canonical implications

The socle construction computes the submodule weight maximum throughout
the open quotient chamber from intersections in a single tensor power.
It detects stable second brick Brauer–Thrall, in addition to ordinary
second brick Brauer–Thrall, at the balanced four-vertex antichain.
