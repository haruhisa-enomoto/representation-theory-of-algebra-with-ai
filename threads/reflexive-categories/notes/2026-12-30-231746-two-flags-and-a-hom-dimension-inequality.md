# Two flags and a Hom dimension inequality on a proper quotient

Date: 2026-12-30T23:17:46+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check. No priority claim.

Let A be a nonzero finite-dimensional algebra over any field k, J its
radical, B=A/ann_A(J²) for the right action. Use finite right modules.
We dualize the [numerical criterion](2026-12-30-231746-ref-rigidity-over-the-quotient-acting-on-the-radical-square.md#3-the-numerical-test)
to get a test for **positive** instances of ref-rigidity. The dimensions
of the flags and the number of levels of the inequality are bounded
just using data at the simples of A. The modules on which the inequality
is tested are arbitrary B-modules. One can work with Hom over B alone
after constructing a finite list of modules from the flags.

## 1. Statement

Use the [two block maps](2026-12-30-231746-ref-rigidity-over-the-quotient-acting-on-the-radical-square.md#2-two-block-matrices)
a_ξ:Dᵢ→F(Y), b_ξ:W(Y)→Gᵢ for ξ∈Ext¹_A(Sᵢ,Y), indexed by the
simple A-modules Sᵢ. Recall the numbers

    a_Y(L) = dim Σ_{i,ξ} a_ξ(Lᵢ),
    b_Y(K) = dim {w∈W(Y) | b_ξ(w)∈Kᵢ for all i,ξ},
    rᵢ = dim ΩSᵢ.

Here L runs over tuples of subspaces of the Dᵢ and K over tuples of
subspaces of the Gᵢ. Put d₁=Σ dim Dᵢ and d₂=Σ dim Gᵢ. A flag of
tuples is a strictly increasing chain for componentwise inclusion,
over the original field k. Use the usual lexicographic order on ℝᵐ,
and let e be its **last** standard basis vector.

**Theorem.** A is ref-rigid iff one can choose

* a flag of at most d₁+1 tuples L and a flag of at most d₂+1 tuples K,
* a positive integer m≤d₁+d₂+3 and lexicographically nonnegative
  weights α_L,β_K in ℝᵐ,

so that

    Σ_L α_L dim Lᵢ − Σ_K β_K dim Kᵢ ≥ e rᵢ             for each i,
    Σ_L α_L a_Y(L) − Σ_K β_K b_Y(K) ≤ e dim Y         for all Y∈mod B. (1)

The same two flags and weights work for every Y. Testing the second
inequality on indecomposables suffices. For each fixed choice of flags,
the left side minus the right side in that inequality has the form

    Σ_s γ_s dim Hom_B(M_s,Y)                                          (2)

for finitely many finite B-modules M_s independent of Y and vectors
γ_s in ℝᵐ. The modules can be obtained by presentations, as in Section 5.

There is an equivalent version without real coefficients. Choose just
the two flags. For every Y∈mod B there must be **no** nonnegative
rational vector u satisfying

    Σᵢ uᵢ dim Lᵢ ≤ a_Y(L)                along the first flag,
    Σᵢ uᵢ dim Kᵢ ≥ b_Y(K)                along the second flag,
    Σᵢ uᵢ rᵢ > dim Y.                                                 (3)

Here one must allow decomposable Y. Eliminating u by rational linear
elimination makes this a fixed finite Boolean combination of integer
Hom dimension inequalities over B, required for every Y. Thus neither
a search over all extensions nor a choice of subspaces depending on Y
is needed. The universal Hom comparisons can themselves be difficult.

## 2. Duality for finitely many modules

Fix any finite list of B-modules Yⱼ. By (4) of the numerical criterion
the only obstruction to ref-rigidity on this list is a positive value of

    Σ rᵢ uᵢ − Σ (dim Yⱼ) vⱼ

on the nonnegative cone defined by the two weak families there.
For this list only finitely many numerical rows occur. The cone is
rational polyhedral, so real and rational existence agree.

Farkas' lemma says the functional is nonpositive throughout the cone
iff it is a nonnegative combination of the defining rows written
as ≤0, including the rows for nonnegativity. Comparing coefficients
gives (1) with m=1 for this list, initially with some finite support
on arbitrary tuples. The direction of the inequality at Yⱼ comes
from the coefficient −dim Yⱼ of vⱼ.

The support on each side can be a flag. Keep the two total weights
fixed and maximize

    Σ_L α_L (Σᵢ dim Lᵢ)² + Σ_K β_K (Σᵢ dim Kᵢ)².

A maximum exists since only finitely many row profiles occur
and the mass on profiles lies in a compact set. Choose one tuple for
each positive profile. If L and L' of positive weight are incomparable,
move an equal positive amount from each to their sum and intersection.
The constraints at Sᵢ do not change, and submodularity of every a_Y
only helps the constraints at Yⱼ. The objective strictly increases
since the two total dimensions move strictly farther apart with the
same sum. The same argument for K uses supermodularity of b_Y and
its minus sign. This proves the assertion for finite lists.

## 3. A single pair of flags

Consider all pairs of flags of the indicated bounded lengths. This
is a finite disjoint union of products of flag varieties on k-points,
one piece per dimension pattern. Give it the Zariski topology on
k-points. Each piece is Noetherian, hence quasi-compact, also for a
non-algebraically-closed k.

For a fixed Y and flag shape the condition a_Y(L)≤p is closed. It
is a rank bound on the images of the variable subspaces by finitely
many fixed maps. The condition b_Y(K)≥q is closed too, being an upper
bound on the rank of the map from W(Y) to the sum of copies of Gᵢ/Kᵢ
given by a basis of extension classes for each i. These assertions
can be checked in the standard affine charts of the Grassmannians.

For a finite list of Yⱼ, the flags admitting scalar nonnegative
weights for (1) on that list form a closed set. Indeed take the finite
union over all bounded integer profiles p,q for which the scalar
inequalities are feasible after replacing a by p and b by q. In
each piece require the closed rank conditions a≤p, b≥q for all entries.
Nonnegativity of the scalar weights gives exactly the desired set.

If A is ref-rigid, these closed sets have the finite intersection
property by Section 2 applied to the union of any finite collection
of lists. Thus a single pair of k-flags works for every finite list,
with weights at this stage still allowed to depend on the list.
This argument has no rational-point descent assumption.

## 4. One system of weights, or no real coefficients

Fix these flags. We give details of the elementary ordered separation
used to make the weights uniform, since the cone of *all* rows need
not be closed. Homogenize the scalar inequalities by replacing 1
with a variable t. Write all rows, including nonnegativity of t and
the weights, as nonnegative scalar products on a vector space of
dimension n equal to one plus the two flag lengths. Let h be the
coordinate row for t. Every finite collection of rows has a solution
with t=1. Therefore −h does not belong to the convex cone of finite
nonnegative combinations of all rows.

There is a linear map from the row space to lexicographically ordered
ℝᵐ with m≤n, taking all rows to nonnegative vectors and h to e.
To construct it, work in the span of the cone. The closure is proper,
since a dense convex cone in finite dimension contains every point
by enclosing it in a simplex with vertices in the cone. Take a
nonzero linear functional nonnegative on the cone by separation.
If positive on h, normalize it there and finish. Otherwise restrict
to the subcone where it vanishes, still containing h and excluding
−h. Its span has smaller dimension. Continue and extend the successive
functionals linearly to the original space. Earlier positive entries
dominate any later entries, while on h only the last entry is nonzero.
This gives the claimed map.

Apply it to the coordinate rows. The images of the weight coordinates
are the vectors α_L and β_K in (1), and the image of the t coordinate
is e. This proves existence of one pair of flags and weights. Conversely,
multiply (3) by the respective nonnegative weights and add. The first
line in (1) bounds e Σ uᵢ rᵢ by the left side of the second, which
is impossible by the strict row in (3). Thus (1) implies exclusion
in (3). Finally if ref-rigidity fails, clear denominators in the
numerical criterion and take Y=⊕ Yⱼ^{vⱼ}. By additivity the resulting
u violates the exclusion for **any** flags. This proves both versions.

## 5. From the homological entries to Hom over B

Every scalar function of Y occurring in (1) or (3) is an integer
linear combination of dimensions Hom_B(M,Y). Here is a presentation
argument that also accounts for the different variances.

Finitely presented covariant functors on mod B are closed under
kernels, images and cokernels since mod B has cokernels. For example
kernels between representables are represented by cokernels. Given
a morphism of presented functors, lift it to representable presentations,
take the kernel of the row of that lift and the target relations, and
project onto the source generators. Quotient by the relations and
the kernel of that projection. This presents the functor kernel.
More explicitly, for presentations P₁→P₀→F and Q₁→Q₀→G and a lift
l:P₀→Q₀, the kernel of (l,−q):P₀⊕Q₁→Q₀ surjects onto ker(F→G).
The kernel of this surjection is the image of P₁ (using a lift of
its composite into Q₁) together with ker q. All these generators are
representable. Cokernels are obtained by adding relations.
For a presentation

    Hom_B(N,−) → Hom_B(M,−) → F → 0

given by f:M→N, the initial kernel is Hom_B(coker f,−). Hence
dim F(Y) is an alternating sum of three Hom dimensions.

On mod B the functor Hom_A(Z,−) is represented by Z⊗_A B.
In particular soc Y as a k-space is given by Hom_A(A/J,Y).
For finite Z the functor Ext¹_A(Z,−) is a cokernel of two such
representables. Also D Hom_A(−,Z) is given by Y⊗_A DZ and is
finitely presented by a finite free presentation of DZ. Applying
this observation to an injective resolution of A gives finite
presentation of D E¹(−), where E¹(Y)=Ext¹_A(Y,A). Thus the kernel
and cokernel of ε_Y are finitely presented covariant functors.

For fixed L the number a_Y(L) is the dimension of the image of

    ⊕ᵢ Ext¹_A(Sᵢ,Y) ⊗_k Lᵢ → F(Y).

This map is natural by functoriality of the two operations in a_ξ.
For b_Y(K) add dim ker ε_Y to the kernel dimension of the map

    E¹(Y) → ⊕ᵢ Hom_k(Ext¹_A(Sᵢ,Y),Gᵢ/Kᵢ)

given by splicing. The latter map is contravariant. Its k-dual is
a map of finitely presented covariant functors and the dual kernel
is its cokernel. Finally dim Y=dim Hom_B(B,Y). This proves (2)
and the assertion about rational elimination. Only the initial
constructions of these fixed B-modules use homological data over A.

## Canonical implications

Ref-rigidity admits a Hom dimension criterion on a proper quotient of
A, with a single choice of two flags on spaces determined by the
simples. The same flags work over the original field simultaneously
for all finite modules over the quotient. This criterion is independent
of any finite-type or approximation hypothesis and retains an
unbounded universal comparison, consistent with the
[decision obstruction](2026-12-30-225424-stable-reflexives-and-undecidable-recognition.md).
