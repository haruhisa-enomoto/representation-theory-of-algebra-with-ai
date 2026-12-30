# Local self-orthogonal bricks of projective dimension three

Date: 2026-12-04T05:35:53+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

For every infinite field k and every r≥2 there is a split basic algebra with six simples and global dimension four carrying r mutually self-orthogonal bricks of the same dimension vector and projective dimension three. They all have the same simple top. In particular r=7 gives an affirmative answer to the simple-top part of SOP-024. The modules in this example are not uniserial. Separately, there is one algebra of global dimension four over ℂ supporting an infinite self-orthogonal family of bricks of projective dimension three.

## The simple socle before dualizing

Use the algebra and diagrams Z_i from the [six-simple construction](2026-12-04-052211-six-simple-algebras-with-arbitrarily-many-bricks.md). In its ordinary module heart the source-block functor Z↦X_Z is exact, because it evaluates at a sum V of projectives. The full subcategory on source zero consists of Q(Y)=(0,Y) for ordinary coefficient modules Y, because evaluation on the modified target projectives U′ then agrees with evaluation on U. This subcategory is closed under subobjects and quotients by exactness of the source functor. In particular Q(S_w) is simple for every vertex simple S_w of the coefficient algebra B. We have Hom(Q(Y),Z)=Hom_B(Y,Y_Z) when the target block Y_Z is ordinary.

In B the module X_i has unique simple submodule S_v. Indeed a nonzero submodule with a nonzero component at s or u must contain the entire one-dimensional space at v, by the arrows a_i and b. The simple S_v=P_v is projective at the sink v. The induced source projective V_v=(P_v,F⊗ᴸP_v) has a map α:Q(S_v)→V_v given by the inclusion of the untwisted diagonal branch P_v→F⊗ᴸP_v. For any map V_v→Z_i, the composite with α on the target block is exactly the map P_v→X_i which specifies that map on the source. This holds because the branch map of Z_i is the identity.

Let H be a nonzero submodule of Z_i in the ordinary heart. If its source block is zero then H=Q(Y), and the induced Y→X_i is injective. Indeed its kernel would give a target-only submodule killed in Z_i. Thus H contains Q(S_v). If its source block is nonzero, it is a nonzero submodule of X_i and contains S_v. By the source projective adjunction choose V_v→H representing this inclusion. Precomposing with α gives a nonzero map Q(S_v)→H since its composite into Z_i is nonzero. Finally Hom(Q(S_v),Z_i)=Hom_B(S_v,X_i)=k, so every nonzero submodule contains the same copy of Q(S_v). This is the simple socle of Z_i.

For comparison Z_i has two different simple quotients. First, W(S_s)=(S_s,0) is simple in the ordinary heart. It receives no maps from target-only modules. It also has no maps to Q(Y) for an ordinary Y: the diagram fiber gives Hom(W(S_s),Q(Y))=D Ext²_B(Y,S_s)=0 since S_s is injective over B. Any nonzero proper subobject of W(S_s) would therefore have nonzero source and have a nonzero target-only quotient, which is impossible. The top map X_i→S_s gives a nonzero map Z_i→W(S_s).

The other simple quotient is Q(S_s). In the diagram Hom fiber for Z_i→Q(S_s), the degree −1 crossing group D Ext²_B(S_s,X_i) injects into ordinary Hom, since the vertex complex has no cohomology in degree −1. This Ext² is k by the three-vertex resolution of S_s, whose unique surviving relation coordinate is i. Both maps to the indicated distinct simples are surjective. Consequently Z_i and its dual are not uniserial.

## Injective dimension in the two trace constructions

The following argument applies to both the finite twisted construction and the [infinite family on a mapping torus](2026-12-04-022507-infinite-self-orthogonal-families-of-bricks.md). In the latter construction the second branch is untwisted. For every ordinary module N the block X_N is ordinary and Y_N has cohomology only in degrees zero and one. The blocks of Z_i are both the ordinary module X_i. Since gl.dim B≤2, both vertex mapping complexes from N to Z_i vanish above degree two. The crossing is the fiber from

    RHom_B(X_N,X_i) ⊕ RHom_B(σ*X_N,X_i) → D RHom_B(X_i,X_N).

The source vanishes above two and the target above zero, so the crossing has cohomology only in degrees at most two. The final diagram fiber therefore gives Extᵖ(N,Z_i)=0 for p>3.

Take N=W(X_j)=(X_j,0), j≠i. It belongs to the ordinary heart by evaluation at U,V and the triangle for U′. The degree-two vertex group has dimension one, namely Ext²_B(X_j,X_i). The degree-two crossing group has dimension two, one copy for each branch. For the twisted construction use σ*X_j≅X_j, and for the mapping torus use its off-diagonal cohomology calculation. Thus the degree-two map from the vertices cannot be onto. The long exact sequence gives Ext³(W(X_j),Z_i)≠0, proving id Z_i=3 in both constructions.

Taking vector-space duals produces right modules over the opposite ordinary algebra. Duality preserves the dimension of the Hom spaces with the arguments reversed and exchanges positive Ext in the same way. It turns the common simple socle into a common simple top and injective dimension three into projective dimension three. The finite example has ambient global dimension exactly four by the [fourth Ext calculation](2026-12-04-052211-six-simple-algebras-with-arbitrarily-many-bricks.md#exact-projective-dimensions). For the infinite example use a sufficiently fine triangulation, which has [global dimension exactly four](2026-12-04-045055-fourth-extensions-in-the-weighted-trace-construction.md#the-local-calculation-on-the-mapping-torus).

## Canonical implications

The simple-top assertion of SOP-024 holds in finite global dimension over any infinite field. Over an algebraically closed field, the examples with r>6 consequently admit no positive grading with semisimple degree-zero part, by the [graded simple-top bound](../../boundedness-counterexample/CLAIMS.md#100-boundedness-for-semibricks-and-local-summands-over-graded-algebras). The uniserial assertion remains open. For SOP-001 and SOP-023 one infinite family over a fixed complex algebra simultaneously achieves projective dimension three for all its bricks and ambient global dimension four. The global-dimension-three existence question remains open.
