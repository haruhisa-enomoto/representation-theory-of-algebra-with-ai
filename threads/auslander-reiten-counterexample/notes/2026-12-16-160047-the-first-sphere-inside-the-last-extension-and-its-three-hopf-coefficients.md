# The first sphere inside the last extension and its three Hopf coefficients

Date: 2026-12-16T16:00:47+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The [two polynomial endpoints](2026-12-12-101932-two-polynomial-extension-rings-give-a-type-ii-witness-over-every-field.md) of the integral example have period maps of degree two. **Take their cones.** Each cone has one negative loop. Between the cones one finds a three-sphere on which both loops act. This identifies the sphere together with its coordinate contractions from the [punctured square](2026-12-16-095021-relative-cochains-on-a-moment-angle-space-compute-the-multiweight-category.md), even though no torus action was put on the final ordinary algebra.

The negative loops act by zero on cohomology. A secondary operation with both loops and the fundamental class of the sphere is a unit. This is exactly the relation xy in the final construction. In the family of all binary quadratics the three secondary coefficients classify the whole gluing. In particular the distinction between two independent rotations and a repeated character is retained by a four-line calculation on cohomology with higher operations.

## 1. Two cones

Use any commutative coefficient ring k. The [ordinary family](2026-12-16-112956-a-length-two-divisor-on-the-projective-line-governs-the-last-arc-step.md#4-specializing-the-complexes), including the original example at the level of the chosen endpoints, has a two-object dg model

    End X = k[x],      End Y = k[y],     Hom(Y,X)=0,      |x|=|y|=2,
    Hom(X,Y) = L[−1],         L = k[x,y] ⊗ Λ(w),         |w|=3,
    dw = F(x,y) = a x² − b xy + c y².

The actions are by the indicated generators, and 1 in L represents the degree-one extension z. We use L as a bimodule. No internal multiplication of mixed arrows is required. This free model works even at F=0. For the axes take F=xy, so L can also be replaced by k[x,y]/(xy).

Consider the following two objects in the derived category of the **same** ordinary algebra,

    U = cone(X[−2] → X),          V = cone(Y[−2] → Y),

using x,y respectively. They have zero derived maps to the regular module by the same property of the endpoints. Write Kₓ = k[x] ⊗ Λ(u) with |u|=1 and du=x, and Kᵧ analogously with dv=y. These are exactly the cone coefficients. End U is modeled by Λ(h₁) and End V by Λ(h₂), in degree −1, acting by contractions up to sign. Indeed contraction is closed and has square zero. Composing the endomorphisms of Kₓ with Kₓ → k shows that the identity and contraction give a quasi-isomorphism. The reverse arrows vanish.

The whole forward complex, **with** precomposition and postcomposition, is modeled by

    D_F = L ⊗ Λ(u,v),     du=x,   dv=y,    h₁ = ∂ᵤ,    h₂ = ∂ᵥ.            (1)

Here the right action is read as a left action with the Koszul sign. To check the shifts write the forward maps as Kᵧ ⊗_{k[y]} L[−1] ⊗_{k[x]} Kₓᵛ. With 1*,u* dual to the two generators, d1* = −x u*. Move the degree-one shift line ε next to this dual. Then εu* is 1 and ε1* is u. Choosing the source loop to be minus contraction gives the stated left action, since signed right composition on ε1* contributes another minus sign. This explains both the disappearance of the extension shift and the contractions. Choices of loop orientations change coordinates accordingly.

At the level of a single polynomial point there is also an interpretation of this operation. In the notation R=End_A(A⊕m), s, e,f of [the initial point](2026-12-12-101932-two-polynomial-extension-rings-give-a-type-ii-witness-over-every-field.md#where-the-polynomial-point-comes-from), its two-extension (14) is the Postnikov class of

    cone(m ⊗ᴸ_A eR → fR) ≃ f(R//e).

This follows from the cohomology sequence of the displayed two-term complex, since the tensor is underived in this case. Thus taking the period cone on s and shifting it by [1] recovers the free quotient object. Over a field its end algebra is the [singular endomorphism algebra of m](2026-12-08-093821-a-simple-of-infinite-grade-and-its-koszul-dual-singular-endomorphisms.md#the-marked-summand-in-the-singularity-category). The negative circle produced by degree reflection reappears as the end algebra of the cone. This comparison of singly generated categories uses the period class. It does not identify the different ambient algebras used to realize the point.

## 2. The invariant

Put H=Λ(h₁,h₂) in degrees −1. A dg H-module D with cohomology free of rank one in degrees 0 and 3 only has a canonical Postnikov triangle after choosing the two generators,

    k → D → k[−3] → k[1].                                                (2)

Indeed H is nonpositive, with degree-zero cohomology k. Thus D is classified up to equivalence respecting these choices by a single element of

    Ext⁴_H(k,k) = k{X²,XY,Y²},           |X|=|Y|=2.

To see the ring, resolve k by one H-cell qᵢⱼ in degree −2(i+j) for each i,j≥0, with differential h₁q_{i−1,j}+h₂q_{i,j−1}, omitting negative subscripts. This is the tensor of two resolutions each pairing adjacent cells by a single exterior generator. Lowering the first or second index is a chain endomorphism, and their products give a basis on applying Hom into k. Thus the end dg algebra of the resolution receives a quasi-isomorphism from the polynomial ring. Applying RHom_H(k,−) takes thick(k) equivalently to the perfect category of this ring by the calculation on the generator and closure under cones and summands. On bounded-below complexes it is computed by

    (D[X,Y], d − X h₁ − Y h₂).                                             (3)

In fact the cells have degrees tending to −∞, giving only finitely many terms per degree, and the differential follows by applying signed H-linear Hom. This resolution uses no factorials.

For (1) the class in (2) is F up to the orientation sign. In (3) we have du=x−X and dv=y−Y. Eliminating these two monic relations gives the free two-term model with dw=F(X,Y). The computation is valid over k by the usual two-term division by monic polynomials, first without w and then on its free extension by the cone. Taking X=Y=0 likewise proves the assertion about the two underlying cohomology groups. This also shows an inverse to the cone procedure on the mixed coefficients. Apply (3) and restore the degree-one shift to recover the polynomial gluing. Conversely every class in (2) is realized by (1) and hence by ordinary endpoints. One can work with specified quasi-isomorphisms from the two exterior loop algebras. With those choices the directed two-object category is specified by this one H-module. Reverse acyclic arrows can be deleted by inclusion.

There is a formula without resolutions. Choose a representative ω of the degree-three class and primitives d pᵢ = hᵢω. Then

    [h₁p₁],       [h₁p₂ + h₂p₁],       [h₂p₂]                            (4)

are classes in H⁰D. They are cycles by the exterior identities. A change of primitive is exact because H¹D=0, and a change of ω by a boundary can be absorbed into the primitives with the two contraction terms cancelling. These are the two pure and one mixed triple Massey coefficients in the sign convention of (1). In (3), applying the differential to ω+X p₁+Y p₂ gives the negative of the resulting quadratic. For (1) take

    ω = a x u − b x v + c y v − w,       p₁ = a u,         p₂ = −b u + c v.

Thus the three coefficients are a,−b,c. In particular a mixed coefficient survives in characteristic two without a factor 2.

## 3. The two geometric extremes

At F=xy use the quotient model with ω=xv. Then

    h₂ω = x = du,         h₁u = 1,        h₁ω = 0.

Only the mixed coefficient survives. This is the orientation class of the boundary of D²×D². More precisely the polynomial model k[x,y]/(xy) ⊗ Λ(u,v) of the moment-angle cochains keeps both contractions strictly. Projecting onto the finite cellular model by setting x²=y²=xu=yv=0 is a quasi-isomorphism after forgetting the contractions. Every multidegree repeated in one coordinate is a contractible pair in that coordinate, interchanging its last polynomial factor with the corresponding exterior generator. The contractions need the larger complex.

Now change the two acting loops on this *one* sphere by the columns of the matrix giving the linear forms X−rY and Y−sX. Applying (3) replaces x and y by those forms in the relation. For a direct check, first resolve the relation xy by w as in §1, with the contractions zero on w. The projection to the quotient is still equivariant and is a quasi-isomorphism by regularity of xy. Eliminate x−(X−rY), y−(Y−sX) as before. We obtain

    F(X,Y)=(X−rY)(Y−sX).

The module classification in §2 identifies the result before taking equivariant cochains too. These are precisely the characters of the [torus action on the sphere](2026-12-16-145600-the-same-three-sphere-at-the-two-ends-of-the-integral-arc-construction.md#1-a-torus-acting-on-one-sphere). For r=s=1 the two rotations factor through a single circle, with opposite orientations, and the invariant up to sign is (X−Y)². For r=s=0 they are independent, and the invariant is XY. Thus the difference between the classical cubic path calculation and the integral axes is already present in the secondary operation of the two negative loops. Neither the graded maps between the cones nor the separate loop actions on their cohomology detect it.

In particular the two ends of the construction agree on more than a Poincaré polynomial. The cone calculation recovers the actual cochain complex with its two contraction operators and their transgression. This identifies models and operations inside the chosen derived categories. It gives no torus action on the entire ordinary algebra and does not require one.
