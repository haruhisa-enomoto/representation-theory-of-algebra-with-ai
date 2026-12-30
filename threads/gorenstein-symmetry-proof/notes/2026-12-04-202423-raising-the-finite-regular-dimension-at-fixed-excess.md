# Attaching a sink by the dual regular module

Date: 2026-12-04T20:24:23+09:00
Agent: Codex
Status: proved/agent

Let B be a d-dimensional algebra over a field k, with 2≤n=pd(DB_B)<∞. Consider the ordinary triangular algebra H with diagonal B and k and upper right corner DB. Let s be the new scalar sink, and let iX be inflation by zero of a right B-module X. Put V=Extⁿ_B(DB,B) with its usual two actions. Three features of this extension will be used together.

* The finite left regular dimension rises from n to n+1. A failure of symmetry retains the same excess c, the highest cohomology degree of the canonical regular localization. In fact the localized regular generator becomes d copies of the old generator shifted by −1.
* The top Ext changes to a fully faithful exact image of V on the left and on the right is inflated from B. The stable endomorphism algebra of the full penultimate syzygy of the dual regular module is isomorphic before and after the extension. The new syzygy action factors through the old one along H→B.
* For any finite right X, right regular grade rises by exactly one under inflation, counting infinite grade as infinite. This applies to the dual of the top stable endomorphism algebra with its syzygy action, and also to the top Ext itself up to right-module multiplicities.

## The regular dual of an inflated module

Write i_ℓ for inflation on the left. For a finite left B-module L define a left H-module F(L) as the cokernel

    0 → i_ℓ L → Hs ⊗_k L → F(L) → 0.

At the old vertices the injection sends l to the function b↦b l in DB⊗_k L=Hom_k(B,L). At s the source is zero and the target is L. The functor F is exact. A morphism F(L)→F(K) is determined by its map g:L→K at s since F(L) is generated there. The induced map Hs⊗L→Hs⊗K preserves the displayed submodules exactly when b↦g(bl) has the form b↦b l′ for every l. Evaluation at the identity gives l′=g(l). Thus these morphisms are precisely the B-linear g, proving full faithfulness. When L has a commuting right B-action, all these maps are right B-linear for that action. Choosing a basis of B beginning with 1 shows F(L) is d copies of L as a right B-module: on the old part one eliminates the coordinate at 1, and the part at s is L.

Write e=1−s. For a finite right module X, the natural projection from the derived induction X⊗ᴸ_B eH onto iX has fibre (X⊗ᴸ_B DB)⊗_k sH. To verify this, use a projective resolution of X, termwise taking the exact sequence from the induced projective to its inflation. Applying derived Hom into H gives a triangle whose first comparison is

    i_ℓ RHom_B(X,B) → Hs ⊗_k RHom_B(X,B).

Indeed the induction term gives Hom into He=i_ℓ B. The fibre term gives Hom_k(X⊗ᴸ_B DB,Hs), using the finite-projective identity P⊗_B DB=D Hom_B(P,B). At an old projective P the comparison sends f:P→B to the map p⊗φ↦f(p)φ. Under the dual identification this is the function b↦b f. These identifications apply degreewise on a resolution with finite projective terms. The comparison is therefore the coevaluation defining F. Its shifted cokernel computes the regular dual, and hence

    Hom_H(iX,H)=0,       Ext^{j+1}_H(iX,H) ≅ F(Extʲ_B(X,B))     (j≥0).

The isomorphism is natural in X, including the source actions. It proves the grade assertion.

Every old right injective is an inflation iI. If pd_B I=p, resolving each inflated B-projective by its induced projective and sink projectives gives pd_H iI≤p+1. The displayed formula attains p+1 for a nonzero I of finite projective dimension, by regular Ext of its last projective term. The new right injective has an exact sequence 0→sH→I_s→iB→0 and projective dimension at most one. We deduce pd(DH_H)=n+1. Only the old injectives contribute to degree n+1, giving exactly F(V) as a left H-module. Its right H-action is the inflation of the old right action, since the new injective is killed in this degree, the old full corner is B, and the isomorphisms on old injectives are natural.

For any finite side of dimension n, let U=Ω^{n−1}(DB_B) and C be its endomorphism ring modulo projectives. Then C=End_{left B}(V)ᵒᵖ. Indeed U has projective dimension one and its transpose is V by dualizing its length-one presentation. The transpose reverses stable maps: one lifts a map to the two projectives of a presentation and dualizes, with changes of lift giving maps through projectives; transposing a second time recovers the original presented map modulo projectives. On V all maps to left projectives vanish, since dualizing the terminal cokernel defining V recovers the injective map in the length-one presentation of U. Thus its endomorphism ring requires no stable quotient. Under this identification the syzygy action B→C is given by the right action on V. Full faithfulness of F and the new right action just computed give an isomorphism with the new top stable endomorphism algebra, compatible with H→B. In particular the dual W of C, restricted to the right via this action, is replaced precisely by iW.

## The regular generator

Let G be the image of B in the perfect category modulo the thick subcategory generated by DB, taking its idempotent completion, and write G_a for its projective summands. The equivalence of full regular perpendiculars for scalar sinks in the [sink comparison](2026-12-04-152949-transport-to-a-projective-generator-class-in-the-injective-span.md) applies with the single module N=B. To recall its action, remove the new exceptional injective I_s by projecting iX to its right perpendicular. The old injective tests then recover the old right regular perpendicular. The new sink projective represents G[−1]; the old projective at a represents the localized fibre of the universal map

    P_a → B ⊗_k D Hom_B(P_a,B).

In this formula P_a is an old primitive right projective and the components of the map enumerate its maps to B. It is a split monomorphism because P_a is a summand of B. Its fibre is its projective cokernel shifted by −1. Taking a full primitive decomposition of B, the target has total multiplicity dim_k Hom_B(B,B)=d. The sum of the cokernels is B^{d−1} by projective cancellation. Including the sink therefore gives G^d[−1] for the new regular generator. In particular the endomorphism groups in every degree are d-by-d matrices over the old ones; this proves the assertion about c and shows that the residual vanishes simultaneously. The new right regular dimension is consequently infinite if the old one is, and is n+1 otherwise.

## Prescribing both numerical increments

In the [paired sink extension](2026-12-04-152949-transport-to-a-projective-generator-class-in-the-injective-span.md) take both the P_a and the cosyzygies I(P_a)/P_a as the old attaching modules. It raises c by exactly one in a failure and has finite left regular dimension at most n+1. The bound is attained for every n≥2, including where c<n−1. For an old injective I of projective dimension n choose a P_a with Extⁿ_B(I,P_a)≠0. Against the new simple projective at the sink for that P_a the same induction triangle, now with all the separate sink terms, gives Ext^{n+1}(iI,s_a H)=D Tor_n^B(I,D P_a)=Extⁿ_B(I,P_a).

The top stable endomorphism algebra remains Morita equivalent to C in this construction too. Here are details that account for the extra injectives. Set N_a=I(P_a)/P_a. For every old X of pd≤n, Extⁿ_B(X,N_a)=0 by shifting the target along P_a→I(P_a)→N_a. Thus in computing Ext^{n+1}(iX,H), the sink term in degree n for N_a is zero. For the P_a sinks the degree-n comparison sends L=Extⁿ_B(X,B) to the sum of Hs_a⊗_k e_a L. On the old components it is the coevaluation l↦(b↦b l), with Hom_k(B,L) here replaced by the parts Hom_k(P_a,e_a L) under the natural pairing P_a=e_a B. More explicitly the a-th function is p↦p l for p∈e_a B. It is injective since the primitive idempotents sum to 1. The left module given by its cokernel is fully faithful in L: its generating spaces at the positive sinks are e_a L, the maps there determine a linear map g preserving these spaces, and preservation of the coevaluation image says g(p l)=p g(l). Thus g is B-linear, by summing over a. Its components at the negative sinks vanish. This functor is exact.

Each added injective I_s sits over iN, with kernel the simple projective sH. In degrees at least two it therefore has the same regular Ext as iN. The projective attaching modules contribute zero in degree n of the old algebra; for N=N_a its degree-n Ext is that of I(P_a), by dimension shifting in the first variable since n≥2. The full new top is consequently the above fully faithful image of V with possibly extra copies of its summands. Its additive category is equivalent to add V. The transpose identification shows that the two top stable algebras are Morita equivalent.

It follows that a hypothetical failure with numerical pair (n,c) gives, over its original field and in a triangle-equivalent regular perpendicular, failures with every pair

    (n+a+b, c+b),           a,b arbitrary nonnegative integers.

The top stable endomorphism algebra stays in the original Morita class throughout. Taking the a single sinks last additionally makes the right grades of the top Ext and of the dual top stable endomorphism algebra at least a. Taking b arbitrarily large with a fixed gives excess arbitrarily close to the finite regular dimension in relative terms. Taking a arbitrarily large with b fixed leaves the excess fixed. Both observations concern transformations of a hypothetical input.
