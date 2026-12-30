# Traces on invariant subspaces at a strict cut

Date: 2026-12-12T15:40:12+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Work over ℂ in the [minimum-rank model](2026-12-07-065515-a-locally-finite-ring-epimorphism-from-a-minimum-rank-torsion-class-model.md)
of Claim 71. Write B for the finite algebra, R for the epimorphic
extension, θ for the strict separator and C for the universal C*-algebra
of the [balanced representations](2026-12-12-143244-bounded-operators-at-a-strict-cut.md)
of Claim 86. A balanced representation on H has orthogonal vertices
and bounded arrows X_a with

    Σ_a [X_a*,X_a] = Θ = Σ_i θ_i e_i.

All such representations have the canonical R-action. We use closed
B-invariant subspaces even when R-invariance is unknown.

For a closed B-invariant subspace E let p be its orthogonal projection
and X_a^E the restrictions of the arrows. Write

    D_E = Σ_a [(X_a^E)*,X_a^E] − Θ|_E
        = Σ_a p X_a (1−p) X_a* p |_E,
    d(E) = Tr D_E = Σ_a ‖[p,X_a]‖²_HS ∈ [0,∞].

The formulas follow by triangular blocks. The trace is the ordinary
operator trace, without normalization. Zero means precisely that
E reduces the arrows.

## A trace and an inequality for maps

Use spaces E with d(E)<∞ admitting finite rank selfadjoint contractions p_n
on E which converge strongly to the identity,
commute with the vertices and satisfy

    sup_n Σ_a ‖[p_n,X_a^E]‖²_HS < ∞.                              (1)

This condition holds for the closed span
of any finitely generated R-submodule in a balanced representation.
Indeed for the span of Rξ use the finite submodules V_n of R in
the [cyclic space estimate](2026-12-12-143244-bounded-operators-at-a-strict-cut.md).
The weights of the images V_n ξ are bounded below by θ[V_n], since
the finite kernels have nonpositive weight. For finitely many vectors
use copies of the same stages and add their images. Projections onto
the resulting finite subspaces satisfy (1) by the finite-dimensional
trace formula, and lower semicontinuity of the Hilbert–Schmidt norm
gives finiteness of d. We call a subspace with these two properties
admissible in this note.

Let E,F be admissible, possibly in different balanced representations.
Write X_a,Y_a for the restrictions. For every bounded B-map T:E→F,
each C_a(T)=Y_a* T−T X_a* is Hilbert–Schmidt and

    Σ_a ‖C_a(T)‖²_HS = Tr_E(D_E T* T) − Tr_F(D_F T T*).           (2)

For every bounded B-map S:F→E one also has

    Tr_E(D_E S T) = Tr_F(D_F T S).                                (3)

In particular T commutes with the adjoints when E reduces its
arrows. This applies to a Hilbert completion of any simple R-module
embedded in a balanced representation, by Claim 86. In that case
the target can be an arbitrary balanced Hilbert space.

To prove this, first take a finite rank vertex-preserving map Z:E→F.
Expanding squares gives

    Σ_a ‖Y_a* Z−Z X_a*‖²_HS − Σ_a ‖Y_a Z−Z X_a‖²_HS
      = Tr_E(D_E Z* Z) − Tr_F(D_F Z Z*).

The Θ terms cancel by vertex preservation. With Z=T p_n the second
sum is bounded by (1) times ‖T‖². Thus C_a(T) is Hilbert–Schmidt by
strong convergence. The following observation justifies the remaining
trace computations. If K_a on E are Hilbert–Schmidt and the **sum**
Σ_a [K_a,X_a] is trace class, its trace is zero. Insert p_n on the
left and cycle the finite rank factor onto the commutator with X_a.
These latter commutators are bounded in Hilbert–Schmidt norm and
converge weakly to zero there by strong convergence and finite rank
approximation. The original trace class sum pairs with p_n in the
limit as with the identity.

One has

    D_F T−T D_E = Σ_a (C_a(T) X_a−Y_a C_a(T)).

Multiply on the left by S and apply the observation to get (3).
Multiplying instead by T* gives a sum of commutators with T* C_a(T)
minus Σ_a C_a(T)* C_a(T). This proves (2). No assumption (1) on
F entered this calculation, so the assertion about unrestricted
balanced targets follows as well.

For every bounded B-map T from an admissible E into any closed
B-invariant subspace of a balanced representation one has

    d(ker T) + d(closure im T) ≤ d(E).                             (4)

If the target subspace is admissible, so are both spaces on the left.
Consider the graph of uT for u>0 inside the direct sum of the ambient balanced representations.
We first check finiteness of d on this graph. A closed invariant
subspace G of an admissible space P with d(G)<∞ satisfies (1) by
compressing the contractions from P. In the commutator calculation
the extra terms are uniformly bounded in Hilbert–Schmidt norm because
the projection of G commutes modulo that ideal with the ambient
arrows. For the graph, regard T as mapping to the
whole second ambient Hilbert space. Both T and T* intertwine the arrow actions
modulo Hilbert–Schmidt operators by (2). The graph projection is

    (1,uT)ᵗ (1+u²T*T)⁻¹ (1,uT*),

using the column J with entries 1,uT as the first factor.
The inverse commutator formula shows that it commutes modulo
Hilbert–Schmidt operators with the arrows, also in the ambient space
since d(E)<∞. The graph need not have its own exhaustion for the next argument.
Indeed (3) only used (1) on the source.

Now (3) for J and its bounded intertwining inverse gives equality of
d on the graph and E. As u tends to infinity, the graph projections
converge strongly to the projection of ker T ⊕ closure im T by the
spectral theorem applied to T*T and TT*. The off-diagonal blocks
converge strongly to zero since us/(1+u²s²) tends to zero and is
bounded on s≥0. Lower semicontinuity proves (4). The kernel has (1)
by compression. If the target is admissible the closed image also
has (1) by compression.

## Consequences for a cyclic space of a trace

In particular α_E(T)=Tr_E(D_E T) is a continuous trace on the algebra
of bounded B-endomorphisms of an admissible E. Its value on an
idempotent, even a nonorthogonal one, is d of the image by (3)
applied to the projection and inclusion. It vanishes on nilpotents.
Indeed factor a nilpotent through its closed image and apply (3)
to replace it by its restriction there, with strictly smaller
nilpotence index. The closed image is admissible by (4) with
admissible target. These assertions use ordinary bounded operators,
without any assumption that this endomorphism algebra is selfadjoint.

Suppose τ is a tracial state of C. Tracial balanced representations
exist by the [finite-dimensional limiting argument](2026-12-07-033452-tracial-moment-solutions-and-a-diffuse-factor.md).
Use the left action on H=L²(C,τ) and take E to be the closed span of
the image of R. Right multiplication by R acts by bounded B-maps on
E. Thus

    β(r)=Tr_E(D_E (−·r))

is a trace on R, vanishes on nilpotents and takes nonnegative real
values on idempotents. On matrix idempotents p over R it evaluates
by the sum on the diagonal. This is d of the closed span of Rᵐp
inside Hᵐ by (3), now with row vectors.

Consequently β induces a positive functional on K₀(proj R). Indeed
an isomorphism of the finite projectives given by two idempotents
acts on their closures by mutually inverse bounded matrices, so (3)
preserves these values. If d(E)>0 the normalized functional is a
state in the simplex J of [Claim 71](2026-12-12-064243-the-state-simplex-and-finitely-presented-modules-at-a-strict-cut.md).
It is bounded before normalization on every projective L by b(L),
the negative limiting weight in the
[finite slope filtration](2026-11-28-135727-finite-slope-filtrations-of-modules-at-an-irrational-cut.md).
Indeed L admits such a filtration by projecting a finite free module.
For a generating finite B-submodule take the image of a generating
submodule of the free module. Finite kernels in L have nonpositive
weight, as for R. Apply the finite trace calculation to the images
in Hᵐ of the exhaustive filtration and take a strong limit of
projections, as in the cyclic case.

There is also a restriction on the norm closure U of the image of R
in the tracial representation. If d(E)>0, the C*-algebra U∩U*
has a nonzero finite-dimensional unital representation. Indeed this
algebra acts by right multiplications on E, including the adjoints.
They commute with all restricted arrows and their adjoints, hence
with D_E. A nonzero eigenspace of D_E gives a finite-dimensional
right module and its dual a left one. Right multiplication is
bounded here because τ is tracial, with the same operator norm for
left and right multiplication. For example a unital selfadjoint
subalgebra of U admitting no finite-dimensional representation
forces d(E)=0. In that case E contains the images of all words in
the arrows and their adjoints on the unit vector, so E=H.

These tests leave open whether d(E) can be positive and whether
the image of R is norm dense in C.
