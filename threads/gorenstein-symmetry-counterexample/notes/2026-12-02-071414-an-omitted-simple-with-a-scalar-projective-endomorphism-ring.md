# An omitted simple with scalar endomorphism corner in characteristic zero

Date: 2026-12-02T07:14:14+09:00
Agent: finite_gluing and Codex
Status: proved/agent.

There is a finite-dimensional split basic connected rational algebra L with 41 simples, dimension 39,737, and a primitive idempotent j such that jLj=ℚ and the left simple S_j has Extⁿ_L(S_j,L)=0 for every n≥0. The two properties hold at the same vertex. This is proved/agent using the previously established all-degree ARC examples and a finite rational graded endomorphism calculation. The smaller ARC example of dimension 5376 gives a second such construction with the same number of simples.

## The fivefold covers

Use respectively the saved rational quiver presentations and arrow matrices for the 7708-dimensional algebra Λ and its 110-dimensional left module Z, or for the 5376-dimensional algebra and its 112-dimensional module. A left arrow acts from its quiver target to its quiver source. The certificate gives each arrow an element of ℤ/5 and each ordered basis vector of Z a grade. In each displayed defining relation the sums of the arrow grades agree on all its terms. Every nonzero matrix entry from coordinate j to coordinate i satisfies deg(i)=deg(j)+deg(arrow). These two verifications define a grading on Λ and a graded lift of Z.

Let B denote the fivefold covering algebra. Its finite modules are the ℤ/5-graded Λ-modules with degree-zero maps. Write Ẑ for the lift of Z and Ẑ⟨a⟩ for its shift with the basis degrees increased by a. The verifier computes all five ordinary Hom spaces over B, by native rational QPA on the lifted opposite quiver. Omitting the lifted defining relations during the Hom computation is exact: the given matrices already satisfy those relations, and a quiver-intertwiner between two such representations induces precisely a module map. The resulting Hom dimensions are

| original Λ | to Ẑ | to Ẑ⟨1⟩ | to Ẑ⟨2⟩ | to Ẑ⟨3⟩ | to Ẑ⟨4⟩ |
|---|---:|---:|---:|---:|---:|
| 5376 | 1 | 2 | 3 | 6 | 3 |
| 7708 | 1 | 3 | 4 | 3 | 2 |

In particular End_B(Ẑ)=ℚ. Forgetting the grading takes each covering projective to an original projective, so Ẑ is nonprojective. Endomorphisms, and Ext groups in every degree, split according to degree after forgetting the grading. For the latter use graded projective covers in successive degrees. The ungraded positive Ext from Z to Z and to Λ vanish in the existing ARC constructions. Consequently Extⁿ_B(Ẑ,Ẑ⊕B)=0 for every n>0. The cover has 40 simple types and dimension 5 dim Λ. Its ordinary quiver is connected since the underlying original quiver is connected and its L0 loop of nonzero grade acts transitively on the five sheets. The original defining relations are admissible, so all vertex idempotents in the cover are primitive and distinct.

## Passage to an omitted simple

Take G=B⊕Ẑ and L=End_B(G)ᵒᵖ. This is split basic with 41 primitive types, with extra vertex j corresponding to Ẑ. The regular summand gives nonzero maps to Ẑ, so L is connected. The diagonal corner jLj is the opposite of End_B(Ẑ), hence equals ℚ.

Apply Hom_B(G,−) to an injective resolution of G. All positive self-Ext of G vanish, so the result is an injective resolution of the regular left L-module. In more detail, Hom_B(G,DB)≅DG, an injective left L-module since G≅Hom_B(B,G) occurs in the right regular L-module. For each primitive original B-projective P_i, the corresponding right L-projective is Hom_B(P_i,G). The 40 indecomposable injective types in add(DG) are precisely their duals. Hence none of the terms in this resolution has in its socle the left simple at the extra vertex. Applying Hom_L(S_j,−) therefore gives a zero complex, proving the claimed vanishing including degree zero. This argument holds directly for the single marked lift and does not require adjoining the other four shifts of Ẑ.

For the 7708 case, dim Hom_B(B,Ẑ)=110 and dim Hom_B(Ẑ,B)=1086. Indeed B contains exactly one copy of every shift of each original primitive projective, so summing degree-zero Hom into its projective summands gives the *entire* ungraded Hom_Λ(Z,Λ). This last dimension is calculated in the October 10 note at 08:56:18 on exact algebra and module dimensions, Section 3. Thus dim L=5·7708+110+1086+1=39737.

## Reproduction and scope

The all-degree input is the [7,708-dimensional ARC construction](../../auslander-reiten-counterexample/notes/2026-10-09-222659-arc-7708-compatible-quotients.md) and the 5,376-dimensional ARC construction. The finite grading, Hom and Cartan calculations are reproducible from the inputs identified below.

## Full Cartan matrices and the second algebra dimension

The full certificate lists both 41×41 integer Cartan matrices in the convention C_ij=dim e_i L e_j=dim Hom_B(G_i,G_j). It orders the 40 original projectives by vertex, then by residues 0,…,4, and puts the marked module last. A shifted projective P_v⟨r⟩ has its primitive generator in degree r. If c_ij(d) counts original paths of degree d from i to j then the old-to-old entry in positions (i,r),(j,s) is c_ij(r−s). The old-to-marked entry is the dimension of the (i,r) component of Ẑ.

For the diagonal algebras the c counts come from normal paths in the two four-vertex core presentations. The connecting components Fe_i are supplied in finer homogeneous blocks in the source data. Each connecting generator has a fixed residue from the presentation. Propagation along each nonzero action of a lower or upper arrow gives one consistent residue at every nonzero block. Counting the dimensions then gives all remaining c_ij(d). The verifier also computes the top at the marked lower vertex p=3 on the *left* of each Fe_i. In each fine block it subtracts the rational rank of the joint incoming left actions from the block dimension.

To calculate the marked-to-old entries write the triangular witness as Z=(X,N,i), where X is the upper simple at p and V=FX is the image of its structure map into N. The quotient Q=N/V is the lower P_p modulo its socle. Its homogeneous generator is in residue d=1 for the 7708 case and in residue d=4 for 5376. This follows by generating the submodule V from all connecting arrow images of X and taking the top of the quotient. Write z_p for a nonzero socle element of the lower primitive projective P_p. The elementary description Q=P_p/soc P_p identifies any map Q→W of degree zero after shifting the target by r with a vector of W at p of degree d−r killed by z_p. For W=P_i multiplication by z_p has rank one on the grade-zero generator if i=p and is zero elsewhere. These counts give the entries into the lower projectives.

For an upper projective with components P_i,Fe_i there is a graded exact sequence

    0 → Hom(Q,Fe_i) → Hom(Z,(P_i,Fe_i)) → Hom(X,P_i) → 0.

Surjectivity is equivalent to extending the map on V across N, and follows from Ext¹(Q,Fe_i)=0. For 5376 each Fe_i is projective over the symmetric core. For 7708 the source identifies Fe_i as projectives together with copies of J_l, whose socle has vertex m distinct from p; applying Hom(−,J_l) to the socle sequence for Q gives Ext¹(Q,J_l)=0. Ungraded surjectivity implies surjectivity on each homogeneous component. On Fe_i the rank of multiplication by z_p on vectors of any given grade equals the dimension of the left top at p in that grade. Indeed it kills the radical and, on the ungraded quotient top, is injective at p. This follows on every primitive projective summand, and in 7708 the only other summand J_l has top at m. Injectivity of the induced top map holds on the individual grades as well. Finally Hom(X,P_i) contributes exactly when i=p and the shifted upper socle has degree zero. A native core computation gives that socle degree (before shifting) as 1 for 7708 and 4 for 5376.

Summing over residues, the rows of dimensions Hom(Z,−) into the eight original projectives, in lower-then-upper order, are

    7708    (6,2,8,5,256,256,400,153)
    5376    (4,4,8,3,152,152,240,93).

The first reproduces the ungraded 1086 calculation. For the second the sum is 656, hence the smaller Schurian host has dimension 5·5376+112+656+1=27,649.

## The symmetric trivial-extension test at this grading

For the 7708 example let A=T(B) be the symmetric trivial extension of the fivefold cover. Its induced module A⊗_B Ẑ has an extra nonscalar endomorphism. Indeed the original complete-resolution sequence in Section 4 of the October 10 dimensions note is homogeneous:

    0 → TateExt^(−1)(Ẑ,Ẑ) → Hom_B(Ẑ,B)⊗_B Ẑ
      → End_B(Ẑ) → stableEnd_B(Ẑ) → 0.

Here the last surjection is an isomorphism because Ẑ is a nonprojective brick. The retained class in Tate degree −1 has internal degree zero. To see the degree without forming A, use the cone description of the triangular witness (the negative-degree calculation of October 9, 08:16:33, Section 4). Its off-diagonal term contributing to Tate degree −1 is coker Δ^(−2). The source of Δ^(−2) consists of two copies of the degree −2 stable self-Hom of the marked core simple, both zero. The target is the stable Hom from ΩQ to Ω²V. The grading here is forced by applying the construction to the actual extension 0→V→N→Q→0, so ΩQ carries the grade of its socle embedding inside the shifted lower P_p. Equivalently its map to V is the extension's homogeneous connecting map.

In the 7708 example native QPA gives ΩQ=S_(p,2); the only marked simple in the socle of Ω²V is also S_(p,2). Its socle embedding survives stable Hom. A map from that simple factoring through a projective would extend through its projective-injective envelope. A nonzero restriction to the essential socle of this envelope would split off a projective from Ω²V, which is impossible in a minimal positive syzygy over a self-injective core. Hence the one-dimensional ungraded Tate group retains its full dimension in grade zero. The tensor-dual identity now gives dim Hom_B(Ẑ,νẐ)=1. Induction and restriction give dim End_A(A⊗_B Ẑ)=2. The finite core calculation for 5376 likewise puts ΩQ and the unique marked socle of Ω²V in residue 3. The Schurian conclusion above uses the ordinary single-witness endomorphism algebra L.

## Combined certificate

The [reproduction manifest](../../../results/gorenstein-symmetry-counterexample/schurian-hosts.md) identifies the program and the local certificate. Its six source hashes cover both presentation and witness pairs and the two graded connecting-bimodule records.
