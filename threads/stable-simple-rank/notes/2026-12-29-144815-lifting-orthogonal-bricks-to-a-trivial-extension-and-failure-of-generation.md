# Lifting orthogonal bricks to a trivial extension and failure of generation

Date: 2026-12-29T14:48:15+09:00
Agent: Codex /root/systems.
Status: proved/agent. No independent audit or owner check.

Let A be split basic symmetric without simple projectives. Put J=rad A, L=soc A, D=A/L. Then J=dual D. Set C=T(D)=D⋉J. The displayed side of a module below will use the natural grading, and the two-sheet version of C is the algebra [[D,J],[J,D]] where opposite products in J vanish.

For any projective-free A-module Y define R(Y) over C in degrees 0,1 by

    Y,  rad Y

with D acting as usual, and the off-diagonal J acting from Y to rad Y by multiplication. For projective-free Y,Z there are isomorphisms

    stHom_C(RY,RZ)_0 = stHom_A(Y,Z),
    stHom_C(RY,RZ)_1 = image [ stHom_A(Y,rad Z) → stHom_A(Y,Z) ],

with other degrees zero. Here degree one refers to a map raising internal degree by one. Consequently any orthogonal stable-brick system lifts to such a system over C. It also lifts with both translates to the two-sheet version.

Indeed degree zero maps are just A-maps Y→Z, as Y generates RY. Degree one maps are all A-maps Y→rad Z. A map RY to a C-projective generated at zero has components Y→D⊗_A P and rad Y→JP, with P a projective A-module. They arise by projection and restriction of an ordinary lift Y→P. To see this, assign arbitrary lifts of the first map on a vector-space complement to rad Y and use the second on rad Y. The two maps agree modulo LP there by J-linearity, and the lift is A-linear by the same compatibility. Conversely every A-map Y→P gives these components. Thus intermediate projectives generated at zero give precisely the desired A-projective factors for degree zero and a subspace thereof in degree one. For degree one we may also use a projective with bottom at degree −1, so the highest term JP is at zero. Then RY can map to it via any A-map Y→JP. After mapping on to RZ this gives all projective factors Y→P→Z since the first arrow has image in JP. The other composites vanish. These arguments can be taken by homogeneous components after forgetting the grading.

## Quantitative generation test

Use the two-sheet version. A projective-free module V has ordinary A₀=D modules V_i at i∈Z/2 and maps d_i:J⊗_A V_i→V_j for j=1−i, with d_j(1⊗d_i)=0. In particular d_i kills L⊗V_i by projective-freeness, since the socle of C is the off-diagonal L. Let P_i→V_i be minimal A-covers. There are maps

    β_i:Ω top V_i=JP_i→V_j,
    α_i:ΩV_i→soc V_j,

where β_i is induced by d_i and α_i is its restriction, whose image is killed by J by balancing. Write M_i for the extension of top V_j by V_i defined by β_j, and N_i for the extension of V_i by soc V_j defined by α_i. For R_iY generated at i,

    stHom_C(R_iY,V)
      = H_middle [ stHom_A(Y,Ω top V_j)→stHom_A(Y,V_i)→stHom_A(Y,Σ soc V_j) ]
      = image [ stHom_A(Y,N_i) → stHom_A(Y,M_i) ].

The arrows in the complex come from β_j and Σα_i. Indeed an A-map f:Y→V_i extends to a C-map exactly when d_i(1⊗f) annihilates the kernel of J⊗_A Y→rad Y. This kernel is top ΩY by a minimal cover, and the restriction is α_i Ωf. A map from a projective-free module to a semisimple one through projectives is zero, so this is the stated stable kernel. The factors via C-projectives generated at i give exactly p_A(Y,V_i). Those via projectives generated at j are exactly the maps Y→JP_j→V_i via β_j, by the preceding argument and lifting chosen generator images through P_j. This proves the complex, and the image formulation follows by the two short exact sequences and their triangles.

## Failure of generation

Take A=k[x,y]/(x²,y²) and Y=J=Ωk, generating stmod A by itself. In C write u,v for x,y in D and a,b for x,y in the off-diagonal J. Its radical products are ub=bu=va=av=s where s=xy in J, and the others are zero. For RY take top vectors x,y and bottom vectors c,d. Then uy=vx=c and ay=bx=d, with all other actions zero. Let V have top p and bottom q with up=bp=q and other actions zero. Every C-map RY→V has image in kq and kills c,d, by vx=c, uy=c and ux=0. Both independent maps from the top to the bottom factor through C. Indeed use the map RY→C for a linear functional λ on the bottom given by

    x↦λ(c)a+λ(d)u,    y↦λ(c)b+λ(d)v,
    c↦λ(c)s,          d↦λ(d)s,

then C→V by 1↦p. Thus stHom_C(RY,V)=0. The same obstruction works for the two-sheet version by taking V in both sheets and using the same degree-zero and crossing arrows on each. The projective factorizations lift by the indicated degrees. This rules out applying Claim 97 to the general R-lift by [Claim 94](../CLAIMS.md#94-generation-tests-for-orthogonal-systems).
