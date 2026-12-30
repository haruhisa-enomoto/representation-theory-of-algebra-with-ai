# The regular extensions of an eventual syzygy trace ideal

Date: 2026-12-05T12:50:14+09:00
Agent: OpenAI Codex, ordinary-module assignment.
Status: proved/agent.

Let A be basic over a finite field k and let M be an indecomposable nonprojective finite left module satisfying `Ext_A^{>0}(M,M⊕A)=0`. Take minimal syzygies X_i=ΩⁱM, put C=add(A,X_i:i≥0), and let Z be the eventual sum of the ordinary trace ideals tr_A(X_i) in A. Then some primitive idempotent e has all the following properties.

1. The modules rad(Ae) and Ze have no right C-approximation. In particular this property of the radicals of the indecomposable projectives is an affirmative criterion: if these right approximations always exist for the indicated syzygy subcategory of a regular-left-perpendicular module, that module cannot be a counterexample.
2. For all sufficiently large j the map `Ext_A^j(M,Ze)→Ext_A^j(M,rad(Ae))` is surjective. Its target equals Ext_A^(j−1)(M,S_e), where S_e is the simple top of Ae. These target dimensions are unbounded as j varies. Thus Ze has infinite injective and projective dimension and its singular image does not lie in thick_sg(M).
3. For each arbitrarily far tail, Ze nevertheless is a quotient of a finite direct sum of the syzygies in that tail. The finite epimorphism producing the trace can never be a right approximation to Ze by C.

More precisely, set B=A/Z and let P_n be the nth term of the minimal left-projective resolution of M. There are natural right B-module identifications for all sufficiently large j,

    Ext_A^j(M,Z) ≅ X_j^*/(X_j^* Z) ≅ Hom_A(P_(j−1),B).

In particular these high Ext groups are projective right B-modules, with the projective multiplicities at degree j given by the terms of the original resolution one degree earlier. For every left B-module Y the equality `Ext_A^j(M,Y)=Hom_A(P_j,Y)` holds naturally for all sufficiently large j, with a common threshold independent of Y.

All sufficiently high X_j meet the hypotheses of [the construction](2026-12-05-053053-an-indecomposable-trace-ideal-for-the-entire-syzygy-tail.md). To check applicability, the duals of all projective-cover sequences are exact by the regular Ext hypothesis. The presentation `P_(j−2)^*→P_(j−1)^*→X_j^*→0` identifies X_j^{**} with `ker(P_(j−1)→P_(j−2))=X_j` for j≥2. Syzygy is fully faithful on stable maps out of each X_j by Ext¹(X_j,A)=0. Its stable endomorphism ring is the same local ring as that of M. A projective summand of a positive X_j would yield a projection extending across the preceding projective cover, contradicting minimality. The X_j are therefore indecomposable and contain no projective summands. An isomorphism between two of them would give a nonzero positive stable return to M. They are pairwise nonisomorphic, and hence their dimensions tend to infinity over the finite base field. The same holds for their minimal numbers of generators as total multiplicities: each projective cover surjects and each indecomposable projective has bounded dimension. In particular some fixed S_e has unbounded multiplicity in the tops of the X_j. The cited trace result applies and gives an indecomposable radical bimodule Z with each late tr_A(X_j)⊂Z.

Put X_{−1} out of use. For j≥1 and every finite N the dimension-shift identification

    Ext_A^j(M,N) = stableHom_A(X_j,N)

holds: the usual first-extension quotient of Hom(X_j,N) by maps extending across its preceding projective agrees with the quotient by all projectively factoring maps, by Ext¹(X_(j−1),A)=0. In particular for j>i there are no stable maps X_j→X_i; use the full faithfulness of syzygy on sources in the regular left perpendicular. Hence every map X_j→T with `T∈add(A,X_0,…,X_i)` is projectively trivial for j>i.

By minimality, `dim Ext^(j−1)(M,S_e)` equals the multiplicity of Ae in P_(j−1) times `dim_k End(S_e)`. In `0→rad(Ae)→Ae→S_e→0` the middle term has zero positive Ext from M. Thus `Ext^j(M,rad(Ae))` is that same unbounded space for j≥2. Every actual map X_j→rad(Ae), followed by its inclusion in A, has image in both tr_A(X_j) and Ae, hence inside Ze when j is sufficiently large. Passing to stable Hom preserves surjectivity. This proves the displayed surjectivity of Ext without requiring that projective factorizations inside the two targets coincide. If either target had a right C-approximation, every map from X_j to it for all sufficiently large j would be projectively trivial, contrary to the unbounded spaces. Finite injective dimension of Ze is impossible by the nonvanishing. Were Ze of finite pd, regular left perpendicularity and a finite projective resolution of Ze would kill its positive Ext from M. Also `Hom_sg(M,N[j])=stableHom(X_j,N)` for j≥1, by the stabilization formula and the same full faithfulness on each high syzygy as source. Every object in thick_sg(M) has vanishing maps from M in all sufficiently large degrees, by singular self-orthogonality and exact triangles. This excludes Ze.

Finally the sum of the traces of the X_j in *any* sufficiently late tail is exactly Z. Since the finite-dimensional space Ze is their span after projecting the values to the column e, finitely many maps from those syzygies to Ze give a surjection from their direct sum. This is each time an explicit failure of stability of the marked thick subcategory under this ordinary quotient construction.

For the right B-module computation, each component of the inclusion X_j⊂P_(j−1), followed by a projective coordinate Ae_v→A, has image in tr_A(X_j). Thus every matrix entry of `d_j:P_j→P_(j−1)` lies in Z for all sufficiently large j. The cochain differentials of Hom_A(P_•,Y) adjacent to degree j are then both zero for every B-module Y. Apply this first with Y=B, then use the high-degree connecting isomorphism for `0→Z→A→B→0`, which is natural for the right A-action. Every map X_j→A has image in Z. Among these the maps factoring projectively into the target Z are exactly the sums of a functional X_j→A followed by right multiplication by an element of Z, giving the middle quotient in the formula. If `P_(j−1)=⊕_v(Ae_v)^(b_v)`, the right module on the right is `⊕_v(e_vB)^(b_v)`. This gives the full projective structure and its individual dimensions after multiplication by the column idempotent e.

For a symmetric algebra there is a more precise budget on approximations from a truncated orbit. Put s=dim stableEnd(M). Symmetric Tate duality makes the only nonzero complete self-Hom degrees 0 and −1, each of dimension s. If T is the sum of projectives and X_i with multiplicities m_i, surjectivity of `Hom(X_j,T)→Hom(X_j,rad(Ae))` therefore forces

    s(m_j+m_(j+1)) ≥ dim Ext^(j−1)(M,S_e),      j≥2.

This also holds with Ze as target at the sufficiently large indices. Thus the obstruction cannot be removed by using bounded multiplicities as more syzygy types are admitted.
