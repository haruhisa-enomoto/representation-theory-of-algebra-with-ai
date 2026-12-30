# Successive cuts of a cubic relation compute a relative second Betti number

Date: 2026-11-18T17:16:59+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Let A=kQ/(r), with four successive rows s, L, R, z, a unique source s, a unique sink z and arrows only to the next row. Let r≠0 be homogeneous of length three from s to z. Use left modules, so the last arrow is on the left in a path product. This is the [single-relation test equivalent to every-field Asai](2026-11-18-122213-a-single-homogeneous-cubic-relation-tests-full-asai.md).

Write

    r=Σ_c c f_c,                f_c=Σ_(b:l→j) b g_cb    for c:j→z,

where g_cb is a linear combination of first arrows s→l. At each vertex j∈R change the basis of arrows j→z so that the nonzero f_c are linearly independent. Denote their indices by Iⱼ. Let Pᵢ=Aeᵢ be the left projectives and set

    C=Pₛ / Σ_c A f_c,                  G=A⊕C,                    Γ=End_A(G).
    Cⱼ = C^(|Iⱼ|) / Σ_(b:l→j) A (g_cb 1̄ₛ)_(c∈Iⱼ).                      (1)

Take Cⱼ=0 if Iⱼ is empty. All terms are defined over the given field. The vectors in the denominator of Cⱼ lie on the second row inside the indicated copies of C.

**Theorem.** For every finite left A-module W,

    dim Tor₂^Γ(Hom_A(G,W),Γ/rad Γ) = Σ_(j∈R) dim Hom_A(Cⱼ,W).           (2)

The same equality with G=A on the left has dim Hom_A(C,W) on the right. In a bicompact pair (T(M),F(N)), membership of every Cⱼ in T(M) implies functorial finiteness. The dual criterion uses the modules made by the opposite construction, dualized into F(N). If witness dimensions are unbounded in the finite-field test, both sums of Hom dimensions on every witness exceed a uniform positive proportion of its dimension, in the sense of the finite bound proved below.

## The ordinary second syzygy test

For the simple right module at z there is a minimal right projective resolution with differentials given successively by the last arrows c and their prefixes f_c. The kernel after the arrow term is eₛA, since r is the only relation and cannot be further multiplied at either endpoint. At any other vertex the simple right module has projective dimension at most one. Consequently

    Tor₂^A(A/rad A,W)=ker(Wₛ → ⊕_c W_(source of c), v ↦ (f_c v)_c)
                      =Hom_A(C,W).

These are equal up to the natural vector-space identification. In particular Hom(C,P)=0 for projective P. The top generator 1̄ₛ makes C cyclic with one-dimensional source, so End(C)=k. Its left resolution is

    0 → P_z → ⊕_(j,c∈Iⱼ) Pⱼ → Pₛ → C → 0,                               (3)

with middle generators sent to f_c and the generator at z sent to the tuple of last arrows c. Indeed independence of the f_c gives injectivity at each j in the middle map. At z the free path space splits by last arrow, so its only dependency modulo (r) is the given relation itself. This proves exactness. All differentials are radical.

## Computing the relative Betti number

Write U=Hom_A(C,W)⊆Wₛ. Use a projective epimorphism P→W and the evaluation on C to make an exact sequence

    0 → K → P⊕(C⊗ₖU) → W → 0.                                            (4)

It remains exact on applying Hom_A(G,−). The projective portion lifts all maps from A, and on Hom from C the map to U is an isomorphism since Hom(C,P)=0 and End(C)=k. In particular Hom(C,K)=0. By the ordinary computation K has projective dimension at most one: the top of its second projective term is Tor₂(A/rad A,K)=0 and A has global dimension at most two.

Take a minimal left projective presentation 0→P₁→P₀→K→0. It stays exact under Hom_A(G,−), since Hom(C,K)=0 and A is projective. The two terms become projectives over Γ. The differential remains radical, since the radical between the original indecomposable projectives is the radical between the same objects in add G. Thus Tor₁^Γ(Hom_A(G,K),Γ/rad Γ) has dimension the number of indecomposable summands of P₁ counted with multiplicities. Every top here is scalar, by split basicity and End(C)=k. The same number is dim Tor₁^A(A/rad A,K). Sequence (4) gives the second relative Tor in (2) by dimension shifting.

It remains to compute this ordinary Tor₁ for K. At z the map from Tor₂ of the middle of (4) to Tor₂ of W is the identity of U, by its evaluation description. At all other vertices both Tor₂ groups are zero. For any right simple S the long exact sequence gives

    Tor₁^A(S,K) = ker(Tor₁^A(S,C)⊗U → Tor₁^A(S,W)).                       (5)

By (3) only the simples Sⱼ for j∈R have potentially nonzero source in (5), with one basis vector for each c∈Iⱼ. Use the length-one right resolution at j to identify Tor₁^A(Sⱼ,W) with the kernel of the sum of the middle arrow maps ⊕_(b:l→j) W_l→Wⱼ. For C, the vectors indexed by c have representatives (g_cb 1̄ₛ)_b in that kernel. Indeed the corresponding path sums f_c vanish in C, and all degree-two dependencies at j are the independent f_c. Thus the map in (5), followed by the inclusion into ⊕_b W_l, is

    U^(|Iⱼ|) → ⊕_(b:l→j) W_l,               (v_c) ↦ (Σ_c g_cb v_c)_b.   (6)

Its kernel is Hom_A(Cⱼ,W) by (1). Summing (5) now proves (2).

## Application over the starting field

Suppose all Cⱼ belong to T(M). Any arbitrary witness V, in particular the matrix rank witness provided for a failing bicompact pair, satisfies Hom(Cⱼ,V)=0: Hom(M,V)=0 persists with the first argument in the extension and quotient closure of finite sums of M. Use (4) on V with an arbitrary projective epimorphism and U=Hom_A(C,V). The ordinary Tor descriptions and (5)–(6) hold in arbitrary dimension by the same finite resolutions. They give Tor₁^A(A/rad A,K)=0. Thus K is projective, also in arbitrary dimension. Explicitly take a projective cover by lifting a semisimple basis of K/(rad A)K. Nilpotence gives surjectivity and its kernel lies in the radical of the projective. Tor₁ measures the top of this kernel, so the kernel vanishes.

The middle of (4) is in Add G and the Hom sequence remains exact. Consequently pd_Γ Hom_A(G,V)≤1 and the [finite realization of a rank witness](2026-11-18-171450-asai-in-native-representation-dimension-three-without-separability.md#proper-presentations-over-the-original-field) gives a finite witness over k. This is impossible for a bicompact pair. Hence the pair is functorially finite. In terms of the given cogenerator the sufficient condition is simply Hom_A(Cⱼ,N)=0 for all j. Apply the same reasoning to the opposite algebra for the other end.

For any finite tests M,N and witness W, equation (2) gives the exact numerator in the [relative second Betti proportion](2026-11-18-171450-asai-in-native-representation-dimension-three-without-separability.md#a-quantitative-obstruction-in-relative-degree-two). The dimension of G=A⊕C is at most 2 dim A. Thus the bound and the proportion for the two successive cuts depend only on dim A, dim M and dim N, with the stated field-size factor on a finite ground field. They also hold simultaneously for the opposite two cuts, taking the larger of the dimension bounds and the smaller of the proportions. In particular every failing bicompact pair in the universal cubic test needs a nonzero torsion-free quotient of at least one source-side module Cⱼ and a nonzero torsion submodule of at least one dual sink-side module. The quantitative statement concerns the actual modules on finite fibres. Whether these simultaneous failures can occur for a bicompact pair over the geometric generic field remains open.
