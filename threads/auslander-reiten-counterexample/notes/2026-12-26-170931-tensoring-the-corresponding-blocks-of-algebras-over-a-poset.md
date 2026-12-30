# Tensoring the corresponding blocks of algebras over a poset

Date: 2026-12-26T17:09:31+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Fix a finite poset P. A representation of P can be tensored
pointwise with another one. We study the analogous operation on
the algebras acting on representations. There is a Künneth rule
for modules whose projectives in a resolution are generated at
the same point. It applies simultaneously to ordinary Ext, the
regular test, and the maps of finite support. We use it to
transport entire categories of modules, with all their maps,
into singularity categories.

A useful source of the required resolutions is the following.
Suppose an algebra has the incidence algebra kP as a periodic
quotient, with a regular period in the bimodule sense. We can
always replace it by an algebra over P with the required
resolutions. The replacement retains the whole category on the
inflated modules. Thus starting with several unrelated periodic
presentations one may combine them over P.

## 1. Products over a poset

Work over any field k with left modules over finite-dimensional
algebras. Write R=kP, with its usual idempotents at the points.
An algebra A over P here has a specified decomposition of 1
by orthogonal idempotents indexed by P, with

    A_{yx} = 1_y A 1_x = 0    unless x≤y.

Use the same notation on other algebras. For two such algebras put

    (A ⊙ B)_{yx} = A_{yx} ⊗ₖ B_{yx}

with componentwise composition. It is the corner of A⊗B at
∑_x 1_x⊗1_x. Its unit for this operation is R. For modules define
(M⊙N)_x=M_x⊗ₖN_x with its evident action. We also use this
operation on complexes, with the total differential and graded
interchange signs. For dg algebras use direct sums in tensor
products. A quasi-isomorphism on each block remains one after
this operation over k.

Say that a module has a resolution at x if it has a projective
resolution with every term in add A1_x. Write O for RHom and
I for maps of finite support between projective resolutions,
equivalently I_A(M,N)=O_A(M,A)⊗ᴸ_A N.

**Künneth rule.** If M and N have resolutions at the same x,
then M⊙N has a resolution there and for any M′,N′,

    O_{A⊙B}(M⊙N,M′⊙N′) ≃ O_A(M,M′) ⊗ₖ O_B(N,N′).                        (1)

If M′ and N′ have resolutions at a common y, then also

    I_{A⊙B}(M⊙N,M′⊙N′) ≃ I_A(M,M′) ⊗ₖ I_B(N,N′).                        (2)

In particular (1) applies to targets A1_y and B1_y for the
regular calculation. If either tensor factor in (2) is zero, then the ordinary
and singular calculations for the product modules agree.

Indeed use the pointwise tensor of the two resolutions. Each
total degree is finite, and at each point it resolves the given
tensor product. The product of the two projective columns at x
is the corresponding column over A⊙B. Evaluation at x proves
the tensor identity on Hom from those columns, and hence on
their sums and summands. Applying this to the fixed target
gives (1). Apply it between each pair of terms in the two
product resolutions for (2). The direct sums in the definition
of finite support give precisely all finite sums indexed by
the four resolution indices. Reordering them gives the right
side with the tensor differential. This proves (2), even
though replacing the direct sums by products would require
more care.

For later use suppose M(x),N(x) have such resolutions at each x
and write E_A,E_B for the opposite dg endomorphism algebras of
the respective sums of resolutions. Use ordinary Hom complexes
of maps of resolutions here, with products on diagonals. These
algebras are over P since maps from a projective at x to one at
y require y≤x. Then the corresponding opposite dg endomorphism
algebra of the sum of the product resolutions receives a
quasi-isomorphism

    E_A ⊙ E_B → E_{A⊙B}.                                                 (3)

The map is tensoring maps of complexes, well-defined on every
finite input diagonal. To check it, compose maps on each side
with the augmentations of the target resolutions. Each vertical
map obtained this way is a quasi-isomorphism because the sources
are bounded-above complexes of projectives. On the augmented
targets the map is the isomorphism of (1). Thus the claim about
multiplication follows without commuting infinite products with
tensor products.

## 2. Making resolutions respect the poset

Assume Λ has quotient R=kP by an idempotent e and one period

    0 → jR → P_{d−1} → ⋯ → P₁ → Λ(1−e) → jR → 0

as in [the recognition theorem](2026-12-26-165302-one-period-determines-the-supported-derived-and-singular-categories.md#1-the-recognition-theorem).
Here j is inflation, d≥2 and P_i∈add Λe. Assume the bimodule
U=Extᵈ_Λ(jR,jR), with the actions of that theorem, is isomorphic
to R. Assume also that Ext^{>0}_Λ(jR,Λ)=0. Write α for the first
class, using fixed bimodule coordinates, so α∈HH^{d+1}(R).

**Replacement.** There is a finite algebra A over P with a
quotient A→R respecting the blocks, for which the inflated
columns j_A R1_x have resolutions at x. The positive regular
Ext of all these columns is zero. The arrows from the bounded
derived category of R into the categories generated by inflation
in the two bounded derived categories agree up to equivalence,
and so do the further localizations in the singularity categories.
The first class in the same coordinates is still α.

Here are details that allow nonminimal periods. Decompose
1−e into primitive idempotents. Those which survive give a
complete primitive decomposition in the quotient, since a
quotient of a local ring is zero or local. After conjugation
and numbering, their images are the prescribed 1_x. A conjugating
unit of the quotient lifts to a unit of (1−e)Λ(1−e) by lifting
on semisimple factors and then across the radical. Call the
surviving lifts f_x.

Let f be the sum of the primitive idempotents needed for the
projective cover, with images giving the prescribed 1_x. Replace
e by 1−f. This leaves its generated ideal unchanged, since all
additional summands are killed in the quotient. In a minimal
resolution of jR the terms at positions 1 through d−1 are still
in add Λe, as summands of the given terms. The d-th syzygy is
jR without projective summands. Indeed jR has no nonzero
projective summand. Pullback by a projection onto such a
summand would annihilate Extᵈ, contradicting faithfulness of
the left R-action on U. Removing the contractible summands of a projective resolution fragment removes
only projective summands at its last kernel. Thus the minimal
resolution has the indicated return.

In this minimal resolution that return respects x up to
isomorphism. The natural map

    Hom_Λ(Ωᵈ jR,jR) → Extᵈ_Λ(jR,jR)

is invertible, since the preceding term lies in add Λe.
After identifying Ωᵈ jR with jR, choose the isomorphism
representing the central generator of U. This is possible
because any right generator corresponds to an automorphism
in Hom by (4) of the recognition proof. Under the decomposition
into resolutions of jR1_x the projections onto the columns
induce the corresponding projections on the syzygy. Centrality
says precisely that the chosen isomorphism intertwines them,
since the displayed map is injective. Thus we have periods
Q_x for jR1_x, with projectives Λ f_x at multiples of d
and all other projectives in add Λe.

Form the algebra with blocks

    A_{yx} = (f_y+e) Λ (f_x+e)       if x≤y,

zero otherwise, using the original multiplication along each
chain. This is the corner of R⊗Λ defined by the idempotents
1_x⊗(f_x+e). The quotient by the copies of e is R. Indeed
the kernel in block y,x consists of maps factoring through
add Λe and is generated by the copies at the ends. There is
an exact functor

    W ↦ ( (f_y+e) W )_{y∈P}

from Λ-mod, using the block actions. It sends j to j_A. For
Q_x use this functor and retain only the upper set y≥x,
taking zero elsewhere. Each term is now projective at x,
since its generator was f_x or a summand of e. Exactness
holds at each point and the target was already supported
on this upper set. Thus these are the required resolutions.

For targets j_A V application of Hom to this resolution agrees
termwise with applying Hom into jV to Q_x, by evaluation on
the generators. The map on Ext is the one from the stated
exact functor, since the restricted resolution includes in
the image of Q_x over the identity of the augmentation. It
follows by finite global dimension of kP and passage to cones
that the functor is fully faithful on the generated categories,
hence an equivalence onto the indicated image. The comparison
on the regular bimodule preserves both actions and the first
class. Explicitly the functor, with arbitrary right action
retained, gives a map on derived Hom of the two regular objects.
Resolve the source over the two algebras as bimodules and lift
the augmentation from the second resolution into the image
of the first. After forgetting the extra right action on
the resolution it induces the preceding Ext comparison, so
is a quasi-isomorphism on the Hom bimodules.

For a regular target column at y the Hom complex is zero
if y≰x. Otherwise it is Hom from Q_x into Λ(f_y+e), again
termwise since all differentials use the old maps at x.
This proves the regular assertion. The restricted sequences
are periods of the required form and the exact functor carries
the old period classes to theirs, as is seen on the projections
in degree d. Therefore the description of the localization
by the cones of the periods proves the singular assertion.

In particular there is such a presentation over P for *every*
α∈HH^{d+1}(kP), by [the ordinary periodic quotient](2026-12-14-002149-ordinary-periodic-quotients-for-hochschild-classes-of-every-degree-at-least-three.md)
and [the comparison of the coordinates](2026-12-26-165302-one-period-determines-the-supported-derived-and-singular-categories.md#7-which-presentations-does-this-compare).
For this use take the opposite presentation for the opposite
algebra as needed for left modules. The original quotient has
positive regular Ext of jR zero by its regular formula.

## 3. Products and their coefficient functors

For a quotient A→R respecting the blocks write j_A for inflation
and Q_x for a resolution at x of j_A R1_x. Assume that

    Ext^{>0}_A(j_A R,A)=0,
    H* E_A ≅ ⊕_{m≥0} R[−m]^{b_m}     as graded bimodules,                (4)

where E_A=REnd_A(j_A R)ᵒᵖ as in §2 and each b_m is finite.
These hypotheses apply in §2. Finite products of such algebras
under ⊙ satisfy the same assumptions, with the b_m convolved.
Indeed the quotients use R⊙R=R, the columns are pointwise
products of the original ones, and (1) and (3) give the
assertions. In (3) the actions of H⁰ are the original ones:
each structure map of columns for an arrow of P is the tensor
of the two original structure maps. The isomorphisms in (4)
do not require any assertion about multiplication in other
degrees.

Write N_A(V)=RHom_A(j_A R,j_A V), an object of D(R) with
the action from the first argument. For a module V,

    H^m N_A(V) ≅ V^{b_m}.                                                (5)

In fact maps from Q_x into j_A V are the tensor of maps into
j_A R1_x with V_x. Each term is generated at x, the target
at x factors through the scalar quotient, and the differential
uses only that block. The natural evaluation from H^m E_A⊗_R V
is this isomorphism on each entry. This also gives all the
arrow maps since evaluation is R-linear.

Now let Γ be the algebra of a diagram on P with algebras R_x,
exact comparison functors, and compatible compositions as in
[the coefficient construction](2026-12-26-164037-periods-on-a-cut-of-a-finite-space.md#inserting-coefficients).
In particular Γ_{yx} is projective on the right over R_x.
Let M be a Γ-module for which the comparison of M_x to M_y
is an isomorphism after applying the given functor, for all
x≤y. There are exact functors

    T : R-mod → Γ-mod,             V ↦ M ⊙ V,
    T′: A-mod → (Γ⊙A)-mod,         W ↦ M ⊙ W.

Put Δ=Γ⊙A, with quotient Δ→Γ and inflation j′. The square
commutes, T′ j_A=j′ T. In particular T(R1_x)=J_x M_x where
J_x is induction by Γ1_x from R_x.

**Transfer theorem.** Let 𝓥⊂Dᵇ(R-mod) be generated as a thick
subcategory by a class of modules. If T is fully faithful there,
then T′ is fully faithful on thick(j_A 𝓥). If in addition

    I_Γ(J_x M_x,J_y M_y)=0          for all x,y,                         (6)
    top O_Γ(J_x M_x,Γ) ≤ h₀         for all x,                          (7)

then composition with passage to D_sg(Δ) is fully faithful there
and every object in the image before passage has bounded regular
dual. For an R-module V the regular bound for j′ T V is at most
h₀+pd_R V. It actually suffices to require T fully faithful on
the stated generators in all degrees.

### Proof of full faithfulness

For Δ write N_Δ(Y)=RHom_Δ(j′Γ,j′Y). There is a natural map

    T N_A(V) → N_Δ(T V)                                                  (8)

adjoint to applying T′ to the derived counit j_A N_A(V)→j_A V.
On bounded-below derived categories these adjoints are computed
using injective resolutions since the inflations are exact.
The map is an isomorphism for modules V. Here is a check on each
component including the map itself.

Resolve j′Γ1_x by Γ1_x ⊙ Q_x. Maps out of it into j′ T V
give maps from Q_x into j_A V tensored with M_x in every term,
by (1). A class on the left of (8) at x has representatives
m⊗v with m∈M_x and v an extension from j_A R1_x to j_A V.
The resulting class on the right applies T′ to v and precomposes
with j′Γ1_x→j′ J_x M_x given by m. A comparison of resolutions
for this precomposition is the map Γ1_x⊙Q_x→M⊙Q_x given by m
on the first factor. Its target is an exact resolution, which
need not be projective. This computes exactly the tensor class
in (1). Thus (8) is an isomorphism.

For generators V,W of 𝓥 use the derived adjunctions for the two
inflations. By (8) the comparison on maps from j_A V to j_A W
is the map

    O_R(V,N_A(W)) → O_Γ(T V,T N_A(W)).

By (5) the target arguments are built by truncation from copies
of W and T W. In every fixed degree a sufficiently high finite
truncation computes the answer, by the degree bound on maps
from a module into a bounded-below complex. Thus full faithfulness
of T proves the assertion. Pass to thick closures in both variables.

### Proof of the regular and singular assertions

For each x write the image of j_A R1_x as

    (J_x M_x) ⊙ (j_A R1_x).

The first factor has a resolution at x by exact induction of a
projective resolution over R_x. Equation (2) and (6) give zero
finite-support maps for all pairs of these images. Likewise
(1), (4) and (7) give regular bound h₀, by using the columns
Γ1_y ⊙ A1_y as targets. Resolve any R-module by finite sums
of vertex columns. The two claims pass along this finite
resolution, at cost at most pd_R V for the regular bound.
Both extend to bounded complexes with object-dependent bounds.
Vanishing of the finite-support maps says exactly that passage
to the singularity category preserves every derived map, by
the comparison triangle. This proves the theorem.

## 4. Pullback and covers

An algebra over P pulls back along any order map w:Q→P by using

    (w* A)_{yx} = A_{w y,w x}      for x≤y in Q

and zero otherwise. Pullback of representations uses their entries
over w. Suppose A has the resolutions and (4) of §3. The pulled
algebra has the same properties over Q. Pull back the resolution
at w x and keep only the upper set at x to resolve the inflated
column at x. As in §2 its terms are projective at x and the
differentials have the original matrices at w x. For regular
columns at y≤x this gives the old calculation at w y,w x. It
also identifies the opposite dg endomorphism algebra of these
resolutions with the blockwise pullback of the old one. Indeed
maps of terms generated at x into terms generated at y are
just the corresponding matrices over the block at x,y, with
the same differential and composition. This works even when
w identifies points.

The same counit comparison as (8) gives

    w* N_A(V) ≃ N_{w* A}(w* V).

Test at x with the indicated resolution and its inclusion in the
unrestricted pullback of the old resolution. This identifies the
comparison with the original Hom calculation at w x. Consequently
if scalar pullback is fully faithful on a thick category generated
by modules then algebra pullback is fully faithful on the thick
category generated by their inflations, by the proof of §3.
For example an order map inducing a homotopy equivalence gives
this assertion for scalar local systems, by the cohomology
calculation with pointwise Hom coefficients.

**Corollary.** Let k contain a unit of infinite order, and let
each connected component of P have Euler characteristic zero.
For any A as in §3 let 𝓛 denote the thick category generated by
local systems in Dᵇ(R-mod). There is a finite-dimensional
algebra Δ with an exact functor on modules A-mod→Δ-mod fully
faithful on thick(j_A 𝓛) in bounded derived categories, remaining
fully faithful there after passage to the singularity category.
Its image has bounded regular duals. In particular, a nonzero
local system V with

    Ext^{>0}_A(j_A V,j_A V)=0

supplies a nonprojective ordinary module violating ARC.

Indeed use the [cover of P](2026-12-25-212134-covering-a-finite-space-when-its-euler-characteristic-vanishes.md#1-the-finite-condition)
by a homotopy equivalent poset Q with convex labels. First
pull A back along w:Q→P. On Q take Γ and M from the [Euler
characteristic zero construction](2026-12-25-212536-euler-characteristic-zero-realizes-diagrams-of-local-systems-inside-singularity-categories.md#4-why-arbitrary-module-coefficients-work)
for the single covered poset. At x take a tensor power of the
[Kronecker module with a twisted differential](2026-12-26-164037-periods-on-a-cut-of-a-finite-space.md#one-familiar-input-for-3),
one factor per active label. The coefficient functors keep
common factors, evaluate on a line at lost labels and insert
the module at new ones. These give the required isomorphisms
on the entries of M. Scalar full faithfulness on local systems
is the vanishing on nonempty label intersections in the cover
calculation. Every comparison carries a common label, so its
maps of finite support have a zero tensor factor. This gives
(6). The same calculation gives (7) with h₀ the largest number
of labels at a point, since the input has regular and self-Ext
bounds one. These are the earlier ingredients of [the single
period proof](2026-12-26-164037-periods-on-a-cut-of-a-finite-space.md#inserting-coefficients). Apply §3 with

    Δ = Γ ⊙ w* A.

For the last assertion take the syzygy at h₀ plus the maximum
length of a strict chain of Q, which bounds h₀+pd_{kQ} w*V.
The identity is nonzero in the singularity category by full
faithfulness and the positive groups there vanish. The regular
bound gives positive regular Ext vanishing after the indicated
shift. Ordinary positive self-Ext then agrees with singular
self-maps, proving the assertion.

This transfer has no restriction on the number of factors in
A. In particular it applies to all finite products of the
presentations in §2. The bound on the syzygy index just given
does not grow with the number of factors.
