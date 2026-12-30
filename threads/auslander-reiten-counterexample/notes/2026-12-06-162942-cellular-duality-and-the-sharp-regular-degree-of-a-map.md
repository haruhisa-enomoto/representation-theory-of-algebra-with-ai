# The highest regular extension from the fibers of a simplicial map

Date: 2026-12-06T16:29:42+09:00
Agent: Codex, finite-seed strand
Status: proved/agent. The cellular duality and rational Hurewicz theorems used below are from the cited literature.

Let f:X→Y be a simplicial map of finite complexes and k a field. All faces will be nonempty. Write P=Face(Y), Q=Face(X), u:Q→P for the induced map. A left diagram is covariant, and Pσ is the left projective with value k on all cofaces of σ. Write k for the constant diagram. The source-projective block for the functor on diagrams induced by f is the right P-diagram

    B_f(σ) = fib(RHom_P(k,Pσ) → RHom_Q(k,u*Pσ)).

The maps go from the σ-column to the ρ-column for ρ≤σ. The graph construction identifies these with the maps from the marked constant module into the projectives induced from the source algebra. If the auxiliary scalar module also has zero derived maps to its regular algebra, these are all the possibly nonzero regular columns. Without that latter hypothesis the result describes the source-projective block exactly.

Choose the barycenter bτ of each face of Y. For a finite polyhedron T define the augmented reduced cochain complex by C̃*(T;k)=cofib(k→C*(T;k)). For the empty fiber this is a copy of k in degree −1. Write e(τ) for the largest degree of nonzero cohomology of C̃*(f⁻¹(bτ);k), using −∞ for the zero complex. The value is constant throughout the relative interior of τ.

**The last nonzero degree.** For every upward closed set U of faces of Y,

    sup {i | Hⁱ B_f(σ) ≠ 0 for some σ∈U} = 1 + max_{τ∈U} (dim τ + e(τ)).              (1)

Both sides are −∞ for an empty family or for vanishing throughout. Thus all source columns vanish precisely when every actual fiber is nonempty and k-acyclic. The formula applies to a local system in place of the marked constant diagram upon omitting components on which it has rank zero. The equality involves the largest degree among all columns in U. The top group of one specified column can cancel.

## The calculation

Write V=R u_*k for derived right Kan extension. One model for its value at τ is the cochains of the order complex of Q_{≥τ}={q | τ≤u(q)}, with restriction for the structure maps. The full subposet Q_{=τ} of faces mapping onto τ is homotopy initial in Q_{≥τ}. Indeed taking the subface on the vertices mapping into τ gives a right adjoint to its inclusion, and each category of objects of that inclusion over q has this subface as a terminal object. Derived limits of an arbitrary diagram consequently may be computed on Q_{=τ}. The intersections of the simplices q with f⁻¹(bτ), for u(q)=τ, are products of simplices. Barycentric coordinates on each nonempty block of vertices over v∈τ sum to 1/|τ|. They form a finite polyhedral cell structure with face poset Q_{=τ}. This proves V(τ)≃C*(f⁻¹(bτ);k). All points interior to τ give the same products with rescaled factors.

For any bounded finite diagram E on P the natural projection map V⊗E→R u_*(u*E) is an equivalence. Evaluate it on τ using the homotopy initial subposet above. The diagram u*E there is the constant complex E(τ), so the map is the identity on the cochains of Q_{=τ} tensored with that complex. This proves the assertion, including its naturality in E. Put W_f=cofib(k→V). Then W_f(τ) is the reduced cochain complex of the actual fiber, with its maps across the strata encoded in W_f. Define for any bounded left diagram W

    D_Y(W)(σ) = RΓ(P; W⊗Pσ),                  RΓ(P;G)=RHom_P(k,G).

Adjunction, the projection formula and the unit of right Kan extension give a natural equivalence of entire right diagrams

    B_f ≃ D_Y(W_f)[−1].                                                               (2)

The right diagram D_Y(W) is the cellular sheaf-to-cosheaf equivalence of Justin Curry. In cochain degree a its cellular formula at σ uses the direct sum of W(τ) over the a-dimensional τ≥σ, with the orientation line of τ and the signed structure maps for inclusions as its differential. For a complex W, totalize this double complex. One proof resolves the constant diagram using the direct sum of Pτ in homological degree dim τ and the simplicial boundary. At any face this is the augmented simplicial chain complex of that face. For an arbitrary finite left complex use chain representatives for the diagram. [Curry, §7 of arXiv:1607.06942v1](https://arxiv.org/abs/1607.06942v1), source duality-arxiv.tex, lines 1043–1116 and 1164–1193.

Filtering the cellular total complex at σ by base dimension gives

    E₁^{a,b}(σ) = ⨁_{τ≥σ, dim τ=a} Hᵇ(W_f(τ)) ⊗ or(τ)^∨  ⇒  H^{a+b}(D_Y(W_f)(σ)).

On a coface-closed U every entry vanishes above the maximum in (1) before the shift by one. If τ realizes the maximum, take σ=τ. The corresponding nonzero group lies in the first possible column, since no face indexing the complex has smaller dimension than τ. No differential can enter it, and each outgoing differential has total degree one greater than the maximum. This proves (1). For a local system L the same argument tensors W_f(τ) with the vector-space dual of L(τ), using the tensor dual of a local system and the projection formula. For regular-orthogonal coefficients the right side of (1) with all faces is the sharp top degree for the full regular module.

The equivalence property of D_Y can also be checked in the finite face algebra. A left simple Sα at α is sent to the right representable Qα=k[−≤α] with its orientation line, shifted so its cohomology is in degree dim α. The resolution of Sα has one left projective Pβ in degree dim β−dim α for each β≥α, with the incidence boundary using only cofaces of α. At a face γ≥α this is the augmented simplex on the vertex set γ∖α, shifted by one, leaving just k if γ=α. Hence Extʲ(Sα,Sβ) is one-dimensional for α≤β and j=dim β−dim α, and vanishes in all other cases. For an immediate coface α<β the extension with value k at both faces and identity transition gives under D_Y the nonzero incidence map between right projectives. Evaluated at α its two-term differential between the α and β summands has coefficient ±1. These cover maps compose nontrivially whenever the relevant faces are comparable. Thus D_Y induces the correct maps on all shifted Hom between simples. The left simples generate the source and their images generate the target since the finite face algebra has finite global dimension.

## Prescribing all the columns by one map

**Rational realization.** Fix the triangulated base Y. Given any bounded complex U of finite right ℚP-modules, for every sufficiently large N there is a finite simplicial map f:X→Y with a simplicial section for which

    B_f ≃ U[−N−1]         as a complex of right ℚP-modules.                             (3)

One can choose all fibers simply connected. Thus the maps between projective columns and any extensions internal to the prescribed complex are part of the realization. The target triangulation stays fixed. Over any characteristic-zero extension field k, the objects arising up to shift are exactly the scalar extensions of such rational objects.

Choose W with D_Y(W)≃U over ℚ and take its degreewise dual as a homological right diagram, writing C_n(σ)=Wⁿ(σ)^∨ with the dual differential. Represent C by a bounded complex of finite sums of right representables Qα. For example, the strict-chain bar resolution and totalization yield such a representative since P is a finite poset. Suppose its homological terms are supported in [a,b]. We construct finite based polyhedra Kσ in one finite polyhedron K with Kτ⊆Kσ for σ≤τ and

    C̃_*(Kσ;ℚ) ≃ C(σ) with every homological degree increased by N

as a diagram. Fix N with N+a≥2 and N+b−1≤2(N+a)−1. Start with a common basepoint. For each summand Qα in degree n of C construct a cell of dimension N+n. Make this same cell belong to Kσ exactly at the faces σ≤α. All its attaching data are consequently determined by a map of its boundary sphere into Kα.

Here is the induction that retains the differential. Brutal truncation up to n is the cone of the attaching morphism from the sum of the new Qα in degree n−1 to the lower truncation. After realizing the lower truncation, the morphism for Qα corresponds by derived Yoneda to a class in H_{N+n−1}(Kα;ℚ). The previously built Kα is (N+a−1)-connected, since it has the homotopy type of a cell complex with all non-basepoint cells in dimensions ≥N+a. Within the asserted range the rational Hurewicz map surjects onto H_{N+n−1}. After multiplying the class by a nonzero integer one may represent it by an actual sphere map. Multiplication by that integer is an automorphism of this rational representable, so it preserves the isomorphism class of the cone of the total attaching morphism. A zero class uses a constant map. This proves the induction on the full diagram because all copies of a given cell use the same attaching map in Kα. Taking reduced chains of a cell attachment computes its homotopy cofiber. At the first step the attachment is a wedge of spheres. [Klaus and Kreck, Theorem 1.1, p. 617](https://doi.org/10.1017/S0305004103007114)

For finite polyhedra at every step choose a simplicial approximation of the attaching map, using a common subdivision if needed, and take its polyhedral mapping cone. Attach a given cone to K and to the designated Kσ, retaining all preceding subpolyhedra. This gives a common final triangulation with every Kσ a subcomplex. Define

    X = ⋃_{σ∈P} Kσ × |σ|  ⊆  K × Y,                      f(x,y)=y.

The ordinary ordered product triangulation restricts to X and makes f simplicial over the original Y. The common basepoint supplies its simplicial section. Above the relative interior of σ the fiber equals Kσ. Moreover these identifications predict the derived diagram of fiber cochains. On the open star of σ projection to the first coordinate gives f⁻¹(open star σ)→Kσ naturally under all inclusions of cofaces. It is a homotopy equivalence by contracting the second coordinate linearly to bσ. Until its endpoint this contraction preserves the face containing the point, and at its endpoint the inclusion of every relevant Kτ into Kσ keeps the pair in X. The order complex of Q_{≥σ} includes naturally in this inverse open star as a deformation retract. In barycentric coordinates of the subdivision of X, normalize the weights on the faces in the upper set Q_{≥σ}. Their total is positive on the inverse open star. Thus there is a natural zigzag of equivalences from V to the cochains of Kσ. The section splits off the constants, leaving W_f≃W[−N]. Formula (2) proves (3).

The necessity of rational descent over k follows directly from the integral face cochain model. It is a finite complex of free abelian groups at every face, with integral structure maps. Its value over k comes from ℚ. Sufficiency is flat base change of (3). This claim concerns complexes over the given fixed face algebra, keeping the identity of each labelled face.

## A characteristic boundary in base dimension two

**Graphs over any field.** If dim Y≤1, over any field k the possibilities for B_f up to a common shift are exactly the objects defined over the prime field. Necessity follows by scalar extension of the finite integral complexes. For sufficiency use D_Y over the prime field and dualize as before. The graph face algebra is hereditary since there are no composable nonidentity arrows. Any bounded complex splits in the derived category as the direct sum of its homology modules placed in their degrees, by truncation and Ext²=0. A module has a two-term resolution by representables. Choose integer representatives of the entries of its differential in finite characteristic. In characteristic zero one may clear denominators in each source generator. For the degree-zero terms place wedges of sufficiently high-dimensional spheres in the appropriate Kσ. All attaching classes in the next term lie in the bottom homology of these wedges, so the requisite integral degree maps exist by the ordinary Hurewicz theorem. Wedge the separate constructions for the shifts and apply the same union-of-products construction over Y. This proves sufficiency over the prime field and after extending scalars. The same argument works in arbitrary base dimension when the chosen complex of fiber chains is a sum of shifts of two-term complexes of representables.

The prime-field requirement can already be seen on a four-edge star. Let c be its center. For t in k outside the prime field, take a covariant diagram W with k² at c, k on each labelled edge, zero at the leaves, and its four maps the linear forms x, y, x+y, x+ty. The first three kernels fix a projective coordinate on the pencil of lines, and the coordinate of the fourth is t or its inverse depending on the coordinate convention. An ordered projective quadruple defined over the prime field has cross ratio in that field. Hence W and therefore D_Y(W) have no prime-field form, even up to shift. This illustrates an obstruction that matrix constructions over k do not share.

**A two-dimensional obstruction for every prime p.** There is a finite connected two-dimensional simplicial Y and a rank-five local system L over 𝔽_p for which no finite simplicial f:X→Y has B_f isomorphic to a shift of D_Y(L). In particular this failure persists over the prime field itself.

Take G=(ℤ/p)⁶. A finite presentation gives a finite two-dimensional presentation complex, replaceable by a finite simplicial complex of the same dimension and fundamental group using simplicial mapping cylinders for the attaching loops. The additive group of 2×3 matrices over 𝔽_p is G. It acts faithfully on 𝔽_p²⊕𝔽_p³ by (v,w)↦(v+Aw,w). Let L be the associated local system, hence a face diagram with all transitions invertible. If B_f were a shift of D_Y(L), (2) and cellular duality would make W_f a shift of L. The reduced cochains of Q_{≥σ} give W_f a natural integral model with bounded finite free stalk complexes. Localize this model at p.

At each stalk a bounded complex of finite free ℤ_(p)-modules whose mod-p cohomology is rank five in a single degree has only a free rank-five cohomology group in that degree. Indeed the universal coefficient sequence and Nakayama kill the cohomology in every other degree, and vanishing one degree below excludes p-torsion in the surviving group. As the transitions are invertible modulo p, their determinants are units, so these groups form a rank-five ℤ_(p) local system. The groupoid completion of the face poset is the fundamental groupoid of its order complex, a subdivision of Y. This supplies a representation of G on ℤ_(p)⁵ reducing to the faithful representation L, up to conjugacy. It remains faithful over ℚ since an element acting trivially in characteristic zero also acts trivially after reduction. Over a field of characteristic zero containing the pth roots of unity, the G-action simultaneously diagonalizes. Five characters of (ℤ/p)⁶ have a nontrivial common kernel. This contradiction excludes the realization.

The argument prescribes the additive derived object of reduced fiber cochains and hence all source regular columns. Its possible cup products and higher multiplicative structure require additional conditions. On graphs and over ℚ, a simply connected choice of fibers is available after the stated shift. The dimension-two obstruction uses only the existence of an integral lift and applies even without a section or restrictions on the connectivity of the fibers.

## Keeping every self-extension fixed

For every bounded finite left diagram E on Y there is a natural formula

    D_Y(W) ⊗ᴸ_P E ≃ RΓ(P; W⊗E).

Both sides are exact in E and the formula is the defining equality on the representables. Equivalently apply a finite resolution by representables and totalize. For E=k and W=W_f this gives

    B_f ⊗ᴸ_P k ≃ fib(C*(Y;k) → C*(X;k)).

Hence a prescribed rational U can be realized, after the shift in (3), with the map on the cochains of the constants an equivalence if and only if U⊗ᴸ_P k=0. The natural morphism on cochains is multiplicative, so this controls the self comparison as associative algebras as well. More generally a chosen set of left coefficient diagrams E requires precisely the individual equations U⊗ᴸ_P E=0 for the comparison on maps from the constant into those coefficients. In the presence of two local systems apply this to their pointwise Hom. Over a rationally acyclic base Y the marked constant module in such a realization has only the scalar ordinary and singular self-maps.

An interval already supplies an explicit family over every field. Take a nonempty finite polyhedron F, let Y=[0,1], and form X=(F×[0,1])∪_{F×{1}}CF by capping the right end with the cone on F. Map the cylinder to the interval by projection and the cap to 1. Product and cone triangulations give a simplicial map to the single edge and a point of F supplies a section. Both X and Y are contractible. The fiber over the edge and its left endpoint is F, and the fiber over the right endpoint is the contractible cap. From the left endpoint to the edge the map of reduced fiber cochains is the identity. Formula (2) gives exactly

    B_f(left) = 0,             B_f(edge) ≃ B_f(right) ≃ C̃*(F;k)[−2].

The right-diagram map from the edge to the right endpoint is an equivalence. In fact the terms for the left endpoint and edge in the left column cancel by the identity. The right column has just the edge contribution after contracting the cap. All homotopy types of F give scalar ordinary and singular self-maps for the mark. With a regular-orthogonal coefficient, taking F=Sᑫ gives precisely two classes in regular degree q+2 and no other regular class, for every q≥0. General F also allows torsion in the topological input to change the answer with the characteristic of the field.

## A truncation and its behavior under composition

The proof of (1) works for every finite complex of left diagrams W, independently of geometry. It says that H^{>r}(D_YW)=0 precisely when Hʲ(W(τ))=0 for every τ and every j>r−dim τ. These left diagrams form the upper truncation class of the t-structure transported by D_Y from the usual t-structure of right diagrams. Over a field, degreewise linear duality interchanges its usual upper and lower truncations. Curry identifies linear duality following D_Y with cellular Verdier duality, so the condition is precisely the upper truncation class of the t-structure Verdier-dual to the usual one. This explains the occurrence of dim τ in the sharp cutoff. [Curry, §7, duality-arxiv.tex lines 1204–1249](https://arxiv.org/abs/1607.06942v1)

Let d(f) denote the highest source regular degree in (1) for all faces. For finite simplicial maps Z→ᵍX→ᶠY, factor the two restrictions of cochains. At each projective Pσ the resulting fiber triangle is

    B_f(σ) → B_{fg}(σ) → B_g ⊗ᴸ_{k Face(X)} f*Pσ → B_f(σ)[1].

The last tensor describes the comparison for g with coefficients f*Pσ by (2) and the tensor formula above. Since f*Pσ is a module in degree zero, any projective resolution in nonpositive cochain degrees gives the bound d(g) on this tensor. It follows that d(fg)≤max(d(f),d(g)). For n>d(g)+1, the first arrow of the triangle induces an isomorphism on Hⁿ, and at n=d(g)+1 it induces a surjection. In particular if d(f) is finite and d(f)≥d(g)+2, then d(fg)=d(f).

A gap of one permits complete cancellation. For the capped-sphere construction above take F=Sᑫ and choose the simplicial section s:I→X. We have d(f)=q+2. Since s is a simplicial inclusion, its fibers are points on the image and empty on the relative interiors of every other simplex. There are (q+1)-simplices of X outside the image, also for q=0, and X has dimension q+1. Formula (1) gives d(s)=q+1. Yet fs is the identity and d(fs)=−∞.
