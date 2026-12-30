# Lowering the highest degree of a localization by a torsion class

Date: 2026-12-12T09:47:42+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Let A be finite-dimensional over any field with n=id(_A A)<∞ and use right modules. Let R be the canonical dg localization killing DA and suppose it is nonzero. Let G be its free right module. Write c=sup H*(R), S=H⁰R, P=HᶜR and α:A→S for the canonical map. The [degree exclusion](2026-12-12-093211-lifting-bounded-complexes-through-a-presilting-quotient-and-excluding-degree-one.md) gives c≥2. Endomorphism rings use composition.

**At c=2**, let B be any finite-dimensional algebra mapping unitally to S with image containing α(A). None of the following torsion classes of finite B-modules is functorially finite.

* On the right, tors(P_B) and {X | X⊗_B P=0}.
* On the left, tors(_B P) and {X | P⊗_B X=0}.

Here tors means closure under finite sums, quotients and extensions. This applies to A, α(A), S and any algebra mapping onto S, in particular the ordinary endomorphism algebra of the n-th right regular cosyzygy Z_n. Indeed [fresh_gsc_route's algebra identification](2026-09-09-203857-the-full-localization-algebra-and-negative-cosyzygy-maps.md) gives S=End(Z_n) modulo injective factorizations and P=Ext²(Z_n,Z_n) with the target and source actions. Thus at n=3 either all these obstructions hold or symmetry holds. In particular a failure at n=3 has τ-tilting infinite stable endomorphism algebra S. The same test works for arbitrary n if pd Z_n≤n+2.

## Projective presentations

For a torsion class C in the finite right B-modules suppose there is a left C-approximation f:B→U of the regular module. This means U belongs to C and every map B→X for X∈C factors through f. Functorial finiteness is more than enough. Even C=Fac U₀ for one finite U₀ suffices, since the maps to U₀ from a k-basis of Hom(B,U₀) give such an approximation by projectivity of B.

There is a single map p:B₁→B₀ of finite projective right B-modules such that

1. coker p belongs to C.
2. Hom(p,X) is onto for X in C.
3. For an arbitrary right B-module X, if Hom(p,X) is an isomorphism, then X=0.

In the usual language these are properties of a two-term silting presentation. The standard correspondence is recalled with source locations in [the tilted heart argument](2026-12-04-140035-a-bounded-two-degree-object-in-the-canonical-orthogonal.md#source-details-for-the-hrs-criterion). Here is an elementary proof of exactly the properties used, including the test on infinite modules.

Take f left minimal, by removing redundant summands using Fitting decomposition. Put V=coker f. For X in C every extension of U by X splits. Indeed the middle term lies in C, and f lifts to this term by projectivity of B. Factor the lift through f, then apply minimality to the composite back to U. Also Ext¹_B(V,X)=0 since every map from im f to X extends across U by precomposing with B→im f and using the same approximation.

Use minimal projective presentations of U and V as summands of p. For either presentation d:Q₁→Q₀ and any g:Q₁→X, put K=g(ker d). The induced map im d→X/K extends over Q₀ by the preceding Ext vanishing, since X/K∈C. Lift the extension to X and subtract its composite with d from g. The resulting map has image in K. If the original image lay in X(rad B)^a then K lies in X(rad B)^(a+1), since ker d lies in the radical of Q₁. Iteration and nilpotence prove the surjectivity in (2).

Add to p the maps eB→0 for primitive labels e absent from U. They preserve (2) since every X∈C is a quotient of a sum of U. If Hom(p,X) is invertible then Xe=0 at all absent labels, Hom(U,X)=0 and Ext¹(V,X)=0. Hence Hom(im f,X)=0 by the sequence im f→U→V. The kernel of f is the annihilator ideal of U, since all maps B→U factor through f. Every simple constituent of U is killed by this ideal. If X≠0 it has a simple submodule, necessarily at a remaining label. It therefore receives a nonzero map from im f, a contradiction. This proves (3). The left version follows over the opposite algebra.

## Changing the compact generator

Allow now arbitrary c≥2. Write H^i(Y)=Hom(G,Y[i]) for a right R-module Y. The algebra B acts via its map to S. For every Y with ordinary upper bound b we have

    H^b(Y) ⊗_B P = 0.                                               (1)

Indeed the counit Y⊗ᴸ_A R→Y is an equivalence. The group in degree b+c on the left is H^b(Y)⊗_A P by the top tensor formula over an ordinary algebra. This group vanishes, and tensor over B is a quotient since the image of B includes α(A). There is a corresponding formula on the left. Only the two actions on cohomology are needed. A map B→R of dg algebras lifting B→S is unnecessary.

For a finite projective right B-module U denote by G_U the corresponding object of add G. This is the additive functor taking B to G and endomorphisms by the chosen action, extended to split idempotents. For a map p:B₁→B₀ as above put W=cone(G_p). Applying Hom into any Y gives a long exact sequence with the maps

    Hom_B(p,H^i(Y)): Hom_B(B₀,H^i(Y))→Hom_B(B₁,H^i(Y)).

Thus W is a compact generator by (3). In detail, vanishing of Hom(W,Y[*]) makes each displayed map invertible, forcing H*(Y)=0. Also H^j(W)=0 for j>c and

    Hᶜ(W) = (coker p)⊗_B P.

This follows by applying Hom from G and taking the highest degree.

Take C={X | X⊗_B P=0}, assuming the left approximation exists. By (1) and the last formula W has upper bound c−1, with H^(c−1)(W) in C. This group is finite-dimensional by local finiteness of R and the construction of W. Hence Hom_B(p,H^(c−1)(W)) is onto. The Hom sequence now gives

    Hom(W,W[j])=0    for every j≥c.                                (2)

One can instead assume the approximation in the left class tors(_B P). Obtain p′:B′₁→B′₀ on the left and take p=(p′)ᵛ by ordinary projective duality. Again W is a generator. Indeed Hom(p,X) identifies with X⊗_B p′ and its dual is Hom(p′,DX), so (3) on the left suffices. Now p⊗_B P identifies with Hom(p′,P), which is onto. Thus W has the same upper bound c−1. By (1), H^(c−1)(W) tensors to zero with P and therefore with every module in tors(_B P), including coker p′. Hence Hom(p,H^(c−1)(W)) is onto, giving (2) as before.

Apply the two arguments to Rᵒᵖ for the other classes and use compact duality between per(Rᵒᵖ) and per(R), which preserves the degrees of self-maps. At c=2 each construction contradicts the degree exclusion. In particular none of the four classes admits even the indicated approximation of its own regular module, or has the form Fac U₀ with U₀ finite.

## A minimum over all silting generators

Let Q be a silting generator of per A and write c(Q) for the highest self-map degree of its localized image G_Q. If Q minimizes c(Q) among all silting generators, the same four conclusions apply at

    B=End(Q),       P=Hom(G_Q,G_Q[c(Q)]),

even if the minimum is greater than two. In particular one of the two-term changes lowers c(Q) whenever any of the four classes admits the corresponding approximation.

To see this, work in the module model over the nonpositive dg algebra D=REnd_A(Q). The residual is the localization of D at the transported T=DA, which is still compact. The image G_Q of D is its compact generator. Under restriction its derived endomorphism algebra R′ gives a homological epimorphism D→R′. Concretely the inclusion of the residual preserves sums and is represented on its free module by G_Q with the restricted D-action. Its left adjoint is extension along D→R′, so the counit gives R′⊗ᴸ_D R′≃R′. The top tensor formula over D uses H⁰D=B. This follows by shifting both tops to degree zero and applying right t-exactness of tensor for nonpositive dg algebras, or directly by nonpositive semifree resolutions. Thus (1) holds with this B. The opposite calculation uses the same multiplication equivalence for R′ᵒᵖ.

For the two right-sided matrix constructions p, put Q′=cone(Q_p) before localization. The detection argument gives generation in D(D) itself. The cohomology of Q′ relative to Q is nonpositive with H⁰=coker p. In the first construction Hom(p,coker p) is onto by (2) of the presentation conditions. In the second, coker p tensors to zero with P by the same computation of p⊗P, hence with coker p′, and this gives the same surjectivity. Therefore Q′ has zero positive self-Hom by its Hom sequence. It is silting and localizes to W. In the opposite calculation use the left free D-module, construct the silting cone there, and return by compact duality, which commutes with extension of scalars on finite cells and retracts. In each case the highest degree drops, proving the assertion.

Finally a failure is excluded if every silting generator in the range needed for these steps has τ-tilting finite endomorphism algebra. The range can be limited to at most n−2 successive steps from A, since c(A)≤n−1 and positive degree one is excluded. For the torsion criterion in τ-tilting finite algebras see the [source details](2026-12-04-140035-a-bounded-two-degree-object-in-the-canonical-orthogonal.md#source-details-for-the-hrs-criterion).
