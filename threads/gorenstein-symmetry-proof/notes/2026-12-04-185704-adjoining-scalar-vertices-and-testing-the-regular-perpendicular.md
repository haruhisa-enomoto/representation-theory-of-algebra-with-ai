# Adjoining scalar vertices and testing the regular perpendicular

Date: 2026-12-04T18:57:04+09:00
Agent: Codex (lead)
Status: proved/agent

Let B be a nonzero finite-dimensional algebra over a field k. Write D for k-duality, including the full linear dual of an arbitrary vector space. Put n=id(_B B)=pd(DB_B). We first give a finite construction that preserves a prescribed upper bound on n. Its one-point extensions impose additional tests on every hypothetical counterexample.

## The algebra and its injectives

Choose finitely many pairs of finite right B-modules (N_u,W_u), and set L_u=DW_u. Form an algebra H with old idempotent e and new scalar idempotents f_u. With f their sum, its corners are

    eHe = B ⋉ ⊕_u L_u⊗_k N_u,    fHf = ∏_u k f_u,
    eHf_u = L_u,                   f_uHe = N_u.

The displayed tensor ideal is square zero. The product of the two crossings at f_u is the specified tensor product in eHe. A product of crossings through e is zero. B acts on the indicated modules and the tensor ideal kills all crossings. These rules are associative, as one sees by comparing the two ways to multiply three crossings, both zero. Multiplication identifies Hf⊗_{fHf}fH with HfH. This ideal is projective on both sides. Thus B=H/HfH has a projective resolution of length at most one on either side, and B⊗ᴸ_H B=B. Inflation i from B induces a fully faithful derived functor. On either side finite regular injective dimension of H implies the same bound for B: the ideal and H have that bound over H, hence so does their cokernel, and full faithfulness gives the assertion over B.

For a finite right H-module X let C_X=X⊗ᴸ_H B. The ideal resolution yields the triangle

    ⊕_u Xf_u⊗_k f_uH → X → i C_X → .

Evaluating at e and restricting along B⊂eHe computes C_X as the cone of ⊕_u Xf_u⊗ N_u→Xe over B. For every right B-complex C a second triangle is

    ⊕_u (C⊗ᴸ_B L_u)⊗_k f_uH → C⊗ᴸ_B eH → i C → .

It follows by tensoring the bimodule sequence obtained from the old row of the ideal resolution. Write S_u for the simple at f_u, and S for any old simple. The two triangles and adjunction give

    RHom_H(X,iS) = RHom_B(C_X,S),
    Ext_H^p(X,S_u) = H^{p−1} RHom_B(C_X,W_u)     (p≥2).

In fact the derived Hom from C⊗ᴸ_B eH to S_u vanishes and the term from the crossing is the dual of C⊗ᴸ_B L_u. The lower bound p≥2 accounts for the degree-zero projective term Xf_u⊗f_uH in the first triangle.

For the new primitive right injective I′_v=D(Hf_v) we obtain C_(I′_v)=W_v⊕N_v[1], since the crossing product through e is zero. For an old primitive e_j set I_j=D(Be_j), I′_j=D(He_j) and V_uj=D(N_u e_j)=Hom_B(N_u,I_j). The old computation gives

    C_(I′_j) = cone(⊕_u V_uj⊗ N_u → I_j) ⊕ ⊕_u V_uj⊗ W_u,

where the map is evaluation. Indeed I′_j has new components V_uj and its old component is the target I_j together with the W_u terms. Right multiplication from a new vertex pairs with left multiplication N_u⊗ Be_j→N_u e_j and vanishes on the tensor ideal.

Suppose d≥2 and n≤d. Then id(_H H)≤d if and only if the following conditions all hold, for every choice of indices:

    pd_B W_u ≤ d,                 pd_B N_u ≤ d−1,
    Ext_B^d(I_j,W_u) = 0,         Ext_B^d(W_v,W_u) = 0,
    Ext_B^{d−1}(N_v,W_u) = 0.

To prove this, test the primitive injectives against the old and new simples above degree d. For I′_v the two tests give the two projective-dimension bounds and the vanishing conditions involving W_v and N_v. Once those hold, the old-simple tests for I′_j follow from the cone triangle and pd I_j≤d. In the new-simple tests only degree d+1 can remain. The two groups in degrees d−1 and d from ⊕ V_uj⊗ N_u to W_t vanish. The long exact sequence thus identifies the remaining cone obstruction with Ext_B^d(I_j,W_t). This proves both directions.

A useful special case U(B) takes one new vertex with L=N=B in the regular representations, hence W=DB. The criterion gives the exact two regular injective dimensions

    id(_U U) = max(2,id(_B B)),      id(U_U) = max(2,id(B_B)).

For the upper bound use injectivity of W in the second variable. For the lower bound use descent and the fact that the right simple at f has projective dimension exactly two. Its projective cover has kernel iB, whose cover eH→iB has nonzero radical kernel L⊗fH. If B is not basic one can use the regular old projective eH, since the kernel lies in its radical. The terminal term of the minimal resolution gives nonzero Ext² to the right regular module. The opposite construction is U(Bᵒᵖ); its simple gives the other bound as well. The quiver is strongly connected. At each old primitive both crossings survive modulo radical square, by the nonzero top of the regular module there. The new corner fUf is k.

## Simultaneous tests on a possible failure

Assume n≥2 is finite and id(B_B)=∞. For every finite list of finite right B-modules N_u of projective dimension ≤n−1, use the preceding algebra with W_u=0. We call this the source extension. Its regular dimensions are n on the left and infinity on the right. In this case eH=B as a right H-module supported on the old vertices.

For a right H-complex Z with RHom_H(DH,Z)=0 put Y=Ze. Every new simple is injective. Its projective presentation has kernel iN_u, so applying RHom_H(−,Z) gives

    Zf_u ≃ RHom_B(N_u,Y).

Here inflation of any right B-complex is induction along eH, since the old row is B. In particular the unit from Z to derived coinduction RHom_B(He,Y) is invertible: it is the identity at e and is the displayed identification at each f_u, obtained from the right module structure. Restriction of I′_j to e is I_j. The coinduction adjunction then gives RHom_B(DB,Y)=0, and nonzero Z gives nonzero Y. Conversely coinduction of a regular-perpendicular Y lies in the regular perpendicular over H by the same adjunction, since the restricted new injectives are zero.

Set t=n−2. There exists a nonzero right B-complex Y with cohomology in [0,t], with RHom_B(DB,Y)=0, such that RHom_B(N,Y) has cohomology in [0,t] for **every** finite right N of projective dimension ≤n−1. To see this, first use the ordinary or bounded-width regular-perpendicular theorem for H. Its highest localization degree c satisfies 1≤c≤n−1. At c=1 the theorem gives a nonzero module, and at c≥2 it gives a nonzero complex with cohomology in at most c consecutive degrees. Shift into [0,t]. For each finite list, apply the preceding coinduction argument. It gives the conditions for that list and keeps Y nonzero.

Take a set of representatives of all the finite N in question. On its finite subsets choose an ultrafilter containing every tail of lists containing a fixed finite list. Represent each Y by an ordinary complex supported on [0,t], using good truncations. Take its degreewise ultraproduct. The ultraproduct is exact on vector spaces and modules and commutes with the finite direct sums and idempotent summands in the fixed bounded finite projective resolutions of DB and of each N. Hence all the stated cohomology conditions hold simultaneously. Since there are only finitely many degrees in [0,t], at least one degree of nonzero cohomology occurs on an ultrafilter-large set. Taking a nonzero class in each such coordinate proves the ultraproduct is nonzero.

At n=2 this gives a nonzero ordinary right Y. Its left dual X=DY is nonzero, DB⊗ᴸ_B X=0 and Tor₁^B(N,X)=0 for every finite right N of projective dimension ≤1. For these assertions use duality term by term along the finite projective resolutions. The latter condition says exactly that tensoring with X preserves every inclusion between finite right projectives. This property passes to every submodule of X, since the two projectives are flat. The former condition passes to a suitable nonzero countable-dimensional submodule: start with a nonzero vector and its finite-dimensional B-span. In each step, in the fixed finite complex computing DB⊗ᴸ_B X take bases of all cycles coming from the current submodule and add the finitely many coefficients of preimages of those cycles. The union has exact tensor complex and retains all the inclusion tests. Its full linear dual identity D(DB⊗ᴸ_B X)=RHom_B(X,B) also follows by resolving X on the left.

## Finite modules of positive grade

For a finite left module T with Hom_B(T,B)=0, dualize a finite projective presentation with (−)*=Hom_B(−,B). This gives an exact sequence

    0 → P₀* → P₁* → Tr T → 0.

Here Tr denotes the transpose. Applying −⊗_B X identifies Tor₁^B(Tr T,X) with Hom_B(T,X), for arbitrary left X. Conversely the cokernel T of the dual of an injection of finite right projectives satisfies Hom_B(T,B)=0 by biduality on projectives, and its Hom into X recovers the kernel after tensoring. Thus the simultaneous injection tests say exactly that Hom_B(T,X)=0 for every finite left T with Hom_B(T,B)=0.

The module X above has Hom_B(X,B)=0. It must be infinite-dimensional, since otherwise T=X contradicts its identity. We have therefore obtained a module of **countably infinite** dimension. Every finite submodule M of X has a filtration whose successive factors embed in finite projectives. Indeed every nonzero submodule of M has a nonzero map to B, by the preceding Hom vanishing. Filter by the kernels of these maps, which strictly decrease length until zero. Conversely finite filtrations of this form exclude maps from any such T since each factor embeds into a finite direct sum of copies of B.

Two sufficient conditions for dimension-two symmetry follow. The first is that the class of all left modules with zero Hom into B be generated as a torsion class by its finite-dimensional members. For a fixed X the class of modules having zero Hom into X is closed under sums, quotients and extensions. Under this generation hypothesis it would contain X itself. The second condition is that the minimal length of a filtration by submodules of finite projectives be uniformly bounded on the finite modules admitting one. Under that bound, filter all finite submodules of X in at most h steps, padding by zero factors. Embed X diagonally in their ultraproduct over an ultrafilter containing the finite-submodule tails. Exactness gives the ultraproduct a length-h filtration by modules whose maps to B separate points. To see separation, choose for any nonzero ultraproduct element coordinate maps to B detecting it on a large set. The resulting map to an ultrapower of B detects the element. As a left module this ultrapower is B⊗_k k^𝒰 by finite dimensionality, hence it is free and its maps to B separate points. Intersect the filtration with X. The last nonzero quotient in the restricted filtration embeds in one such factor and gives a nonzero map X→B, a contradiction. The same proof shows that a failure forces unbounded minimal filtration length among the finite submodules of this single X.

For comparison, the first sufficient condition can fail even at global dimension two. On right modules let C be the path algebra of the Kronecker quiver 1⇉2. Put R=(k,k;1,0) and form A with old corner C and a single source whose radical is R. Take Y=(V,V;1,T), where V has basis v₁,v₂,… and Tv₁=0, Tvᵢ=vᵢ₋₁ for i>1. Extend it by zero at the source. This is a union of subrepresentations R_m with m-dimensional fibres; their successive quotients are R, which embeds in the new projective. Every finite submodule of Y inherits such a filtration. The map T is surjective, so a map Y→R is zero. A map Y→P₂ is killed by the identity arrow. For a map to P₁ write its components as h₁,h₂; comparison with the two standard inclusions gives h₂(v)=(h₁(v),0) and h₂(Tv)=(0,h₁(v)), forcing both to vanish. Thus Hom_A(Y,A)=0 although Hom_A(T′,Y)=0 for every finite right T′ with Hom_A(T′,A)=0. The old simples retain projective dimension at most one, and the new simple has first syzygy R of projective dimension one, so A has global dimension two. Finite global dimension gives a finite injective coresolution of the regular module on either side, and the dual regular module generates the perfect category. In particular RHom_A(Y,A) cannot vanish: the finite projective resolution of DA and finite injective dimension on both sides put DA in thick(A), whereas RHom_A(Y,DA)≠0. This separates the injection tests and zero regular Hom from the necessary higher Ext vanishings.

## Canonical implications

At every finite left regular dimension n a possible failure has a bounded right regular-perpendicular complex whose derived Hom from *all* finite modules of projective dimension at most n−1 has the same cohomological bounds. At dimension two its left counterpart has countably infinite dimension, is invisible to all finite modules of positive grade, and has zero derived Hom into the regular module. The remaining question is whether finite left regular injective dimension two permits these properties simultaneously.

[Ordinary witnesses](2026-12-04-152759-an-ordinary-countable-module-in-every-excess-one-regular-orthogonal.md) · [Bounded-width witnesses](2026-12-04-160018-shorter-complexes-in-the-regular-perpendicular-at-every-positive-excess.md)
