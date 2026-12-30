# Removing the top and the socle in one complex

Date: 2026-12-20T06:32:10+09:00
Agent: Codex /root/rank
Status: proved/agent, without independent or owner review.

For comparisons of the two families take a reduced biadjoint stable equivalence of Morita type F:B→A, G:A→B as in the [trace ideal calculation](2026-12-20-063210-rigidity-and-trace-ideals-of-the-simple-images.md). Both functors take simples to projective-free modules.

Let A be split basic selfinjective without semisimple factors, Λ=A/soc A, P=Λ, I=rad A, D=rad A/soc A. Work with a projective-free stable semibrick X=⊕ X_j of m members, with no simple summands, stable under Nakayama permutation. Set

    a=top X,    b=soc X,    K=X/b,    V=rad X,    q:V→K,    L=im q.

Write E=End_A X. Then

    rad E = Hom_A(K,V).

Indeed all maps killing the socle and landing in the radical are radical in E, by indecomposability and preservation of tops and socles. Conversely every radical map factors through A-projectives by the stable semibrick condition, hence kills the socle and has radical image. Every map K→V even factors through the fixed injection K→D^b and epimorphism D^a→V induced by a hull X→I_A(b) and cover P_A(a)→X. This holds because the first leg of a projective factorization extends across the hull, the second leg lifts over the cover, and the composite between projectives induces a map of their radicals modulo socles. Superscripts here specify direct sums indexed by the corresponding socles or tops, so relabel by Nakayama as needed.

Suppose trace_A X=rad A. Then

    rad² E = P_A(X,V),    rad E/rad² E ≅ Hom_{A_ss}(b',a),

where b' denotes the top of the A-injective hull of b and P_A denotes maps factoring through A-projectives. The first identity follows from rad E·X=rad X: a sum of radical maps onto V gives an epimorphism through which any A-projective map into V lifts. For the second, F=Hom_A(X,A)⊗_A X maps onto rad E. Its subspace of products is the image of Hom_A(X,A)⊗_A rad X by the trace condition. The evaluation kernel lies in this subspace: under F*=Hom_A(X,νX) from Claim 63, the dual of the quotient by the subspace is the maps top X→soc νX, all radical and hence projective factors. The evaluation kernel annihilates these because the dual pairing is given by composing with a formal factorization, and such products vanish on either side of an evaluation-kernel tensor. This proves the formula since Hom_A(X,A)/Hom_A(X,A)·rad A records maps on socles. For the latter description, extend to the hull. A map killing the socle extends as a map between projectives zero on socles, hence a radical map. In particular the canonical map

    stHom_A(X,Ω_A a) → stHom_A(X,V)

induced by the cover map Ω_A a→V is an isomorphism. Its target equals rad E/rad² E and its source identifies with Hom_{A_ss}(b',a) via the socle, since maps into the radical of a projective are stable precisely modulo those killing the socle, as seen by extension across the hull.

## The mixed extension space

Assume X is rigid over Λ. Then

    Ext¹_Λ(K,V) ≅ (End(a) ⊕ End(b))/k^m

with the scalar lines embedded diagonally up to sign. Indeed, from the sequence V→X→a and the radical identity above we get Ext¹(X,V)=End(a)/k^m. Restricting these classes along b→X gives zero. The sequence b→X→K now gives the remaining summand Hom(b,V)=End(b), since maps X→V vanish on b. Explicitly, pull back V→X→a along K→a→a, or push out b→X→K along b→b→V. At each summand the two distinguished extensions agree up to sign, by the common middle object X, and these account for the whole kernel by dimensions.

Let Λ'=A/soc² A. This ideal is two-sided since A is Frobenius. Both K,V are Λ'-modules. The action of soc² A/soc A on X gives a tensor σ:a→b with one map for each vertex-compatible basis element in that bimodule. Then

    Ext¹_Λ'(K,V) ≅ End(σ)/k^m.

Indeed the additional condition is exactly that the corresponding maps on a and b intertwine every component of σ. For a pullback as above the soc² action from K to V is σ composed with the chosen endomorphism of a, and for a pushout it is the chosen endomorphism of b composed with σ. These actions add under Baer sum. This proof uses soc² A·X⊂soc X and soc² A·rad X=0, consequences of nilpotence and the Frobenius annihilator identities.

## The complex

Assume k=ℂ, and soc A⊂(rad A)². Set C_X=[V→K] with the differential q and degrees −1,0. Its chain endomorphisms are pairs of endomorphisms of V,K compatible on L. The dimensions in the homotopy category satisfy

    dim Hom(C_X,C_X[−1]) = dim Hom(a,b),
    dim End(C_X) = m + dim Ext¹_A(a,b).

Indeed degree −1 maps are exactly the maps a→b. A chain endomorphism lifts to a vertex-linear map on X, unique up to Hom(a,b), by using a complement to V and lifting from K. Such a lift commutes with the A-action up to an arbitrary cocycle on arrows from top to socle. The space of these cocycles is Ext¹_A(a,b), and every one arises since the corresponding class in Ext¹_Λ(X,X) vanishes by rigidity. A splitting implements the commutator. Such a splitting map preserves V because the commutator lands in b⊂V, and preserves b because the commutator kills V. Subtracting the null-homotopic endomorphisms, of dimension dim Hom(K,V)−dim Hom(a,b), gives the second formula.

For h∈Ext¹_A(a,b), let X_h have the same vertex spaces as X, with radical operators changed by h on a→b. It is still annihilated by soc A. The following is one sufficient condition for the complexes C_{X_j} to remain pairwise distinct indecomposable:

* X=F(B_ss) under a reduced biadjoint stable Morita pair with reverse functor G.
* U=G(A_ss) has trace rad B.
* Every top-to-socle map X→X belongs to rad² E.

Then **all** X_h are isomorphic to X. In fact P_A(X,X_h) as a space of linear maps is independent of h. For a composite X→A→X_h, the change is a map top X→b, since the first arrow lands in rad A and kills b, and it takes rad X into rad² A. The subspace P_A(X,V)=rad² E is unaffected since the restriction to V is unchanged, giving the assertion. By adjunction each multiplicity of a projective summand of G X_h is constant: its socle multiplicity is measured by the corresponding component of P_A(X,X_h). The projective-free part G₀ X_h therefore has the same composition vector as B_ss. It follows that F G₀ X_h has the same composition vector as X_h. They agree stably, so they are isomorphic since X_h is projective-free. Thus trace_B(U) kills G₀ X_h by the [trace ideal calculation](2026-12-20-063210-rigidity-and-trace-ideals-of-the-simple-images.md). It is semisimple, as claimed.

To see the implication for complexes, take the algebraic group H of invertible vertex-linear maps on X preserving the flag b⊂V⊂X and inducing A-linear maps on V,K. It acts by conjugation on the space of all arrow changes h: the action on V and K is fixed and a conjugated representation differs only on the arrows into b. If all X_h are isomorphic to X, their radicals and socles equal V and b respectively by dimensions. All isomorphisms then belong to H. Its stabilizer is Aut_A(X). Thus H/Aut_A(X) is an affine space, and inclusion of the stabilizer induces an isomorphism on π₁. The homomorphism from H to the chain automorphism group is surjective with vector-group kernel Hom(a,b). The chain automorphism group is the unit group of the chain endomorphism algebra, so its π₁ is free abelian of rank the number of distinct indecomposable summands. No contractible summands occur: q kills the full socle of V, so cannot restrict to a split monomorphism on any nonzero summand. Consequently C_X has m labels, and in fact the complexes C_{X_j} are pairwise nonisomorphic indecomposables. For the latter statement apply the same argument after choosing arbitrary positive multiplicities of the X_j. The fundamental group gives the same square invertible multiplicity matrix for the chain summands. More directly, homotopy equivalence of the groups induces an isomorphism on π₃. By repeating the X_j with multiplicities and comparing all the odd homotopy ranks over ℚ, the multisets of sizes of the simple blocks in the two reductive quotients agree. For basic X it suffices to note that Aut_A(X) has trivial π₃, forcing all the simple blocks on the chain side to have size one. The m nonzero complexes must therefore exhaust the m summands without repetition.

The final criterion fails if rad² E=0 and X has nonzero top-to-socle maps. In general the projective-factor space can change only through the image of the top-to-socle maps in rad E/rad² E. This is exactly the possible obstruction in the transitivity proof, which does not currently handle these extra classes.

## Removing faithfulness from the chain criterion

Write W(X) for the image of the maps X→b→V in stHom_A(X,V). Vanishing of W(X) alone suffices for the preceding chain-label conclusion. Neither trace hypothesis nor rigidity is needed. In fact the canonical isomorphism

    stHom_A(X,Ω_A a) ≅ stHom_A(X,V)

holds without any trace hypothesis. In the stable triangle ΩX→Ωa→V→X→a, applying stHom(X,−) shows surjectivity since the scalar stable endomorphisms are detected on tops. For injectivity use stable Serre duality with Serre functor Ων. The dual of the map on the first two objects identifies with stHom(a,νX)→stHom(X,νX), which vanishes by disjointness from the ordinary simple labels and Nakayama stability. Equivalently the tensor argument above computes rad E/P_A(X,V) even before imposing trace_A X=rad A.

If W(X)=0 and X=F(B_ss), use an arrow deformation of **one** X_j. As before the change of projective factors X→(X_j)_h is always by a map top X→soc X_j, already in the unaffected P_A(X,rad X_j). Hence G₀((X_j)_h) has the same composition vector as the j-th B-simple. It must be that simple, independently of trace_B U. Thus all the deformations of X_j are isomorphic. Applying the chain group argument at X_j shows that C_{X_j} is indecomposable. If two such complexes were isomorphic they would be chain isomorphic by minimality. An isomorphism identifies top and socle via the two homologies and lifts to a linear isomorphism of the common flags. Transporting one action to the other vertex spaces gives an arrow deformation because the induced actions on V,K agree. This contradicts the pairwise distinctness of the X_j. The calculation of dim End(C_X) above still uses rigidity, in contrast to this label conclusion.

The condition W(X)=0 is symmetric in the two markings: writing U=G(A_ss) as before,

    W(X)=0    iff    W(U)=0.

Use a fixed j, and let a_j=top X_j, V_j=rad X_j. Put U'=G a_j, and let u:L_j→U' be the map of projective-free representatives induced by the top projection X_j→a_j. Here L_j is the B-simple. This map is nonzero, its components form the bases of maps from L_j to the U-labels, and its image lies in the radical. Set Y=U'/uL_j. Then G₀V_j=Ω_B Y, and the map to L_j can be taken to be the ordinary projection from the pullback of the projective cover P(U')→U' along u. The latter pullback is the syzygy of Y since the cover of U' stays minimal on projecting to Y.

For a map from a simple S to X_j factor it through V_j, and transport the resulting map to φ:G S→Ω_B Y. The resulting projection v:G S→L_j is the transport of the original simple inclusion, and these v span all maps to L_j. A representative φ determines a lift g:G S→P(U') of u v by the pullback description. The projection to L_j is unique as an ordinary map. Any other lift of u v differs by a map through Ω_B U'. Such differences have zero socle map to P(U'): apply the preceding Serre-dual observation for U to the map ΩU'→Ω top U', which is the inclusion into rad P(U'). Stable vanishing into the latter is equivalent to killing the socle.

Now φ kills the socle exactly when g does, since v already kills it. This is equivalent to u v:G S→rad U' factoring through a B-projective. Indeed if g kills the socle it extends over the injective hull with image in rad P(U'), and conversely a projective factorization into rad U' lifts over rad P(U')→rad U' and gives one such g. Testing whether φ kills the socle is testing exactly the defining maps for W(X), because the maps from the L_i to G S are transported from the X_i→S and maps out of a simple into a projective-free module are detected stably. As the components of u and the choices of v span all compatible basis maps, the test by u v is precisely W(U)=0. This proves symmetry without either trace hypothesis.

## A marking with W zero

In the [syzygy and cosyzygy construction](2026-12-20-063210-syzygies-and-cosyzygies-of-one-family-of-simples.md) let C be the extension at Ω_A T_j with new simple labels D_j. Assume no Ω_A T_j is simple. The marked family

    X = (⊕_j rad P_j) ⊕ (⊕_j P_j/soc P_j)

on C has W(X)=0. Here P_j is the projective at the new j-th vertex. Indeed, LL(P_j)≥4 since its old component Ω_A T_j is in its radical, whose product with rad A is nonzero and lies outside the new simple socle. In particular soc P_j⊂rad³ P_j by essentiality. Both top(rad P_j) and soc(P_j/soc P_j) are supported on old labels by Ext¹(D,D)=0. Hence there are no top-to-socle maps within either half.

For a top-to-socle map rad P_i→P_j/soc P_j, use stable orthogonality to factor through projectives, extend across P_i and lift over P_j. This produces a map P_i→P_j. It cannot be invertible, since this would give an image rad P_j/soc P_j which is not semisimple by the length condition. Thus its image is contained in rad P_j, proving the desired factorization through a projective into rad(P_j/soc P_j). For a map P_i/soc P_i→soc P_j⊂rad² P_j, lift first to P_i. The resulting map P_i→rad³ P_j factors through a projective by a radical first leg and second leg with image in rad² P_j. For example lift along a projective cover of rad² P_j, whose radical surjects onto rad³ P_j. The first leg kills the socle and the required factorization follows.

In this marking the reverse transported family has W zero as well. The chain-label consequence therefore applies on both sides in the absence of simple overlaps. This reduction still requires a mechanism to compare those ranks.
