# A single flag and the extension groups of three-manifold local systems

Date: 2026-12-05T13:04:39+09:00
Agent: Codex, semibrick construction agent
Status: proved/agent, without independent audit or owner check

## The geometric construction

Let X be a connected closed oriented triangulated three-manifold. Fix a flag of simplices v⊂e⊂f⊂t, one vertex, edge, face and tetrahedron. A single ordinary finite-dimensional algebra A(X) will work for all regular covers of X that are rational homology spheres, provided that any two covers under consideration are dominated by another such cover. For example take a nested tower. The algebra and its multiplication depend only on X and the chosen flag.

If the regular covers Xᵢ→X form an infinite tower of strictly increasing degrees, the result is an infinite self-orthogonal semibrick over ℚ and over ℂ. Its members are the local systems from the simple representations of the finite deck groups. More precisely, the exact functor from the union of their semisimple representation categories to mod A(X) preserves Hom and all positive Ext. The algebra is defined over ℚ. We use left modules here, so the right-module version in FRONTIERS uses the opposite algebra.

Such towers exist. The Calegari–Dunfield congruence covers are regular over a single orientable closed three-manifold and have unbounded degree. Boston–Ellenberg proved unconditionally that all the manifolds in that tower are rational homology three-spheres. In the Calegari–Dunfield source `main_a.tex` lines 370–385 give regularity of every composite, and lines 688–712, 743–753 explain the normal congruence subgroups and the passage from the initial orbifold to a manifold. The Boston–Ellenberg source `main_a.tex` lines 271–285, 317–343 give their criterion and its application to that tower. [Calegari–Dunfield, arXiv:math/0508271v4](https://arxiv.org/abs/math/0508271v4). [Boston–Ellenberg, arXiv:0902.4567v1](https://arxiv.org/abs/0902.4567v1).

### The ordinary multiplication

Let P be the poset of nonempty simplices of the chosen triangulation. Its incidence algebra B has basis [a,b] for a⊆b and multiplication [b,c][a,b]=[a,c], with incompatible products zero. For each original vertex w use the projective T_w=Be_w. It has one basis vector (s,w) for every simplex s containing w. The path [a,b] carries (a,w) to (b,w) whenever w∈a. Set T=⊕T_w and I=Endₖ(T). The action ρ:B→I is injective. In each source-target corner a⊆b an original vertex of a detects the path. Distinct corners have disjoint matrix entries.

Give I its B-bimodule structure by ρ, and write J=I/ρ(B) as a bimodule. In I let E take (e,v) to (t,v), killing the other basis vectors. Define the relative normalized two-cochain β by

    β([f,t],[e,f])=E

and zero on every other composable pair of strict incidences. Extend over the diagonal algebra of P. The Hochschild coboundary δβ has just one nonzero value, namely

    (δβ)([f,t],[e,f],[v,e])=−ρ([v,t]).

Indeed no strict incidence starts at t. Neither [e,f] nor [f,t] factors as a product of two strict incidences. Right multiplication of E by an incidence into e is zero except for [v,e], and Eρ([v,e])=ρ([v,t]) since v is itself the source. Thus δβ lands in ρ(B). The quotient α of β in J is a cocycle. Its nonzero value is genuine: ρ([e,t]) has a matrix entry for each of the two vertices of e, whereas E uses one of them.

Give B′=B⊕J multiplication

    (a,j)(b,l)=(ab, a·l+j·b+α(a,b)).

The cocycle identity is associativity, and J²=0. This gives a one-flag recipe without solving a linear system. Finally take the ordinary algebra

    A(X) = [ B′     T ]
           [ DT     k ].

The old corner acts on T and DT through B. A product T⊗DT→B′ sends its rank-one operator into J by the quotient I→J. The reverse pairing DT⊗T→k is zero. The Morita context identities follow from J acting trivially on T and DT. The marked module for a local system U has its given B-diagram on P, zero at the additional vertex and zero J-action. An ordinary map between marked modules is an intertwiner of their monodromies.

### Why a cover supplies all the coefficients at once

Two deck-group representations U,V in the directed union come from some common quotient H, with regular cover p:Y→X. Write D=Homₖ(U,V) with action by conjugation. On Y the local system D becomes constant. The cochain complex on X is the H-invariant subcomplex upstairs. A finite group over a characteristic-zero field has exact invariants, hence

    Hʳ(X;D) = (Hʳ(Y;k)⊗D)^H.

The cover is a connected oriented rational homology three-sphere, and deck transformations preserve the pulled-back orientation. Only degrees zero and three occur, both equal to D^H=Hom_H(U,V). Cupping with an orientation class ω on X identifies the two copies: its pullback is deg(p) times the normalized orientation class of Y. This scalar is nonzero in characteristic zero. This calculation applies to all objects of all the deck-group categories and to nonsplit endomorphism division algebras.

For locally constant B-diagrams U,V, the relative bar resolution over the vertex algebra k^P identifies Ext_Bʳ(U,V) with Hʳ(X;D). In degree r its cochains are one copy of Hom(U_{a₀},V_{aᵣ}) for each strict chain a₀<⋯<aᵣ. Transport identifies this with the usual simplicial local-coefficient complex on the barycentric subdivision. A relative Hochschild r-cochain of B whose value on every flag is a scalar times its composite acts on these complexes by simplicial cup product with that scalar cochain. Explicitly the characteristic cochain on an r-chain is the scalar times the transport of U along the chain. Precomposing a flat map U→V gives the same description with coefficients D. By the displayed δβ calculation the associated class η∈HH³(B,B) is supported on the single maximal flag v<e<f<t with value −1. It pairs ±1 with the oriented fundamental cycle, so it is a generator of H³(X;k). This proves that η_U identifies Hom_B(U,V) and Ext_B³(U,V), up to an invertible common sign convention.

### Why the ordinary algebra removes exactly that class

Let q be the new scalar idempotent. In the derived quotient by q, the old corner of A(X) has the dg model

    Q = [ I → B′ ],     I in degree −1,

with d equal to projection onto J followed by inclusion. Indeed adjoining h with |h|=−1 and dh=q gives negative corner words T hʳ DT. Products of two such words vanish by the zero reverse pairing. The pairs h²ˢ, h²ˢ⁺¹ for s≥1 contract. Its cohomology is H⁰Q=B and H⁻¹Q=Bε. Restriction from the derived quotient is fully faithful on its image in D(A), which contains the inflated marked modules because they vanish at q. See Braun–Chuang–Lazarev, `source/localisation.tex` lines 1497–1577 for the idempotent quotient and explicit dg model. [Derived localisation of algebras and modules, arXiv:1505.01146v3](https://arxiv.org/abs/1505.01146v3).

The first higher multiplication on the cohomology of Q records how the chosen binary lift of B-multiplication fails to be associative. The failure is δβ=ρ(η), so in a minimal model m₃(b₁,b₂,b₃)=η(b₁,b₂,b₃)ε, up to sign. Degree excludes every further higher operation and every triple product with an ε input. In the bar calculation for two marked modules filter by number of ε's. Before m₃ the square-zero factor contributes the polynomial variable u of degree two. Inserting m₃ in the cochain u, which takes bε to the action of b, gives η_U. The differential is a derivation on a self-Hom algebra and acts through the source self-Hom on a mixed pair. Its value on f·uʳ for degree-zero f is r(fη_U)uʳ⁻¹. Seed cohomology occurs only in degrees zero and three; the classes from degree three have no further outgoing component. Thus the nonconstant columns cancel by the calculation

    d(uʳ)=rωuʳ⁻¹,       d(ωuʳ)=0.

The filtration is finite in each total degree. Only D^H in degree zero remains. This is the ordinary-algebra degree-three transfer already present in the crossed-extension proof, with a different input and the explicit one-flag cocycle. [Crossed-extension calculation, Sections 2–4](../../enomoto-questions/notes/2026-10-11-164622-eno004-nonsplit-third-ext-cancellation.md).

### A proof directly in the ordinary bar resolution

The same degree-three argument can be made without derived quotients, minimal A∞ models, or a citation to their theory. Use the normalized ordinary bar resolution of A relative to its split diagonal algebra S⊕kq, with S=k^P. Its words for Hom from one marked module to another have old endpoints. Each internal q is isolated because q rad(A) q=0. Group the two arrows at such a visit into one letter T⊗DT=I, and count every ordinary old radical letter in B′ singly. If the resulting word has length l and j letters of type I, its ordinary bar degree is l+j. Filter cochains decreasingly by this shortened length l. The ordinary coboundary preserves l or raises it by one. The length-preserving part combines the T and DT of one visit to their product I→J⊂B′. Combining two old letters or an old letter with the outside of a visit gives the next differential. The product at the meeting of two visits is zero because DT·T=0. The module actions at the endpoints obey the same rule.

Over the semisimple diagonal S, the cohomology of tensor words for the first differential is obtained by taking the cohomology of each letter. This leaves old letters rad(B) in internal degree zero and a copy Bε in internal degree −1, where ε²=0. The induced next differential is the ordinary graded bar coboundary of B⊗k[ε]/(ε²). Thus the second page, with its total grading, is Ext_B*(U,V)⊗k[u], |u|=2. The formula follows also by tensoring a B-projective resolution with the elementary free resolution by repeated multiplication by ε. On a self-Hom algebra u is central. The page is multiplicative by the usual composition cup product. Deconcatenation at a visit to q contributes nothing to a product of marked cochains since the marked modules have zero q-space.

The differential on u can be computed by **one ordinary two-cochain**. Choose an S-bimodule linear section s:J→I of the quotient p:I→J and let r:I→B be the retraction determined by i − s(p(i)) = ρ(r(i)). Denote the projection B′→B by π and put l(a,j)=s(j). On two old elements a′,b′ define φ with values B by

    ρ φ(a′,b′) = β(πa′,πb′) + (δl)(a′,b′).

The right side lies in ρ(B), since pβ=α and the J-coordinate projection B′→J has Hochschild coboundary −π*α. It follows at once that δφ=π*η on three old elements. Two particular mixed identities, writing di for (0,p(i)), are

    φ(di,b′)=r(i·b′)−r(i)π(b′),
    φ(a′,di)=r(a′·i)−π(a′)r(i).

For instance the first follows from ρφ(di,b′)=s(p(i))π(b′)−s(p(i)π(b′)). Now let Γ be the normalized ordinary bar two-cochain of A with values in the inflated B-bimodule B. On two old letters use φ. On a q-visit, use Γ(t,λ)=r(t⊗λ) for t∈T, λ∈DT. Use zero on the other corners. Its ordinary Hochschild coboundary is exactly π*η on three old letters and zero elsewhere. Indeed for (t,λ,b′) it equals −φ(di,b′)+r(i·b′)−r(i)π(b′), where i=t⊗λ. The other possible q-visit gives the second mixed identity. Inputs with a new endpoint give zero.

The shortest-length component of Γ is the length-one cochain r on I. On its cohomology ker(I→J)=ρ(B), it takes bε to b. After applying the action on U it therefore represents u. Its only remaining coboundary has length three, the ordinary representative of η_U. By the definition of the spectral sequence this proves d₂(u)=η_U (up to a global sign if all bar conventions are reversed). An actual intertwiner U→V is already a permanent cocycle. Multiplicativity gives d₂(fuʳ)=r fη_Uuʳ⁻¹. The previous homology-sphere cohomology calculation proves that the third page consists of Hom(U,V) in degree zero. Since 0≤l≤l+j in every fixed total degree, the filtration is finite and computes ordinary Ext. This proof uses only ordinary normalized bar resolutions, elementary finite filtered complexes, and the usual tensor-product resolution. It applies unchanged to the rank-one Lie model whenever the cochain β lifting η has been specified.

### The criterion for any three-manifold and any semibrick of local systems

The ordinary bar calculation gives more than the tower assertion. For any finite local systems U,V on any connected closed oriented three-manifold X, write D=Homₖ(U,V) and let ι:H⁰(X;D)→H³(X;D) be cup product with ω. On the second page each Hᵖ(X;D)uʳ has total degree p+2r and shortened length p+r. The above d₂ sends H⁰uʳ to H³uʳ⁻¹ by rι and vanishes for p>0. Indeed d₂(xuʳ)=±rxη_Uuʳ⁻¹ for all x, by cup-product compatibility. A later dₛ sends old cohomological degree p to p+2s−1, which exceeds three for s≥3. Thus the only possible extra pieces in positive even degrees are ker(ι), and the only possible extra pieces in odd degrees at least three are coker(ι). In degree one the answer is H¹.

Poincaré duality identifies H³(X;D) with the dual of Hom(U←V). Under this identification ι sends f to the functional g↦Tr(gf), up to the orientation scale. When U,V are semisimple, this pairing is nondegenerate: for any nonzero intertwiner f, choose an equivariant inverse on its image using complements, so gf is a projection of positive rank. Its trace is nonzero in characteristic zero; exchanging U and V treats the other kernel. The same argument applies to any ordered pair in a semibrick even when its members are not simple as local systems: off the diagonal both Hom spaces are zero, and on the diagonal a nonzero f in the division endomorphism ring can be paired with its inverse. Consequently for any such pair and r≥0 one obtains

    Ext_A^{2r+1}(U,V) ≅ H¹(X;Hom(U,V)),
    Ext_A^{2r+2}(U,V) ≅ H²(X;Hom(U,V)) ≅ Dₖ H¹(X;Hom(V,U)).

In each displayed degree there is a single surviving piece, so even the vector-space identifications require no choice of splitting. In particular EVERY semibrick of local systems with first cohomology zero for each ordered pair yields a self-orthogonal semibrick in mod A(X), irrespective of its monodromy image. No hypothesis of simple connectivity or asphericity on X is needed for the cellular proof.

For a finite regular cover p:Y→X this gives an equivalence: **all representations of its deck group form a semisimple subcategory with zero ambient positive Ext if and only if b₁(Y)=0**. One direction was the transfer and duality calculation. Conversely the regular representation kH is the direct image of the constant system on Y. Hence H¹(X;kH)=H¹(Y;k) by the lifted cellular cochains. Use the marks 1 and kH in the degree-one formula. Orientability and ordinary duality identify b₁(Y)=0 with the rational homology three-sphere property. Thus an infinite tower of this sort is an exact topological criterion for the entire chosen tower category, in addition to supplying its individual examples.

At every strict step of the tower the new deck group's regular representation has a simple constituent nontrivial on the kernel of the map to the preceding deck group: otherwise the kernel would act trivially on the regular representation. The assertion works over both ℚ and ℂ by Maschke. Choosing one such simple at every step gives infinitely many pairwise nonisomorphic bricks. Conversely the full exact subcategory generated by all the deck representations is semisimple and its ambient higher Ext vanishes. Over ℚ the geometric example gives division endomorphism rings as F08 requires. A nontrivial absolutely rational irreducible representation of a finite odd p-group cannot exist: the nontrivial center of its faithful image would have to act faithfully by rational roots of unity of p-power order. Complex constituents are selected after changing fields. All the resulting modules have the same fixed rational ambient algebra, extended to ℂ when appropriate.

### The four-cell calculation

For S³→ℝP³ take the two one-dimensional rational representations 1 and sign of its deck group C₂. The cellular cochains for their Hom local system form

    k ─(g−1)→ k ─(1+g)→ k ─(g−1)→ k.

Equal characters give 0,2,0, so there is one scalar each in degrees zero and three. Distinct characters give −2,0,−2, so there is no cohomology. For equal characters, d(u)=ω and d(u²/2)=uω display the first two cancellations. Over ℚ the antiderivative of uʳ is uʳ⁺¹/(r+1), proving every cancellation. The cover of ℝP³ tests the conclusion on two actual scalar modules; the regular homology-sphere tower supplies the infinitely many labels.

## The rank-one Lie interpretation

The degree-two variable also explains the original sl₂ family. Let g=sl₂(k) and let ω(x,y,z) be a nonzero scalar multiple of the Killing form paired with [y,z]. The skeletal string Lie 2-algebra of g has the Chevalley–Eilenberg algebra CE(g)[u], |u|=2, du=ω. Baez–Crans give precisely the ternary bracket that dualizes to this differential; see `arxiv-source.tex` lines 3486–3544. The loop-group picture identifies its compact real counterpart with the extension that kills the fundamental class in degree three. [Baez–Crans, arXiv:math/0307263v6](https://arxiv.org/abs/math/0307263v6). [Baez–Crans–Stevenson–Schreiber, arXiv:math/0504123v3](https://arxiv.org/abs/math/0504123v3).

For finite g-modules V,W, the cohomology of CE(g,Hom(V,W)) is Hom_g(V,W) in degrees zero and three. Whitehead's lemmas give degrees one and two. The invariant subspace projects isomorphically to the coinvariants in degree three by complete reducibility and the invariant volume. Thus the string complex with these coefficients has cohomology precisely Hom_g(V,W) in degree zero. On the trivial coefficient the calculation uses only the three brackets [e,f]=h, [h,e]=2e, [h,f]=−2f: the differential g*→Λ²g* is an isomorphism and the remaining part is polynomial differentiation into ωk[u]. For V=k² its endomorphisms split as scalars and the three-dimensional adjoint representation. Its nontrivial summand has no Lie cohomology.

In the old four-level PBW algebra B choose η on consecutive degree-one inputs to be t³ times the determinant of their g-components divided by 6, and zero in other corners. There is no composable relative bar four-chain. Its action on a marked V is ω times the identity: the three-generator leading part of the CE-to-bar comparison is the alternating tensor in e,f,h, and all correction terms in the homogenized comparison have an anchor t, which this cochain kills. Equivalently the top comparison (4) of the original proof has w_g with its three alternating g-letters and other basis terms containing t. Thus all simple rational representations Symⁿ(k²), with no omitted weights, give absolutely scalar bricks after ordinary realization. If a multiplication table is desired, the coinduced I=Endₖ(B) with bimodule action (aFb)(x)=F(xa)b and ρ(b)(x)=xb admits the explicit β(a,b)(x)=η(x,a,b). The cochain identity δη=0 gives δβ=ρ(η). This removes even the choice of a lift from the original 3249-dimensional construction. It is the Cartan volume and its primitive u that account for vanishing. The Casimir polynomial permits using smaller matrix coefficients in the four-simple construction.

## Transgressing a class of any odd degree in an ordinary algebra

Let k have characteristic zero, B a finite-dimensional k-algebra, and η∈HHᵈ(B,B) with odd d≥3. Assume a family of B-modules has no cross-Ext between distinct members in any nonnegative degree, its members are bricks, and each diagonal has just a copy of End_B(U) in degrees zero and d, identified by composition with η_U. There is one ordinary finite-dimensional algebra to which inflation sends the entire family as an all-positive-Ext-orthogonal semibrick. The construction applies to a semisimple subcategory when the hypotheses hold additively. This is an ordinary realization of the odd-volume calculation; no smoothness hypothesis on B is needed.

Write m=d−2. For any B-bimodule K put H(K)=Homₖ(B,K) with (aFb)(x)=F(xa)b. The injection i_K(k)(x)=xk is split as a right B-map. Starting at B and repeatedly dividing H(K) by the embedded K gives an exact sequence

    0 → B → I_{m−1} → ⋯ → I₁ → I₀ → J → 0.

Each I is a successive H(K). A chosen normalized s-cocycle c with values K has the lift h(a₁,…,aₛ₋₁)(x)=c(x,a₁,…,aₛ₋₁), and δh=i_K(c), directly from δc=0. Projecting h to the next cokernel and iterating produces a normalized 2-cocycle α with values J, explicitly and with successive connecting image η. Form B′=B⊕_α J as above.

Let E be B⊗k(0→1→⋯→m−1)/(paths of length two), with the quotient on the quiver factor. Give M the structure of a B–E bimodule by Me_j=I_j, its commuting B-actions, and its right-arrow maps I_j→I_{j−1} from the sequence. Set N=B⊗S₀ with its ordinary E–B actions, where S₀ is the left source simple of the quiver factor. Both outer B′-actions factor through B. The ordinary algebra is

    C = [ B′   M ]
        [ N    E ].

The M⊗_E N→B′ pairing is the natural map coker(I₁→I₀)→J followed by inclusion; use I₀→J when m=1. Set the reverse pairing to zero. Associativity again follows from the trivial J action on both crossing bimodules.

The left E-projective resolution of N is B tensored with the length m−1 resolution of S₀, with terms the projectives at 0 through m−1. All maps are right B-linear. Hence M⊗ᴸ_E N is the complex I_{m−1}→⋯→I₀ in degrees −m+1,…,0. After homotopically killing the idempotent of E, the old corner is modeled by

    I_{m−1} → ⋯ → I₀ → B′

in degrees −m,…,0; the product of any two negative elements is zero. For an explicit verification the Drinfeld model has negative words M h E h⋯E h N. They are the usual two-sided bar computing M⊗ᴸ_E N, shifted by one, with last multiplication into B′. Two negative words multiply to zero by NM=0. Compare the bar resolution of N to the preceding finite resolution as an E–B complex. The bar terms are E-free on the left and, since N=B⊗S₀ is B-free on the right, also E⊗Bᵒᵖ-projective. Thus the usual comparison from bar to the finite augmented resolution can be chosen right B-linear and is a homotopy equivalence after forgetting the right B-action. Tensoring with M preserves this equivalence; the chain map respects the map into B′ as well as both outer B′-actions, and so gives the claimed dg quasi-isomorphism. For m=1 one may use the smaller scalar extra corner in the original construction.

The two cohomology groups of this corner give the graded algebra B⊕Bε, with ε central, ε²=0 and |ε|=−m. The minimal A∞ structure has only one possible higher operation, m_d on d inputs from B. Its class is the iterated connecting class of α. One can see this by choosing vector-space sections of all the intervening quotient maps. Transfer begins by lifting the binary multiplication error α to I₀, where its coboundary lifts to I₁. Repeating gives η in the kernel B of the last differential. Every other transfer tree involving two lifted negative values contributes zero because the negative ideal has square zero. Other choices of lifts change the resulting Hochschild representative by a coboundary. Equivalently the preceding explicit contracting cochains h implement each lift with the specified representative. A module concentrated in degree zero has only its strict B-action, by degree.

The relative bar Hom filtration by ε-count gives Ext_B*(U,V)[u] before this extra operation, with |u|=d−1. On the self-Ext algebra inserting m_d in u gives η_U; classes supported on B arguments have no extra differential. Since u is even,

    δ(uʳ)=rη_U uʳ⁻¹.

This yields zero immediately off the diagonal. On the diagonal its only cohomology is End_B(U) in degree zero. Finiteness of the filtration in each degree follows from ordinary nonpositive algebra inputs bounded above by zero and |ε|<0. Hence there is no unexamined higher-differential or convergence issue. The fully faithful restriction from the derived quotient gives the required ordinary Ext calculation.

The geometric tower and the sl₂ model in this note use d=3. For a finite triangulated closed oriented odd-dimensional manifold of dimension d≥3 with an infinite tower of regular rational-homology-sphere covers, the same incidence cochains and the odd-degree realization give the corresponding theorem in dimension d, conditional only on the stated tower. No additional tower-existence claim is needed here.
