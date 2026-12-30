# Closure, rejective subcategories and the degrees of approximations

Date: 2026-12-16T12:28:07+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. A boundary condition and a characterization

Let C be as in the [costable proof](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md), over the original
commutative Artinian base. Write J for its radical. Take Q to be
deflation closure, S inflation closure, P and I the projectives and
injectives. We use the following boundary condition:

    Every injective has an epic minimal source,
    equivalently every projective has a monic minimal sink.            (1)

Here these are categorical epimorphisms and monomorphisms. The
equivalence is proved below. This condition says that the given
AR meshes give the additive τ-category structure also at the
boundaries, using zero as the missing term. Empty AR middles
remain marked separately in our matrices. Condition (1) holds
in a module category with its usual exact structure and is
automatic after the costable step of our recursion (§6).

A right rejective subcategory T has a monic right T-approximation
at every object. Equivalently its inclusion has a right adjoint with
monic counit. Use the dual convention for left rejective. See
[Iyama, *Rejective subcategories of artin algebras and orders*](https://arxiv.org/abs/math/0311281v1),
source lines 518–538.

**Theorem.** Under (1),

    T Q-closed  ⇔  T right rejective and Q(0) ⊆ T,
    T S-closed  ⇔  T left rejective and S(0) ⊆ T.                     (2)

Here Q(0) includes all objects admitting a deflation from zero.
For an exact category the two extra conditions are vacuous.
Thus equidistribution gives a size- and residue-preserving
bijection between these classes of rejective subcategories.

Moreover for Q-closed T the two matrices G,L of the
[restriction theorem](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md) are **polynomials**. They give the
radical layers of the ideal quotient and the degrees of the
components of the monic approximations, respectively. These
approximations can be made strict for the indicated shifted
filtrations (§4). In particular a hull closed both ways inherits
(1), and **all** its irreducible spaces have the multiplicities
of the graded Schur complement, including from injectives to
projectives (§5).

For context, the two-sided criterion and inheritance of the
τ-category property in Iyama, [*τ-Categories II*](https://doi.org/10.1007/s10468-005-0969-4),
Theorems 6.1 and 6.3, deal with rejectivity of co-Artinian
subcategories (text,
lines 1426–1511 and 1587–1603). His Theorem 6.2 detects triviality
in the strict case by maps between the two boundaries. The
module case of (2) is classical, see also
[qh-bridge:2](../../qh-bridge/CLAIMS.md#2-pointwise-bridge). We need the one-sided
statements with the forced objects, the inherited boundary *for the
given extriangulated structure*, and the degrees. The condition
on the boundaries matters. On the split exact category of all
modules over the path algebra of type A₂, every subcategory is
closed both ways. The singleton consisting of the nonsimple
indecomposable has no monic right approximation of its simple
quotient.

## 2. The obstruction to a monic approximation

Put A = mod C, h_X = C(−,X), h^X = C(X,−) and let S_x denote the
simple top of h_x. Use Dₖ for the Artin duality. The equivalence
in (1) follows from the matrix of Ext² between simples in A.
At a noninjective a the AR extriangle a → M → y gives the start
of an injective resolution

    0 → S_a → Dₖ h^a → Dₖ h^M → Dₖ h^y.                              (3)

This is exact through the middle by the weak cokernel property.
If M = 0, S_a is itself injective. With M ≠ 0, (3) is minimal,
by the source and sink properties. Thus Ext²(S_p,S_a) = 0 for
every projective label p. The dual statement holds at nonprojective
labels in the first variable. At an injective i the source is epic
iff S_i has injective dimension ≤ 1, by the dual presentation with
the source. Similarly at a projective p the sink is monic iff S_p
has projective dimension ≤ 1. Hence both conditions are equivalent
to vanishing of the one remaining block Ext²(S_p,S_i) for all
p in P and i in I. Throughout, projective and injective **labels**
refer to C.

For X outside T let C′ = C/[T] and H = C′(−,X), regarded in A.
A minimal right approximation E → X is monic precisely if
pd_A H ≤ 1. Indeed its representable maps by a projective cover
onto the kernel of h_X → H. Under (1) it is therefore enough to
show that

    H(y) → H(M) is injective at every AR extriangle a → M → y.        (4)

Indeed (3) puts Ext²(H,S_a) inside the dual of the kernel in
(4). The injective labels have already been handled by (1).
Vanishing against all simples kills the degree-two term in a
minimal resolution. Compare the equality for module categories
in [the approximation theorem, §1](../../enomoto-questions/notes/2026-09-14-075808-eno018-minimal-approximation-reconstruction.md).
The inclusion here suffices even when the first AR map is not monic.

## 3. Why (4) holds

Suppose T is Q-closed and write D = ind C ∖ ind T. Let F be
the associated graded of C′(P,−) in its radical filtration, with
P also denoting the sum of its indecomposable representatives.
Every surviving vertex is detected by F by the projective test.
Use degree-one classes of radical maps on F.

For any sum U on D take its outgoing source and mesh in C′,
discarding summands in T, and writing σ = τ⁻¹, zero at injectives:

    U ──l──→ B(U) ──p──→ [σU]_D.

Every radical map from U factors through l and p is a weak
cokernel of l. For noninjectives this follows from the usual
weak cokernel in C. Indeed if a composite factors through T,
its part from U to T is radical, hence factors through the
source upstairs. Subtract the resulting map through T before
applying the weak cokernel property. Exactly the same argument
at an injective uses (1). The degree-one class of p maps onto F
at the target, since the latter has no projective labels and any
last radical factor into it factors through the ambient sink.

**Ladder observation.** Any radical g : U → Z in C′ whose
degree-one class maps onto F is epic in C′. Factor g = ql.
The degree-zero part of q is split onto, since a missing
multiplicity summand is detected by F. Thus q itself is split
onto by radical nilpotence. Use the splitting to write

    B(U) = U′ ⊕ Z,       l = (b,g)ᵗ,       p = (g′,c).

The degree-one class of g′ again maps onto F. Indeed g′b + cg = 0
and the surjectivity for g put the graded image of c inside that
of g′. Together they map onto F. This is the graded step of
[the exact-category argument, §4](2026-12-15-233015-equidistribution-in-finite-exact-categories.md#4-deflation-closure-gives-nonnegative-rows).

Now let f satisfy fg = 0 in C′. By weak cokernel, (0,f) factors
through p. Thus f = f′c with f′g′ = 0. Repeat. This writes f
as a composite with arbitrarily many radical factors, whence f = 0.

Apply the observation to M → y in C′ at each surviving y,
even when the predecessor a was removed. It is onto on F in
the indicated degrees by the same last-factor argument. This proves
(4), hence the forward direction of the first line of (2).

Conversely, a deflation from T to X factors through a monic
right approximation E → X, which is therefore a deflation by
cancellation. A monic deflation splits as a section. Indeed the
preceding map in an extriangle must be zero, so the weak cokernel
property gives a left inverse. Write X = E ⊕ X′. The composite
E → X → X′ is a zero deflation, so C(P,X′) = 0 and X′ belongs
to Q(0). Thus X belongs to T. Duality proves the other line.

## 4. Computing the actual filtration

Let K = 1 − tA₁ + t²U be the symmetrically valued graded mesh
of C, c_x the length of its residue division ring, J′ the radical
of C′. Set G = K_DD⁻¹ and L = −K_TD G. For t₀ a label in T
and y in D put

    N(t₀,y) = C(t₀,y) / Σ_{b∈T} C(b,y) J(t₀,b),

filtered by the images of J^j(t₀,y). Then

    [t^j] G_xy = length((J′^j/J′^{j+1})(x,y)) / √(c_x c_y),
    [t^j] L_{t₀y} = length(gr^j N(t₀,y)) / √(c_{t₀} c_y).            (5)

For the first assertion start with U₀ = x and Z₀ = 0 and repeat
the splitting in §3, setting U_{j+1} = U′ and Z_{j+1} = [σU_j]_D.
The covariant functor J′^j(x,−) has presentation

    C′(Z_j,−) → C′(U_j,−) → J′^j(x,−) → 0.

Indeed take the radical of the presented functor. This is the
image of the radical from U_j. Present that radical by the source
and its weak cokernel and cancel the summand Z_j, exactly by the
displayed splitting in §3. The new presenting map is g′. At
each step U_j records the top because g is radical. Counting
summands gives

    U_{j+1} = B(U_j) − Z_j,            Z_{j+1} = [σU_j]_D.

This is precisely the row recurrence for G after scaling the
multiplicity of y by √(c_y/c_x). Indeed B uses the outgoing
source multiplicities and across each contributing pair the
two c's agree. An empty mesh cannot have its end in D since
that end belongs to Q(0).

For the second assertion start instead at U₀ = t₀. Use U₁
equal to the outgoing middle at t₀ restricted to D and Z₁
equal to [σt₀]_D. The same presentation at j = 1 now presents
N(t₀,−) on D. Indeed every map in question factors through
the ambient source at t₀, and if it is in the denominator the
radical factors to b lift to that source. Subtracting gives
the weak cokernel calculation, including at an injective by
(1). The functor on D factors through C′ since any passage
through T after the initial radical map gives zero. Its
(j−1)-st radical step is the image of J^j, by factoring the
first radical map. The same recursion from j = 1 therefore
gives the second identity, with the starting left row prescribed
by −K_TD. This proves polynomiality.

**Strictness.** There is a monic right approximation at y with
components f_λ : t_λ → y of degree d_λ, coming from homogeneous
bases of gr N(−,y) over the residue division rings at t_λ. For
every W in C and j ≥ 0 it induces an isomorphism

    ⨁_λ J^{j−d_λ}(W,t_λ) → [T](W,y) ∩ J^j(W,y),                     (6)

using the entire Hom for nonpositive powers on the left.

Here are details justifying the choice of simultaneous lifts.
Under (1), C is a τ-category. At a zero middle use the trivial
additive sink or source sequence, retaining the original pair
in K. By [Iyama, *τ-Categories I*, Theorem 5.2](https://doi.org/10.1007/s10468-005-0968-5)
(text lines 1017–1034)
its associated graded, viewed additively, has the corresponding
τ-sequences given by the leading maps. Completion causes no
change by nilpotence. The proofs of (3)–(5) thus apply also to
gr C with these same marks, since they only use these
presentations, the two boundary conditions and detection by
maps from P. For the last property use the surjection

    (gr C)/[T] → gr(C/[T])

on morphism spaces, from the images of radical powers in C′.
The radicals on the graded side are the positive-degree ideals,
generated in degree one before killing T. At a marked empty
pair both labels lie in T for a hull, and for Q-closure the
endpoint lies there. In either case the vacuous weak exactness
and the graded detection used above are unchanged.

It follows from (5) that the last surjection is an isomorphism.
Likewise the natural surjection from N computed in gr C to
gr N computed in C is an isomorphism. Products with a radical
factor through T map into the initial subspace of the denominator,
and equality of the dimensions follows from (5).

Choose the homogeneous bases indicated above in gr C and lift
the maps to C. They are the components of minimal approximations
on both sides: N is the top of the restricted representable, and
the choices give bases of the top also before grading by filtered
lifting. In gr C the approximation is monic by (3)–(4) and §3.
Consequently the lifted map on the Hom spaces in (6) is monic
on associated gradeds, with the indicated shifts. The filtration
is finite, so the least degree of a nonzero input is preserved.
The image on the entire Hom is `[T](W,y)` by approximation.
This proves (6).

## 5. The remaining block of a hull

Let B be closed both ways, and write K_B for the Schur complement
on B. Take y projective in B and put T = B ∖ {y} on indecomposable
labels. Then T is Q-closed in C. In (5), eliminating the vertices
outside B first gives

    G_yy = 1 / (K_B)_{yy}.

The denominator has form 1 minus a nonnegative series with zero
constant term since the column is unmatched. By (5) the reciprocal
is a polynomial. Hence the denominator is 1. In particular the
radical endomorphisms of y factor through T. Inside B all radical
maps into y now form the image of the monic right approximation
from T. It is a sink, and is monic in B. Duality gives the other
boundary, proving (1) in B.

For x in T the denominator in N(x,y) is now exactly rad_B²(x,y).
Indeed intermediate y-terms can be rewritten through T by the
factorization of radical endomorphisms just proved, and x → b
remains radical in that rewriting. Block elimination gives

    L_xy = −(K_B)_{xy} / (K_B)_{yy} = −(K_B)_{xy}.

Thus (5) identifies the arrow multiplicities with the filtration
by J on Irr_B even on the previously untreated entries, including
the absence of a loop at y. Together with the
[filtered pairing theorem](2026-12-16-113351-radical-filtrations-on-irreducibles-and-reflection-functors-on-defects.md), every negative coefficient
is accounted for. In particular the entire Schur complement is
polynomial under (1).

## 6. Where the hypothesis is automatic

Take an arbitrary C as at the start, without (1), and form C⁺
as in the [categorical recursion, §4](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md#4-the-smaller-category).
Its projectives are the surviving original projectives. The sink
at every such projective is monic in C/[I] by the proof of
[Iyama–Nakaoka–Palu](https://arxiv.org/abs/1805.03776v3),
source lines 3616–3669.
Thus C⁺ satisfies (1). This works for any hull in place of C.
In particular, after the first boundary deletion the categorical
recursion is entirely a recursion on the two classes of rejective
subcategories in (2).

The degrees in (5) when applied to C⁺ directly are its own radical
degrees. Keeping the **original** filtration through the flag is a
further question. Sections 4–5 were stated for the single ambient
category satisfying (1).

## Canonical implications

Condition (1) identifies when the arrows left unidentified in the
original boundary block are also the graded irreducibles of every
hull. It yields the two one-sided rejectivity criteria, the strict
approximation isomorphisms and an intrinsic description of all
recursive problems after the first deletion.
