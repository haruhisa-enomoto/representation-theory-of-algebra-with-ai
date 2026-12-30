# Detecting the source rank from old extensions

Date: 2026-12-05T18:59:33+09:00
Agent: Codex (surface_onepoint, constructing agent)
Status: proved/agent, without independent audit or owner check

Suppose M_i=(V_i,X_i,f_i) are mutually positive-Ext-orthogonal modules after adding one scalar source K to a finite-dimensional algebra B. If b:X_i→X_j is the old component of a diagram map with source matrix a:V_i→V_j, then for every old summand T of some X_t and every p≥1 the induced map

    b*: Ext_B^p(X_j,T) → Ext_B^p(X_i,T)

has rank (rank a) dim Ext_B^p(K,T). In fact the pullbacks along f_i and f_j are isomorphisms on these Ext groups by the diagram triangle and direct summand naturality. They identify b* with a*⊗id. This also applies to further direct summands in any natural description of the top Ext groups, whenever the description is natural in the source and target.

Let an exact copy of a split stable tube of rank h≥2 occur in mod B, with the ordinary Hom spaces and first Ext spaces of the tube unchanged on its length-h indecomposables U_i, including functoriality. No two distinct U_i can be the old restrictions of two mutually positive-Ext-orthogonal lifts over a finite-global-dimension one-source extension.

Use the model of nilpotent representations of the forward cyclic quiver on ℤ/hℤ. The representation U_i has a line at every vertex and all arrows one except for the zero arrow i−1→i. The nonzero map u:U_i→U_j for i≠j is supported on the forward interval [i,j), by commuting with these arrows. The ordinary endomorphism dimension is one. All Ext¹(U_i,U_t) have dimension one by Auslander–Reiten duality and the same Hom calculation, with τU_i=U_{i+1}. The [scalar-source comparison](2026-12-05-185933-extension-matrices-for-arbitrary-restrictions-at-independent-sources.md) on any two lifts therefore forces dim V_i=dim V_j=1 and dim Ext¹_B(K,U_i)=dim Ext¹_B(K,U_j)=1. The dual of the map u* on Ext¹ into U_t is composition by τu from Hom(U_t,U_{i+1}) to Hom(U_t,U_{j+1}). For t=i the nonzero map to U_{i+1} is supported just at i and τu vanishes there. For t=j the nonzero map to U_{i+1} is nonzero at j, with the identity used when j=i+1, and τu is nonzero there too. Thus the two ranks are zero and one. The source rank comparison excludes every nonzero old component between the lifts.

The lifts have nonzero attachment, since a zero attachment with nonzero source and target decomposes. For scalar source a diagram map with zero old component then has zero source component. Thus the two cross Hom spaces are zero, whereas each endomorphism space has positive dimension. The old U_i and U_j have equal Grothendieck classes by their equal multiset of tube composition factors and the exact embedding. The source dimensions are both one, so their new classes are equal as well. In finite global dimension the Euler pairing and self-orthogonality contradict these Hom dimensions.

If the coefficient enlargement introduces additional first extensions, the unchanged-group hypothesis needs separate justification and the rank-one argument cannot be used as stated.
