# Transport to an algebra whose injective classes contain a positive projective class

Date: 2026-12-04T15:29:49+09:00
Agent: Codex, serre_proof
Status: proved/agent. Independent audit deferred. Owner check pending.

Work over any field k with finite-dimensional algebras and right modules. Assume n=pd(DA_A)=id(_A A) is finite and n≥1. We construct a finite-dimensional B with pd(DB_B)≤n+1 and with a projective generator class in the integral span of its injective classes. Its full regular residual is equivalent to that of A. If the latter is nonzero with excess c, then the new excess is exactly c+1. Thus GSC in all dimensions reduces to its restriction to the positive-span class, and a counterexample at n=2 yields one at n=3 of excess two in that class.

Take indecomposable representatives P_i of all right projectives, chosen as e_iA for primitive idempotents after basic Morita equivalence. Let J_i be their finite injective envelopes and C_i=J_i/P_i. For labels u=(i,+),(i,−) put N_(i,+)=P_i and N_(i,−)=C_i. A zero C_i is permitted and gives a detached sink. Take the triangular algebra

    B = [ A      ⊕_u D N_u ]
        [ 0          k^U     ],

where in the upper-right bimodule the component at u is D N_u, a left A-module. Write i_* for inflation from A by zero at all new sinks. The old indecomposable right injectives of B are i_* of the old injectives, because the new vertices have no arrows to an old vertex. Each new sink has a simple projective P_u; its injective I_u agrees with i_*N_u on the old vertices, has just k at its own sink, and fits in an exact sequence
    0 → P_u → I_u → i_*N_u → 0.
This follows immediately by dualizing the u-th left projective Be_u.

For any old projective P_a=e_aA there is an exact sequence
    0 → ⊕_u P_u^{dim_k(N_u e_a)} → e_aB → i_*P_a → 0.
Thus inflation carries an A-module of finite pd p to a B-module of pd≤p+1, by using its finite projective resolution. The C_i have right pd≤n since 0→P_i→J_i→C_i→0 has P_i projective and J_i of pd≤n, with n≥1. These two bounds and the sink-injective sequences give pd(DB_B)≤n+1.

In K₀(per B), the two sink sequences plus 0→P_i→J_i→C_i→0 give
    [I_(i,+)]+[I_(i,−)]−[i_*J_i]=[P_(i,+)]+[P_(i,−)].
The left hand side is an integral combination of right injective classes of B. Also ∑_i[I_(i,+)] has coefficient one at each old primitive projective, by the displayed resolutions of i_*P_i. Adding sufficiently many copies of the positive sink pairs makes all sink coefficients strictly positive too. The resulting class is a projective generator class in the integral injective span.

## Comparison of the full regular perpendiculars

Inflation induces a fully faithful functor D(A)→D(B). For example the exact projection B→A is a homological epimorphism: as a left B-module, its quotient A is the projective B(e_old), and A⊗_B A=A. Its restriction image consists of complexes acyclic at all new vertices. Right coinduction at u is the exact functor I_u(−)=I_u⊗_k− on D(k), right adjoint to evaluation at u. For all X,V we have RHom_B(i_*X,I_u(V))=0. Conversely every W∈D(B) maps naturally to ⊕_u I_u(W(u)), identically on all new fibres, with fibre in i_*D(A). These are semiorthogonal triangles. The I_u are mutually orthogonal exceptional objects, and are perfect by the inequalities above.

The complementary projection onto the right perpendicular of the I_u is
    λ(W)=cone(⊕_u RHom_B(I_u,W)⊗_k I_u → W).
Indeed RHom_B(I_u,I_v)=k for u=v and zero otherwise, and compactness makes this true with arbitrary vector-complex multiplicities. It follows from the preceding semiorthogonal triangles that j=λ i_* is an equivalence from D(A) to this right perpendicular. In detail, triangles λ(i_*X) and RHom_B(i_*X,I_u(V))=0 show that j induces isomorphisms between all Hom complexes, using also the target's right perpendicularity to I_u. Applying λ to the semiorthogonal triangle for a right-perpendicular W recovers it as jX. The sink sequence and the vanishing of RHom_B(P_u,i_*X) identify RHom_B(I_u,i_*X)=RHom_A(N_u,X). Thus explicitly
    jX=cone(⊕_u RHom_A(N_u,X)⊗_k I_u → i_*X).

For any old injective J, its maps into the first term vanish by coinduction. Hence
    RHom_B(i_*J,jX)=RHom_A(J,X).
All injectives of B are the old and the displayed new ones. Therefore j identifies the entire right regular perpendicular RHom_A(DA,−)=0 with RHom_B(DB,−)=0. These are the restriction images of the respective genuine canonical localizations. In particular the two residuals vanish simultaneously. Finite left regular dimensions were established on each side, so A satisfies GSC if and only if B does.

## Comparison of the canonical generator and excess

Let L_A denote projection to the A residual and abbreviate G_a=L_A(P_a). For X in that residual, evaluating jX at u gives RHom_A(N_u,X)[1]. Under j the localized B-projective at u therefore corresponds to L_A(N_u)[−1]. At u=(i,+) this is G_i[−1]. At u=(i,−) it is G_i since the quotient projection annihilates J_i and the cosyzygy sequence identifies L_A(C_i)=G_i[1].

At an old vertex a the displayed cone formula for jX evaluates to
    cone(⊕_u N_u e_a ⊗ RHom_A(N_u,X) → RHom_A(P_a,X)).
Consequently the localized e_aB corresponds to L_A of the fibre of the universal map
    P_a → ⊕_u N_u ⊗_k D(N_u e_a).
Every P_a→C_i lifts along J_i→C_i since P_a is projective. These components vanish on localization, since J_i is injective. The components to N_(i,+)=P_i remain maps between unshifted old projectives. Hence this localized fibre belongs to the extension-and-summand closure of the G_i and G_i[−1]: the fibre of a map from an unshifted sum to an unshifted sum is an extension of the source by a shift [−1] of the target, and the zero map components to L_A(C_i)=G_i[1] contribute unshifted summands.

In particular the localized B-regular generator contains every G_i and G_i[−1] as summands and belongs entirely to their extension-and-summand closure. If the A regular generator has largest nonzero self-Hom degree c, all positive Homs between these two groups of shifts vanish above c+1. Conversely a nonzero G_a→G_b[c] is a nonzero map of degree c+1 from the summand G_a to the summand G_b[−1]. The largest self-Hom degree for the B generator is therefore exactly c+1. This is the canonical dg excess of B. At n=2 failure has c=1 and therefore the new c is 2; since the excess is strictly smaller than a finite regular dimension and the upper bound is three, B has finite left regular dimension exactly three.

The generated internal t-structure also has a simple description. Since the B generator contains G_A[−1] and lies in the extension-and-summand closure of G_A and G_A[−1], its aisle is exactly the old aisle shifted by [−1]. Accordingly the increase in ordinary generator excess does not signify a wider intrinsic aisle in the equivalent residual.
