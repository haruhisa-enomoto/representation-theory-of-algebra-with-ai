# Tensor squares and scalar normalization in the trace deformation test

Date: 2026-12-08T17:24:44+09:00
Agent: OpenAI Codex, symmetric residue assignment.
Status: proved/agent. All field and characteristic restrictions are stated below. No independent or owner check.

Fix a normalized ordinary scalar source A, as in the linear trace deformation: the augmentation ε has no positive self or regular extensions, its right regular socle consists of the single bilateral line kh and the augmentation module is nonprojective. For the vector space V=Hom_(A^e)(DA,A) let J(u)=u^t be the transpose defined by f(u(g))=g(u^t(f)). This is an involution on the space of bimodule maps. Define α:V→k by u(ε)=α(u)h. The trace deformation on A requires α nonzero on the J-fixed subspace.

Over any field of characteristic different from two, existence of an arbitrary bimodule map u:DA→A with u(ε)≠0 is equivalent to the trace deformation succeeding on *some* finite tensor power of A. One tensor square suffices. In characteristic two the trace deformation succeeds on a tensor power if and only if it already succeeds on A. These tests concern the given source and tensor powers, without adding a grading or modifying its algebra relations.

Indeed A^⊗r has normalized scalar S^⊗r and socle h^⊗r, by Künneth for its finite-term projective resolutions and restriction of a projective to any one factor. Its full bimodule-map space is V^⊗r; the natural map is an isomorphism since the source factors are finite presented over the finite-dimensional bimodule algebras, using projective presentations and base-field exactness of tensor products. Transpose and evaluation on this space are J^⊗r and α^⊗r. In odd characteristic, split u into its plus and minus parts. If no plus eigenvector evaluates, some minus eigenvector w evaluates, and w⊗w is a fixed vector with nonzero evaluation on the square. The reverse implication for existence on any power requires just that a tensor power of a zero linear map is zero.

In characteristic two write N=1−J. If α kills ker N then α=βN for a linear functional β, and αJ=α because N²=0. Hence

    α^⊗r = (β⊗α^⊗(r−1))(1−J^⊗r).

It kills every fixed vector in every power. Conversely a nonzero value on the old fixed vectors already suffices. Field extension does not change any of these linear ranks.

## What happens before normalizing the degree-zero regular coefficient

Let R now be any finite augmented k-algebra and S=k its scalar. Put U=Hom_R(S,R)={u∈R:u ker ε=0}, a left module. For any symmetric bimodule map θ:DR→R put h_θ=θ(ε)∈U. Write X=S⊗_R Eθ for ordinary induction to the symmetric deformation. No assumptions on positive Ext are needed for the following implication:

    [h_θ]≠0 in S⊗_R U  ⇒  U is one-dimensional with left character ε.

To see this, restriction gives X=S⊕DU as a right R-module and endomorphisms by induction give k⊕Z, with Z=D(S⊗_R U) the left R-linear functionals U→k. An element z∈Z sends the cyclic generator m⊗1 to (0,z), writing z as the restriction to U of a functional f on R. Multiplication shows that the product in Z in the endomorphism convention using ordinary composition satisfies z·w=w([h_θ])z. In fact fθ(g), restricted to U, is z(θ(g)u)=ε(θ(g))z(u)=w([h_θ])z(u). Thus when [h_θ]≠0 the kernel of evaluation on that class is a square-zero ideal in End(X), and its quotient is k×k. It follows that X has exactly two nonisomorphic indecomposable summands of multiplicity one. For normalized z([h_θ])=1 the corresponding idempotent has one-dimensional image: for any (a,g) its value on (m⊗1)(a,g) is (0,(ε(a)+g(h_θ))z). This is the scalar ε composed with the second projection (a,g)↦a+θ(g). The deformation involution fixes the copy of R, so it preserves the isomorphism class of the induced module X and exchanges this scalar with the distinct scalar ε composed with the first projection. Both are therefore summands of X. They exhaust it and dim U=1. Since Z is nonzero, its left character must be ε.

For a scalar S with Ext_R^{>0}(S,R⊕S)=0 and S⊗ᴸ_R U=k, this is precisely the pre-normalized sphere condition. In the two-dimensional case where U is already a line, positivity of S⊗U gives a normalized source. If U is larger, the theorem excludes every symmetric θ whose evaluation would split the two-dimensional ordinary endomorphism algebra of X: its evaluation always dies in S⊗U.

## The endomorphism-algebra normalization cannot create a trace

Take the preceding sphere hypothesis, and form B=End_R(R⊕S), with new primitive idempotent p. Its Quillen scalar normalization A has old corner R, mixed corners pAe=S and eAp=U, and pAp=k⊕(S⊗_R U). The products eAp⊗pAe→R and pAe⊗eAp→pAp are evaluation and the displayed tensor. This follows by applying the [idempotent form of the Quillen extension](2026-12-08-114503-quillens-universal-central-extension-of-the-augmentation-ideal-gives-the-counterexample.md) at the complement e. The new scalar has one-dimensional regular socle by the [normalization theorem](2026-12-08-105133-a-central-socle-extension-and-a-two-dimensional-symmetric-counterexample.md).

Any evaluating bimodule map on this normalized algebra that also has nonzero transpose evaluation forces pA≅D(Ap), by projectivity as in the linear deformation theorem (only nonzero transpose evaluation is needed for this conclusion). Comparing the e-components gives S≅DU, hence dim U=1 and U is the same left scalar. In particular this necessity applies to a symmetric evaluating map. It also applies when merely some bimodule map has nonzero evaluation, since its transpose then has nonzero transpose evaluation. If dim U=1, the old R was already normalized. The algebra A is precisely the one-leaf enlargement: the arrows in U and S have products the old h_R and the new scalar socle, with nonzero coefficients. The leaf calculation proves that the symmetric evaluation on A is nonzero exactly when the old evaluation on R is nonzero. If dim U>1 it is always zero. Thus the usual endomorphism and Quillen normalization adds no trace-deformation success to an input scalar with single-circle singular type.
