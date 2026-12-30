# Two stable bricks and a thirteen-dimensional test of mixed extensions

Date: 2026-12-04T13:45:54+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Let A be a finite-dimensional algebra over k with n=id(_A A)<∞. Let X₁,X₂ be the only two nonisomorphic noninjective indecomposable types of the n-th right cosyzygy Z_n. Suppose both have stable endomorphism ring k, where stable means modulo injectives, and suppose Extʲ(Z_n,Z_n)=0 for j≥2. If the stable Hom spaces in both directions between X₁ and X₂ have dimension at most one, then id(A_A)=n. In a failure the stable maps in the direction specified below form a space of dimension at least two. The Ext hypothesis holds automatically at n=2.

## A single stable arrow cannot support the two required loops

Put X=X₁⊕X₂, E=End_A(X) modulo injective factorizations, J=rad E and M=Ext¹(X,X) with left pushforward and right pullback. The [one-sided top theorem](2026-12-04-133630-universal-extensions-from-the-one-sided-tops-of-the-first-ext-bimodule.md) shows that a failure requires two distinct labels i,o. The right top M/MJ is supported exactly at i as a right module and e_i(M/MJ)e_i≠0. The left top M/JM is supported exactly at o as a left module and e_o(M/JM)e_o≠0. Moreover M⊗_E M=0.

The only nonzero radical entries are between distinct vertices and J²=0. Indeed a composite returning to its initial indecomposable is in the radical of its endomorphism division algebra, which is zero. Since the right module M is generated at i, its o-component is radical and is annihilated by J. Since the left module M is generated at o, its i-component is radical and is annihilated by J. Consequently the opposite-direction arrow space e_o J e_i acts trivially on both sides. What remains is the path algebra K on i→o with arrow space W=e_i J e_o; right K-modules send the i-fibre to the o-fibre. A zero-dimensional W contradicts the two nonzero components. If W has dimension one, M as a right module contains the indecomposable representation (k→k) with identity arrow: its o-fibre is nonzero and the arrow surjects onto that fibre. The dual of M as a left module, considered as a right module, also contains this representation: its i-fibre is nonzero and the arrow out of it is injective. These statements follow by splitting a single linear map into its kernel, rank and cokernel. It follows that Hom_K(M,D M)≠0, contradicting D(M⊗_E M)=0. This proves dim_k e_i J e_o≥2 under a failure. The arrows tested are stable maps X_o→X_i.

## A finite algebra in which all mixed extension replacements have self-extensions

The bound of two is attained by genuine extension groups. The example also tests the stronger hypothesis of vanishing *derived* tensor square over the endomorphism algebra. It works over every field.

Let E be the path algebra of the two-arrow Kronecker quiver 1⇉2, composing paths in traversal order. Let U,V be thin left E-modules on the two vertices with arrow pairs (1,0) and (0,1), respectively. A left module lets an arrow act from its vertex-2 fibre to its vertex-1 fibre. There are no maps V→U, by the two arrow equations, and no extensions of V by U, by the hereditary Euler form on their common dimension vector (1,1).

Adjoin two distinct sinks p,q to E with incoming left columns U,V. More precisely B₀ has diagonal algebras E,k,k and off-diagonal blocks e B₀ p=U and e B₀ q=V, where e=e₁+e₂; the other off-diagonal blocks are zero. It has dimension ten. Freely adjoin an arrow z:p→q, or equivalently set

    B = B₀ ⋉ (B₀p ⊗_k qB₀).

There is no path q→p. This adds the three dimensions of B₀p and gives an ordinary thirteen-dimensional algebra. It is directed, so it has finite global dimension. Inflate X_i=e_i B₀ along B→B₀ for i=1,2. Their endomorphism algebra is E by restriction to B₀. Their projective resolutions are

    0 → (e_iU)⊗_k qB → e_iB → X_i → 0.

The kernel consists of paths using z and q is a sink. The restriction Hom_B(e_iB,X_j)→Hom_B((e_iU)⊗qB,X_j) is zero because z acts by zero on X_j. Hence the first self-Ext of X=X₁⊕X₂ is the E-bimodule M=V⊗_k D U, and the higher Ext groups vanish. Its derived tensor square over E vanishes: D(DU⊗ᴸ_E V)≅RHom_E(V,U)=0 on left modules. Both one-sided top graphs have their required loops at different labels.

Every nonzero module Y in the extension closure of X₁,X₂ has self-Ext in degree one. If its filtration has a copies of X₁ and b copies of X₂, the degree-zero Hom matrix for the two original objects has diagonal (1,1) and off-diagonal entries 2 and 0, while each of the four first Ext spaces has dimension one. Bilinearity of the Euler form gives

    χ_B(Y,Y) = a²+2ab+b² − (a+b)² = 0.

Such a Y has projective dimension at most one, so dim Ext¹_B(Y,Y)=dim End_B(Y)>0. Thus this example excludes every finite sequence of mixed extensions and coextensions whose proposed rigid replacement is filtered by these two modules. It supplies no asymmetric algebra.

Two necessary canonical properties distinguish this example. At excess one, the actual Z_n has projective dimension n+1. Also the evident map B→E kills the two terminal vertices, and is a homological epimorphism: the inflated left E-regular module is Be, projective on the left, since there are no paths from p or q to the old vertices. Thus Q=M inflated via this action has Q⊗ᴸ_B Q=0. In the actual localization, degree one at the top forces Q to be a direct summand of Tor₂^A(Q,Q), by [the multiplication-kernel theorem](../CLAIMS.md#13-the-localization-unit-controls-the-first-nonzero-self-tor). The example misses this particular return, even though the two one-sided radical cycles and all the indicated extension groups occur for ordinary modules.
