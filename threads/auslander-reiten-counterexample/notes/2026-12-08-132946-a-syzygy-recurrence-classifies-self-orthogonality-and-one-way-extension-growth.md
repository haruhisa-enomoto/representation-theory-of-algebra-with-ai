# Two self-orthogonal modules and the exponential growth of the extensions between them

Date: 2026-12-08T13:29:46+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent over every field, without independent or owner check.

For each integer l≥1 the [one-sink construction](2026-12-08-125312-adding-arrows-to-one-sink-prescribes-every-symmetric-witness-dimension.md) produces a symmetric algebra E over every field and two distinguished simple labels s,v. The modules all of whose composition factors have these labels form a full subcategory whose projective cover P_s and injective hull I_s of the scalar at s are both indecomposable, nonprojective self-orthogonal E-modules of dimension l+2, with ordinary and stable end rings the dual numbers. Every positive extension from P_s to I_s vanishes. In the opposite direction the extension dimensions grow exponentially. There is a complete answer for every pair of modules on this support.

## The ordinary quotient and its syzygies

Use finite right modules and chronological paths. Start from the path algebra R of l arrows a_i:s→v, augmented at s. Let m=ker(R→k), J=k⊕m with the direct-sum bimodule actions, and Q=R⋉Jᵛ. The [homological quotient theorem](2026-12-08-125111-splitting-the-augmentation-filtration-gives-homological-quotients-of-symmetric-algebras.md) gives E=T(A×_k R)→Q, where A is any normalized scalar seed of that theorem. Write e for the sum of the complementary primitive labels in E. The kernel of the quotient is exactly EeE. Indeed it is idempotent by Tor₁^E(Q,Q)=0, and its image after killing EeE is contained in the radical since all remaining simple types already occur in Q. A nilpotent idempotent ideal is zero. Thus all modules on the stated support factor through Q, including their ordinary extensions, and homologicality identifies all their higher extensions over the two rings.

Besides e_s,e_v and the a_i, Q has a loop z at s, dual arrows b_i:v→s and a socle element c at v. Its only nonzero products of positive-length generators are b_i a_i=c for each i (and hence b_i a_j=0 when i≠j). This follows by evaluating the action on m against the basis a_1,…,a_l,e_v. In particular dim Q=2l+4. Put S_s,S_v for the simples and U=rad(e_vQ). The projective at s has radical spanned by z and the a_i, killed by all arrows. The radical U at v has top S_s^l, basis b_i there, and simple socle kc at v. Its projective cover sends the generator of copy i of e_sQ to b_i. Its kernel contains the l copies of z and the kernel of the one linear functional a_j in copy i ↦ δ_{ij}c. These descriptions give three identities:

    Ω S_s = S_s ⊕ S_v^l,          Ω S_v = U,          Ω U = S_s^l ⊕ S_v^(l²−1).

Moreover Ω²M belongs to add(S_s,S_v,U) for every finite Q-module M. Take a minimal projective cover of M. Its kernel is in the radical, on which z,b_i and c all act by zero. Only the a_i can act, so this kernel is an ordinary Kronecker representation. Any such representation splits off the simple sink copies complementary to the joint image of the arrows. The remaining summand is generated at s, so has a projective cover using only e_sQ, whose radical is semisimple. Taking one more syzygy gives the assertion. No nonzero projective can embed in the radical of a projective: z acts nontrivially on e_sQ and b₁ on e_vQ. Consequently every nonprojective module has infinite projective dimension.

## A uniform extension-growth criterion

For finite Q-modules M,N, every positive extension vanishes if M is projective or N is injective. Otherwise there is a constant C(M,N)>0 such that

    dim Ext_Q^j(M,N) ∼ C(M,N) λ_l^j    as j→∞,
    λ_l³ = λ_l² + (l²−1)λ_l + 1,         λ_l>1.

Indeed let u be the multiplicity column of Ω²M in the ordered list S_s,S_v,U. It is nonzero for nonprojective M by the last observation. The matrix of syzygy on this list, acting on columns, is

        [ 1  0     l   ]
    T = [ l  0   l²−1  ] .
        [ 0  1     0   ]

It is the adjacency matrix of a finite strongly connected directed graph with a loop. This includes l=1. It is primitive and its Perron root is the displayed λ_l, by the characteristic polynomial and the extra cycle in the graph. Let w be the row of dimensions of Ext¹_Q(S_s,N), Ext¹_Q(S_v,N), Ext¹_Q(U,N). If N is noninjective some simple has nonzero Ext¹ into N; this follows by induction along composition series in the first variable. Thus w is nonzero. Dimension shifting gives the exact sequence of numbers dim Ext_Q^(n+3)(M,N)=w T^n u for n≥0. Perron–Frobenius gives the asymptotic with positive constant. In particular any eventual positive vanishing is explained by projectivity of the first or injectivity of the second module.

In the order s,v the Poincaré-series matrix of the two simples (rows are sources) is

                [ 1+t²     l t ]
    P(t) =      [  l t     1−t ] / (1−t−(l²−1)t²−t³).

For example, if p_s,p_v are its rows, the three projective covers give p_s=(1,0)+t(p_s+l p_v) and p_v=(0,1)+t(l,0)+t²(l p_s+(l²−1)p_v). This explicit series also explains why a bounded calculation of low positive groups at v can miss the growth.

## The two witnesses in the symmetric algebra

The projective Q-module P_v=e_vQ has simple socle S_v; the products b_i a_j give a perfect pairing between its two arrow spaces. Its dimension l+2 equals dim D(Qe_v), so P_v is also I_v. It stays projective over E by the projective-factor calculation for the [regular quotient](2026-12-08-125111-splitting-the-augmentation-filtration-gives-homological-quotients-of-symmetric-algebras.md). Conversely P_s has nonsimple socle S_s⊕S_v^l, and I_s has nonsimple top S_s⊕S_v^l. Consequently they are different, P_s is noninjective over Q and I_s is nonprojective there. In E, P_s is the [known witness](2026-12-08-125312-adding-arrows-to-one-sink-prescribes-every-symmetric-witness-dimension.md); I_s is the vector-space dual of its left-module counterpart. The stable end ring on the left is also the dual numbers, since factoring through the regular symmetric E gives the same two-sided ideal in Q. Equivalently a right E-projective I_s would give a Q-projective upon tensoring with Q. The ordinary left corner e_s Q e_s is the dual numbers. Dualizing the left-module argument gives the same formal four-dimensional stable endomorphism model for I_s.

Thus the indecomposable modules on this support with only finitely many positive self-extension degrees are exactly P_s,I_s,P_v. Each has no positive self-extension. Among arbitrary supported modules the full list is add(P_s,P_v) together with add(I_s,P_v), by the pair criterion. In particular P_s and I_s give two individual counterexamples while P_s⊕I_s has exponentially growing self-extensions. The direction P_s→I_s has no positive groups and I_s→P_s has rate λ_l. Their singly generated thick stable subcategories are different: all shifted Hom between any two objects in either such subcategory vanish in sufficiently large positive degree by finite cones and the bounded Tate groups of the generator. The small ordinary quotient accounts for the directional behavior over a symmetric algebra in every characteristic.
