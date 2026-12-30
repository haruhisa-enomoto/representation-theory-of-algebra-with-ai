# A hereditary quiver from the endpoints of a socle cut

Date: 2026-11-18T13:03:45+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Fix a [two-sided socle cut](2026-11-18-124844-bricks-as-subobjects-after-a-two-sided-socle-cut.md)
over an algebraically closed field. In the chosen quotient heart, written
as modules over a split basic algebra Γ, its coefficient sequence is

    0 → J → E → D → 0,        J = Sⱼ,     D = Sᵢ[−1].

Here Sᵢ and Sⱼ are ordinary simples of B=A/ka. Let L be the Γ-radical
of J, and let T be the inverse image in E of the Γ-socle of D. Put
C=T/L, with endpoint layers D′=T/J and J′=J/L. Write pₓ for the
multiplicity of the Γ-simple at x in D′ and q_z for its multiplicity
at z in J′. Let X and Z be the respective supports. They are disjoint.
Indeed a common simple would give a nonzero composite J→simple→D,
whereas Hom_Γ(J,D)=Hom in Dᵇ(B) from Sⱼ to Sᵢ[−1], which is zero.

Define a bipartite quiver Q with sources X and sinks Z. The number of
arrows x→z is

    pₓ q_z − dim R_zx,

where R_zx is the image of e_zΓeₓ on C in Homₖ(Cₓ,C_z). The vertex
spaces Cₓ and C_z have dimensions pₓ and q_z. Concretely choose a
basis of H_zx = Homₖ(Cₓ,C_z)/R_zx as the arrows. A representation
specifies linear maps H_zx→Homₖ(Uₓ,Y_z). The radical acts on C through
the indicated spaces R_zx, since both endpoint layers are semisimple.

**Theorem.** The full subcategory of admissible configurations with
L⊗V ⊆ K ⊆ T⊗V is equivalent to the full subcategory of representations
of Q having no ordinary quiver simple as a direct summand. Every
nonsimple Q-representation stable for an integral weight gives a stable
A-brick. A stable family of one dimension vector and weight on Q gives
a family of one dimension vector and integral weight on A. In particular,
a component of Q outside finite Dynkin type gives stable second brick
Brauer–Thrall at A. If Q is a union of finite Dynkin diagrams, this
interval of admissible configurations has only finitely many indecomposables.

## The common factor space

Pass to C⊗V. At a source write the chosen subspace as an injection
αₓ:Uₓ→Cₓ⊗V. At a sink write the quotient by the chosen subspace as
a surjection β_z:C_z⊗V→Y_z. The Γ-submodule condition says precisely
that β_z(s⊗1)αₓ=0 for s∈R_zx. Thus

    h_zx(s mod R_zx) = β_z(s⊗1)αₓ

defines a Q-representation. Combine the contractions of all αₓ and
the rows of all β_z to form the two maps

    ⊕ₓ Cₓ*⊗Uₓ  →  V  →  ⊕_z C_z*⊗Y_z,
                 λ     μ

where λ(c*⊗u)=(c*⊗1)αₓ(u) and μ(v)_z(c)=β_z(c⊗v). Incoming scalar
maps from (k,J) to (V,K) identify with ker μ. Outgoing scalar maps to
(k,J) are precisely the functionals vanishing on im λ. These descriptions
hold for the preimage in T⊗V because L⊆J⊆T. Admissibility therefore
means that λ is surjective and μ injective.

Conversely form a single block map F between the two outer spaces from
the maps h_zx of any Q-representation. Its entry from c*⊗u at x,
evaluated at c∈C_z, is h_zx(c⊗c* mod R_zx)(u). Take V=im F, let λ be
F with target restricted to its image, and let μ be the inclusion. The
resulting maps αₓ are injective exactly when the outgoing arrow maps
at each x have zero joint kernel. Indeed the rank-one maps c⊗c* span
Homₖ(Cₓ,C_z), and μ is injective. Dually the maps β_z are surjective
exactly when the images of all incoming arrows span Y_z at each z.
In a bipartite quiver any joint kernel at a source or complement of the
incoming images at a sink splits off copies of the corresponding simple.
Conversely a simple direct summand gives such a kernel or complement.
This proves the assertion on objects, including reconstruction of K
by taking the preimage in T⊗V.

A quiver morphism intertwines the two block maps and hence induces a
unique linear map between their images. It commutes with the injections
αₓ and quotients β_z and preserves the two submodules. Conversely a
scalar-space map carrying K into K′ induces unique maps on the source
subspaces and sink quotients, and these intertwine the quiver arrows.
Recovering the original scalar-space map follows from surjectivity of
λ and injectivity of μ. These constructions prove full faithfulness.

## Ordinary stability

Let Sᵛ denote the Γ-simple at vertex v and identify the Grothendieck
groups of the heart and of ordinary A-modules as in the socle cut. The
ordinary class of the reconstructed module M is

    [M] = (dim V)[J] − [K]
        = Σ_z (dim Y_z)[Sᶻ] − Σₓ (dim Uₓ)[Sˣ].                     (1)

For a nonsimple Q-representation stable under an integral weight η,
each occupied source x has ηₓ>0, since the source simple is a proper
quotient. Each occupied sink z has η_z<0, since its simple is a proper
submodule. Choose positive integral weights w on the Γ-simples with
wₓ=ηₓ and w_z=−η_z on the occupied vertices. The supports are disjoint,
so the remaining values can be any positive integers. Use θ=−w in the
ordinary coordinates. Equation (1) gives θ[M]=0.

For a subspace W⊆V, define Uₓ(W)=αₓ⁻¹(Cₓ⊗W) and Y_z(W)=β_z(C_z⊗W).
These form a Q-subrepresentation. At sources the intersection of K
with E⊗W contributes Uₓ(W) modulo L⊗W. At sinks its codimension in
C_z⊗W is dim Y_z(W). This uses intersection in vector spaces and passage
to C after removing L⊗W, which is valid by splitting the fixed vector
spaces L_v⊆T_v⊆E_v at each vertex. Hence

    w([K∩(E⊗W)]) − (dim W) w([J])
        = Σₓ ηₓ dim Uₓ(W) + Σ_z η_z dim Y_z(W).

For 0<W<V this subrepresentation is nonzero because μ is injective.
It is proper because the equality Uₓ(W)=Uₓ for all x would put the
image of λ in W. Stability on Q makes the displayed quantity strictly
negative. The [ordinary submodule weight formula](2026-11-18-125442-stability-weights-after-a-two-sided-socle-cut.md)
proves θ-stability of M. Equation (1) and the choice of w depend only
on the quiver dimension vector and η. Full faithfulness preserves
nonisomorphism throughout the family.

For a non-Dynkin component, the ordinary Dynkin quadratic-form
criterion gives a nonzero nonnegative integral vector d with
q_Q(d)≤0. One can take the null root of an extended Dynkin subgraph,
including a double edge, extended by zero. The Euler value of any
representation of vector d is q_Q(d), and its projective dimension is
at most one. The [Euler gap](../CLAIMS.md#20-e-finiteness-forces-a-uniform-quadratic-euler-gap)
and [stable-family characterization](../../brick-conjectures/CLAIMS.md#5-e-infinitude-is-equivalent-to-a-fixed-dimension-infinite-stable-brick-family)
give an infinite common-weight stable family on Q. Its members are
nonsimple since their common dimension vector affords infinitely many
isomorphism classes. In finite Dynkin type Gabriel's classification
gives finiteness on the quiver and hence on the indicated interval.
[Gabriel, Unzerlegbare Darstellungen I](https://doi.org/10.1007/BF01298413)

## Shared vertices in the full endpoint modules

There is a different test outside the two-layer interval. For an
admissible K⊆E⊗V put L₁=K∩(J⊗V), P=im(K→D⊗V) and Q=(J⊗V)/L₁.
The inverse image of P in E⊗V modulo L₁ is an extension of P by Q.
The section K/L₁ splits it. All choices of a section give admissible
configurations of the same ordinary class [Q]−[P]: the incoming scalar
test depends only on L₁, and the outgoing scalar test only on P.
The choices form an affine space under Hom_Γ(P,Q).

If K is a brick and the ordinary algebra is brick-discrete, then

    dim Hom_Γ(P,Q) = dim {g∈Endₖ(V) : gP⊆P, gL₁⊆L₁} − 1.            (2)

Here g acts only on the V factor. The units of the displayed algebra
are exactly the scalar-space automorphisms preserving the two fixed
terms. Their orbit through the section has dimension the right hand
side, since its stabilizer is the scalar units. Brickness is open on
the affine space of sections by the scalar-map equations. If the affine
dimension were strictly greater than the orbit dimension, the nonempty
open brick locus could not be covered by finitely many orbits. On that
locus all orbits have the same dimension, and isomorphisms between
sections with these terms necessarily preserve P and L₁. This proves (2).

For any admissible configuration, even a decomposable one, fix a
vertex h with D_h and J_h both nonzero. If there are nonzero pure
tensors

    d⊗v ∈ P_h ⊆ D_h⊗V,       b⊗l ∈ ((L₁)_h)⊥ ⊆ J_h*⊗V*,
                             with l(v) ≠ 0,                          (3)

then the original A has an infinite semibrick at socle rank one
and at one fixed ordinary dimension vector. The symbol ⊥ denotes the
vector-space annihilator, with d∈D_h and b∈J_h*.
Scale l so that l(v)=1. The Γ-submodule P_v={d′∈D : d′⊗v∈P}
and the Γ-quotient Q_l=J/(1⊗l)L₁ both have nonzero h-coordinate
by (3). Restrict the given section to P_v via d′↦d′⊗v and apply
1_E⊗l. The result is a section of the pullback over P_v of E
modulo (1_J⊗l)L₁, with kernel Q_l. This is well-defined on classes
modulo L₁ and its projection to D is the identity on P_v.

Both P_v and Q_l have the Γ-simple at h as a composition factor.
Choose a submodule P′ of P_v surjecting onto this simple and a quotient
Q′ of Q_l containing it, using composition series. Restrict and push
out the section once more. Its space of choices contains an affine
line because Hom_Γ(P′,Q′) contains the nonzero composite through the
simple. The corresponding subobjects of E project onto P′ and have
nonzero J-quotient Q′. In scalar rank one these two nonzero conditions
are precisely admissibility. Distinct choices give distinct subobjects
of the same length, so neither contains the other. All nonzero scalar
maps at rank one are invertible. Hence the reconstructed modules are
pairwise Hom-orthogonal bricks of class [Q′]−[P′].

Consequently, on a brick-discrete algebra, at each such vertex the
span of all vectors v occurring in the first group of pure tensors in
(3) is orthogonal to the span of all functionals l occurring in the
second. In particular, if dim D_h=dim J_h=1, fixing bases identifies
P_h and (L₁)_h with subspaces of V and forces P_h⊆(L₁)_h.

There is also a dimension bound. Put r=dim V>0, p=dim D_h and j=dim J_h.
For a space of dimension t in kᵖ⊗V, the vectors of V occurring in its
pure tensors span a space of dimension at least

    b(p,t) = min(r, max(0, t−(p−1)(r−1))).

Indeed, if that span has dimension s<r, take a complement of dimension
r−s. The intersection with the tensor product on that complement has
dimension at least t−ps and contains no nonzero pure tensor. Its
dimension is at most (p−1)(r−s−1) by the projective dimension theorem
applied to the Segre variety. This gives the bound, including the
automatic case s=r. Apply it on each side of (3). Brick-discreteness
forces b(p,dim P_h)+b(j,dim Q_h)≤r for every admissible K.

## Canonical implications

Every socle cut with a brick-finite quotient in a potential counterexample
to stable second brick Brauer–Thrall has a forest of finite Dynkin
diagrams as this quiver, in every quotient chamber under consideration.
In particular each R_zx has codimension at most one. For thin E, the
sources are the maximal vertices of the downset supporting D and the
sinks the minimal vertices of the upset supporting J. An arrow between
them is exactly an incomparable pair in the support order. Thus the
test also covers extended Dynkin configurations of incomparable pairs
with branches. Admissible subobjects outside the interval can involve
deeper layers of the two endpoints.
