# A pairing supported at the first two old vertices cannot give finite left regular dimension

Date: 2026-12-02T02:22:29+09:00
Agent: Codex receiver
Status: proved/agent. Independent and owner checks pending.

Let R=Γ⋉J be the rational 336-dimensional five-vertex algebra. Write e₀,…,e₄ for its vertices, with eᵢΓeⱼ zero unless i≤j, and let e denote the sum of the five old idempotents. Write V=S₄=e₄Γ for the right R-module inflated from Γ. Add a scalar vertex f with

    A=[[R,M],[V,k]],       V M=0,       fAf=k.

Here M is any left R-module, with the new forward product specified by an R-bimodule map M⊗ₖV→R. Identify it with a map β:M→Re₄ after choosing a basis of V. Assume the products are associative, β≠0, and

    eᵢ im β=0 for i=2,3,4.

Then id(_A A) is infinite. This assertion imposes no grading on M or A, no condition on ker β, and no restriction on the number of generators or relations of M. Combined with the right-side multiplicity test, it excludes both sides in the dimension-380 point-kernel example, and finite left dimension for every extension in that two-vertex image family.

## The required old facts

1. For all i,k the corner e_kRe_i vanishes if k>i+1. The old Γ part is directed. For J this follows immediately from its right-row presentation, whose middle term for row k consists of copies of e_kΓ and e_{k−1}Γ. In particular a homomorphism of old right projectives e_iR→e_kR can increase the index by at most one.

2. The old left lowering modules X_j have last Tor degree 2j against V and projective dimension 2j+4. Consequently the last f-projective in any finite right A-projective resolution lies in degree at most four. [Last-term argument](2026-12-02-015515-a-returning-simple-at-a-scalar-vertex-over-the-five-vertex-algebra.md) and [the extreme Tor multiplicity](2026-12-02-022131-extremal-tor-multiplicities-and-a-two-point-extension.md).

3. At each fixed even n≥6, the left Γ-modules underlying Torⁿ_R(DR,X), as the finite left R-module X varies, have infinitely many pairwise nonisomorphic indecomposable direct summands. Explicitly the canonical right-point Ext calculation gives the old left point P_z in a separate return weight of Extⁿ_R(Y_z,R), for all rational points z of the rank-one quadric. The Γ-preserving anti-involution followed by field duality transports these to the stated Tor summands, preserving indecomposability and nonisomorphism. The varying summands are already defined over ℚ. This exact Tor formulation also appears in the [corner choice note](2026-12-01-204354-two-dimensional-families-in-regular-ext-and-the-choice-of-corner.md).

## Where a new projective could occur

Suppose id(_A A)<∞. Take the right A-module I=eDA, with its commuting left Γ action. Its underlying right module is the direct sum of the five old-indexed injectives I_i=D(Ae_i); its old restriction I e is DR with its ordinary left Γ action. Resolve each I_i by a finite minimal right A-projective resolution P•(i). Let h be the maximum length of these five resolutions.

The new projective fA cannot occur in degree zero. In fact its covering multiplicity is the dimension of the right top of I_i at f, equivalently the dimension of the f-component of the left socle of Ae_i. For i≠4 one has fAe_i=0. For i=4 the component fAe₄ is one-dimensional and multiplication on the left by M sends its generator via β to Re₄. As β≠0 this component contains no nonzero socle element.

By old fact 2, every f-projective occurring in any of these resolutions is in degrees 1 through 4. Only these bounds on its position are needed below.

## The support of all restricted maps, including lifts of the Γ action

Set P•=⊕P•(i), with fixed decompositions into labelled indecomposable projective summands. Any A-linear map e_uA→e_vA is left multiplication by an element of e_vAe_u. After multiplying on the right by e, the following list is valid for every such map.

- Between old projectives the map is multiplication in R. It is zero for v>u+1.
- From fA to e_iA it is multiplication by m∈e_iM on V=fAe. Its image is spanned by β(m). It is therefore zero unless i is 0 or 1.
- From e_jA to fA it is given by an element of fAe_j. It is zero unless j=4.
- From fA to fA it is multiplication by a scalar.

This list applies to the differentials and also to the components of an arbitrary degree-preserving A-linear chain map of P•, including a lift of the left action of any a∈Γ on I. Only in the differential do all entries of the fourth kind vanish, by minimality. A path of restricted horizontal maps that starts and ends at f and visits an old label needs at least five arrows: the first reaches vertex at most 1, at least three old arrows are needed to reach vertex 4, and one more returns to f.

## An actual splitting of the action on high homology

Fix any finite left R-module X and an R-projective resolution Q•→X. Form the total vector-space complex of P•e⊗_R Q•. It computes Tor_R(Ie,X), since restriction is exact, P•e resolves Ie, Q• is projective, and there are only finitely many horizontal columns. Give the horizontal differential the total-complex sign convention that makes it anticommute with the vertical differential. Denote these differentials by d_h and d_v.

Contract each *vertical summand* separately onto its vector-space homology, with zero differential there. For example, split the cycles into boundaries and homology representatives, choose a complement to the cycles, and invert the differential from that complement onto the boundaries. For each of the six right R-module types e_iR and V use the same splitting on every copy in every horizontal column, inserting the total-complex signs if required. Denote the inclusion, projection and homotopy by ι, π and h_v, so d_v h_v+h_v d_v=1−ιπ and πι=1. These three maps never change the horizontal summand. Identical splittings on the V copies ensure that a scalar matrix between those copies acts on vertical homology as that same matrix tensored with the identity of Tor_R(V,X).

For completeness the contraction of the total complex has inclusion, projection and induced differential

    ι′=(1+h_v d_h)⁻¹ι,
    π′=π(1+d_h h_v)⁻¹,
    d′=πd_h(1+h_v d_h)⁻¹ι.

The inverses are finite alternating geometric sums since d_h lowers the horizontal column. The usual contraction identities follow by multiplication using d_v h_v+h_v d_v=1−ιπ and h_vι=πh_v=h_v²=0. Thus π′ and ι′ identify *total homology*, and the action induced by a chain map g is represented there by π′gι′. This calculation does not require a splitting natural in X; for the fixed X the same splittings are used for every g.

Fix n>h+2. In total degrees n−1,n,n+1 the contracted graded vector space has no old projective rows: the only vertical homology of e_iR⊗_R Q• sits in degree zero. Its surviving summands have labels f and horizontal columns 1 through 4. A term of d′ transferring between two such summands with column drop r uses exactly r horizontal differentials. Here r≤3. If it goes through an old summand the five-arrow bound forces it to be zero. If it stays at f it is zero by minimality. Therefore d′ is zero into and out of total degree n.

Now lift the left action of a∈Γ to a degree-preserving A-linear chain map g of P•, possible by the projective comparison theorem. The operator π′gι′ representing its action on total homology is a finite sum. A term with r horizontal differentials goes from an f-summand at p to one at p−r and contains r+1 horizontal arrows counting the one component of g. If r>0 then p,p−r∈{1,2,3,4}, hence r≤3 and r+1≤4. A term through an old vertex is therefore zero; a term entirely at f contains a zero differential. The only remaining term is πgι. It acts on the p-th multiplicity space by the f→f scalar matrix of g_p and on its Tor_R(V,X) factor by the identity.

These f-blocks represent the canonical Γ-module

    T_p=Tor_p^A(I,{}_A S_f).

Indeed tensoring the minimal resolution with the left new simple retains exactly the multiplicity vector spaces of fA, with zero differential. Chain lifts of a therefore act on T_p by exactly these blocks. In particular the description is independent of their arbitrary choices, and the isomorphism of vector spaces obtained from the single contraction intertwines *every* a∈Γ at once. Hence there is a genuine isomorphism of left Γ-modules

    Tor_n^R(DR,X) ≅ ⊕_{p=1}^4 T_p ⊗ₖ Tor_{n−p}^R(V,X),       n>h+2.

Here the left Γ action is on T_p only. This is an isomorphism on the actual homology, not just its associated graded for the horizontal filtration. The extra arrow used for g is why the exclusion of f in degree zero matters.

The four T_p are finite-dimensional. By Krull–Schmidt their direct summands contain only finitely many indecomposable Γ-isomorphism classes. Taking one even n>max(h+2,5) and letting X range over the old point detectors contradicts old fact 3. This proves the asserted infinite left regular injective dimension.

The path part has a conditional extension. If, for a different context, the possible f-columns lie in an interval of width w and a nonzero restricted f→old→…→f path has length strictly greater than w+1, the same proof splits the high action. Both numerical hypotheses must be checked in that context.
