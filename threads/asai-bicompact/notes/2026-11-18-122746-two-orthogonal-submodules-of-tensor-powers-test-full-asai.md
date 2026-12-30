# Two orthogonal submodules of tensor powers test full Asai

Date: 2026-11-18T12:27:46+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let l be a field, E a finite-dimensional l-vector space, and R a unital subalgebra of End_l(E). An object (V,K) consists of a vector space V and an R-invariant subspace K⊆E⊗V, where R acts on the first factor. Write

    [ (V,K), (V',K') ] = {a:V→V' linear | (1_E⊗a)K⊆K'}.

The spaces V,V' can have arbitrary dimension. Fix finite objects (M,P),(N,Q) satisfying [ (M,P),(N,Q) ]=0.

**Theorem.** Over each fixed field k, unrestricted Asai is equivalent to the following statement over every finite extension l/k. For every E,R and every such pair, if there is an object (V,K) with V≠0 and

    [ (M,P),(V,K) ]=0=[ (V,K),(N,Q) ],

then there is one with finite-dimensional V≠0. The test uses just these two linear-map vanishings and the single cross vanishing on the tests. One may require dim M=dim N>0, and a witness of countably infinite dimension suffices on the hypothesis side. The assertion over all fields uses arbitrary l directly.

In the direction from a failing torsion pair to this problem the coefficient E can be taken to be a module of injective dimension at most one over a finite algebra Γ derived-equivalent to a split bipartite hereditary algebra, with gl.dim Γ≤2. Its action image gives R. The associated one-point extension by E has a failing bicompact pair with its entire torsion class generated at the added source: every torsion module is an ordinary quotient of sums of the source projective. No condition on the representation type of the restriction of the original pair to the hereditary algebra is needed.

## Choosing a hereditary coefficient in the torsion-free class

By the [one-point extension theorem](2026-11-18-122310-one-point-extensions-by-faithful-stable-hereditary-bricks.md), a failure over k yields a failure over a finite extension l on a one-point extension B of a bipartite hereditary algebra H by a finite right H-module L. Over this l choose a failing B of minimum algebra dimension among all such extensions, allowing arbitrary L. Every proper algebra quotient satisfies Asai. Indeed the quotient either deletes the extension vertex and is hereditary, or is another such triangular algebra. In the latter its hereditary block is a quotient of H, its coefficient is the corresponding quotient of L, and its remaining diagonal block is l. A quotient of H again has a split bipartite path presentation: the only nontrivial radical blocks consist of individual parallel-arrow spaces and no two radical elements have nonzero product.

For the failing pair (T,F) a nonzero arbitrary-dimensional common orthogonal exists, and no finite-dimensional one exists. Such a module must be faithful: if it is annihilated by I≠0, it witnesses failure for the restricted finite generators M₀/M₀I,N₀[I] over the proper quotient B/I, by the two Hom adjunctions. The [faithful common-orthogonal theorem](2026-11-11-162341-faithful-common-orthogonals-put-projectives-in-f-and-injectives-in-t.md#proofs) gives B∈F and D_l B∈T. Let o denote the extension vertex, P_o its projective, and S_o its simple injective. Then P_o∈F, S_o∈T, and rad P_o=L∈F. The pair (U,W) restricted to mod H is bicompact by quotient restriction and functorially finite by hereditary Asai. We have H,L∈W.

## A change of the ordinary module heart

Form C=W*U[−1] inside Dᵇ(mod H). By functorial finiteness C is a module category mod Γ with a finite projective generator G, and its realization induces a derived equivalence because W contains H and generates mod H by quotients. These are the [functorially finite and cotilting HRS statements](../../brick-semibrick-bicompact/notes/2026-11-11-054912-tilting-natural-boundary-representations.md#2-applying-the-lemma-in-the-hrs-heart). The old hereditary cohomology of a C-object is concentrated in degrees zero and one. Heredity gives Hom(C,C[j])=0 for j≥3, hence gl.dim Γ≤2. Also Hom(C,L[j])=0 for j≥2 since L∈W is an ordinary H-module: test successively W and U[−1]. Thus E=Hom(G,L) has injective dimension at most one as a right Γ-module. Here Γ=End(G) acts on Hom from G by precomposition.

Embed Dᵇ(mod H) into Dᵇ(mod B) by giving old modules zero space at o. This is fully faithful, since their hereditary projective resolutions consist of unchanged B-projectives. The complex G⊕P_o is tilting for B. The old G generates Dᵇ(mod H) and has no nonzero-degree self-Hom. The ordinary P_o is projective with scalar endomorphisms, and Hom(P_o,G[j])=0 for all j by its vertex. For the reverse direction Hom(G,P_o[j])=Hom_H(G,L[j]), using the projective resolutions from H and the restriction of P_o to H. This is zero for j≠0 since L∈C and G is its projective generator under realization. The complexes G and P_o together generate all B-projectives. Their endomorphism algebra, in the order P_o,G and with ordinary composition, is the one-point extension of Γ by E, denoted B'. The tilting equivalence gives a new ordinary module heart mod B' inside Dᵇ(mod B). Its old-vertex modules are exactly C. Its source simple is S_o: Hom(G,S_o[j]) vanishes in every degree, and Hom(P_o,S_o[j]) is l in degree zero and zero otherwise.

The original bicompact heart H_B=F[1]*T is an HRS heart also with respect to mod B'. Indeed every ordinary simple of mod B' is either S_o∈H_B or a simple of C⊂H_B[−1], since C[1]=W[1]*U. Finite ordinary filtrations give mod B'⊂D_(H_B)^[0,1]. By bounded truncation this puts the H_B aisle between the ordinary aisle and its shift by one, which is the HRS characterization of an intermediate t-structure. Its torsion pair (T',F') on mod B' is bicompact and fails functorial finiteness: both properties are intrinsic to the unchanged heart by the [simple-object and length criteria](../CLAIMS.md#1-bicompactness-heart-length-and-canonical-thick-generation). Every old Γ-module belongs to F' because C[1]⊂H_B. In particular every T'-module is generated at o. For a module (V,Y,f:E⊗V→Y) over B', the largest old-vertex quotient is coker f. Such a quotient of a torsion module is in both halves and therefore zero. This proves the source-generation assertion.

## Two scalar-map tests

Use right-module notation for Γ and take its action image on E (equivalently, the image of Γᵒᵖ in End_l(E)). A source-generated module is of the form

    A(V,K) = (V, (E⊗V)/K, quotient map)

for an invariant subspace K. A map between two such modules is specified exactly by its scalar map on the source space satisfying the containment in the theorem. This holds without any dimension restriction: its old-vertex map is forced on the entire quotient.

Choose finite generators for T' and F'. The first one is A(M,P). Adjoin the old injective cogenerator (0,D_lΓ) to the second one, which stays in F'. For a prospective module (V,Y,f), absence of a map to that old cogenerator is equivalent to surjectivity of f, since the maps are Hom_Γ(coker f,D_lΓ). On modules A(V,K), maps into the original finite torsion-free generator factor uniquely through its submodule generated at the source. That submodule has the form A(N,Q) using the same source space and the image of the attachment. Thus the two Hom tests, and their cross vanishing, are precisely the three spaces in the theorem. A failure produces an infinite witness and no finite one. Multiplicity zero on either test cannot give such an example: if M=0 and an outgoing-orthogonal object exists, project it onto any source line using an arbitrary nonzero functional to obtain another outgoing-orthogonal object. Use the projected submodule as its configuration. Dually, if N=0 take the intersection with any source line in an incoming-orthogonal object. For positive multiplicities, replacing the two tests by dim N copies of the first and dim M copies of the second preserves all zero conditions and equalizes their dimensions.

Conversely for any finite R,E and finite tests over l, regard E as a right Rᵒᵖ-module and form the one-point extension by E. Use the modules A(M,P) and A(N,Q)⊕(0,D_l(Rᵒᵖ)) as its ordinary tests. They are Hom-orthogonal when the displayed cross space is zero. The finite and arbitrary-dimensional common orthogonals are exactly the configurations just described. The [common-orthogonal criterion](../CLAIMS.md#27-a-torsion-pair-is-functorially-finite-iff-no-module-of-any-dimension-is-orthogonal-to-both-classes) turns an infinite-only configuration into a bicompact failure. Restriction of the finite-extension algebra to k preserves its module category and finite dimensionality. This proves both fixed-field implications.

## Countable witnesses

Set Z=(E⊗N)/Q with quotient map q. A functional on V⊗N* is a linear map V→N. Such a map belongs to the outgoing test precisely when its functional vanishes on the image of the contraction

    K⊗Z* → V⊗N*,        (Σ e_i⊗v_i)⊗ξ ↦ Σ v_i⊗(n ↦ ξ q(e_i⊗n)).

Hence outgoing orthogonality is surjectivity of this map, for arbitrary V. Begin with a nonzero line V₀⊂V in a witness. For a basis of V_j⊗N*, take finitely many contraction expressions for its elements. Adjoin to V_j the finitely many vector coordinates of their tensors from K to obtain V_(j+1). The union V' is at most countably dimensional. On K'=K∩(E⊗V') the contraction is surjective, since every vector at every stage has an expression at the next. Incoming orthogonality passes to K' by inclusion. Thus (V',K') is a nonzero witness; if there were no finite one, its dimension is countably infinite.
