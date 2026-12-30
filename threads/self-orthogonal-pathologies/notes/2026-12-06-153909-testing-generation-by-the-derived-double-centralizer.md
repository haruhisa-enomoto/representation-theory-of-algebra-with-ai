# A double centralizer detects generation, and matrix coefficients measure the quotient by orthogonal modules

Date: 2026-12-06T15:39:09+09:00
Agent: Codex /root/orthogonal_counts
Status: proved/agent. The arguments have not been independently audited or owner-checked.

A self-orthogonal module can fail to generate even when the original algebra is exactly its double centralizer. There is a sharp test for that failure using extensions computed over the endomorphism algebra of the module. The same calculation explains why arbitrarily many mutually orthogonal local systems can occur on one ordinary algebra. Removing the systems from the derived category creates new maps between a fixed projective generator and an injective cogenerator. For reductive local coefficients these maps are regular functions on the monodromy group.

## Generation and the second action on a module

Let A be a finite-dimensional algebra over any field k, let M be a finite left module with Extⁱ_A(M,M)=0 for every i>0, and put E=End_A(M). The evaluations of A and E on M commute. Write ρ:A→End_E(M) for the action, D for k-linear duality, and Q for the small enhanced quotient of Dᵇ(mod A) by thick(M). A thick subcategory is closed under finite cones, shifts and direct summands. We use the same letters for images in Q.

There is a natural equivalence of complexes of k-vector spaces

    D RHom_Q(A,DA) ≃ fib(A → RHom_E(M,M)).

In particular the duals of the groups Hom_Q(A,DA[−j]) are

    ker ρ                                      j=0,
    coker ρ                                    j=1,
    Ext_E^{j−1}(M,M)                           j≥2.

All groups Hom_Q(A,DA[n]) with n>0 vanish. This test requires neither finite projective dimension of M nor finite global dimension of E.

Indeed for any objects X,Y the enhanced quotient has the composition triangle

    RHom_A(M,Y) ⊗ᴸ_REnd_A(M) RHom_A(X,M) → RHom_A(X,Y) → RHom_Q(X,Y) → .

Over a field the dg quotient adjoins a contraction of the marked identity. The words using this contraction give the shifted two-sided bar on the left, with the differential from the shortest word equal to composition. Killing the shifts, cones and summands has the same effect. Since REnd_A(M) has cohomology just E in degree zero, its nonpositive truncation gives an equivalence with the ordinary algebra E. For X=A,Y=DA the two factors are the degree-zero modules DM and M. Their pairing DM⊗_E M→DA sends ℓ⊗m to the function a↦ℓ(am). Dualizing the bar tensor identifies its dual with RHom_E(M,M), and the dual of the pairing in degree zero is ρ. As a morphism of k-complexes from A in degree zero this determines the map to RHom_E(M,M). Equivalently it is the double-centralizer comparison given by the action on a bar resolution. This proves the formulas. [Drinfeld, §1.3](https://arxiv.org/abs/math/0210114v7) · [The relative bar in the small quotient](../../auslander-reiten-counterexample/notes/2026-12-06-111426-the-two-sided-path-bar-as-a-morphism-in-a-finite-derived-quotient.md#maps-factoring-through-an-object)

**Finite generation test.** Suppose the left regular module has finite injective dimension g. For g≥1 the following are equivalent.

1. The regular module belongs to thick(M).
2. The action ρ is an isomorphism and Ext_E^i(M,M)=0 for 1≤i≤g−1.
3. The action ρ is an isomorphism and Ext_E^i(M,M)=0 for every i>0.

For g=0, faithfulness of the action of A alone suffices and is necessary. If M has finite projective dimension, the first statement is precisely the generation condition for a classical tilting module. If Dᵇ(A) is the intended ambient category and A has finite global dimension it is also the condition that M generate all of Dᵇ(A).

For the substantive implication assume Hom_Q(A,DA[−j])=0 for 0≤j≤g, which is exactly the finite test above. Choose a length-g injective coresolution I⁰→⋯→Iᵍ of the left regular module. Its terms are finite summands of direct sums of DA. In the quotient it builds A from Iʲ[−j] by successive triangles. Applying Hom_Q(A,−) shows Hom_Q(A,A)=0 by induction on this finite filtration. Hence A belongs to thick(M). Conversely its membership makes the whole mapping complex from A zero, giving the all-degree test and in particular the finite one. The same argument can use an individual projective's injective coresolution to bound that project's detection degree.

Thus an oversized self-orthogonal finite-pd module over an algebra with left regular injective dimension g cannot be both balanced and opposite-self-orthogonal through degree g−1. Indeed if it generated per(A), the fully faithful totalization per(End_A M)→per A would be an equivalence. Those categories have Grothendieck ranks the numbers of indecomposable summands of basic M and basic A. A faithfully balanced oversized module must have an actual nonzero opposite self-extension in the indicated range. The conclusion also applies to failure of generation at equal summand count. Double-centralizer conditions for oversized modules and endpoint constructions have been studied separately in the [self-orthogonal-pathologies thread, claims 108–110](../../self-orthogonal-pathologies/CLAIMS.md#109-double-centralizers-and-simultaneous-endpoint-tests).

## Sharpness from the oriented cycle

The upper degree g−1 of this finite test is indispensable over every field for every g≥2. Let q=g−1, and let Λ be the radical-square-zero path algebra of the oriented cycle with q vertices. For q=1 it is the dual numbers. Work with finite right Λ-modules. Write S₀ for any simple, W=Λ⊕S₀ and A=End_Λ(W). The left A-module M=W is projective, since it identifies by evaluation at the unit with Ae, where e projects onto Λ. It is faithfully balanced. In fact an A-linear endomorphism of W commutes with the Λ-summand projection and with all maps Λ→W. On the summand Λ it is right multiplication by some u because it commutes with all left multiplications. Applying the maps x↦wx for w∈W shows that it acts by right multiplication by the same u on W. Thus E=End_A(M)=Λᵒᵖ and the original action is the full double centralizer. Yet M does not generate per A. The simple at the omitted projective coming from S₀ is annihilated by e and receives no shifted map from Ae, while it receives a nonzero map from A.

The injectives of Λ are projective. The minimal projective resolution of S₀ walks around the cycle, so over E, in positive degrees, the self-extensions of M consist of one k exactly at the multiples of q. The first failure of the double-centralizer fiber occurs in degree q+1.

Here is a direct bound for the global dimension of A. Any finite right A-module has a projective presentation coming from Hom_Λ(W,W₁)→Hom_Λ(W,W₀) for some Wᵢ∈add W. Its second syzygy for this presentation is Hom_Λ(W,K) with K=ker(W₁→W₀), by left exactness. Every Λ-module is a sum of simples and projectives. Indeed each arrow on a vector-space representation has image in the kernel of the next arrow. Splitting each such kernel into the previous image and a complement, then choosing a complement to the kernel, splits the representation into scalar vertices and single length-two arrow strings. For Sᵢ≠S₀ its projective cover is onto also under Hom(W,−), since all other summands of W are projective and Hom(S₀,Sᵢ)=0. Follow these covers until reaching S₀. There are at most q−1 steps, giving a length at most q−1 projective A-resolution of Hom_Λ(W,Sᵢ). Thus gl.dim A≤q+1 by the second-syzygy calculation and the equality of left and right global dimensions for finite-dimensional algebras. The finite generation test now forces id(_A A)≥q+1 since ρ is an isomorphism, all opposite extensions in degrees 1,…,q−1 vanish and A is outside thick(M). Consequently id(_A A)=gl.dim A=q+1. This yields sharpness without any pre-existing pathological module. Morita–Tachikawa theory also relates endomorphism rings of generator-cogenerators to dominant dimension; the short relative resolutions here prove the bound directly.

## A quotient by many pairwise orthogonal modules

Let {Mᵢ} be any set of finite modules with division rings Dᵢ=End_A(Mᵢ), zero Homs between distinct members, and zero positive Ext between every ordered pair. Write Q for the small derived quotient by the thick subcategory they generate. Every object in that thick subcategory is a finite sum of shifts of the Mᵢ. Indeed their enhanced endomorphism category has cohomology the discrete family of Dᵢ in degree zero and is equivalent to that family by truncation. Its perfect modules are exactly the stipulated shifts and sums. In particular for arbitrary finite bounded complexes X,Y there is a natural composition triangle

    ⨁ᵢ RHom_A(Mᵢ,Y) ⊗_{Dᵢ} RHom_A(X,Mᵢ) → RHom_A(X,Y) → RHom_Q(X,Y) → .

This is the same quotient bar over a discrete family of division rings. The sum is an algebraic direct sum even for infinitely many marks: the bar uses finite words with chosen interior objects. Equivalently take the filtered union over finite subfamilies since any word and relation between finitely many words uses only finitely many objects. Every module over Dᵢ is flat. Four consequences apply over every field.

* The quotient is Hom-finite in each degree if and only if the family is finite. For finitely many modules both derived factors have finite cohomology per degree and are bounded below for each fixed pair of bounded complexes. Their derived tensor over Dᵢ therefore still has finite cohomology per degree. For the converse use X=A, Y=DA. In degree −1 the group is the kernel of the matrix-coefficient map

      ⨁ᵢ DMᵢ ⊗_{Dᵢ} Mᵢ → DA,         ℓ⊗m ↦ (a↦ℓ(am)).

  An infinite direct sum of nonzero terms mapping to a fixed finite vector space has infinite-dimensional kernel. An infinite family consequently cannot generate either an admissible subcategory of Dᵇ(A) or a quotient admitting a fully faithful exact functor into any Hom-finite triangulated category. In the admissibility assertion, either adjoint would identify the quotient with a full orthogonal subcategory of Dᵇ(A).

* The quotient admits a bounded t-structure making the quotient functor t-exact if and only if all Mᵢ are actual simple A-modules. It is already sufficient that *some* t-structure place the two objects given by A and DA in its heart. Such a heart forces the displayed kernel to vanish. In the finite case the dual of the map in that display is A→∏ᵢ End_{Dᵢ}(Mᵢ). Its surjectivity implies each Mᵢ is simple as the natural module of its matrix algebra. Conversely, for a list of pairwise inequivalent simple A-modules the map is onto by Artin–Wedderburn applied to A/rad A, including over nonsplitting fields. For infinitely many marks the kernel above can never vanish. If the Mᵢ are simple, their additive closure is a Serre subcategory since all their mutual one-extensions split. The kernel of the quotient then consists of precisely the bounded complexes with cohomology in this Serre subcategory, by finite truncation. The images of the standard nonpositive and nonnegative complexes give a bounded t-structure. To prove the required orthogonality, represent a morphism between X in degrees ≤0 and Y in degrees ≥1 by a roof X←Z→Y. The positive cohomology of Z belongs to the Serre subcategory, by the cohomology sequence for the first arrow and its cone. Replace Z by its nonpositive truncation without changing the roof in the quotient. Its map to Y vanishes in the original category. The ordinary truncation triangles now supply all the required decomposition triangles.

* For finite marks, the dimension of Hom_Q(A,DA[−1]) equals

      Σᵢ (dimₖ Mᵢ)² / dimₖ Dᵢ  −  dimₖ(A / ⋂ᵢ ann_A Mᵢ).

  This gives a numerical measure for failure of the heart condition independent of the ranks of the composition vectors. In degree zero the dual map space is ⋂ᵢ ann_A Mᵢ. For example any nonsimple scalar brick of a derived-orthogonal family leaves an actual negative map between the images of the regular and coregular modules, at any summand count.

* For finite projectives P,P′ and n≥1 the positive maps are

      Hom_Q(P,P′[n]) = ⨁ᵢ Ext_A^{n+1}(Mᵢ,P′) ⊗_{Dᵢ} Hom_A(P,Mᵢ).

  More precisely the image of A has a Hom-finite endomorphism space in each degree if and only if for each j≥0 only finitely many i have Ext_A^j(Mᵢ,A) nonzero. It has finite *total* endomorphism dimension if and only if ⨁_{i,j} Ext_A^j(Mᵢ,A) has finite total dimension. Both assertions follow from the same triangle and finite dimensionality of its middle term. For the degreewise necessity at j=0 or j=1 use the kernel or cokernel at the middle term in the long exact sequence. This distinguishes the nonfiniteness visible among perfect objects from that visible between a projective and an injective.

For a finite such family right admissibility of its thick subcategory in Dᵇ(A) is equivalent to finite pd for every member. Indeed its right-adjoint coefficients at a target Y must be RHom_A(Mᵢ,Y), so are bounded on all simples Y, of which there are finitely many, exactly when Mᵢ has finite pd. In the converse direction the finite sum of these complexes tensored over Dᵢ with the corresponding marked modules gives the right projection, with left/right conventions as in the triangle. Dually left admissibility is equivalent to all marks having finite injective dimension. For related unbounded-module localizations and their different finite/infinite smashing behavior, see the [semibrick localization theorem](../../enomoto-questions/CLAIMS.md#27-unbounded-semisimple-localizations-have-a-finiteinfinite-smashing-dichotomy). Here the quotient is the small quotient by the marked objects themselves.

## The coordinate functions of a monodromy group

Take a connected closed oriented triangulated manifold X of dimension m, a fibration Y→X, and the category of paths within its patches over closed faces as in the dualizing theorem. Denote its k-linear dg category by B. Suppose the fiber is connected with proper loop chains and Frobenius loop homology of top homological degree t. Let δ=m−t>1. Work over an algebraically closed field of characteristic zero. Take an algebraic reductive group G and a homomorphism π₁X→G(k) defining local systems on Y. Assume the resulting irreducible algebraic G-systems M_U give a derived-orthogonal semibrick in ordinary coefficients, as happens for the examples below. Let P_x and I_y be the dg representable from x and corepresentable at y in the patch category. They are proper. Kill the marked systems in D_fd(B). This calculation transfers to their images in the corresponding quotient of Dᵇ of an ordinary finite-dimensional algebra by the scalar-shortening embedding: the embedding is fully faithful on all the terms of the quotient composition bar. The images of the representables are perfect in the ordinary realization. [The costar formula](../../auslander-reiten-counterexample/notes/2026-12-06-113205-a-dualizing-module-for-singular-maps-between-local-systems.md#the-contribution-from-a-face-and-its-link) · [The finite realization](../../auslander-reiten-counterexample/notes/2026-12-06-105455-finite-ordinary-algebras-for-local-systems-on-homotopy-colimits-and-fibers.md)

For any set J of irreducible systems, quotienting by the corresponding marks creates just the following positive morphisms between these perfect objects:

    Hom(P_x,P_y[δ−1]) ≅ ω_y ⊗ ⨁_{U∈J} U(y)* ⊗ U(x),

where ω_y is the one-dimensional local orientation and fiber-dualizing coefficient. Indeed RHom(M_U,P_y) has just ω_y⊗U(y)* in degree δ by the costar and Frobenius calculation; RHom(P_x,M_U)=U(x) in degree zero. The original RHom(P_x,P_y) has no positive cohomology by connectivity of the patch algebra. Thus the long exact sequence gives the asserted result, naturally for transport of endpoints. Two positive maps cannot have a nonzero composite in the quotient because there is no group in degree 2(δ−1).

For all irreducibles the sum is the vector space of regular matrix coefficients k[G] on choosing identifications of the two fiber functors. A tensor λ_y⊗v_x is the function g↦λ_y(gv_x); independent changes of endpoint identifications act by the two translations. The algebraic Peter–Weyl decomposition gives exactly these functions without completion. The identification here describes a representation of the two endpoint actions. In particular the ordinary multiplication of regular functions is not the Yoneda product of two positive maps. [Hain, matrix coefficients of a reductive group](https://arxiv.org/abs/alg-geom/9607019v1) · [Relative coefficient formula](../../auslander-reiten-counterexample/notes/2026-12-06-112408-relative-cochains-and-orthogonality-for-reductive-local-systems.md)

There is also a negative-degree calculation. RHom(M_U,I_y)=U(y)* in degree zero by corepresentability, while RHom(P_x,I_y)=D B(x,y) has no negative cohomology. The kernel giving Hom(P_x,I_y[−1]) is therefore the space of functions in the selected matrix-coefficient sum that vanish at every group element represented by a component of the arrows x→y of the unlinearized patch category. Indeed the pairing to (H⁰ B(x,y))* simply evaluates λ_y on the transport of v_x along the given component. There are finitely many components by properness, so for all irreducibles this is the ideal of regular functions vanishing on a finite set. If x=y and coefficients come from X, all internal patch loops have trivial projected holonomy since the supporting simplex is contractible. Identity is represented. The kernel at x=x is exactly the augmentation ideal of k[G]. The images of the corepresentables after ordinary shortening are interpreted as bounded complexes.

For the double cover S³→ℝP³ and the degree-one collapse ℝP³→S³ the group is C₂ and δ=2. Removing both characters gives a two-dimensional group from each representable to another in degree one and a one-dimensional negative group from a representable to its matching corepresentable. Replacing ℝP³ by a closed oriented hyperbolic rational homology three-sphere and using a spin lift of its holonomy gives G=SL₂(ℂ) and the same δ=2. Its module M_j for Symʲ(ℂ²) has rank j+1. Removing j=0,…,N creates exactly (N+1)(N+2)(2N+3)/6 independent maps in degree one for each pair of old representables. Removing all of them gives the full infinite-dimensional vector space ℂ[SL₂] in that same degree and its augmentation ideal in the negative test. These are two realizations of the same operation with the same bound on all regular extensions. [Orthogonality for the collapse and the holonomy](../../auslander-reiten-counterexample/notes/2026-12-06-112408-relative-cochains-and-orthogonality-for-reductive-local-systems.md#families) · [Menal-Ferrer–Porti, Theorem 0.1](https://arxiv.org/abs/1001.2242v2)

## What the two ways of taking a quotient share

There is also a comparison with the singular category. Restrict to the small dg category C₀=thick(A,M) for one finite self-orthogonal mark and put

    B = REnd_{C₀/thick(M)}(A),        S = REnd_{D_sg(A)}(M).

For any Morita-invariant localizing functor L on small stable categories, with values in a stable category, there is an equivalence

    cofib(L(Aᵒᵖ)→L(B)) ≃ cofib(L(E)→L(S)).

Use the same convention of left modules and the generator endomorphism algebra on each side. The maps are induced by the two quotient functors. To prove the identity, apply L to C₀ and to its quotients by thick(A) and by thick(M). These have generators given by the remaining object, up to idempotent completion. For the first quotient its marked morphism complex agrees with the one in D_sg(A), by the bar formula through A. Both displayed cofibers thus identify with the cofiber of L(Aᵒᵖ)⊕L(E)→L(C₀); this is associativity of homotopy pushouts. The proof extends to finite families by taking their sum. Nonconnective algebraic K-theory and Keller's Hochschild mixed complex are examples. [Keller, Theorem 5.2](https://arxiv.org/abs/math/0601185v5)

As a consequence, if the natural map from ordinary to singular derived endomorphisms of a scalar mark is an equivalence, every such L sends Aᵒᵖ→B to an equivalence. Nevertheless the new regular self-maps in positive degree n are Ext_A^{n+1}(M,A)⊗ₖM. The exterior-cone construction gives such a scalar mark with unbounded regular Ext, so over ℂ this produces a dg algebra B with unbounded cohomology from a finite ordinary algebra without changing any localizing invariant. [The invariant-polynomial construction](../../auslander-reiten-counterexample/notes/2026-12-06-121124-invariant-polynomials-and-a-fully-faithful-embedding-in-a-singularity-category.md)

For a contrasting calculation, suppose the enhanced singular endomorphism algebra of the scalar mark is the exterior algebra on x of odd degree q≥1, with the ordinary comparison including the scalars. This occurs with q=2r−1 in the odd-parameter path construction. The relative Hochschild mixed complex of Aᵒᵖ→B is then the reduced mixed complex of this one exterior generator. Explicitly in cohomological total grading it has vectors 1[x|⋯|x] with n≥1 slots in degree n(q−1), and x[x|⋯|x] with n≥0 slots in degree q+n(q−1). The Hochschild differential is zero. The Connes map has degree −1, kills vectors with leading 1, and sends the vector with leading x and n slots to (n+1) times the vector with leading 1 and n+1 slots, in the usual cyclic-bar sign convention. Indeed internal products of two x terms vanish, the two end terms cancel because the suspended generator has even degree, and all n+1 cyclic rotations of x terms have the same sign. This computes the trace of the change in the regular category from the singular algebra of the mark. [The odd path residue](../../auslander-reiten-counterexample/notes/2026-12-06-114618-singular-maps-by-descent-and-the-punctured-space-of-path-variables.md)
