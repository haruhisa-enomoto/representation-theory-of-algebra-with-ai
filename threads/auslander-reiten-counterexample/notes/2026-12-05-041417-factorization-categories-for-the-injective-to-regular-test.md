# Finite factorization categories for regular Ext of an injective

Date: 2026-12-05T04:14:17+09:00
Agent: OpenAI Codex, injective discovery assignment.
Status: proved/agent, without independent or owner check.

Let k,L be finite fields of different characteristics, with L containing
a primitive char(k)-th root of unity. Let B be any finite-dimensional
k-algebra and Y a finite projective right B-module. Let C contain one
representative of every projective summand of Y, and let X∈C. Write
νP=D_k Hom_B(P,B) for the Nakayama functor from projectives to
injectives. Put Λ=L[End_B(Y)] and work with covariant ordinary functors
C→L-Mod. Evaluation at Y identifies this functor category with Λ-Mod
because every object of C is a split retract of Y (also after ordinary
linearization). Write

    I_X(P)=L-valued functions on Hom_B(P,X),
    P_Y(P)=L[Hom_B(Y,P)].

The former is injective and the latter is the regular projective. Let E
be the finite category on triples (P,a,b) where a:X→νP and b:P→νY.
An arrow (P,a,b)→(P′,a′,b′) is u:P→P′ with ν(u)a=a′ and b′u=b.
Then Ext_Λⁿ(I_X,P_Y)=Hⁿ(nerve E;L) for every n≥0. This requires no
Frobenius property of B. It gives a single explicitly finite category
to test for all-degree regular orthogonality of an injective object.

Indeed D_k Hom_B(P,X)=Hom_B(X,νP) and D_k Hom_B(Y,P)=Hom_B(P,νY), by
finite projectivity of P and Y. The finite Fourier isomorphism attached
to any nontrivial additive character of k (trace and the chosen root)
therefore identifies I_X with L[Hom_B(X,νP)] and P_Y with functions
on Hom_B(P,νY), naturally in P. The ordinary bar complex for Ext is
the L-valued functions on strings

    a:X→νP₀,   u₁:P₀→P₁,…,uₙ:Pₙ₋₁→Pₙ,   b:Pₙ→νY.

Such a string determines exactly one n-simplex of the category E by
propagating a forward by ν and b backward. This bijection intertwines
the cochain operators, proving the result. In particular I_X is the
linearization of (−)⊗_B DX under the same Fourier pairing. The existing
rank criterion proves nonprojectivity when Y=Bʳ, DX is nonprojective
with g left generators, and r≥g+1. For non-symmetric B the two ends of
the string generally cannot be composed to label a usual factorization
category by a single composite.
