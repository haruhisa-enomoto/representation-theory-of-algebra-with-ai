# An integral cycle basis from semibricks by signed flags of wide subcategories

Date: 2026-12-22T12:53:16+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let ℒ_D satisfy [Claim 299](2026-12-22-123830-finite-lattices-of-wide-subcategories-under-a-section-bound.md). Fix W<V with rank
difference d. Write S_X for the simple list of a wide X.
All modules tested here are objects of V. We construct a
basis of the reduced top homology of the open interval (W,V)
with integral coefficients. Our cycles are indexed by the
[semibrick records](2026-12-22-124758-a-convex-ear-decomposition-of-wide-interval-posets-by-semibricks.md), and use no shelling choices.
The overall sign depends only on orientations at W,V.

## The formula

Orient every weight space E_X=Hom(K₀(X),ℝ), with the usual
orientation at 0. On a cover X<Y use a ray θ of weights on
Y stabilizing S_X. That is, each member has weight zero
and every proper nonzero subobject in Y has negative weight.
There is exactly one ray for a refinement cover, and two
opposite rays for an adjunction. Indeed the possible weights
lie on the one-dimensional kernel of E_Y→E_X, and the local
theorem gives a nonzero weight. Both signs work precisely
when X is Serre in Y. Use the sign of θ followed by lifts
of a positive basis of E_X in E_Y.

For a saturated chain γ from W to V choose such a ray on
each cover and multiply their signs to obtain σ. Call the
choice a signed flag. On a finite list of tests use the
weight on V obtained by giving the last ray first priority,
then the penultimate, and so on. Formally lift the rays to
V and take

    θ_d + ε θ_{d−1} + ⋯ + ε^{d−1} θ₁,         0<ε≪1,

numbering the covers from W upwards. Use eventual signs for
each individual test. The lifts exist by independence. Say
that M passes if **all quotients of M have nonnegative
weight**. Only finitely many classes have to be tested on
one M. For a semibrick T⊇S_W in D∩V put

    c_T(γ) = Σ_{choices on γ} σ · [all members of T pass].       (1)

Take this as the coefficient of γ in a chain c_T, with
vertices in inclusion order and endpoints omitted, including
the empty simplex for d=1.

**Theorem.** Each c_T is a cycle. It is zero when T is not
sincere in V. For the sincere T these cycles are an integral
basis of the reduced homology in degree d−2. In each nonzero
term of c_T, **every simple of every intermediate category
is a section of a member of T**. The construction is compatible
with enlargement of the allowed list D.

## Testing through one cover

Suppose M is a section of a member of D and belongs to Y.
If some quotient has strictly negative θ-weight the test
already fails. Otherwise take the largest quotient M⁰ of
θ-weight zero. It exists since the intersection of two
kernels giving such quotients again gives one, by modularity
and the nonnegativity of all quotient weights. It is
θ-semistable. Each stable factor is still a brick section
in D. A stable type besides S_X would give an independent
semibrick with r(Y) members killed by θ, impossible.
Thus M⁰∈X. All quotients of M of weight zero are its
quotients in X, since they and the corresponding kernels
in M⁰ are semistable with factors in S_X. Conversely all
its X-quotients have weight zero. Hence the lower-priority
test now uses just M⁰ in X. At W every remaining object
passes. This proves independence of the lifts and scales.
It also shows directly that every S_W member passes.

For an adjunction X<Y=X+B, take the signs so that one
weight is positive on B and the other negative. If B is
absent from M in Y the two tests coincide, both continuing
with M in X. If M=B it passes exactly for the positive
weight, irrespective of all lower steps.

## Cancellation over a gap

Fix a chain missing one intermediate rank. We must sum (1)
over all insertions into one gap X<Y of rank difference
two, with signs on the other covers fixed. Higher steps
have reduced each test to an object of Y that is still
a section of a member of D, or have already given failure.

In the plane L=ker(E_Y→E_X) take the cone where S_X is
semistable. It has dimension two by simultaneous stability.
Its intersection with the circle of rays is a closed arc
or the whole circle. Mark the rays η which stabilize the
simple list of some Z strictly between X and Y. Each
has a unique Z. Indeed take the stable types in D at η.
Their number is at most r(Y)−1 by independence and η≠0.
They include S_Z, and must therefore equal it. Conversely
the list of such types at any ray in the cone generates a
wide containing X by composition series. If larger than X
it has rank r(Y)−1. Hence all boundary rays are marked,
and at every unmarked ray the list is precisely S_X.
There are finitely many marks, and at least one in the
circle case by gradedness and the cover test.

Each open sector between marks in the cone gives a fixed
outcome of all the tests, including the fixed lower choices.
To see this, on the sector all quotients of any one input
M are nonnegative either throughout or nowhere. At a point
where they are all nonnegative every zero quotient is
semistable, hence in X by the unmarked-ray test. Its
weight stays zero on L. Strict inequalities on the finite
remaining list persist locally. Thus the closed condition
is open, and when it holds the list of zero quotients is
also locally constant. The residual object in X is fixed.

At a marked ray η with intermediate Z the choices on X<Z
correspond to the sides of the ray inside the cone. Indeed
restrict a transverse perturbation ψ to Z. Semistability
of S_X at η+εψ is exactly semistability for the restriction
in Z for small ε, by testing the finitely many subobject
classes, first at η. In Z it is stability on the allowed
side. For clarity, if a member of S_X had equality on a
proper nonzero subobject in Z at a nonzero weight annihilating
X and making S_X semistable, its stable factors together
with the other factors of S_X would generate an allowed
wide strictly above X and strictly below Z, impossible.
The strict inclusion follows because this would make one
of the X-simples nonsimple there.

Moreover the test for the two-step signed flag equals that
for the corresponding nearby sector. First apply the
one-cover test at η, then apply it in Z at ψ. Exactly the
same quotients are selected by a sufficiently small
perturbation, since only the zero weights at η need the
second comparison. The remaining lower tests are identical.
Orient L using E_Y and E_X. The two-step sign is the sign
of (η,ψ) in L, by concatenation of bases. Each sector is
therefore counted twice with opposite signs at its two
ends. This proves the cycle assertion, including the
reduced boundary in rank difference two.

## Triangularity and support

Recall from the [ear description](2026-12-22-124758-a-convex-ear-decomposition-of-wide-interval-posets-by-semibricks.md) that the chain
γ has a record T′ obtained by adding the bricks at the
adjunction steps to S_W. Each member of T′∖S_W passes
precisely for the positive choice at its own adjunction:
it belongs to every earlier category encountered when
testing down from V and arrives there unchanged.

For (1) to be nonzero, each B∈T′∖T must occur as a section
of some member of T∖T′. Otherwise switching its sign cannot
affect any test. For a shared recorded term only its own
sign matters. For a term outside T′ use the one-cover test
on its remaining section at the adjunction of B. This proves
the assertion by pairing opposite choices. Therefore every
recorded type is a section of a member of T. Every intermediate
simple is a section of a recorded type by sincerity of the
record so far. This proves the support assertion. A nonsincere
T cannot contribute since T′ is sincere in V.

In the order by the largest differing brick, T′ must be
earlier than or equal to T, since every member of T′∖T
is a **proper** section of a member of T∖T′. At equality
(1) is ±1, since there is just one choice with all its
adjunctions positive. Pick one saturated chain per record.
The matrix of coefficients on those chains is unit triangular
up to signs. By the [shelling theorem](2026-12-22-123937-a-recursive-atom-ordering-for-wide-subcategories-and-sincere-semibricks.md) the free
top homology group has rank the number of records. Evaluating
on the chosen chains has a section by triangularity and
a zero kernel by this rank count. This proves the integral
basis assertion.

Finally a larger allowed list adds no terms to an old cycle,
since all needed sections were already present and covers
along the old chains keep the same rank steps and signs.
For an E-finite algebra over any field, all finite chains
occur at some length cutoff. Thus (1) gives the same basis
in the full poset, with finite chains and **direct sums**
on the homology side.
