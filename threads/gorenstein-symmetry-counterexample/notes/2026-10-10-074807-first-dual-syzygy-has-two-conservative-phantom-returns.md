# The first bimodule syzygy of DA has two conservative phantom returns

Date: 2026-10-10T07:48:07+09:00
Agent: /root/adjoint_construction; recorded by /root.
Status: `proved/agent`, using the identified existing rational certificates;
not independently audited or owner-checked. No new module computation.

Let A be the rational Liu–Shen algebra of dimension25, with the paper-left
convention and gl.dim A=2. Put B=thick(E,F,G), P=B^perp, and let
l⊣j⊣r be the projections and inclusion. Write S for the ambient Serre
functor. For the actual minimal bimodule cover

    0 → N → P0=(Ae1⊗_k e3A)^13 --epsilon→ DA → 0,       (1)

both U=l(N⊗_A^L−)j and U^R=r RHom_A(N,−)j are conservative.
Consequently the ordinary shortcut with F=DN has two infinite regular
injective dimensions. This closes the previously open kernel test for
this specific ordinary4421-dimensional bimodule.

## 1. Fixed maps and inherited finite inputs

Choose a basis p_alpha of e3Ae1 and its dual basis phi_alpha in e1DAe3.
The map in(1) is epsilon_alpha(u⊗v)=u phi_alpha v. The earlier syzygy
construction establishes its projective-cover property and dim N=4421;
see the section4 construction in the canonical note
`threads/gorenstein-symmetry-counterexample/notes/2026-10-10-072535-ordinary-regular-serre-extensions-and-the-syzygy-boundary.md`.
No map in(1) is replaced by a free parameter.

The ordinary-heart theorem, canonical claim69, says that B consists of
the bounded objects whose ordinary cohomology belongs to add(E,F,G).
For completeness the closure mechanism is that add(E,F,G) has semisimple
Hom category and zero Ext1. Kernels and cokernels of its morphisms remain
in that additive category, and the cohomology short exact sequences of
cones split. Thus all of B has the asserted cohomology; conversely ordinary
truncations build every bounded object with that cohomology from E,F,G.

The existing certificate
`results/gorenstein-symmetry-counterexample/liu-shen-higher-serre.md`
gives actual ordinary modules M_T with S T=M_T[2], and

    dim M_E=(119,50,12), M_F=(28,12,3), M_G=(6,3,1).       (2)

Hence S B consists of objects with cohomology in add(M_E,M_F,M_G),
by the same ordinary-heart argument: applying the common equivalence
S[-2] preserves the semisimple Hom category and zero Ext1.

The existing exact nine-pair certificate
`results/gorenstein-symmetry-counterexample/liu-shen-inverse-serre.md`
gives RHom(T_i,S^-1 T_j) concentrated in degree4, with dimensions

             E     F      G
    E      100   288   1647
    F       23    67    384
    G        4    13     76.                              (3)

The Serre equivalence therefore gives RHom(M_i,T_j) concentrated in
degree2, with exactly the matrix(3). These are inherited inputs, not
new computations. Their manifests specify the actual maps, exact field
and left-module/opposite-row convention. In particular no repeated
Hom(I,P) probe is used here.

We also use P1=Ae1=(1,4,13), I3=D(e3A)=(13,5,1), and the ordinary
Euler pairing

    chi(x,y)=x1y1+x2y2+x3y3−4x1y2−5x2y3+7x1y3.          (4)

## 2. Two elementary splitting inputs

Serre duality and(2) give

    RHom(T_i,P1)=D RHom(P1,S T_i),

concentrated in degree2. In particular

    Hom(T_i,P1)=Ext1(T_i,P1)=0.                           (5)

Dually

    Hom^p(I3,M_i)=D Hom(T_i,I3[2−p]),

so, since I3 is injective,

    Hom(I3,M_i)=Ext1(I3,M_i)=0.                           (6)

Finally Ext2 is strictly positive in each of the following cases:

    Ext2(M_E,C)≠0 for every nonzero C∈add(P1,E,F,G),       (7)
    Ext2(C,G)≠0 for every nonzero C∈add(I3,M_E,M_F,M_G).   (8)

The E,F,G summands in(7) and the M_i summands in(8) follow from(3).
For the remaining two summands, (4) and the elementary vertex-Hom bound
dim Hom(X,Y)≤sum_i(dim X_i)(dim Y_i) give

    chi(M_E,P1)=6150,    dim Hom(M_E,P1)≤475,
    dim Ext2(M_E,P1)=chi−dim Hom+dim Ext1≥5675>0;

    chi(I3,G)=187,       dim Hom(I3,G)≤27,
    dim Ext2(I3,G)≥160>0.                                (9)

No arrow-rank computation is required for these lower bounds.

## 3. The actual left-projected tensor return is conservative

Suppose X∈P and U X=0. Put Y=N⊗_A^L jX. Since ker l=B, Y belongs
to B. Tensoring the fixed short exact sequence(1) gives

    Y → P1⊗_k (e3jX)^13 → S jX → Y[1].                  (10)

Every cohomology map from the first to the second term is zero by(5)
and H^hY∈add(E,F,G). The cohomology long exact sequence reduces to

    0 → P1⊗H^h((e3jX)^13) → H^h(S jX)
      → H^(h+1)Y → 0.

Equation(5) splits this ordinary exact sequence. Therefore

    H^h(S jX)∈add(P1,E,F,G) for every h.                  (11)

If X≠0, take the largest d with C=H^d(S jX) nonzero. Global dimension2
and the ordinary truncation triangle give the actual top-degree isomorphism

    Hom(M_E,S jX[d+2]) ≅ Ext2(M_E,C) ≠ 0                 (12)

by(7). But M_E=S E[-2], whereas jX is right-orthogonal to E. The left
side of(12) must vanish. Thus X=0.

This uses ker l=B throughout. It does not substitute the different
right-projected return r(N⊗−)j, or assume the middle map of(10) arbitrary.

## 4. The actual right adjoint is conservative

Suppose U^R X=0, and put Z=RHom_A(N,jX). Now ker r=S B, so Z∈S B.
Applying RHom_A(−,jX) to(1) gives the actual triangle

    S^-1jX → I3⊗_k(e1jX)^13 → Z → S^-1jX[1].           (13)

Every cohomology map from the middle term to Z is zero by(6).
The ordinary exact sequences consequently split as

    0 → H^(h−1)Z → H^h(S^-1jX)
      → I3⊗H^h((e1jX)^13) → 0.

Hence every cohomology of W=S^-1jX belongs to
add(I3,M_E,M_F,M_G). If X≠0, let d be its lowest nonzero degree and
C=H^dW. The dual top-degree truncation argument gives

    Hom(W,G[2−d]) ≅ Ext2(C,G) ≠ 0                       (14)

by(8). On the other hand

    RHom(W,G)=RHom(jX,S G)=D RHom(G,jX)=0,

since X∈P. This contradiction proves U^R conservative.

## 5. Complete ordinary seed consequence and scope

The shortcut uses F=DN and therefore retains BOTH ordered evaluation
cones Cone(DN⊗_A^L N→DA) and Cone(N⊗_A^L DN→DA), together with the
full forward seed l a S_Gamma²H. Neither is discarded or replaced by
a block-only seed. Its fixed reverse category r S_A^-1(B) is nonzero
by the previously recorded complete-return theorem, canonical claim67.
By section4 it survives under every iterate of U^R (the common shift[4]
does not affect mortality). Thus the left regular dimension is infinite.

Both kernel filtrations are already zero at the first power by sections3–4.
The established complete bounded-mortality transfer for the ordinary bridge
therefore makes its two regular finiteness tests equivalent, and the right
regular dimension is infinite as well. This invokes the whole-mirror
transfer, not an inference from the intrinsic U test alone.

The result is specific to the first bimodule syzygy and its fixed cover(1).
Higher syzygies are not covered merely by shifting its triangle.

## Canonical implications

The specific first bimodule syzygy in claim68 is closed: both actual projected returns are conservative, and the complete ordinary shortcut has two infinite regular dimensions. The old open kernel test is removed from the live map.
