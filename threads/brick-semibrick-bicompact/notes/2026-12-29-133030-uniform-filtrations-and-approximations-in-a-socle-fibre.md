# Uniform filtrations for the two extreme lifts of a torsion class

Date: 2026-12-29T13:30:30+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Use the two-sided socle chart of the [socle reduction](2026-11-18-124844-bricks-as-subobjects-after-a-two-sided-socle-cut.md). Thus A is a finite-dimensional basic algebra over an algebraically closed field, a∈e_j rad A e_i spans a two-sided socle ideal, and B=A/(a). Fix a functorially finite torsion pair (t,f) of mod B, with ordinary finite module conventions. View either class also in mod A by inflation. Denote its lower and upper torsion lifts by

    r = Filt_A(t),         s = {}^⊥f.

These are the extremes among torsion classes of A whose restriction to B is t. In fact r is quotient-closed, since taking images of a filtration gives factors which are quotients of its original factors. It is extension-closed by construction and its intersection with mod B is t. The assertion for s follows from s∩mod B=t, the definition of f, and the fact that any map from an object of a lifting torsion class into f has image in t∩f. Set

    C = s ∩ r^⊥ = {X : X/aX∈t, X[a]∈f},

using the two adjoints X↦X/aX and X↦X[a] to inflation. In particular r^⊥=t^⊥. We work under the acyclic complement hypothesis of [acyclic defects](2026-12-29-133030-acyclicity-and-uniform-saturation-at-an-arbitrary-mark.md) on the corresponding marked object of the tilted heart. In the brick-finite quotient setting with no infinite semibrick, this follows from the absence of infinite endofinite admissible bricks and the open complement criterion of [marked duality](2026-12-29-121842-removing-semistable-quotients-of-a-generic-brick-and-open-orbits-at-a-mark.md). One may directly assume that at a splitting E=D⊕W respecting the primitive idempotents, the upper-right rectangular blocks c:e_p Γ e_q→Hom(W_q,D_p) are onto whenever p≤q, for some ordering of all labels.

**Conclusion.** Both r and s are functorially finite. In fact r consists of modules filtered by a uniformly bounded number of objects of t. Dually s^⊥ consists of modules filtered by a uniformly bounded number of objects of f. The subcategory C itself is functorially finite in mod A. The bounds concerning C and the filtration of r use the chosen configuration model, and the dual bounds may use the corresponding dual chart.

If S_i∉t then X∈s implies aX=0, since X/aX surjects onto S_i⊗rank(a|X). Thus s=r=t. For the dual f-filtration, any X∈t^⊥ has X[a]∈f and X/X[a]∈add S_i⊂f, since S_i∉t. Likewise if S_j∉f then S_j∈t, and X∈s has a two-step t-filtration using aX. In this case X∈r^⊥ implies aX=0, so s^⊥=r^⊥=f. In either case C=0. It remains to suppose S_i∈t and S_j∈f.

## Uniform filtration by the socle operation

Write V_X=e_i(X/X[a]), N_X=X[a] and Y_X=X/aX. For any X, there is a natural triangle in the derived category of B

    Y_X[−1] → E⊗V_X → N_X → Y_X,

where E=(rad Ae_i→Be_i) is in degrees 0,1. Indeed E⊗V_X is identified with (N_X→Y_X) by choosing lifts of the top vectors to X as in the socle chart. The induced map of complexes is a quasi-isomorphism since it is an isomorphism on the kernel and cokernel. Changing the lifts adds the homotopy determined by a map Be_i⊗V_X→N_X. The same homotopy argument for a morphism X→X' gives naturality. The inclusion of D=S_j⊂E identifies D⊗V_X→N_X with the inclusion of aX.

Let H=f*t[−1] be the finite tilted heart. For X∈s write T_X=t(N_X), the largest B-torsion submodule of N_X, and U_X=N_X/T_X. Taking H-cohomology gives the exact sequence in H

    0 → T_X[−1] → Y_X[−1] → E⊗V_X → U_X → 0.

Here N_X has tilted cohomology T_X[−1] in degree −1 and U_X in degree zero. Let K_X be the image of the middle map into E⊗V_X. Its pure coefficient subspace F₁, defined by D⊗v⊂K_X, is the subspace of V_X corresponding to T_X∩aX under aX≅S_j⊗V_X. This follows from the restriction of the map to U_X on D and from full faithfulness on the ordinary f-modules in H.

Pass from X to X'=X/T_X, which still belongs to s. Then

    V_X' = V_X/F₁,      K_X' = image of K_X in E⊗(V_X/F₁).

The coefficient assertion follows by applying a. For the second, use naturality of the displayed sequence and the epimorphism Y_X[−1]→Y_X'[−1] in H. Indeed its ordinary unshifted kernel is a quotient of T_X and hence belongs to t.

Iterate X↦X/T_X. By the preceding formulas, the coefficient space and the subobject at step h are the projections by F_h from [acyclic defects](2026-12-29-133030-acyclicity-and-uniform-saturation-at-an-arbitrary-mark.md),

    F₀=0,        F_{h+1}={v : D⊗v ⊂ K_X+E⊗F_h}.

With the uniform stabilization bound N there, the step-N object Z has T_Z∩aZ=0. Consequently (Z/T_Z)[a]=N_Z/T_Z∈f, since a vector whose a-image belongs to T_Z already has zero a-image. Thus the quotient after at most N+1 steps belongs to C. Every removed submodule is in t. The kernel of the resulting quotient map belongs to r, and its target belongs to r^⊥. This is precisely the r-torsion decomposition of X. If X belongs to r the target is zero, proving the asserted filtration statement. Duality for the opposite algebra exchanges the filtration of r with that of s^⊥. The dual marked object is the dual of E with mark D^⊥: dually represent the same two-term construction by the injective at the head in place of the projective at the tail, or argue as follows. With k-dual denoted by *, the natural complex (N_X→Y_X) dualized and placed in degrees 0,1 is (N_{X*}→Y_{X*}), with V_{X*}≅V_X*. Take X=Ae_i, which has coefficient rank one. The quasi-isomorphisms above for X and X* identify the two marked objects, exchanging the ordinary cohomology endpoints. The tilted hearts are related by the same shifted duality, so the opposite ordering gives the required surjections.

## From bounded filtrations to approximations

Any functorially finite subcategory of mod B remains so inside mod A by the two adjoints to inflation. Finite products of functorially finite classes under the operation of extensions are functorially finite. Here is a direct argument. For a source X, let u:X→F₀ be a left approximation in the quotient class F. Choose a projective surjection P→F₀, and set R=ker(X⊕P→F₀) using u and that surjection. Push out along a left approximation R→L₀ in the submodule class L. The map on X into the resulting extension of F₀ by L₀ is a left approximation in L*F. Indeed, any given map X→Y to an extension 0→L'→Y→F'→0 induces a factorization X→F₀→F'. Lift P→F₀→F' to Y, inducing R→L', and then use the left approximation to factor this latter map. The pushout yields the required map to Y. The dual argument gives right approximations.

Thus r and s^⊥ are functorially finite in mod A. The ordinary functorial finiteness correspondence for the two halves of a torsion pair yields the assertion for s as well. Equivalently, the explicit left approximation for s below can be obtained using the analogous construction for r^⊥ in the opposite algebra, or from the finite torsion-pair criterion.

## Approximations of the chart in mod A

We prove covariant finiteness of C. First replace the source X by X/r(X), where r(X) denotes its r-torsion submodule. This leaves all maps to C unchanged. Hence we may suppose N_X∈f but need not suppose Y_X∈t. Then the map π_X:E⊗V_X→N_X of the triangle above is in H, although it need not be epic.

For M∈C, put N_M=(E⊗V_M)/K_M in H. A map X→M is specified by the two linear data

    g:V_X→V_M,    q:N_X→N_M in H,    qπ_X=π_M(1⊗g).

Indeed maps on N are ordinary B-maps. As in the socle chart, the equality is precisely the condition that the two maps on rad Ae_i⊗V_X differ by the restriction of a map Be_i⊗V_X→N_M. Such a correction gives an A-map on the two pushouts. Two A-maps inducing the same pair differ by a map through X/N_X≅S_i⊗V_X into N_M, which is zero since S_i∈t and N_M∈f.

Choose a projective presentation P₁→P₀→N_X in H and a projective surjection b:Q→E⊗V_X. Lift π_X b to h:Q→P₀. Every q lifts along the quotient onto N_M to a map v:P₀→E⊗V_M, with conditions

    v(P₁)⊂K_M,        (v h−(1⊗g)b)(Q)⊂K_M.

Conversely these two conditions give the specified pair. In a fixed module model of H, let V₀ be the direct sum of V_X and Hom_H(P₀,E)*. Use the first summand to give the universal g₀:V_X→V₀ and the second to give the universal v₀:P₀→E⊗V₀. Let K₀⊂E⊗V₀ be the sum of the two displayed images for these universal maps. By construction, configuration maps (V₀,K₀)→(V_M,K_M) give a natural surjection onto Hom_A(X,M). There is no need to choose the lifts v naturally.

Take the finite left approximation of (V₀,K₀) by an admissible configuration from [acyclic defects](2026-12-29-133030-acyclicity-and-uniform-saturation-at-an-arbitrary-mark.md), and let M₀ be its module in C. Apply the natural surjection to that approximation, obtaining a map X→M₀. Surjectivity, naturality, and the chart equivalence show that this is a left C-approximation. The opposite algebra gives right approximations. In fact the ordinary dimensions of these approximants are at most a fixed constant times dim X. The fixed finite heart has projective generator H₀, and for N_X∈f the dimension of Hom(H₀,N_X) is O(dim X) using a fixed bounded portion of a projective resolution of the bounded complex H₀. Hence one may take a free P₀ of size O(dim X) in the module model, and dim V₀=O(dim X). The coefficient bound for the configuration approximation and the ordinary dimension formula of the socle chart finish the estimate.

## Scope

This applies to arbitrary multiplicities and arbitrary Loewy lengths as soon as the indicated acyclic complement hypothesis holds. It gives control of all finite extremal lifts of every torsion class of the brick-finite quotient. It does not directly bound the number of torsion classes strictly between the two lifts.
