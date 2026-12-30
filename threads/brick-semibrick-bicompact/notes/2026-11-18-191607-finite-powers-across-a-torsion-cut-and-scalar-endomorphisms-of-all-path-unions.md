# Finite powers across a torsion cut and scalar endomorphisms of all path unions

Date: 2026-11-18T19:16:07+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let k be any algebraically closed field. Work in the [minimum-rank
model](2026-11-18-185913-removing-exterior-semistable-simples-by-tilting-and-deleting-a-heart-simple.md)
of a prospective brick-infinite E-finite algebra. Here K is a
brick-infinite functorially finite torsion class of a finite-dimensional
basic algebra B. Orthogonal neighbors of each K-brick in K form a
finite set, and every compact torsion subclass of K is functorially
finite. Fix any non-functorially finite t⊂K and put f=t^⊥. An
f-relative simple belongs to f and has every proper quotient in t.
A t-relative simple belongs to t and has every proper submodule in f.

**Theorem.** For every f-relative E∈K and positive integer r there
are arbitrarily long f-relative F∈K and an ordinary exact sequence

    0 → E → Fʳ → Q → 0,                          Q∈t.

For every t-relative D there are arbitrarily long t-relative T and
an ordinary exact sequence

    0 → N → Tʳ → D → 0,                          N∈f.

One may replace Fʳ or Tʳ by any sum of r sufficiently long relative
simples from either side in K, with the length threshold depending on
the fixed endpoint and r. Thus in the finite tilted heart f[1]*t a
fixed E[1] surjects onto arbitrarily high powers F[1]ʳ, and a fixed
D contains arbitrarily high powers Tʳ.

Every union G of a countably infinite strictly increasing chain of
f-relative simples in K has End_B(G)=k. This includes countable k.
At the one cut there are exactly |k|^ℵ₀ isomorphism classes of such
unions: their shifts are pairwise orthogonal simple objects of the
large heart when taken from different isomorphism classes. Over the
algebraic closure of a finite field their number is the continuum.
For every sufficiently long fixed t-relative D, arbitrary finite
direct sums of these simples with arbitrary finite multiplicities
are quotients of D in the large heart.

## Stability over division rings inside the covered region

Let θ be a unit weak separator of the cut and let h be ordinary length.
It strictly separates t and f, has zero finite semistable category
W_θ, and lies in an open neighborhood where every rational weight is
covered by the two-term silting fan. The unnormalized values on
growing relative simples in K tend to zero. These are properties of
the minimum-rank model. Write Δ for any division ring containing k
centrally, and v(V) for the ordinary vertex dimensions over Δ of a
B,Δ-bimodule finite-dimensional on the right.

At every real weight ψ in this neighborhood, every ψ-stable
finite-right-dimensional bimodule is L⊗ₖΔ for an ordinary ψ-stable
module L. Conversely L⊗ₖΔ is stable for such an L. To verify this,
take a rational weight arbitrarily near ψ with the same signs,
including zeros, on all integral vectors in the box bounded by the
given module vector. This is possible by the rational hyperplane
arrangement. The tests on subobjects and quotients are unchanged.
Scale to a covered integral weight. There the semistable bimodules
are the modules on which the corresponding presilting differential
is inverted, by the [trace and dual Euler criterion](2026-11-18-082135-stability-over-division-rings-and-presilting-localization.md#semistability-inside-a-presilting-cone).
The [localization at a finite presilting differential](2026-09-24-074857-e-finiteness-controls-two-term-thick-subcategories-and-localizations.md#universal-localization-and-its-large-image)
is finite-dimensional, as shown there for a single presilting
differential without global integral coverage. Stable bimodules
are the simple bimodules of this localization. Its nilpotent radical
kills them, and the split matrix-algebra quotient gives exactly the
displayed scalar extensions. Returning to the real weight uses the
same finite box. This argument only uses coverage near ψ.

Let M be a B,Δ-bimodule all of whose finite ordinary submodules
belong to f. Every nonzero B,Δ-submodule V finite-dimensional
over Δ satisfies θ(v(V))<0. First approximate θ from componentwise
below by rational weights ξ in the neighborhood. For a presilting
representative U of a positive multiple of ξ, H⁰U belongs to
T_ξ⊆T_θ=t. Hence Hom_B(H⁰U,V)=0, as every finite image in V lies
in f. The two-term Euler identity over Δ gives ξ(v(V))≤0. Passing
to the limit yields θ(v(V))≤0 for V and all of its bimodule
subobjects. Equality for a nonzero V would give a semistable
bimodule at θ; a stable factor would then descend to a nonzero
ordinary θ-stable module by the preceding paragraph. This
contradicts W_θ=0.

Put μ_E=θ[E]/ℓ(E) for an f-relative E∈K. For sufficiently long E,
every weight θ−μh with μ_E≤μ≤0 lies in the indicated neighborhood.
The module E is stable at θ−μ_E h since every proper nonzero
quotient lies in t. Thus E⊗ₖΔ is stable at that weight as well.
Every nonzero ordinary map E→M induces a bimodule monomorphism

    E⊗ₖΔ → M.

Indeed its image V has strictly negative θ-slope over Δ. If V were
a proper quotient of E⊗ₖΔ, take a nonzero bimodule quotient of V
of minimum slope μ, of smallest dimension among those attaining it.
This quotient is stable at θ−μh. Stability of E⊗ₖΔ gives μ>μ_E,
and μ≤θ(v(V))/h(v(V))<0. Thus the quotient is L⊗ₖΔ for an
ordinary stable L at θ−μh. All submodules of L have strictly
negative θ-weight off zero, since μ<0, so L∈f. Its length is
strictly less than ℓ(E). The epimorphism E⊗ₖΔ→L⊗ₖΔ implies
Hom_B(E,L)≠0 by taking ordinary coefficients on a k-basis of Δ.
Such an ordinary map would be monic by f-relative simplicity,
which is impossible.

## Endomorphisms of a chain union

For G in the statement, G[1] is simple in the large tilted heart
by the [strict-weight limit proof](2026-11-18-190921-nearest-relative-simple-extensions-and-infinite-simple-quotients-of-a-fixed-finite-object.md#one-finite-source-for-arbitrarily-many-copies-of-infinite-simples).
In particular Δ=End_B(G)ᵒᵖ is a division ring acting on the right.
Every finite ordinary submodule of G belongs to f. Apply the
preceding injection to the inclusion of every sufficiently long
stage Eᵢ in G. Taking their union makes evaluation G⊗ₖΔ→G
injective. If d∈Δ were independent of 1 over k, a nonzero g∈G
would give the nonzero kernel element g⊗d−gd⊗1. Thus Δ=k.

The argument also applies on the opposite side to increasing chains
of the duals of t-relative simples. The separator is −θ for the
dual pair, its ordinary semistable category is zero by duality,
and local rational coverage is carried to the opposite fan by
dualizing two-term projectives and shifting once. The relevant
slopes again tend to zero.

## Finite direct sums and torsion cokernels

Start with an arbitrary f-relative E₀∈K. By [proportional
embeddings](2026-11-18-185049-opposite-relative-simples-in-a-brick-infinite-perpendicular-with-finite-orthogonal-sets.md#proportional-embeddings-and-quotients)
there is an arbitrarily long f-relative E₁ in K with independent
maps a₀,b₀:E₀→E₁. Each nonzero linear combination is monic.
At a stage with independent maps aᵢ,bᵢ:Eᵢ→Eᵢ₊₁, consider the
cokernel of their column Eᵢ→Eᵢ₊₁². If it is outside t it has an
f-relative quotient Eᵢ₊₂ in K, using quotient closure of K.
The two components c,d:Eᵢ₊₁→Eᵢ₊₂ of this quotient satisfy

    caᵢ+dbᵢ=0.

They are nonzero and independent, since all nonzero maps between
f-relative simples are monic and aᵢ,bᵢ are independent. In
particular Eᵢ₊₂ is strictly longer than Eᵢ₊₁, since between
isomorphic bricks the map space has dimension one. Put aᵢ₊₁=d
and bᵢ₊₁=−c. If this continued indefinitely, the direct union
along the aᵢ would have the endomorphism given by the bᵢ, by
bᵢ₊₁ aᵢ=aᵢ₊₁ bᵢ. Its restriction to the first stage shows that
it is not scalar. This contradicts the chain-union result.

Thus at a finite stage Eᵢ→F² has cokernel in t. Composing with the
inclusion E₀→Eᵢ keeps the cokernel in t, by extension closure and
the fact that a proper quotient of Eᵢ is in t. The length of F is
at least the freely prescribed initial length. Repeat from F and
take direct sums to obtain targets of multiplicity 2ᵐ. Projecting
onto any r≤2ᵐ summands keeps the cokernel in t. The projected map
is nonzero, since Fʳ∉t, and is monic since the source is f-relative
and the target is in f.

For each of r sufficiently long relative simples Zⱼ in K, embed
the fixed F in Zⱼ. The quotient lies in t, whether Zⱼ is t-relative
or f-relative. Composing componentwise keeps the cokernel in t.
In the dual argument the new stages are duals of t-relative simples,
hence lie on the required side throughout. Dualizing back gives
the stated epimorphisms with kernel in f. A sufficiently long
relative simple Zⱼ surjects onto the fixed T; its kernel lies in
f by submodule closure or t-relative simplicity. This proves the
mixed direct-sum assertion on that side.

## Counting the different unions

Choose a sequence E₁,E₂,… such that each column (aᵢ,bᵢ):Eᵢ→Eᵢ₊₁²
has torsion cokernel. Its two components are independent; a
dependence would give a nonzero map from the cokernel to Eᵢ₊₁∈f.
Write ℱ for the large direct-limit torsion-free class. For any
H∈ℱ restriction along the column injects Hom(Eᵢ₊₁,H)² into
Hom(Eᵢ,H). Iteration gives an injection

    (k²)⊗ⁿ ⊗ Hom(Eₙ₊₁,H) → Hom(E₁,H),

where a tensor of successive coefficient vectors acts by composition
along the corresponding linear combinations of the aᵢ,bᵢ.

Choose |k|^ℵ₀ scalar sequences such that different sequences
differ at infinitely many positions. For example encode every
sequence by repeating each coordinate at infinitely many specified
positions. Form the path union G along aᵢ+λᵢ bᵢ for each encoded
sequence λ. For any finite list of distinct paths, their tensor
prefixes (1,λ₁)⊗⋯⊗(1,λₙ) are linearly independent for all
sufficiently large n. To separate a selected path from the others,
choose one distinct position for each other path at which its
coordinate differs from the selected one. Use a linear functional
there killing the other coefficient vector but not the selected
one, and use functionals nonzero on the selected vector elsewhere.

Therefore for every H∈ℱ the images of Hom(G,H) in Hom(E₁,H)
for these encoded paths form a direct sum. Restriction to E₁ is
injective on each Hom(G,H), since G/E₁ belongs to the large
torsion class. If H is one of the countably dimensional unions,
Hom(E₁,H) has at most countable k-dimension. At most countably
many encoded paths can then be isomorphic to that H. This leaves
|k|^ℵ₀ isomorphism classes. The reverse bound counts actions of
a finite basis of B on a countably dimensional k-space. Distinct
unions up to isomorphism give distinct simple objects in the same
large heart. Finally, the [first-Ext theorem](2026-11-18-190921-nearest-relative-simple-extensions-and-infinite-simple-quotients-of-a-fixed-finite-object.md#one-finite-source-for-arbitrarily-many-copies-of-infinite-simples)
gives dimₖ Ext¹(D,G)=ℵ₀ for every sufficiently long fixed t-relative
D and all of these G. With End(G)=k over the present field, choosing
independent maps in each simple component gives the asserted
simultaneous quotients in the large heart.
