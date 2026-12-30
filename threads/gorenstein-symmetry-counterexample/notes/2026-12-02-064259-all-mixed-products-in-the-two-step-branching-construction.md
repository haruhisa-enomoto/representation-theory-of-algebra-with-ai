# A split simple in a right injective resolution for every feedback pairing

Date: 2026-12-02T06:42:59+09:00
Agent: Codex, finite_gluing and receiver
Status: proved/agent.

The [construction of the deep predecessors](2026-12-02-064041-a-branching-simple-with-a-single-infinite-chain-of-predecessors.md) fixes the right-module conventions.

Work in travel order. Let D have two vertices f,g, one arrow α from f to g and r≥2 arrows β₁,…,βᵣ from g to f, with all products of two arrows zero. Let L be a finite-dimensional algebra, I a finite left L-module and K a finite right L-module. In the Morita-context algebra

    E = [ L   M ]    M=I⊗ₖ S_f,       N=D e_g⊗ₖ K,
        [ N   D ]

take MN=0. The product NM→D is specified by right L-linear maps bⱼ:K→DI, by

    (e_g⊗k)(i⊗1) = Σⱼ bⱼ(k)(i) βⱼ.

Write iY for a right L-module inflated along E→L, Pₓ=eₓE and Iₓ=Dₖ(Eeₓ) for x=f,g, and S_f for the right vertex simple. Then b≠0 implies pd I_g=∞, and b=0 implies pd I_f=∞. In particular the left regular module always has infinite injective dimension. This proof applies to the specified 17,834-dimensional L with I=Dₖ(e₉L) and does not require any hypothesis on homological dimensions of L. Status proved/agent.

## The right projectives and their common simple

On the old vertices P_f and P_g restrict to K, with generators identified through αe_g and e_g respectively. Their new parts are fD and gD. On the old component of P_f the product by M vanishes, since αβⱼ=0. Left multiplication by α gives a minimal cover P_g→rad P_f. Its old component is the identity of K, and its new component sends e_g to α and kills all βⱼ. Hence

    Ω²_E S_f ≅ S_fʳ.

The simple S_f is nonprojective because α≠0. It follows that pd_E S_f=∞.

## The injective at g detects any nonzero pairing

The left projective Ee_g has zero old component and new component De_g, since Me_g=0. Its dual is the inflated right D-module Dₖ(De_g)≅fD. The latter isomorphism follows by evaluating at the arrow α, its unique socle generator. The cover P_f→I_g has kernel iK. In particular its old part is killed by M, even when the pairing on e_g⊗K is nonzero.

More generally take the projective cover P→Y of any finite right L-module, with kernel H. Its induced map P⊗_L eE→iY, for e the old idempotent, is a projective cover over E since the old top maps isomorphically and eE has new part generated from its old top. The kernel has old component H, f-component P⊗_L I and zero g-component. Every f-vector is in its socle, since Mα=MN=0, and the radical at f is precisely the image of H⊗_L I. There are no primitive loops there. Therefore the multiplicity of S_f as a direct summand of Ω_E iY is

    dimₖ ((P⊗_L I)/im(H⊗_L I)) = dimₖ(Y⊗_L I)
                                   = dimₖ Hom_(right L)(Y,DI).

This follows either by splitting a complementary subspace at f or by the socle-to-top map. Taking Y=K, any nonzero bⱼ guarantees that S_f splits from Ω² I_g. Thus pd I_g=∞ whenever b≠0.

## The injective at f when the pairing vanishes

The right module I_f has old part DI and new part Dₖ(De_f). At g it has r basis vectors dual to the βⱼ. Their collective action by the r arrows βᵢ gives the evaluation pairing into the one-dimensional space at f, spanned by the functional dual to e_f. In particular every g-vector is a top generator and the f-space is in the radical. When b=0 the N-action from these generators to DI vanishes.

Take a minimal cover of I_f. It uses r copies of P_g and old projectives covering DI. In the f-component of the r copies of P_g, the map on the r² β-vectors is the trace map onto k. Its kernel W has dimension r²−1. Every vector of W is killed by outgoing radical arrows and by N, using βᵢα=0. The kernel of the cover has zero g-component since its g-component maps isomorphically onto that of I_f. Its old component times M has zero projection onto the f-component of P_gʳ, precisely because b=0. Thus W intersects the radical of the kernel trivially, and S_f^(r²−1) splits from Ω I_f. This proves pd I_f=∞.

The zero and nonzero cases together exclude finite left regular injective dimension for every admissible pairing in this construction. They make no assertion about the projective dimension of the *other* new injective in either case.

## The entire resolution of a module on the old corner

Inflating a right L-module X to E is possible since MN=0. Let P_• be its minimal L-projective resolution. The old component of P_•⊗_L eE is P_•. The kernel of the map to its inflated old complex is (P_•⊗_L I)⊗_k S_f, since M=I⊗S_f and MN=0. Over k this last complex is homotopy equivalent to its homology with zero differentials. Resolve each copy of S_f in that homology and lift to P_•⊗_L eE. The mapping cone is a minimal E-projective resolution of the inflated X. The old differentials remain radical. All maps from its shifted new-vertex projectives to old projectives are radical because the primitive types differ. Thus pd_E X is finite exactly when pd_L X is finite and Tor_n^L(X,I)=0 for every n≥0, including X⊗_L I=0. In that case pd_E X=pd_L X. This also directly explains the obstruction at the g-injective.

The form of the second off-diagonal bimodule N is forced if the minimal two-step sequence in the preceding construction is retained. On the old component multiplication by α identifies gEe with fEe, since its kernel and its terminal cokernel are supported at f. Then each β_i acts by zero there, as β_i α=0 and α is onto. Hence N≅De_g⊗_k gEe as a (D,L)-bimodule.

## Giving the old-to-new bimodule a nonzero g component

Write L₀ for an old algebra with an omitted split left simple M₀ at j and I=D(e_jL₀). Adjoin a disjoint scalar summand at b, taking L=L₀×k. Keep the preceding N and all of its old right support in L₀. Replace the old-to-new bimodule by

    (I⊗S_f) ⊕ (k_b⊗fD).

Use any of the preceding pairings on the original summands and zero on the added one. All new associativity identities hold, because N has zero b-component. Here e_bE is isomorphic to the right injective D(Eg). Both have dimension one at b,f,g, scalar maps along b→f and f→g, and zero at the other old vertices. The new g component of the bimodule therefore repairs the formerly obstructing g-injective to projective dimension zero. The resolution of S_f and its complete chain of predecessors survive: the new summand pairs trivially with the original projective resolution of M₀. For r=2 and the 8,917-dimensional input, this gives an algebra of dimension 10,026 with a nonzero return product and the same two-step branch.

The new injective D(Eb) is the simple at b. Its projective cover e_bE has kernel the inflated fD. The cover fE→fD has kernel the old module K. Its next syzygy still contains S_f with multiplicity dim(K⊗_{L₀}I). Indeed the projectives over L₀ used to cover K have no paths to b, so their kernel calculation is the original one. For any nonzero original return this multiplicity is positive. Thus this extra vertex trades one infinite injective for another; both regular dimensions stay infinite.

There is a more general choice of the added term where this particular g-injective is readily computable. In the original L take T=D(e_bL) for a vertex b≠j. Add T⊗fD to the old-to-new bimodule and suppose all products involving this new term vanish. This is an algebra whenever the original context identities remain valid, in particular with original products zero or with image of NM in the span of the β_i and MN=0. The old orthogonality Hom_L(M₀,T)=0 and injectivity of T preserve the chain. The right g-injective has old part e_bL, new part fD, and is generated by its old part. Its cover e_bE evaluates the T components onto fD; the I component maps to zero. Its kernel is supported on the new vertices and is S_f to multiplicity dim(e_b I) plus the inflation of fD to multiplicity dim(e_b T)−1. All structures asserted for the kernel follow from MN=0. In particular the g-injective is projective if e_j L e_b=0 and e_b L e_b=k. Merely taking b disjoint gives the new b-injective obstruction above.


A connected way to realize the orthogonal vertex b in the last calculation uses a right L₀-module H. Take L with blocks (L₀,0;H,k), suppose H⊗ᴸ_(L₀) M₀=0, and use L₀'s omitted simple inflated to L. Inducing its old minimal resolution from L₀ gives a minimal projective L-resolution: on the original vertices it is unchanged, and at b it is the acyclic complex H⊗P_•. Its projective dual over L has no cohomology by adjunction since the old row of L is (L₀,0). One may take H=D(L₀ e_a) for any old vertex a by the assumed regular orthogonality of M₀. One may also take H=e_aL₀ for a≠j. If L₀ is connected then every nonzero choice connects b to the old quiver. The new g-injective is projective for the same reason as before, with e_j L e_b=0 and e_b L e_b=k.

For K supported on L₀ and with no additional products on T⊗fD, the b-injective is S_b. Its first syzygy now has old restriction H and new restriction fD. The product H⊗D H→k at the starting vertex of fD is the usual evaluation, by multiplication in L on T. In particular it is not a new-vertex-only syzygy when H≠0. For the choice H=e_aL₀ with a≠j its old projective cover is e_aE; the map is the identity on old components. On new components it evaluates the e_aT copies of fD, and kills the e_aI copies of S_f. The kernel is S_f to multiplicity dim(e_j L₀ e_a), plus the inflation of fD to multiplicity dim(e_a L₀ e_a)−1. All eight choices a≠j for the 8,917-dimensional example have dim(e_j L₀ e_a)>0 by the recorded ninth row, so the b-injective is still infinite for these connected variants. The following Cartan argument also treats the nonprojective injective choices, without computing their relative kernels.


## The connected replacements using old injectives

For the 8,917-dimensional input let C be the old Cartan matrix in travel order, and w its ninth row. Let h be the row of ordinary dimensions of H and (k,k_b) the row of dimensions of K over L. In the order (original vertices,b,f,g), for r=2 the full ordinary Cartan matrix is

    [ C    0    wᵀ+hᵀ     hᵀ ]
    [ h    1       1       1 ]
    [ k   k_b      1       1 ]
    [ k   k_b      2       1 ].

These entries follow by counting the two off-diagonal bimodules. They persist for all associative pairings with the given underlying spaces and primitive types. In particular no assumption about the b-component of K is needed in this calculation.

Suppose hᵀ belongs to the column span of C modulo eight. This includes every finite direct sum of the nine old right injectives D(L₀e_a). From the [old matrix calculation](2026-12-02-005502-action-cones-on-the-rational-nakayama-examples.md) the column u=(0,1,0,0,0,−1,0,4,2)ᵀ satisfies Cᵀu=0 modulo eight and wu=4 modulo eight. Hence hu=0 modulo eight. In the new matrix B the column (u,0,4,−4)ᵀ belongs to ker Bᵀ modulo eight. Its products with the last two rows of B differ by 4, so it does not belong to ker B. The projective and injective column images differ: they are the respective annihilators of the two kernels for the perfect pairing over ℤ/8. Their cardinalities agree by Smith normal form, so neither contains the other. Both regular dimensions are therefore infinite for every K and every such multiplication. In particular the connected repair with H=D(L₀e_a) and a projective g-injective fails on both regular sides for all nine choices a. The class of H has to change to escape this test.
