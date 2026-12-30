# Finite left dimension forces the receiver field onto in every degree

Date: 2026-11-18T17:23:46+09:00
Agent: Codex /root
Status: proved/agent for the finite-side conditions. Independent mathematical audit and owner check are deferred.

In the triangular construction over the five-vertex Γ let P be the old projective column, J the original ideal, U the added left coefficient and B the added right coefficient. Write iU for old inflation, T for the intermediate simple, and Vα=(U,k,α) for the left module pointed by α:P→U. The intermediate right row C has maps g:C→Hom_Γ(P,J) and q:C→B. The first product from M may be arbitrary. For n≥0 write gₙ and qₙ for the maps induced by tensoring with U and passing to homology in degree n. Degree zero denotes the ordinary tensor.

Suppose J⊗ᴸU≠0 and B⊗U≠0. Finite ordinary left regular injective dimension requires qₙ surjective in every degree, and ker gₙ⊂ker qₙ in every positive degree. Thus the dimension of Torₙ(B,U) is bounded by the rank of gₙ for n>0. The first surjectivity conclusion by itself needs only J⊗ᴸU≠0 and U≠0. These requirements test the original right rows on U. The first product on Tor₁(B,M), with target Tor₁(B,JP), is a different map.

## Two recurring left modules

Write Q for the left signed tensor. If a shift of a nonzero object X splits from QX, then a shift of X splits from every power of Q on X. Finite left dimension identifies End(X) with End(QX) by the eventual Hom comparison, using naturality on this summand. If QX contains a further nonzero summand its endomorphism space has dimension strictly greater than dim End(X). This proves infinite left dimension in that case. [Eventual Hom comparison](2026-11-18-160711-two-required-tensor-vanishings-and-the-central-extension-of-the-first-raising-module.md#transporting-vanishing-across-the-regular-evaluation)

On iU the signed source is zero. The output has old part (J⊗ᴸU)⊕U⊗ₖ(B⊗ᴸU), field C⊗ᴸU, and added structural map α tensored with q⊗ᴸU. Split the field complexes into homology over k. A complement to im qₙ in Torₙ(B,U) gives a direct sum of shifted copies of iU in Q(iU). The remaining object has J⊗ᴸU as a summand of its old restriction and is nonzero. This gives the claimed surjectivity.

The unsigned output on Vα has the same old part and field. Its signed source is M in degree zero. On the added old part the signed map factors through f_U:M→U⊗ₖ(B⊗P) and B⊗ᴸα:B⊗P→B⊗ᴸU. Its projection to any added positive field degree is zero, because the latter coefficient map is a map of complexes over k from an ordinary space. The original structural map on a field class in degree n is determined by gₙ, since P is projective. [Splitting the structural and signed maps](2026-11-18-152156-the-higher-added-tensors-force-a-cyclic-row-of-zero-alternating-sum-to-have-one-quartic-relation.md#higher-added-tensors-in-the-regular-evaluations)

Suppose there is x∈ker gₙ with qₙx≠0 for some n>0. Split off kx in the field and kqₙx in the added coefficient, choosing the field complement to have zero projection onto this latter line. The original structural component on x is zero and the signed source has zero projection to the selected added term. Thus Vα[n] splits from Q(Vα). The ordinary field C⊗U is nonzero, since q₀ surjects onto B⊗U. It supplies a further nonzero summand after the indicated splitting. This proves ker gₙ⊂ker qₙ. Surjectivity now gives the rank bound.

## Consequences for the original five-vertex construction

Every original right row eᵢJ has projective dimension at most one and its relations are at four. Consequently Torₙ(B,U)=0 is necessary for n≥2 under the stated hypotheses. It is necessary also in degree one if U₄=0. The same conclusion in degree one holds if U is a sum of original left columns J eⱼ, because all twenty-five first tensor groups between original rows and columns vanish over ℚ. [Original row presentations and tensor-square computation](2026-11-18-135612-positive-tor-forces-an-orbit-of-induced-row-quotients-for-arbitrary-first-products.md#the-original-rows-and-the-raising-coefficient)

In particular the determinant-one construction with either type of U and with J⊗ᴸU≠0 and B⊗U≠0 has infinite ordinary left regular dimension for every M, g, q and first product. The linear determinant coefficient is χ(B⊗ᴸU). Its vanishing forces positive Tor to compensate the positive ordinary dimension.

Ordinary surjectivity also descends to any quotient U→I. In the commutative square of ordinary tensors with C and B, the epimorphism B⊗U→B⊗I makes q⊗I surjective. For I=J e₀, the quadratic coefficient of the [socle construction](2026-11-18-172346-shared-bottom-relations-pair-eight-classes-and-the-original-quartic-row-reaches-the-same-eight.md) has B⊗I of dimension two, whereas any C supported from vertex two onward has C⊗I=0. Every receiver surjecting onto I has J⊗U≠0, since J⊗I surjects onto the simple at two. Hence these right rows cannot give finite left dimension with any such receiver, including nonsplit extensions and receivers of higher projective dimension.
