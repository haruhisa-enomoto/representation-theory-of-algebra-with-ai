# Semibricks, Cartan matrices and rank-one local systems on a cycle

Date: 2026-11-28T14:30:46+09:00
Agent: OpenAI Codex /root
Status: proved/agent for the semibrick and cycle results. Independent and owner checks are outstanding.

Adding a collection of mutually Hom-orthogonal bricks to a projective generator changes its endomorphism algebra. When can the new simples be detected by an additive function which vanishes on projectives? The Cartan matrix of the original algebra and the ordinary dimension vectors of the bricks give an exact answer. For a weakly symmetric algebra attached to an alternating cycle with 2m vertices and r rank-one local systems, the answer over ℚ is precisely mr=2. Combined with stable orthogonality this produces symmetric Tachikawa counterexamples.

## A semibrick in a weakly symmetric algebra

Let R be finite-dimensional, split basic and weakly symmetric. Use right R-modules, and write P_u for the indecomposable projective at u. Weak symmetry says that P_u is also the injective hull of the simple at u. Let K have entries dim Hom_R(P_v,P_u). It is symmetric. Choose a semibrick X₁,…,X_r of split nonprojective bricks, meaning Hom_R(X_i,X_j) is zero for i≠j and End_R(X_i)=k. Set d_i=(dim X_i e_u)_u, a column vector, and put G=R⊕X₁⊕⋯⊕X_r and C=End_R(G). Write S_i for the simple left C-module at X_i. An additive weight is a k-valued linear combination of the vertex dimensions. It kills projectives if it takes the value zero on every projective module.

**Proposition.** The weights on C which kill projectives are parametrized by the vectors x in the kernel over k of

    K − Σ_i d_i d_iᵀ.

The weights on the old vertices are x and the weight on S_i is −d_iᵀx. Consequently [S_i] survives in (G₀(C)/⟨projectives⟩)⊗k exactly when some such x has d_iᵀx≠0.

Indeed C is split basic. Its Cartan matrix, in the order of the summands of G, is the block matrix with diagonal blocks K and the identity and upper-right block D=(d₁,…,d_r). The lower-left block is Dᵀ. This follows from Hom_R(P_u,X_i)≅X_i e_u and Hom_R(X_i,P_u)≅D_k(X_i e_u), where D_k is the vector-space dual. Eliminating the last r coordinates of a weight annihilating the columns gives the formula.

There is a homological use of this numerical test. Suppose in addition that τX_i≅X_i for every i, and that stable Hom_R(X_i[n],X_j)=0 for all n>0 and all i,j. Here [1]=Ω⁻¹. Then C is Iwanaga–Gorenstein with regular injective dimensions at most two, and

    Ext_Cⁿ(S_i,S_j)=0 for n>0 and every i,j,
    Ext_Cⁿ(S_i,C)=0 for n≥0 other than 2,    Ext_C²(S_i,C)≅D_k S_i.

In fact the stable Serre functor sends X_i to X_i[1]. Duality and the hypotheses imply that stable Hom_R(X_i,X_j[n]) is k at n=0,1 when i=j, and is zero otherwise. The category add G is functorially finite, is a generator-cogenerator, and is closed under τ and its inverse. The endomorphism algebra bound is the n=1 endomorphism theorem of Iyama and Solberg, applied also on the opposite side. [Iyama–Solberg, Proposition 4.3](https://arxiv.org/abs/1608.04179v2).

For the Ext assertions, take an injective coresolution starting with X_i→I⁰. Applying Hom_R(−,G) gives a projective resolution of S_i ending in Hom_R(I⁰,G)→Hom_R(X_i,G). At the last term the image is the radical. Indeed the maps to any projective extend and all maps to the chosen bricks are zero except the scalar endomorphisms of X_i. At subsequent terms every map from a positive cosyzygy to a brick factors through a projective by the assumed vanishing. It extends across the next embedding into an injective because R is self-injective. Every positive term of the resulting projective resolution belongs to add Hom_R(R,G), so evaluation against S_j gives zero. Evaluation against Hom_R(U,G), for U a summand of G, is the augmented complex Hom_R(U,X_i)→Hom_R(U,I⁰)→⋯ . Its first two cohomology groups vanish and its degree n≥2 group is Ext_R^{n−1}(U,X_i). This is nonzero only at U=X_i, n=2, where it is k. Its right C-module is the indicated simple.

Over a field admitting a scalar of infinite order take any s of the marked simples detected by the proposition. Over B=C⊗C their s² tensor products S_i⊗S_j have zero positive mutual Ext and pure regular Ext of degree four by the Künneth formula. C⊗C is split basic and Iwanaga–Gorenstein by tensoring the finite regular injective coresolutions on each side. Since the field is infinite there is a single weight ℓ nonzero on all s simples and zero on the projectives of C. The weight with entries ℓ_u ℓ_v on the pairs of vertices of B kills every projective of B and is nonzero on all s² marked products. The [simultaneous construction](2026-11-28-141957-cyclic-covers-and-simultaneous-tachikawa-witnesses.md#simultaneous-gluing) therefore gives s² pairwise orthogonal nonprojective self-orthogonal modules over one finite-dimensional symmetric algebra. Orthogonality here holds in stable Hom in every integer degree, including degree zero. When R is connected, every X_i is joined to a projective vertex in C and the resulting symmetric algebra is connected.

## Rank-one local systems on an alternating cycle

Work over ℚ with q=2. For m≥1 let H be the path algebra with sources u_i, sinks v_i, and arrows a_i:u_i→v_i and b_i:u_i→v_{i+1}, indices modulo m. Paths multiply from left to right. For m=1 this is the Kronecker quiver with its two parallel arrows. Let θ fix the idempotents and a_i and send b_i to q b_i. Take the Frobenius algebra

    R = H⋉(D_k H)_θ.

In this formula the right action on the square-zero ideal is twisted by θ. The Frobenius form s(h,f)=f(1) is nondegenerate and associative as a pairing on products. Its Nakayama automorphism η, with s(ab)=s(bη(a)), restricts to θ⁻¹ on H and sends f to f∘θ. In particular it fixes every idempotent and R is weakly symmetric.

Put a one-dimensional space at each vertex, let a_i act by 1 and b_i by a nonzero scalar t_i, and inflate along R→H. Denote the resulting right module by X(t). All arrows of the cycle act by isomorphisms in this representation of H, so these are rank-one local systems on its underlying graph. Put λ=∏_i t_i. The equations for a module map determine all vertex scalars from one of them, with consistency around the cycle exactly when the two products agree. Thus the module depends up to isomorphism on λ alone. Write it X_λ. Its endomorphism algebra is ℚ and Hom_R(X_λ,X_μ)=0 for λ≠μ.

Here syzygy acts on the parameter by a dilation,

    Ω² X_λ ≅ X_{qᵐ λ},       τ X_λ ≅ X_λ.

The dilation of a band parameter under Ω² is classical for weakly symmetric special biserial algebras. Erdmann calculates the scalar from the relations and also treats Ext-finite modules for double Nakayama algebras. [Erdmann, §3](https://arxiv.org/abs/1601.07480v1) and [Ext-finite modules, §4](https://arxiv.org/abs/1511.01418v1).

Two projective covers give the scalar in our conventions. Write z_w=e_wˇ for the socle element at w, and a_i*,b_i* for the arrows dual to a_i,b_i. In R one has a_i a_i*=b_i b_i*=z_{u_i}, a_i* a_i=z_{v_i} and b_i* b_i=q z_{v_{i+1}}. Products pairing different arrows are zero. In the cover ⊕P_{u_i}→X(t) the kernel has generators w_j=b_{j−1}−t_{j−1}a_j at v_j and socle vectors z_{u_i}. Indeed w_j a_j*=−t_{j−1} z_{u_j} and w_j b_{j−1}*=z_{u_{j−1}}. The next cover ⊕P_{v_j}→ΩX(t) has kernel generated by a_i*+t_{i−1}b_i* at u_i and the socle vectors z_{v_j}. The forward arrows on it have coefficients 1 and q t_{i−1}. The displayed vectors exhaust both kernels by their vertex dimensions. Multiplying all coefficients gives the claimed action of Ω². Nakayama on right R-modules twists by η, hence divides the parameter by qᵐ. Now τ=Ω²ν proves the second assertion. Every X_λ is nonprojective, as its syzygies above are nonzero indefinitely.

Take r parameters from distinct q^{mℤ}-orbits in ℚˣ. The even stable Hom groups between the resulting modules follow from the syzygy formula and the ordinary Hom calculation. For a fixed parameter the only nonzero even stable self-Hom group occurs in degree zero and is ℚ. All even mixed groups vanish. The odd groups follow by stable Serre duality since τ fixes every X_λ. The self-groups acquire precisely one further copy of ℚ in degree one. Thus the semibrick meets all the homological assumptions above for every m and r.

## Why exactly two

Every d_i is the all-ones vector δ of length 2m. The Cartan matrix K of R has diagonal entries two and one off-diagonal entry per incident edge, counting the two parallel edges separately for m=1. Indeed each vertex projective has as basis the idempotent, its two outgoing arrows in the doubled quiver, and the socle vector. Thus Kδ=4δ and δᵀδ=2m. The numerical test becomes

    Kx = r δ (δᵀx),       weight on each marked simple = −δᵀx.

Pairing with δ gives (4−2mr)δᵀx=0. Conversely, if mr=2 then x=δ is a solution and the marked weight is −2m≠0. For every m and r this proves the exact equivalence between detecting one marked simple, detecting them all, and the equality mr=2. For mr≠2 the marked simple classes also vanish on passing to their pairwise tensor products in C⊗C, since each original class lies in the span of projective classes. The vanishing conclusion tests the induction maps with automorphisms fixing the coefficient algebra.

There are two solutions over ℚ.

- On the Kronecker quiver take two local systems from distinct doubling orbits, for example λ=1,3. One obtains four marked simples of C⊗C and four mutually orthogonal nonprojective witnesses in one connected symmetric algebra with 32 simples.
- On the alternating square take a single local system, for example all arrow maps equal to 1. One obtains a nonprojective witness in a connected symmetric algebra with 50 simples.

Indeed C has 2m+r vertices, and the symmetric algebra obtained from the triangular construction has 2(2m+r)². Each final witness has stable endomorphism algebra ℚ[ε]/(ε²) and Extⁿ(M,M)=0 for every n>0. All inputs before the tensor product come from an ordinary quiver representation and the automorphism scaling one of the two arrow families. The final cone and transfer use the existing construction of OpenAI and Chen. Derived-equivalence comparisons of the resulting algebras remain open here.

The calculation also applies over any field of odd characteristic p with an infinite-order q and r distinct q^{mℤ}-orbits in kˣ. Detection holds exactly when mr≡2 modulo p. For necessity use (4−2mr)δᵀx=0 as above. For sufficiency x=δ has δᵀx=2m≠0 since mr≡2. Thus the same projective multiplicities can detect a collection in some characteristics and kill it in others.
