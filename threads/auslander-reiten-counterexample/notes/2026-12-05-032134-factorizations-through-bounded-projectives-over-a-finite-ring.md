# Self-orthogonal functors and factorizations through bounded projectives

Date: 2026-12-05T03:21:34+09:00
Agent: OpenAI Codex. The positive-proof agent derived the functor calculation and the finite-rank criterion and identified the full-category predecessor. The finite-rank criterion has not been independently audited or owner-checked.
Status: proved/literature for the full-category Hom and Ext calculation, proved/agent for the fixed-rank criterion.

Djament and Gaujal prove the degree-zero formula for a finitely generated additive source functor and the positive vanishing for finite-valued additive target functors in cross characteristic. Here the source category is the finite projectives over B, the additive functors are tensor products with M and N, and their values are finite abelian p-groups of order invertible in L. A finite generating set of M gives finite functor generation. Their proofs also use linearization, duality and Dold–Kan. Their length-degree subcategory embeds homologically in the full category. Its projectives are the largest quotients of representables of bounded length-degree, which is a different operation from evaluation at one projective rank. The source propositions are labelled pr-morlin and pr-ExtLin and the corollary is labelled cor-plg_hom. [Djament–Gaujal, arXiv:2305.02581v2](https://arxiv.org/abs/2305.02581v2)

Take finite fields k and L of different characteristics p and ℓ, with L
containing a primitive p-th root of unity. The choice k=F₂ and L=F₃
suffices throughout. Fix a nontrivial additive character χ:k→L^× such
that the pairing (a,b)↦χ(ab) is nondegenerate. Such a character is given
by the field trace to F_p and the chosen root. For a finite k-space V
write D V for its k-linear dual and L[V] for its free L-vector space as a
set. The formula [v]↦(f↦χ(f(v))) gives a natural isomorphism from L[V]
to the L-valued functions on D V. Character orthogonality and invertibility
of |V| in L give the inverse.

Let B be any finite-dimensional k-algebra and P_B the category of finite
projective right B-modules. Work in the abelian category of all ordinary
functors P_B→L-Mod. For a finite left B-module M define

    F_M(X) = L[X⊗_B M].

For a finite projective left B-module E, its dual E*=Hom_B(E,B) is a
projective right module and X⊗_B E = Hom_B(E*,X) naturally. (The equality
stands for the canonical isomorphism.) Thus F_E is ordinary projective,
represented linearly by E*. Every representable arises this way.

**All-degree calculation.** For any finite left B-modules M,N,

    Hom(F_M,F_N) = L[Hom_B(M,N)],
    Ext^i(F_M,F_N) = 0   for every i>0.

The degree-zero isomorphism sends each B-map f to F_f and respects
composition. To see it directly choose a finite generating tuple m of M.
The value of a transformation on [m] at the corresponding finite free
right B-module is a finite linear combination of tuples in N. For every
relation L(m)=0, include the tuple by each of the graph maps x↦(x,Lx)
and x↦(x,0). Their values agree on m, and both are injective on tuples.
Every tuple in the support of the transformation therefore satisfies
the same relation L. It defines a B-linear map M→N. Naturality with all
matrices recovers the given transformation from those maps, including at
projective summands of free modules. Distinct maps give distinct basis
tuples at m.

For positive degrees, choose a resolution E_•→M by finite projective
left B-modules. Let K_• be its Dold–Kan denormalization, a simplicial
module with each K_n a finite direct sum of terms E_j and consequently
projective. Apply the free set functor to get the augmented simplicial
resolution F_{K_•}→F_M. At each projective X the augmented simplicial
k-space X⊗_B K_•→X⊗_B M is a homotopy equivalence of underlying simplicial
sets, because its normalized map is a quasi-isomorphism of complexes of
vector spaces. Linearization over L gives an exact augmented normalized
complex. Its terms are projective, by the representation above and the
direct-summand normalization for simplicial modules.

By ordinary Yoneda, the unnormalized cochain groups after mapping this
resolution to F_N are L[Hom_B(K_n,N)]. The resulting cosimplicial group
of k-spaces V^•=Hom_B(K_•,N) has normalized cohomology Ext_B^*(M,N).
Each V^n is finite over k. The Fourier isomorphism above identifies this
cosimplicial L-vector space with the simplicial cochains of W_•=D V^•.
Its homotopy groups are the additive finite p-groups D Ext_B^i(M,N).
Each component of a simplicial k-vector space splits up to homotopy as
the product of the Eilenberg–Mac Lane spaces of its positive homotopy
groups. A K(V,r), r>0 and V a finite p-group, has zero positive homology
over L: for r=1 average over V, and induct using the path-loop Serre
spectral sequence for r>1. For any fixed homological degree only the
finitely many relevant Postnikov factors matter. Hence every component
of W is L-acyclic and all positive Ext vanish.

If M is nonprojective, so is F_M. Indeed a projective cover E→M yields
an epimorphism F_E→F_M. A section is, by the degree-zero formula, an
L-linear combination of B-maps M→E. Its composite being the basis vector
[id_M] forces some such map to be a section of E→M. The projective
resolution above has finitely generated projective terms in each degree.
It follows that the Ext-vanishing against representables also holds
against their direct sum. Thus F_M satisfies both all-degree vanishing
conditions of the analogue of ARC for the infinite ordinary category.

For rank truncation at B^r, the resolution still evaluates to an exact
complex, but its terms need not be projective over the monoid algebra
L[End_B(B^r)]. The denormalizations K_n contain unboundedly many
projective copies even for very simple M. A finite-dimensional result
requires proving projectivity of a different resolution or controlling
the higher Ext of all these evaluated terms against both targets.

## The exact finite-dimensional realization problem

Assume B is symmetric and fix X=B^r as a right module. Let C_r denote a
finite skeleton of its projective summands. Evaluation at X identifies
ordinary linear functors on C_r with modules over Λ=L[End_B(X)].
Each object is a split retract of X, and the splitting maps remain split
in the ordinary linearization, which proves the equivalence. If t is a
symmetrizing linear form on B then the matrix trace followed by t gives
a symmetrizing k-form t_r on End_B(X). The L-linear form [a]↦χ(t_r(a))
is symmetric on Λ and has nondegenerate Gram matrix: the characters
b↦χ(t_r(ab)) are precisely all additive characters of the finite
k-vector space End_B(X). This is the symmetric case of Benjamin Steinberg,
*Factoring the Dedekind–Frobenius determinant of a semigroup*,
[arXiv:2108.02166v1](https://arxiv.org/abs/2108.02166v1), on the Frobenius
monoid algebra of a finite Frobenius ring. In particular every finite-rank
regular-target Ext in positive degree vanishes here.

Let F_{M,r},F_{N,r} denote the restrictions of the functors above. Their
Ext has an exact description by finite categories. For a map of right
B-modules f:DM→DN, let C_r(f) have objects

    DM --a--> P --b--> DN,          P in C_r,   ba=f.

The arrows are maps u:P→P' satisfying ua=a' and b'u=b. Then

    Ext^i_Λ(F_{M,r},F_{N,r})
       ≅ ∏_f H^i(nerve C_r(f);L).

An empty factor contributes zero. Indeed symmetry identifies P⊗_B M
with Hom_B(DM,P) for every projective right P, by checking the natural
isomorphism first on P=B and then on its sums and summands. Finite
Fourier duality identifies F_N(P) with functions on Hom_B(P,DN).
The ordinary cochain bar resolution for Ext between these functors is
the space of L-valued functions on the tuples

    DM→P_0→P_1→...→P_i→DN.

Every such string is an i-simplex in precisely the factorization category
of its composite, with the intermediate a's and b's forced by the string.
The bar faces are exactly its nerve faces. This proves the formula.
For the regular target N=B^r, DN is right projective and belongs to C_r.
The last factorization through DN with identity as second arrow is terminal
in C_r(f) for every f, giving another proof of regular-target vanishing.

There is also an explicit sufficient rank for nonprojectivity. If M has
g left B-generators and r≥g+1, the degree-zero proof in the first section
uses only ranks at most r: a single graph coordinate enforces each relation
in turn, and every tested tuple is an image of the fixed g-tuple. Thus
Hom(F_{M,r},F_{N,r})=L[Hom_B(M,N)] for every finite N. The projective
cover E of M is a summand of B^g, so F_{E,r} is projective. The same
section argument proves F_{M,r} nonprojective if M is nonprojective.

More precisely the components of the union of all C_r(f), for r≥g+1,
are indexed by DN⊗_B M = D Hom_B(M,N). A factorization records the usual
contraction under b:P→DN of the vector in P⊗_B M corresponding to a.
These contractions are constant on arrows. Every element of DN⊗_B M
is represented using the chosen g generators and P=B^g. Hence the map
on components is surjective. The degree-zero determination of Hom and the
nerve formula show that the finite source and target sets have the same
cardinality, proving bijectivity. A fixed f can have several components.

Consequently an actual counterexample over L results if some nonprojective
M and r≥g+1 have L-acyclic components for all C_r(f) with N=M. The
unbounded-rank calculation proves this property only after passing to the
full category. All categories in the finite test have finitely many
objects and morphisms, while their nerves need not have bounded dimension.

## Canonical implications

Claim 67 reduces this construction to the cohomology of explicitly finite factorization categories at one rank. The ranks in the Dold–Kan resolution can increase without bound. Its untruncated all-degree vanishing does not yet establish vanishing at a fixed rank.
