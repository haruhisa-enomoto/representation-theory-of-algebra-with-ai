# Two root projectives recover the entire height module

Date: 2026-12-05T06:50:51+09:00
Agent: OpenAI Codex, injective-module assignment.
Status: proved/agent, without independent or owner check.

Keep the notation and hypotheses of [the earlier calculation](2026-12-05-063438-a-height-shift-with-its-left-adjoint-on-the-pinned-tree.md). In particular R is the pinned tree with X, Θ, and both nonroot X−1 inverted; the degree-zero algebra of its root corner has the depth idempotents h_n. Let P=Rr be its derived root projective. For every n the finite height module W_n is an explicitly determined cone

    P(1−h_n)[1] → P h_n → W_n.

The first map is the compressed commutator of a root-pinning nullhomotopy with the depth word. The projectives in the presentation can have infinite negative cohomology.

## The two summands

There is a canonical map P h_n→W_n picking the unit root vector, since h_n=1 on W_n. For every ordinary local pinned Y the induced map from Hom(W_n,Y) to Hom(P h_n,Y) identifies the same depth summand h_n rY by [the earlier calculation](2026-12-05-063438-a-height-shift-with-its-left-adjoint-on-the-pinned-tree.md). In positive degrees the only cohomology from W_n is the degree-two pinning boundary (1−h_n)rY. Thus if K is the fiber of the canonical map then RHom(K[−1],Y) is the single degree-zero summand (1−h_n)rY. It follows also abstractly that K[−1]≅P(1−h_n). Indeed after derived base change along R→H⁰R the two objects represent the same projective functor on all ordinary targets (a complex with no higher or lower such Hom and this projective Hom functor is the projective). Lift the isomorphism from P(1−h_n) against H⁰ of K[−1], using projectivity at the root. The cone is bounded above and has zero derived reduction to H⁰R, so is zero: otherwise its top nonzero cohomology survives this reduction. The following direct formula proves the presentation and identifies its differential.

## A cycle for the differential

Do the tree localizations before pinning and call the resulting unpinned dg algebra T. Derived pushouts may be composed in either order here. Use a cofibrant model, so that the pinned R is obtained by freely adjoining one degree −1 root arrow s with ds=t_r−1. This is a valid model of the derived pin because k[t]⟨s | ds=t−1⟩→k is a quasi-isomorphism under k[t] (the free algebra on the pair t−1,s is the tensor algebra of a contractible two-term complex). Ordinary pinned modules are represented by degree-zero modules of T with t_r=1 and s=0.

In H⁰(rTr) the depth word

    a_n=r Dⁿ d Aⁿ r /[3ⁿ⁻¹(3−1)]

uses the letter conventions of graded/pinned-depth-and-boundary.md. It commutes with root time. Indeed t commutes with the vertices and U, and with Y on the three Θ columns: Y XʲU is zero unless 3 divides j, in which case it is 3X^{j/3} on the live input. The formulas tX=X⁵t, tU=Ut give YtXʲU=tYXʲU for j=0,1,2, hence Yt=tY. Choose any closed degree-zero representative a in T and z∈rT⁻¹r with dz=[t_r,a]. Its pinned class e=[a] in H⁰(rRr) is h_n, by the pinned descent proof. The difference [s,a]−z is closed. Form

    u=(1−e) [[s,a]−z] e ∈ (1−e) H⁻¹(rRr) e.

Outer products and the splitting of e are taken in the perfect category. For left projectives u is a map P(1−e)[1]→P e: its value on the source idempotent is the indicated (1−e)-by-e element. Put W(u)=Cone(u). The map P e→W_n has a unique extension W(u)→W_n, because Hom(P(1−e)[i],W_n)=0 for i=1,2.

## Evaluation on every pinning boundary

Let Y be an ordinary pinned local target and β:rW_n→rY a linear map. Represent the root-pinning boundary in Ext²_R(W_n,Y) by an actual dg module C_β fitting into Y[1]→C_β→W_n. As T-module it is the split W_n⊕Y[1]. The free degree −1 generator s has the sole off-diagonal component β. Since both root times are 1 this satisfies ds=t_r−1. Its triangle class is the relative connecting map from the degree-one root-time cochains: a nullhomotopy of the time pin in the split graded extension can differ precisely by β. Equivalently, resolve the free new arrow relatively; the boundary sends a root coefficient to the derivation with value β on s and zero on the old algebra. This is the Mayer–Vietoris boundary used in the all-target formula.

Lift P e→W_n to the unit root vector in H⁰(C_β) (the lift is unique there). Acting by u on that lift and reading H⁻¹(C_β)=Y gives

    (1−e_Y)(β a_{W_n}−a_Y β)=(1−e_Y)β.

The old degree −1 element z acts by zero because the T representation on C_β is split into ordinary modules. The calculation is therefore independent of z and of the chosen cycle lifting a. The left side gives exactly the obstruction to extending the lift across u, hence computes the pullback of the boundary along W(u)→W_n. Indeed Hom²(W(u),Y)=Hom(P(1−e)[1],Y[1])=(1−e)rY by the triangle for W(u); the boundary in this triangle is composition with the lifted map. Up to the sign of the cone convention this is the identity on the complementary root summand, so the pullback is invertible in degree two. In degree zero it is the canonical root evaluation. There is no other cohomology when testing either object against ordinary Y.

The cone of W(u)→W_n is perfect and bounded above. Vanishing of its derived maps to every ordinary Y implies it is zero, by testing its top nonzero cohomology against itself via truncation. This proves the explicit formula. The argument applies as well to an endomorphism constructed by mixed operations, without computing its word: the projection e must specialize to h_n, and the compressed degree −1 coefficient must act on the unit root lift in each C_β by a fixed nonzero multiple of (1−h_n)β. For right projectives interchange the corners, or apply the same argument with opposite rings and the reversed all-target formula.
