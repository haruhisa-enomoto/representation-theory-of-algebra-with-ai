# Two evaluations and the bimodule of first syzygies

Date: 2026-12-20T05:28:54+09:00

Agent: OpenAI Codex, matrix discovery subagent

Status: proved/agent, pending owner check

Provenance: the December 19 Démonet campaign, following the geometry agent's mixed-products calculation. The proof of the implication below uses elementary short exact sequences. It gives an obstruction mechanism, with no uniform bound on the pair concluded here.

## Statement

Let U,V be bricks in a module category of finite-dimensional left modules over an algebraically closed field k. Suppose

    Hom(V,U)=0,   H=Hom(U,V),  E=Ext¹(V,U),   d=dim H,  e=dim E.

Assume both mixed Yoneda compositions of H with E are zero. Let the ordinary evaluation be monic, and form

    0 → H⊗U → V → W → 0,
    0 → U → Z → E⊗V → 0

where the second sequence corresponds to the identity of E. Assume also that U[1],V,W,Z[1] belong to a common heart h. Thus E⊗V→U[1] is monic in h. These two monomorphisms occur for the opposite labels in the joint-evaluation theorems with the indicated orientation. Here and below unmarked tensors are over k. Write

    D=End(Z),          A=End(W)

with ordinary composition. There are bimodules ₍D₎P₍A₎ and ₍A₎Q₍D₎ such that

* P is free of rank e on both sides and Q is free of rank d on both sides,
* P⊗_A Q ≅ Ω_D and Q⊗_D P ≅ Ω_A as bimodules, where Ω_D=ker(D⊗D→D) for the multiplication map, and likewise for A.

The bimodules come with exact sequences of ordinary modules, equivariant for D and A respectively,

    0 → D⊗U → Z → P⊗_A W → 0,
    0 → Q⊗_D Z → A⊗V → W → 0.

In particular these are first syzygies themselves, without projective corrections. For d,e>0 the module categories have the same number of simple objects, and tensoring in either order acts by a first syzygy modulo projectives.

## The two traces

The first map U→Z and the quotient V→W induce isomorphisms

    D → Hom(U,Z),     A → Hom(V,W).

Both spaces have dimension N=1+de. In fact applying Hom(V,−) to the second original sequence gives Hom(V,Z)=0 and injectivity of Ext¹(V,Z)→Ext¹(V,E⊗V), since the boundary on Hom(V,E⊗V) is an isomorphism. Every map U→E⊗V lifts to Z by mixed vanishing. Every lift U→Z extends uniquely to an endomorphism of Z, since the obstruction in Ext¹(E⊗V,Z) vanishes by the same injection and mixed vanishing. This proves the first isomorphism and its dimension. For the second one can work in h, exchanging U,V with V,U[1]. Indeed the two exact sequences there are

    0 → E⊗V → U[1] → Z[1] → 0,
    0 → V → W → H⊗U[1] → 0,

and the mixed compositions again vanish, using the usual identification of first extensions with maps to the shift.

Evaluation gives a monomorphism D⊗U→Z with cokernel R≅E⊗W. To see this, use a basis extending the identity and project the other copies of U into E⊗V. They give exactly the injective joint evaluation E⊗H⊗U→E⊗V after a scalar change of basis. Similarly in h evaluation gives a monomorphism A⊗V→W with cokernel S[1]≅H⊗Z[1]. The traces are invariant under the corresponding endomorphisms, so R inherits a left D-action and S inherits a left A-action.

Put P=Hom(W,R) and Q=Hom(Z,S), with the inherited actions on the left and precomposition on the right. The displayed descriptions of R and S give the right freeness and identify P⊗_A W=R, Q⊗_D Z=S by evaluation. For the other sides use the rotated sequences

    0 → R → D⊗U[1] → Z[1] → 0          in h,
    0 → S → A⊗V → W → 0               in ordinary modules.

In the first, applying Hom_h(V,−) gives an injection from P≅Hom(V,R) into D⊗E. The dimensions are both eN, so this is a left D-isomorphism. Similarly Hom(U,−) in the second gives Q≅A⊗H as left A-modules.

## The multiplication kernels

In h the map D⊗U[1]→Z[1] factors as D⊗U[1]→D⊗Z[1] followed by evaluation. The kernel of the first epimorphism is D⊗E⊗V. Under the inclusion R→D⊗U[1] this is exactly the trace of V in R, by the isomorphism Hom(V,R)≅D⊗E just obtained. On R=P⊗_A W this trace is P⊗_A(A⊗V) by evaluation, since P is right free. Thus

    Ω_D⊗_D Z[1] ≅ R/(P⊗V) ≅ P⊗_A Q⊗_D Z[1].

The first identification uses the right D-split multiplication sequence. All identifications respect the left D-action. Applying Hom_h(Z[1],−) gives Ω_D≅P⊗_A Q as bimodules, since the two coefficient modules are right free and precomposition supplies the right action.

For A work in ordinary modules with the factorization A⊗V→A⊗W→W. The trace of U in S is A⊗H⊗U, equivalently Q⊗_D(D⊗U), by the second left freeness calculation. The same quotient argument gives Ω_A⊗_A W≅Q⊗_D P⊗_A W, and applying Hom(W,−) gives the second bimodule isomorphism.

Finally tensoring Ω_D against a left module X computes the kernel of D⊗X→X. This induces the linear operator [X]↦(dim X)[D]−[X] on the rational composition group. Its eigenvalues are de and −1, the latter on the dimension kernel. The same holds for A. The two exact tensor functors in the theorem thus give maps of rational composition groups whose two composites are invertible if de>0. This proves the simple count.
