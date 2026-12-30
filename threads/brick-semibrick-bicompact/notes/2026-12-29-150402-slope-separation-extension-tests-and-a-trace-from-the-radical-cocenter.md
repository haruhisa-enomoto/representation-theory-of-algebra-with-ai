# Slope separation, extension tests and a trace from the radical cocenter

Date: 2026-12-29T15:04:02+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check. Assumes preservation of Harder–Narasimhan filtrations in the indicated range, supplied for E-finite algebras over ℂ by [the simultaneous realization](2026-12-29-150402-simultaneous-realization-of-all-slopes-for-an-e-finite-algebra.md).

Let C be a smooth elliptic curve over the complex numbers, A split basic, E an A-bundle of type R=⊕(A e_i)^{r_i} with top degrees −g_i. Assume r_i>0. Let

    F(X)=Hom_A(E,X⊗O_C),            n_X=r[X],          d_X=g[X].

This is an exact faithful functor of rank n_X and degree d_X on X by the top filtrations. Use the slope d_X/n_X on ordinary modules. Assume F carries semistable modules to semistable bundles at all slopes used, hence preserves the Harder–Narasimhan filtrations there. Equivalently, in each argument one may simply assume preservation for the modules under discussion.

## Extensions

Write X<Y if every Harder–Narasimhan slope of X is strictly smaller than every one of Y. For X<Y, both

    Hom_A(X,Y) → Hom_C(FX,FY),
    Ext¹_A(Y,X) → Ext¹_C(FY,FX)

are injective. For the second statement take an extension W of Y by X mapping to a split extension. Choose a strict intermediate slope. The piece of FW above this slope maps isomorphically onto FY. It is the F-image of the corresponding piece of W and F is faithful and exact, so the original sequence splits.

Put D=n_X d_Y−n_Y d_X. Riemann–Roch, curve duality and Hom_C(FY,FX)=0 give the two upper bounds by D. In addition let b be the bilinear form obtained by pairing the two indicated images by Serre duality. Then

    hom_A(X,Y) + ext¹_A(Y,X) − rank b ≤ D.                        (1)

In particular the sum bound holds if either all induced self-extension traces at X or all those at Y vanish. This includes ordinary rigidity of either endpoint.

## A common cocenter functional

There is one class λ_E in J/[A,A], J=rad A, controlling b simultaneously for all X,Y. Here [A,A] is the span of commutators, contained in J by the split basic assumption. If ξ is an extension of Y by X and f:X→Y, let δ:A→Hom(Y,X) be the off-diagonal block of the action in a vector-space splitting of ξ respecting the idempotents. Then up to a common sign determined by the transition convention,

    b(f,ξ) = λ_E( a↦tr(δ(a) f) ).                                  (2)

More exactly λ_E is an element of J/[A,A], paired in (2) with its dual. The trace kills commutators by the derivation formula and the intertwining property of f. It is independent of the splitting since changing it changes δ by an inner derivation. The same trace is obtained on the other endpoint by cyclic permutation.

For a direct verification, write Cech transitions for F in End_{A^op}(⊕(e_i A)^{r_i})^× acting by block matrices on the vertex spaces. Reduce a transition modulo its radical and use the indicated diagonal-matrix splitting to write it as g₀(1+j), with g₀ in the product of the GL_{r_i} and j radical. For each overlap, the trace of the infinitesimal transition from the self-extension f^* ξ of X is

    tr((1+ρ(j))⁻¹ δ_f(j)) = tr(δ_f(log(1+j))).

Here δ_f(a)=δ(a)f on A and the symbols on matrices mean componentwise application to the vertex blocks. The identity follows from cyclicity after expanding the finite logarithm, since the trace of the derivative of j^l is l times the trace with one differentiated factor. The derivative of every sufficiently high power vanishes as well. The term g₀ contributes zero because the vector-space splitting respects the idempotents.

Take the sum of diagonal entries of log(1+j) modulo [A,A]. This is additive under multiplication of transitions, by the logarithm formula modulo commutators and invariance under conjugation by the diagonal group. For an elementary check of the logarithm formula one may interpolate one unipotent factor by 1+t j and differentiate the trace modulo commutators. The inverse times the derivative is additive modulo commutators and integration in characteristic zero gives the identity at t=1. The resulting cocycle therefore defines λ_E in H¹(C,O)⊗(J/[A,A]), and identify H¹(C,O) with the ground field as in the Serre pairing. Taking traces of the induced extension gives (2). In particular the sum bound holds for all separated pairs if that cocycle is trivial.

## Adjunction

The left and right adjoints on derived categories evaluated at a bundle V are

    P(V)=RΓ(E⊗V)[1],               I(V)=RΓ(νE⊗V).

This follows from tensor-Hom adjunction and Serre duality. Suppose for X in a specified slope interval P(FX) and I(FX) are ordinary A-modules. A sufficient condition is that every slope of the underlying bundle E be less than minus the upper endpoint and every slope of νE greater than minus the lower endpoint. Then P(F−) and I(F−) are exact in that interval. The counit P(FX)→X is epic and the unit X→I(FX) is monic. For instance, if the counit had nonzero cokernel, the map to that cokernel would be taken by F to zero by adjunction, contradicting faithfulness. Dually for the unit. Write K_X for this kernel and L_X for this cokernel. Both are exact functors on that interval. Their classes in ordinary coordinates for Cartan matrix B=(dim e_i A e_j) are

    [K_X] = B (n_X g − d_X r) − [X],
    [L_X] = −Bᵀ(n_X g − d_X r) − [X].

Each HN slope of K_X lies at least as high as the lowest slope of X, and each HN slope of L_X lies at most as high as the highest slope of X, assuming HN preservation for the necessary tests. Indeed if Y<X, apply Hom(−,Y) to the counit sequence. Hom(P(FX),Y)=0 by adjunction, and Ext¹(X,Y)→Ext¹(P(FX),Y) is exactly the above injection under adjunction. Hence Hom(K_X,Y)=0. The other side is dual.

For X<Y the same long exact sequence gives

    hom_A(K_X,Y) = D − hom_A(X,Y) + ext¹_A(X,Y),
    hom_A(X,L_Y) = D − hom_A(X,Y) + ext¹_A(X,Y).

These formulas involve the other direction of ordinary extensions from the one in (1). For semistable X,Y of the same slope with Hom_C(FX,FY)=0 one obtains hom_A(K_X,Y)=hom_A(X,L_Y)=ext¹_A(X,Y).
