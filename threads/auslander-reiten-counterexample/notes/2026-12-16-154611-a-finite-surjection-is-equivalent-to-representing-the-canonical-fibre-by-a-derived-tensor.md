# A finite surjection is equivalent to representing the canonical fibre by a derived tensor

Date: 2026-12-16T15:46:11+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check.

This gives a normal form and a transfer theorem for ordinary contraction. The derived tensor in the statement uses only ordinary finite modules. It can be much easier to obtain than a surjection onto the original algebra.

Let X be a rigid scalar brick over a finite-dimensional algebra A over a field k. Use finite right modules. Write F_X for the [canonical augmented fibre](2026-12-14-064929-the-fibre-of-a-rigid-brick-and-a-finite-square-zero-contraction.md#the-fibre-complex-before-choosing-an-algebra). It is the unique object in D⁻(mod A) with cohomology in add X, augmented by the identity on H⁰=X, zero positive cohomology and RHom_A(F_X,X)=k. Write D for k-duality.

**Theorem.** The following are equivalent.

1. Some finite algebra surjection L→A makes the inflation of X exceptional.
2. Such a surjection exists with X⊗ᴸ_L A≃F_X. One may take a triangular enlargement of A followed by a single square-zero extension.
3. F_X≃V⊗ᴸ_C J for a finite-dimensional algebra C, a finite right C-module V and a finite C–A-bimodule J.
4. There are a finite-dimensional C, a finite A–C-bimodule H and a finite right C-module Z such that

       F=RHom_C(H,Z),                 H⁰F=X,            RHom_A(X,F)≃k.     (1)

The last k is in degree zero. In item 4 no condition is placed on the higher cohomology modules of F. In particular no periodicity or bound on their dimensions is assumed. In item 2 the algebra can be constructed from the data of item 4. Its kernel need not be square-zero over A.

**Transfer.** Suppose T:mod R→mod A is a k-linear exact functor carrying W to X and inducing an isomorphism Ext*_R(W,W)→Ext*_A(X,X). If W admits any ordinary contraction, then X admits one with the canonical fibre. In fact T(F_W)≃F_X and the argument gives the finite algebra realizing it. The map on self-Ext is the actual one induced by the functor.

## 1. An arbitrary tail can be kept

For 1⇒4 take C=L, H=A with its A–L actions, Z=X. Adjunction gives (1). We prove 4⇒2. The [two cones and triangular construction](2026-12-16-145307-a-repeating-complex-gives-a-finite-ordinary-contraction.md#2-two-cones-give-the-target-for-the-test) apply once we give a finite representation of a certain modified tail. We include the details of the change because they remove the repetition hypothesis.

Represent F by Hom_C(H,I^•) for an injective resolution of Z in nonnegative degrees with finite terms. Embed X→J⁰ into an injective over A, extend the map to F⁰ and take U=Cone(F→J⁰). Embed the whole H⁰U into an injective J¹, extend the induced map to U⁰ killing the incoming boundaries, and take the second cone. Both cones have zero negative cohomology, since both embeddings are injective. Let K be the good truncation of the second cone in nonnegative degrees. There are an exact sequence, its two-extension z and a map h

    0→X→J⁰→J¹→Y→0,            z∈Ext²_A(Y,X),           h:Y→H⁰K.

In fact J⁰/X injects into H⁰U and J¹ maps to H⁰K killing that image. Applying RHom_A(X,−) to the two cones, the first map on H⁰ takes the identity to the given embedding and the second is injective on the resulting quotient. Thus

    H*RHom_A(X,K)=D₀ in degree zero,
    D₀=im(Hom_A(X,J¹)→Hom_A(X,Y)).

Here rigidity gives the last identification, and h induces the isomorphism D₀→Hom_A(X,H⁰K), as in the cited proof.

In degrees ≥1 the complex K is exactly the tail

    Hom_C(H,I³) → Hom_C(H,I⁴) → ⋯

with the two cone signs cancelling. Set Z₃=ker(I³→I⁴). Its preceding differential therefore amounts to a map

    u:K⁰→Hom_C(H,Z₃).

There is a finite representation for this complex after just one extra vertex. Put

    C′=[ C   DZ₃ ],      H′=(H,DK⁰,φ),       Z′=(0,k).
       [ 0    k  ]

The new right action φ:H⊗_C DZ₃→DK⁰ is adjoint to u, so H′ is an A–C′-bimodule. Then

    RHom_{C′}(H′,Z′) ≃ fib( K⁰ → RHom_C(H,Z₃) ) ≃ K.                    (2)

For clarity an injective resolution of Z′ starts with D(C′e_new)=(Z₃,k,ev), followed by (I³,0),(I⁴,0),… . The first quotient is (Z₃,0), and the remaining terms are injective by restriction to the old corner and its exact right adjoint. Applying Hom_{C′}(H′,−) gives K⁰ followed by the displayed tail. The first differential is u followed by the inclusion, under the adjunction identifying maps into the new injective with D(DK⁰). This proves (2) with the A-actions.

Now form B=[A,H′;0,C′] with X′=(X,0) and Y′=(Y,Z′,ψ) for the map ψ adjoint to h. The [triangular calculation](2026-12-16-145307-a-repeating-complex-gives-a-finite-ordinary-contraction.md#1-a-triangle-with-a-finite-auxiliary-algebra) gives a lift z′∈Ext²_B(Y′,X′) of z and

    RHom_B(X′,Y′) ≃ fib( RHom_A(X,Y) → RHom_A(X,K) ).

Thus composition with z′ identifies Extⁿ_B(X′,Y′) with Extⁿ⁺²_B(X′,X′) for all n≥0. In positive degrees this is dimension shifting. In degree zero h removes precisely the excess D₀. Apply the [two-extension criterion](2026-12-14-064929-the-fibre-of-a-rigid-brick-and-a-finite-square-zero-contraction.md#an-ordinary-finite-realization-from-a-two-extension): extend B by Homₖ(Y′,X′) with class z′. This gives a finite algebra P, and X is exceptional on P. Its derived fibre over B has cohomology in add X′. The kernel of B→A is the projective left column at the new block, which tensors to zero with X′. Applying −⊗ᴸ_B A therefore gives cohomology in add X, and P→A has the required fibre. The bound on the left projective dimension of A justifies applying this argument to the infinite lower tail by truncation. This proves 4⇒2.

## 2. Direction of the tensor and transfer

Clearly 2 implies 1 and 3. Given 3, duality gives

    D F_X ≃ RHom_{Cᵒᵖ}(J,DV)

as a complex of left A-modules. Its H⁰ is DX and RHom_{Aᵒᵖ}(DX,DF_X)=k by the defining property of F_X. Apply 4⇒2 on the opposite side, then take the opposite surjection. Duality gives 1 for X. Applying 1⇒4⇒2 once more if needed gives the claimed right fibre. This finishes the equivalence.

For transfer, apply the exact functor T to a bounded-above complex representing F_W. It preserves all cohomology modules and all truncations. For a finite truncation the map on derived Hom into the mark is a quasi-isomorphism by the self-Ext hypothesis and induction on layers. For a fixed j one computes maps into W[j] using a sufficiently long finite truncation, and likewise for X[j]. Thus T(F_W) is F_X by uniqueness. Every such exact functor is tensor with the R–A-bimodule T(R) projective as a left R-module. Indeed it agrees on finite free modules, hence on all finite presentations, and exactness gives flatness and then projectivity. So if F_W≃V⊗ᴸ_C J then

    F_X ≃ V⊗ᴸ_C (J⊗_R T(R)).

This proves transfer by item 3. In particular it suffices for X to be an exact image of a split rigid simple inducing the stated self-Ext isomorphism. Such a simple has the finite contraction by its injective copresentation. The direction of transfer matters: an exact functor takes the canonical complex forward, while reversing the finite construction uses the opposite side.

## 3. Consequences for ARC

On a field with a unit of infinite order, the [fixed-fibre regular correction](2026-12-16-142228-the-same-eight-dimensional-mark-and-path-fibre-with-a-variable-regular-dual.md#3-a-change-in-the-regular-target-invisible-on-the-entire-derived-fibre) changes any such ordinary contraction into a finite surjection onto A with X exceptional of infinite grade. Namely use the one-dimensional injective character M of Δ of that proof at a=0. The new algebra is P⊗Δ, and X⊠M is literally X on inflation. Its full regular dual vanishes and P⊗Δ→P is homological, hence the canonical fibre stays fixed. Here Δ can be built from a separate pair of elementary handbook circles. For a pure-boundary d-sphere with bounded dual one can instead use [the given sphere and one circle](2026-12-16-144047-killing-all-positive-self-extensions-when-a-brick-is-generated-on-one-dimensional-components.md#3-a-surjection-for-a-sphere-with-no-lift-hypothesis). Neither version needs a supplied ARC witness.

The ordinary equivalences and the transfer work over every field. They concern existence and do not imply that the original L in item 1 has the canonical fibre or bounded regular dual.

## Canonical implications

Allowing arbitrary layers in a finite ordinary contraction does not enlarge the class of contractible rigid scalar bricks. There is always a possibly different contraction realizing the canonical path fibre. The remaining existence problem is exactly a representation of that complex by one derived tensor of ordinary finite modules. The property transfers along exact functors inducing an isomorphism on the self-extensions of the marked object.
