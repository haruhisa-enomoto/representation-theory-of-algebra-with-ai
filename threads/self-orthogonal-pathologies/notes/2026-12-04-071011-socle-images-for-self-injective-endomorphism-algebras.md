# Socle images for self-injective endomorphism algebras

Date: 2026-12-04T07:10:11+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Let A be a finite-dimensional algebra over an algebraically closed field, let M be a basic finite right module with indecomposable summands M₁,…,Mᵣ, and assume E=End_A(M) is self-injective. Endomorphisms multiply by composition. Associated with the Nakayama permutation of E is a family of r nonzero A-modules Uᵢ, each an image of a map between two summands of M, satisfying

    dim Hom_A(Mⱼ,Uᵢ) = δᵢⱼ,       dim Hom_A(Uᵢ,Mⱼ) = δ_{π(i),j}.

The Uᵢ are a semibrick: their endomorphism rings are k and all cross-Homs are zero. If E is weakly symmetric, every brick summand of M is Hom-orthogonal in both directions to every other summand. Consequently an oversized finite-pd self-orthogonal module consisting of bricks cannot have symmetric or weakly symmetric endomorphism algebra.

## The socle maps

Write eᵢ for the idempotent selecting Mᵢ. The algebra E is basic and split. Each indecomposable projective right E-module eⱼE is injective with simple socle, and the simple types of these socles run through the simple modules once. Let π(i) be the index whose projective has socle of type i. The left and right socles of the regular bimodule E agree. Indeed E is Frobenius: its regular right module is the sum of all indecomposable injectives once and hence is isomorphic to DE. A Frobenius functional identifies either socle with the annihilator of the radical under its associative pairing; the Nakayama automorphism preserves the radical. More explicitly, if x annihilates rad E on the right, then for a in rad E and every b, the Frobenius functional on bax equals its value on xν(ba), which is zero. Nondegeneracy gives ax=0. Equality follows by the left-right symmetric argument.

Choose a nonzero generator zᵢ of e_{π(i)} soc(E) eᵢ. As a map Mᵢ→M_{π(i)} it has image Uᵢ. All radical maps out of M_{π(i)} kill Uᵢ. Composing a map from Mⱼ to Uᵢ with the inclusion in M_{π(i)} therefore gives a map in the left socle of E, hence in its right socle. In that row only column i can contribute, with one-dimensional space spanned by zᵢ. The surjection Mᵢ→Uᵢ realizes this generator. For maps out of Uᵢ, precompose with that surjection and use the right annihilation of zᵢ by the radical. Only the row π(i) of column i contributes, and the inclusion Uᵢ→M_{π(i)} realizes it. Finally a map Uᵢ→Uⱼ is determined by precomposition with Mᵢ→Uᵢ. The first formula forces it to vanish for i≠j and bounds the diagonal dimension by one.

If π(i)=i and Mᵢ is a brick, the nonzero socle endomorphism zᵢ is a scalar isomorphism. Hence the radical kills eᵢ on both sides. All morphisms between distinct summands are radical, proving the asserted orthogonality. For weakly symmetric E the permutation is the identity; symmetry implies this condition. If all Mᵢ are bricks, E is thus a product of copies of k. For a self-orthogonal M of finite projective dimension the Euler pairing with the Mᵢ then gives the identity matrix, so their perfect classes are independent and r≤n(A).

## Euler tests in finite global dimension

Now suppose A has finite global dimension, M is self-orthogonal and r>n(A). For at least r−n(A) indices i some positive Ext_Aᵖ(M,Uᵢ) is nonzero. Indeed each index with vanishing in all positive degrees yields an integral Euler functional χ(−,Uᵢ) taking value δᵢⱼ on [Mⱼ]. Those functionals are independent. Dually at least r−n(A) indices have some nonzero Ext_Aᑫ(Uᵢ,M), by applying χ(Uᵢ,−). The two subsets of indices may differ.

In fact the nonzero degrees must satisfy p<pd M and q<id M. If d=pd M>0, the surjection Mᵢ→Uᵢ gives Extᵈ(M,Mᵢ)→Extᵈ(M,Uᵢ) onto; the source vanishes. The inclusion Uᵢ→M_{π(i)} gives the dual assertion. Thus in projective dimension three each first-direction defect occurs in degree one or two.

## The module over its endomorphism algebra

There are two further restrictions on an oversized example. First, M cannot be projective as a left E-module. To see this, suppose it were projective and apply −⊗_E M to a projective resolution and an injective coresolution of the simple right E-module Sᵢ. Both sequences remain exact. In particular Sᵢ⊗_E M identifies with Uᵢ: factor the socle map eᵢE→e_{π(i)}E through its image Sᵢ before tensoring. The projective resolution supplies arbitrarily long exact sequences ending at Uᵢ with every preceding term in add M. Dimension shifting along this resolution in the second variable of Ext(M,−), using Ext^{>0}(M,M)=0 and finite pd M, shows Ext^{>0}(M,Uᵢ)=0. The Euler tests give r≤n(A).

Second, the right action map Aᵒᵖ→End_E(M) cannot be onto, even if faithfulness on the A side is not assumed. As a left E-module M is faithful. Evaluation on a finite basis of M embeds E in a finite direct sum of copies of M as left E-modules. This embedding splits by self-injectivity, so all r indecomposable left E-projectives belong to add(_E M). The number of simple types of End_E(M) equals the number of distinct indecomposable summands of this left module, hence is at least r. Surjectivity would give it at most n(A) simple types. This second obstruction needs no homological dimension bound or self-orthogonality.

## Canonical implications

For SOP-027 symmetric endomorphisms are excluded for oversized families consisting of bricks, including both known brick constructions. Any self-injective example in finite global dimension requires a nonprojective left module over its endomorphism algebra, failure of the double centralizer map, and the positive Ext defects at the socle images described above. The symmetric and self-injective existence questions for unrestricted summands remain open.
