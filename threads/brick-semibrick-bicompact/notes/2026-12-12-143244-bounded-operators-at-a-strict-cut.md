# Bounded operators at a strict cut and simple modules of the interval limit

Date: 2026-12-12T14:32:44+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Use the [minimum-rank model](2026-12-07-065515-a-locally-finite-ring-epimorphism-from-a-minimum-rank-torsion-class-model.md)
of Claim 71 over ℂ. Write B for the basic finite-dimensional algebra,
(t,f) for its torsion pair, θ for the strict real separator, and R for
the [epimorphic extension](2026-12-07-070703-no-finite-modules-in-the-epimorphic-extension-of-the-minimal-model.md).
We use left modules and write |V| for dimension and θ[V] for the
weight of the composition vector. Fix a bound quiver of B. A balanced
representation on a Hilbert space H has orthogonal vertex projections
e_i and bounded arrows X_a satisfying the bound quiver relations and

    Σ_a (X_a* X_a − X_a X_a*) = Σ_i θ_i e_i.

The following uses ordinary algebraic modules, including for an infinite
Hilbert space. It gives a norm version of the
[tracial moment test](2026-12-07-033452-tracial-moment-solutions-and-a-diffuse-factor.md).

**Theorem.** The universal unital C*-algebra C of this equation and
the bound quiver is nonzero. The arrow and vertex map B→C extends
uniquely to a ring map R→C. Every simple R-module embeds algebraically
into a balanced representation. In any such embedding its closed
linear span reduces all the arrows. In particular it admits a Hilbert
space completion satisfying the equation, with all the R-operators
bounded in the norms from C.

For a finite B-submodule V of H with orthogonal projection p_V,

    Σ_a ‖[p_V,X_a]‖²_HS = −θ[V].                                  (1)

For a vector ξ in H the projection p onto the closure of Rξ satisfies

    Σ_a ‖[p,X_a]‖²_HS ≤ b(R),

where b(R) is the negative supremum of θ[V] over finite left
B-submodules of R containing B. If b(R)=0, the image of R is norm
dense in C. More generally, for every closed left ideal L of C
for which R/(R∩L) is simple, the image of R is dense in C/L.
Here and below R∩L denotes inverse image under the ring map.

## Existence and uniform bounds

For any bounded choice of the parameter, the norms of the arrows in
a balanced solution are bounded uniformly, also in infinite dimension.
Use F_j annihilated by the j-th radical power, beginning with F_0=0.
Arrows send F_j into F_{j−1}. A common bound c for the adjoints on
F_{j−1} bounds every arrow on F_j by duality. The equation bounds
each adjoint on F_j by the square root of ‖θ‖∞ plus the number of
arrows times c², with the entire sum under the square root. Stop at
the Loewy length. Thus one can take the supremum norm over balanced
representations to construct C, factoring out elements of seminorm zero
and completing. Cyclic *-representations suffice.

To see nonvanishing, choose unbounded f-relative simples E_i of the
cut. They are objects of f all of whose proper quotients belong to t.
Their normalized θ-weights tend to zero by the
[relative-simple theorem](2026-11-18-185913-removing-exterior-semistable-simples-by-tilting-and-deleting-a-heart-simple.md).
They are stable for θ−θ[E_i]ℓ/|E_i|, with ℓ the sum of the coordinates.
Indeed the total weight is zero and the proper nonzero quotients have
strictly positive weight. For clarity here is the finite-dimensional
minimization in King's moment criterion in our sign convention, which
also works for real weights.

Given a stable tuple X at weight α, minimize

    Σ_a ‖g X_a g⁻¹‖²_HS + 2 Σ_i α_i log |det g_i|

over invertible vertex changes g. Scalar rescaling is immaterial,
so normalize the sum of the logarithms of all singular values to zero.
If the function were bounded above along an escaping sequence, divide
the logs by their maximum absolute value. Pass to limiting right
singular bases at each vertex and limiting normalized logs. There are
at least two distinct limiting levels. Every matrix entry going
from a lower to a higher level is zero in the limiting bases,
since otherwise its squared norm grows exponentially while the
determinant term grows at most linearly in the maximum absolute log.
The proper nonempty lower level sets thus span submodules, of strictly
negative weight. Summation by parts shows that the determinant term
divided by twice the maximum absolute log tends to the sum of successive
positive gaps times the negatives of those weights. This positive
limit is impossible. Hence a minimum exists by compactness. Varying
the new tuple by exponentials of arbitrary vertex Hermitian matrices
gives exactly the balance equation at α. Uniform boundedness now
gives a nonzero balanced Hilbert space ultraproduct at θ.

## The two algebraic tests

For a finite invariant V, the vertex projections preserve V and
(1−p_V)X_a p_V=0. Taking traces on V proves (1). Thus V has
nonpositive weight. A nonzero map from an object of t would have
a finite image of strictly positive weight, impossible. For each
fixed finite T∈t the equations defining Hom_B(T,H) are bounded below
in norm, uniformly in H. Indeed write the equations on tuples of
images of a fixed basis, using a basis of B. If there were unit tuples
with errors tending to zero, their Hilbert space ultraproduct would
give a nonzero such map. The uniform arrow bound ensures all equations
pass to the limit.

Take F∈f. The conjugate Hilbert space with the adjoint right action
is balanced for the opposite algebra at −θ. Thus the same argument
applies to the right module D F in its torsion class, with D finite
complex linear duality. More explicitly, use a finite projective
presentation P₁→P₀→D F→0 of right modules and evaluate its first map
on H by tensor, obtaining d_H. The kernel of the Hilbert adjoint
d_H* is the continuous dual test Hom on D F just considered. This
follows by taking continuous duals of the finite direct sums of vertex
Hilbert spaces, with action by precomposition. The same ultraproduct
argument gives a uniform lower bound for d_H* on its domain. Hence
d_H is onto, so the algebraic tensor D F⊗_B H vanishes. In particular
even discontinuous B-linear maps H→F vanish.

Both tests hold for every unital left C-module. In a faithful Hilbert
space representation of C the finite matrix of the T equations has a
left inverse over C by taking the inverse of its Gram matrix on the
domain. The matrix d has a right inverse by the analogous argument on
the codomain. One works in the rectangular vertex corners, with
inverses in the corresponding square corners. These identities pass
to arbitrary modules. Hence the regular C-module belongs to the core
t^⊥∩{}^⊥f and has its canonical R-action. Fullness makes all right
multiplications R-linear. This gives the asserted homomorphism R→C,
unique by epimorphy. The actions on the other C-modules coincide
with their canonical ones.

## Embedding the simple modules

Fix a nonzero balanced H. For a maximal left ideal I of R and any
finite subset J⊂I, the finitely presented module R/Σ_{r∈J} Rr is
nonzero. By the [one-sided module test](2026-12-12-064243-the-state-simplex-and-finitely-presented-modules-at-a-strict-cut.md)
it maps nontrivially to H. Choose a unit vector killed by J. In a
Hilbert space ultrapower along the finite subsets containing each
fixed finite subset eventually, one obtains a unit vector killed
by I. Here the R-action is the coordinatewise action, since each
operator is bounded and the extending action is unique. The vector
therefore generates a copy of R/I.

Every simple R-module G shifts to a simple of the large tilted heart,
so it is an almost torsion B-module. It is infinite-dimensional and
has scalar endomorphisms. Indeed R is a countable union of
finite-dimensional stages, and the endomorphisms are determined
by their values on one generator. A nonscalar element of a division
algebra of countable dimension over ℂ would be transcendental and
its scalar resolvents linearly independent, which is impossible.
Thus G is not endofinite. By the
[finite slope filtration theorem](2026-11-28-135727-finite-slope-filtrations-of-modules-at-an-irrational-cut.md)
it has an exhaustive increasing sequence of finite B-submodules V_i
with −θ[V_i] tending to b(G)=0. In an embedding into H, (1) makes the
commutators tend to zero even in absolute Hilbert–Schmidt norm.
The projections increase strongly to the projection onto the closure,
which therefore commutes with the arrows and their adjoints.

## The estimate and the two density assertions

For ξ∈H take the same finite slope filtration of R with generator B.
Map its stages to H by evaluation on ξ. Their kernels are finite
submodules of R, hence have nonpositive weight. The negative weights
of the images are bounded above by those of the stages, tending to
b(R). The projections on the images increase strongly to p. Apply (1)
and lower semicontinuity of the sum of squared Hilbert–Schmidt norms
under strong convergence, obtained by testing finite orthonormal sets.

If b(R)=0, every closed cyclic R-space in a balanced representation
reduces the arrows, hence is the corresponding closed cyclic C-space.
A bounded linear functional on C is a matrix coefficient in a
*-representation, for instance by writing it as a linear combination
of four positive functionals and taking the direct sum of their GNS
representations. If it annihilates R it annihilates C by this equality
of cyclic spaces. Hahn–Banach gives norm density.

For the quotient version let a functional on C annihilate R and L.
Write it as a matrix coefficient with input ξ and output η. Project
ξ onto the orthogonal complement of the closure of Lξ. That closure is
invariant for C since L is a left ideal, hence reducing. Its vectors
are orthogonal to η. The new input gives the same functional and is
annihilated by L. If nonzero, its R-span is thus a simple module by
the maximality assumption. Its closure reduces by the preceding
argument, and the functional again vanishes on C. This proves density
in the Banach quotient.

The theorem gives no automatic vanishing of b(R). Even norm density
of an algebra of bounded operators in a C*-algebra does not in itself
place the adjoints of its algebraic generators in that algebra.
