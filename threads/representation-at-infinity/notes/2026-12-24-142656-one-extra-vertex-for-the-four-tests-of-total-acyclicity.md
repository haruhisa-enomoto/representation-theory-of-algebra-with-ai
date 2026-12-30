# Building the four tests for total acyclicity into the dynamics of a symmetric algebra

Date: 2026-12-24T14:26:56+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here is one use of the [two fixed points construction](2026-12-24-135505-two-fixed-points-and-every-orbit-avoiding-one-vertex.md).
We may start with **any** finite-dimensional A. One extra simple
in a symmetric algebra R makes the exceptional part of the
syzygy dynamics recover total acyclicity over A. This works
separately at each of the four levels of the
[window tests](2026-12-24-040935-four-tests-for-totally-acyclic-complexes.md).
It includes a way to prescribe extra tests on the old side.

## 1. Statements

Work over a field k. Use left modules over a nonzero
finite-dimensional A and D for k-duality. Choose a finite left
A-module W, possibly zero. For a complex L of projective
A-modules require exactness of

    L,           DA ⊗_A L,            DW ⊗_A L.                         (1)

On finite terms the last two tests are exactness on applying
Hom into A,W. For arbitrary projectives exactness after tensor
is equivalent to exactness of Hom into each of these same
finite targets by vector-space duality. For A this also tests
all projectives, by the finite-algebra criterion in the
[arbitrary-module theorem](2026-12-24-013753-the-two-conditions-for-a-totally-acyclic-complex-over-a-square-zero-extension.md#1-a-criterion-in-terms-of-arbitrary-complexes).
For instance (1) gives exactness after tensor by DA with
arbitrary vector space coefficients, hence on Hom into
products of A, which contain the free modules as summands.
For W=0 this is ordinary total acyclicity.

We construct a connected symmetric R with one more simple than
A and with a marked one-dimensional simple T at c. Write

    t_j(M)=dim Hom_R(Ω^j M,T)             (j∈ℤ)

for M without projective summands. These count copies of Rc
in the complete minimal resolution P of M, with M the
cokernel of P₁→P₀. When arbitrary modules are allowed use
absence of such copies in place of the number zero. For
finite modules let ℙ be the closed cone of projective-free
outgoing Hom profiles as in [the uniform estimate](2026-12-24-135505-two-fixed-points-and-every-orbit-avoiding-one-vertex.md#1-statement)
and S its syzygy operator. The two-sided avoidance face is

    ℱ = { h∈ℙ | (S^j h)(T)=0 for every integer j }.

It is the common zero face of the two coefficients a,b from
the asymptotic formula

    λ^{−n} dim Extⁿ_R(M,N) → a(M)b(N)/a(T).                              (2)

Use nonzero minimal complexes throughout, with nonzero central
term. The following rows are equivalences, over the original
field.

| Test on A | Test on R |
| --- | --- |
| A doubly infinite complex satisfying (1), allowing arbitrary projectives | A nonzero projective-free module, allowing arbitrary dimension, avoiding c in the entire resolution in both directions |
| Finite windows of (1) with arbitrarily small relative error | ℱ≠0 |
| Finite exact windows of (1) in every radius | For every b some nonzero finite projective-free M has t_j(M)=0 for all −b≤j≤b |
| A doubly infinite complex of finite projectives satisfying (1) | A nonzero finite projective-free M has profile in ℱ |

The error in radius b is the sum of the homology dimensions
of the three complexes for |j|≤b, divided by dim L₀. In the
second row we require arbitrarily small error in every radius,
allowing bounded minimal complexes of finite projectives. The
same row is equivalent to **more than two fixed points** of
normalized syzygy on the closed projective-free slice.
If the row fails, all points except the backward fixed point
go forward to the forward one, and vice versa, uniformly away
from neighborhoods of the excluded point.

The second row has a more precise form. Use the cone of ranks
in Dᵇ(A-mod) vanishing on all translates of A, DA, W as in
§4 below. This cone with its translation is an equivariant
linear **retract** of ℱ, and the map to it kills no nonzero
point. In particular the positive eigenvalues in ℱ are
exactly those of that cone. We also identify the one-sided
exceptions to positivity in (2).

## 2. Adding one vertex

Let C be the local algebra with two loops and radical square
zero. Use the following right A-module with C acting through k
on the left. Construct the triangular algebra H, its trivial
extension G and finally the algebra R,

    V=DA ⊕ DW,                H=( A   0 ),
                                 ( V   C )
    G=H ⋉ DH,          R=G with r≥100(dim G)² loops added at c.

Here e,c are the two diagonal idempotents in that order.
The last operation uses [the trace of the trivial extension
and the trace-dual socle element](2026-12-24-134900-adding-loops-at-one-socle-gives-a-common-limit-for-syzygies.md#1-operation-and-theorem)
at c. It applies since the two loops survive modulo radical
square by projection to H. The trace-dual line lies in radical
square, for example by multiplying a nonzero vector in cHe by
a dual element of e(DH)c with pairing one. Indeed the product
is supported at c and vanishes on rad C. These operations
give a symmetric algebra with unchanged simple labels from H.
H is connected as V contains DA, and connectedness persists by
reduction of central idempotents. If A has radical power l
zero with l≥1, the (l+1)-st radical power of H is zero using
(rad C)V=0. The (l+2)-nd of G and R is zero. A product
with one dual entry evaluates on a product containing l+1
old radical factors, and any product with two dual entries
vanishes.

The whole calculation uses the following pieces:

    eRe=A ⋉ DA,          cRe=V,             eRc=DV,                    (3)
    R→A,                 a surjective algebra map.

The map kills c, the dual ideal and the added loops.
The right action of eRe on V and the left action on DV
factor through A. The two off-diagonal products take values
in DA and the marked socle line, respectively. Both statements
follow by the trivial extension product, since eHc=0. The
number of added loops will be relevant only to the dynamics.

## 3. Actual complexes and exact windows

For an R-projective complex P take L=A⊗_R P. This is a genuine
complex of projectives even at the positions where Rc occurs.
Reduction keeps the old projective multiplicities, discards
the marked ones, and preserves minimality. If Rc is absent
at the relevant positions then

    cP = V ⊗_A L

there, by (3), including the differentials. In these positions
eP is an extension of L by DA ⊗_A L. The latter is the image
of the ideal DA acting on eP. Its identification is canonical
by checking it on summands of copies of Re. Since cP tests
DA ⊗_A L, exactness of P forces (1) on the interior by
this short exact sequence of complexes. Conversely use

    P=Re ⊗_A L.

The c-part is V ⊗_A L and the e-part is L ⊕ (DA ⊗_A L).
These formulas show exactness wherever (1) holds, and every
term avoids Rc. Radical differentials remain radical by (3).
The constructions work also with arbitrary multiplicities.

Over a symmetric algebra a minimal doubly infinite exact
complex is the complete resolution of its middle cokernel.
Indeed a kernel lies in the radical of its projective and
contains its socle by minimality of the differentials, since
radical matrices kill the socle by symmetry. Thus one has
covers and injective envelopes, and every image has no
projective summand. This works for arbitrary projectives
over a finite-dimensional symmetric algebra as well. Free
modules are injective since maps on ideals involve only
finitely many summands, the radical is nilpotent and socles
are essential. Conversely the spliced complete resolution of
a projective-free module has these properties. The central
term is nonzero exactly when the module is nonzero.
This proves the first and fourth rows.

For exact windows take homological indices. If a complete
resolution avoids Rc on [−b−2,b+2], reduction gives a window
of radius b. Conversely induce a window satisfying (1)
in radius b+2. It gives a minimal R-complex exact throughout
that interval. Its middle cokernel identifies with the image
in the next term, so has no projective summand. The covers
and envelopes just used are valid on the interior. Completing
the resolution at both ends preserves at least the terms
in radius b and hence their avoidance. The middle sizes on
the two sides, measured on projective terms, are comparable
by fixed positive constants. The size of a central module
is comparable to that of its projective cover. This proves
the third row and compares the minimum nonzero sizes for it,
up to fixed factors and a bounded change of radius.

## 4. A retraction on ranks

For a finite-dimensional algebra B write 𝓡_B for the pointwise
closed cone of nonnegative multiples of the functions

    l_P(f)=rank Hom_{Dᵇ(B-mod)}(P,f)

on arrows, for bounded finite projective complexes P. This is
the [common rank cone](2026-12-24-035234-the-two-syzygy-actions-as-faces-of-a-single-cone-of-ranks.md).
Use 𝓡_A⁰ for its face vanishing on every translate of A, DA,
W. The proof of [the local estimates for total acyclicity](2026-12-24-040935-four-tests-for-totally-acyclic-complexes.md#2-local-bounds-and-passage-to-a-limit)
shows that 𝓡_A⁰≠0 is exactly the second test on the left:
include DW among the homology errors there. The local bounds
on term sizes continue to hold from the first two errors,
and the new error is another coordinate on the rank cone.
In particular a rank on this face vanishing at the semisimple
quotient of A is zero.

For R the same common-cone theorem, using symmetry, identifies
the closed projective-free profile cone with the face in
𝓡_R vanishing on all translates of R. Indeed every profile
there has its whole orbit, and the reduction in that theorem
is precisely removal of projective summands. Formula (1)
there identifies t_j with the rank on T[j]: Ext¹(Ω^{j−1}M,T)
reads the next top. Thus ℱ is identified with the face
vanishing on R and T in every degree. Translation of targets
by [1] gives S.

Use the exact functors i from A to R by inflation, and
u from R to A by Y↦eY restricted to A. We have u i=1.
Precomposition of ranks with these functors gives

    ℱ → 𝓡_A⁰,             𝓡_A⁰ → ℱ,           ρ↦ρ∘i,   η↦η∘u,

respectively. These are continuous linear maps commuting
with translation. They take values in the ambient cones
by projective adjunction with reduction and induction
respectively. Here no derived boundedness is needed on
arbitrary complexes for these adjoints, since we apply
them to bounded projective approximants.

To check the faces, uR=A⊕DA⊕DV and uT=0. In the other
direction i(DV) belongs to thick(R⊕T). Indeed in Rc take
the submodule with e-part DV and c-part the socle line.
It is a submodule by (3). Its quotient is supported at c,
as is the socle line, and the intervening quotient is
i(DV). Hence iA and iW belong to this thick subcategory.
The map Re→iA has kernel with e-part DA and c-part V.
It contains i(DA) with quotient supported at c, by (3).
This gives i(DA) as well. Thus all necessary vanishings
follow by triangles. A rank on ℱ restricting to zero
vanishes on every simple and every shift, hence is
zero. This proves the retraction and the second row.
In particular no extra positive eigenvalues can appear
on the larger face, and all those on the smaller one lift.

The same maps give retractions on the closed cones generated
by exact complete resolutions with finite projective terms,
and on the intersections of the closed cones from finite
exact windows. In the latter case on R use complete resolutions
avoiding Rc in each prescribed window before closure. Indeed
the finite comparisons of §3 are comparisons of projective
complexes on the prescribed interval. They therefore give
the required identities on each fixed finite list of
arrows, using bounded roofs and a sufficiently large interval
to calculate all maps and homotopies, as in the common-cone
proof. The bounded changes of radius disappear on intersection.
This proves in particular the analogous nonvanishing and
eigenvalue assertions on these smaller cones.


## 5. The two fixed points and the one-sided tests

If ℱ≠0 its slice at size one is a nonempty compact convex set,
since the size is given by evaluation at DR. Normalized
syzygy is a continuous self-map. It has a fixed point by the
compact convex fixed point argument. To recall it in this
setting, for any finite set of coordinates and tolerance
cover the set by finitely many relatively open sets of small
diameter on those coordinates. Map it continuously into the
convex hull of one chosen point per set using a partition
of unity. Composing with normalized syzygy gives a map of
that finite hull into itself to which Brouwer applies. A
cluster point as the finite set grows and the tolerance
shrinks is a fixed point. This point is distinct from both
common fixed points since they do not lie on ℱ.

If ℱ=0, [the recurrence assertion and uniform estimate](2026-12-24-135505-two-fixed-points-and-every-orbit-avoiding-one-vertex.md#5-the-closed-cone)
give exactly the convergence stated in §1. Indeed a=0
holds on the slice only at the backward common point, since
otherwise there would be a forward cluster point on ℱ.
Similarly b=0 holds only at the forward common point. Outside
any neighborhood of the first excluded point a is bounded
away from zero by compactness, as required for uniformity.
When ℱ≠0, every additional fixed point is on ℱ by the same
theorem. Its size factor belongs to [2/r,r/2], applying the
top bounds there on orbits avoiding T, or using the following
direct bound. All its shifts have zero c-top. At h with zero
c-top, μ(Sh)≤(dim G) μ(h) since only old projectives occur
in the cover, with unchanged sizes on those labels. The
same holds in the reverse direction by symmetry when the
c-socle has size zero. Both hold on ℱ. Here μ is evaluation
at DR and dim G<r/2.

Finally a(M)=0 for some finite nonprojective iff there is
a finite nonprojective left A-module X with

    Ext_A^{>0}(X,A⊕W)=0.                                               (4)

Indeed eventual avoidance is equivalent to a=0 by the
[one-socle theorem](2026-12-24-134900-adding-loops-at-one-socle-gives-a-common-limit-for-syzygies.md#1-operation-and-theorem).
Reducing an avoiding positive tail as in §3 gives a
nonterminating minimal resolution whose tensor with V is
eventually exact. Taking a sufficiently late cokernel gives
(4). Conversely (4) implies infinite pd, since the last
regular Ext of a nonprojective of finite pd is nonzero.
Inducing its minimal resolution gives a minimal R-resolution
of Re⊗_A X avoiding Rc in every term, by the Tor vanishings.
For b the criterion is the opposite one with DW. On the
right the c-part tests exactness of the reduced complex
itself via the summand A of DV, and tests tensor with W.
The e-part then gives exactness after tensor with DA by
the same filtration. Conversely the three exactness tests
on a resolution tail give exactness of the induced tail
on the right, as required. These two one-sided tests concern
individual finite modules. They need not follow from a
nonzero ℱ.
