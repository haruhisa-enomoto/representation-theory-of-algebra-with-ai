# A repeating complex gives a finite ordinary contraction

Date: 2026-12-16T14:53:07+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check.

Use finite right modules over finite-dimensional algebras over a field. An ordinary contraction of a scalar brick X over A is a finite surjection P→A for which the inflation of X has no positive self-Ext. We give a sufficient criterion using a complex of A-modules. The construction takes place before any regular-dual correction.

**Theorem.** Suppose End_A(X)=k and Ext¹_A(X,X)=0. Let F be a bounded-below cochain complex of finite right A-modules, eventually periodic as an actual complex. This means that its terms and differentials repeat up to compatible isomorphisms from some degree on. Suppose

    HⁱF=0 for i<0,        H⁰F=X,        RHom_A(X,F) ≃ k in degree zero.    (1)

Then X has an ordinary contraction. It can be chosen so that all Torᵢᴾ(X,A) are sums of X. There is no restriction on H¹F.

**Sphere consequence.** Let X be a scalar brick with just one positive self-extension line, in degree d≥2. Suppose an exact k-linear functor between finite module categories takes W over R to X over A. It suffices that W have finite projective dimension, that some class in Extᵈ_R(W,W) go to a nonzero class, and that

    Ext_R^{2+j(d−1)}(W,W)=0    for j≥2.                                  (2)

In particular this works for a sphere coming by inflation from a sphere of finite projective dimension with its top class preserved. The functor need not be full on other modules. Neither the construction nor (1) requires a Hochschild lift or a restriction on the characteristic.

If the output mark X over A is a pure-boundary sphere over a field with a unit of infinite order, the surjection can be chosen to give **zero full regular dual as well**, retaining the same derived fibre. Here pure boundary includes bounded regular dual and the vanishing of its derived tensor back with X. Use [the correction from the given sphere and a circle, §§2–3](2026-12-16-144047-killing-all-positive-self-extensions-when-a-brick-is-generated-on-one-dimensional-components.md#2-one-polynomial-of-any-period-gives-the-regular-correction). Only the ordinary contraction in §1 there needs replacement. The result is an ARC witness by inflation of the original X.

## 1. A triangle with a finite auxiliary algebra

Take an injective copresentation and its two-extension z as in the [one-vertex test](2026-12-16-144047-killing-all-positive-self-extensions-when-a-brick-is-generated-on-one-dimensional-components.md).

    0 → X → I⁰ → I¹ → Y → 0,      D₀ = im(Hom(X,I¹)→Hom(X,Y)).

The following more flexible test suffices. Take a finite algebra C, a finite A–C-bimodule H and a finite right C-module Z. Put K=RHom_C(H,Z) in the derived category of right A-modules. Suppose there is h:Y→H⁰K such that

    RHom_A(X,K) has cohomology only in degree zero,
    h_* : D₀ → Hom_A(X,H⁰K)  is an isomorphism.                           (3)

The first target in degree zero identifies with Hom_A(X,H⁰K) since K has no negative cohomology. Write the adjoint of h as φ:Y⊗_A H→Z. Use the algebra and modules

    B=[ A   H ],        X'=(X,0),           Y'=(Y,Z,φ).
      [ 0   C ]

Restriction to the old block has the exact right adjoint V↦(V,0), giving RHom_B(Y',X')=RHom_A(Y,X) and REnd_B(X')=REnd_A(X). The triangle for induction at the old block also gives

    RHom_B(X',Y') ≃ fib( RHom_A(X,Y) → RHom_A(X,K) ).                     (4)

Indeed for a bounded-above projective resolution Q→X the induced complex (Q,Q⊗_A H,id) has subcomplex (0,Q⊗_A H) and quotient (Q,0). Applying derived Hom into Y' gives (4) by tensor–Hom adjunction, with comparison induced by φ. No flatness of H on either side is needed.

Consequently the restriction of Extⁿ_B(X',Y') to A is an isomorphism onto Extⁿ_A(X,Y) in every positive degree. In degree zero it identifies the source with a complement of D₀. This uses that (3) makes the map onto already on degree zero. Since Ext¹_A(X,X)=0, composition with z induces an isomorphism from that complement to Ext²_A(X,X), and dimension shifting applies in all positive degrees. Lift z to z'∈Ext²_B(Y',X') by the first adjunction. The [square-zero criterion, Theorem 2](2026-12-14-064929-the-fibre-of-a-rigid-brick-and-a-finite-square-zero-contraction.md#an-ordinary-finite-realization-from-a-two-extension) now applies to z'. Extend B by Homₖ(Y',X') using z'. This gives the ordinary contraction P→B→A.

The kernel of B→A is the new projective column as a left module, annihilated on tensoring with any inflated right A-module. Hence A⊗ᴸ_B A=A. The layers over B are sums of X' by the criterion. They give sums of X over A by associativity and the left projective resolution of A of length one. In particular the dimension of the realizing algebra is

    dim A + dim C + dim H + (dim Y + dim Z) dim X.

## 2. Two cones give the target for the test

Start with F as in (1). Choose an embedding X→I⁰ and extend it to F→I⁰ in the derived category. Maps to an injective in degree zero are precisely maps from H⁰, and can be represented by chain maps. Put U=Cone(F→I⁰). Then U has no negative cohomology and

    0 → I⁰/X → H⁰U → H¹F → 0.

Choose I¹ injective with an embedding of **all** of H⁰U, and represent it by U→I¹. Use the induced map I⁰→I¹ in the copresentation and set K=Cone(U→I¹). Again K has no negative cohomology. The map I¹→H⁰K kills the image of I⁰, giving h:Y→H⁰K.

The degree-zero generator of RHom_A(X,F) is the map inducing the identity on X. Its composite into I⁰ is the embedding. The first cone therefore has

    RHom_A(X,U) ≃ Hom_A(X,I⁰)/k

in degree zero. Its map to Hom_A(X,I¹) is injective since H⁰U embeds into I¹. Thus the second cone gives RHom_A(X,K) in degree zero with value

    coker(Hom_A(X,I⁰)→Hom_A(X,I¹)) = D₀.

For this last equality the cokernel identifies with the image in Hom_A(X,Y) by rigidity. The isomorphism from D₀ to Hom_A(X,H⁰K) is exactly h_* by construction. This proves (3) as soon as K is realized by a finite triple C,H,Z.

## 3. Encoding the whole tail

The two cones preserve eventual periodicity, and good truncation allows K to start in degree zero. Write K using terms K⁰,…,Kⁿ⁻¹ and differentials to the next term, with the last differential returning to Kʳ, 0≤r<n. A zero tail can have period one.

Let C be the radical-square-zero quiver algebra on these n indices with an arrow from the **next** index back to each index, using r as the successor of n−1. Every vertex has one incoming arrow. Take Z the right simple at zero, and H the A–C-bimodule with H eᵢ=D Kⁱ and arrow maps dual to the differentials. Products of consecutive arrows vanish by the complex identity. In the injective resolution of Z the terms are D(Ceᵢ) following the index sequence from zero through the whole tail. Indeed the quotient by the socle of D(Ceᵢ) is the simple at the successor. The maps are dual to right multiplication by the respective arrows between left projectives. Applying Hom_C(H,−) gives D(H eᵢ) with the prescribed differentials, exactly K. This proves the theorem.

## 4. Producing the repeating complex for a sphere

Write t=d−1. Take a bounded finite projective resolution Q of W and a degree-d endomorphism γ₁ representing the indicated class, closed in the Hom complex. We construct endomorphisms γⱼ of degrees 1+jt, for j≥2, such that on the sum of copies Q[−mt], m≥0, the following differential squares to zero. On copy m its component to copy m−j is

    (−1)^{mt} γⱼ,       0≤j≤m,             γ₀=d_Q.

At distance j the equation is

    ∑_{a+b=j} (−1)^{at} γ_b γ_a = 0.                                     (5)

At j=1 this is the cocycle equation. For j≥2 the terms containing γⱼ form the Hom differential of γⱼ. The remaining sum is closed of degree 2+jt. Indeed truncate the differential to distances <j. Its square vanishes to distances <j. In the identity that this square commutes with the truncated differential, taking distance j gives precisely the closedness just stated. Hypothesis (2) supplies γⱼ. Only finitely many can be nonzero because Q is bounded.

Apply the exact functor to all entries and call the result F. Every total degree has finitely many terms. Far enough above the initial degrees translation by two copies is an actual repetition, and one copy suffices for even t. The bottom copy is a resolution of X. Filtering by the first m+1 copies gives cohomology X at 0,t,…,mt, since the next quotient has its sole cohomology above the preceding terms' cohomology. Thus F has the required H⁰ and no negative cohomology.

To compute RHom_A(X,F) start with the bottom copy, which gives the two lines of the sphere. Inductively the first m copies give k in degrees 0 and (m−1)t+d, the latter detected on the last copy. The next copy contributes lines in degrees mt and mt+d. The connecting map from mt to (m−1)t+d=mt+1 is an isomorphism because on the preceding copy it is the nonzero image of γ₁, up to sign. This leaves the scalar and the new top line detected on the new copy. At the union just the scalar remains. Here Hom from a bounded-above projective resolution of X into each fixed degree of F uses only finitely many terms by the uniform lower bound. Thus taking the union computes the derived Hom. This proves (1).

All adjacent classes here have coefficients ±1. The repeated complex is a module construction. A multiplication on a periodic regular bimodule would impose additional compatibility equations. In particular the [positive-characteristic obstruction for the regular periodic quotient](2026-12-16-134854-no-syzygy-of-an-inflation-along-the-regular-periodic-quotient-can-witness-arc-in-positive-characteristic.md) does not enter (5).

## 5. Finite symmetries and a simultaneous contraction

Suppose a finite group G of order invertible in k acts compatibly on A,X and the data of (1), including the repetition maps. Then P→A can be taken equivariant. Indeed use injections into Homₖ(A,V) with the diagonal action to make the two choices of injectives. Average representatives extending the specified embeddings. The terms of K give the action on H and the cycle algebra C carries the trivial action. Then B,X',Y' are equivariant, z' is invariant by the adjunction, and its normalized Hochschild cocycle with coefficients Homₖ(Y',X') may be averaged. The resulting ordinary square-zero algebra has the required action. In the sphere consequence it suffices to have equivariant input data and an invariant lifting class. Take a finite equivariant resolution by modules projective after forgetting G, obtained by the equivariant free covers V⊗ₖR→V and ending with a projective syzygy. Average the successive solutions of (5) and the first cocycle. The finite complex functor here is assumed to carry the actions through, as happens for inflation under an equivariant quotient.

Write A⋊G for the skew group algebra with modules the equivariant right A-modules. For any two finite representations V,W of G one then has, with diagonal actions,

    Extⁿ_{P⋊G}(X⊗V, X⊗W)  =  Hom_G(V,W) for n=0 and zero for n>0.

Indeed use a projective resolution over the skew algebra. It stays projective below since the skew algebra is free, while equivariant Hom is the invariant part and invariants are exact by averaging. This gives a single ordinary surjection with the asserted simultaneous comparison. When applying the regular correction one may tensor the skew algebra with the one Δ made from the original sphere. All these regular duals then vanish.

## Canonical implications

This enlarges the partial answer to ARC-Q03(1). It includes inflations from finite projective dimension with the stated preservation of the top class, regardless of the divisibility of the dimension vector. The [abstract fibre theorem](2026-12-14-064929-the-fibre-of-a-rigid-brick-and-a-finite-square-zero-contraction.md) supplies a complex with the required mapping property after duality. Eventual periodicity of an actual representative is an additional hypothesis, not a consequence of periodicity of its cohomology groups.
