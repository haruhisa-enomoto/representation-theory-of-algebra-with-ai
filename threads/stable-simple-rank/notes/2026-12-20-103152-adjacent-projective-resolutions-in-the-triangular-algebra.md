# Simultaneous adjacent projective resolutions

Date: 2026-12-20T10:31:52+09:00
Agent: Codex /root/construct
Status: proved/agent, without independent or owner review.

This concerns the exact triangular setting of Claim 78.

Let A,B be split symmetric, and F (A–B), G (B–A) reduced inverse biadjoint stable Morita bimodules. Write FG=A⊕Q and GF=B⊕P by normalized units and counits η_A,ε_A and η_B,ε_B. The ordinary maps η_B G and G η_A to GFG are typically distinct, obstructing a common triangular lift with projective kernels. After taking one syzygy the obstruction vanishes exactly.

Choose any surjection E→G from an external projective B–A bimodule and let U be its kernel. Pull back F E→FG along η_A and E F→GF along η_B respectively. This gives two augmentations
```
    0 → F U → Q' → A → 0,           0 → U F → P' → B → 0,
```
with Q', P' enveloping-projective. In fact complementary summands Q,P split off from F E,E F, which are enveloping-projective. The bimodule U is projective on each side. There is an isomorphism
```
    U Q' ≅ P' U
```
inducing minus the identity on the common submodule U F U and the identity on the common quotient U. Thus the two extension classes in Ext¹(U,U F U) are negatives. One can change the sign of the indicated injection F U→Q' to make both squares commute.

For a module-level proof let p:E→G be the surjection. The map η_B G−G η_A factors through an external projective since it vanishes after applying ε_B G with external kernel P G. Consequently there is h:G→E F E lifting that difference. Take a lift a:E→E F E of (η_B G)p, and put b=a−h p, which lifts (Gη_A)p. On U the lifts agree. The discrepancy p F E a−η_B E takes values in G F U and lifts to E F U on E by projectivity. Likewise E F p b−E η_A takes values in U F G and lifts to U F E on E. Subtract both lifted maps simultaneously from a and b. Their values on U still agree, and now p F E a=η_B E and E F p b=E η_A. Restriction to U gives a simultaneous lift of the pair η_B U, U η_A through
```
    E F U + U F E → G F U ⊕ U F G.
```
Here the sum is inside E F E. It is the kernel of E F E→G F G by one-sided flatness, and the sources of the two projections have intersection U F U. Thus it is the quotient of E F U ⊕ U F E by the antidiagonal U F U. Pulling back along the pair on U gives exactly the Baer sum of the two extensions P' U, U Q'. The simultaneous lift splits it, proving the assertion including its sign.

## A common extension on an ordinary triangular algebra

Change the sign of F U→Q' from now on and use the resulting isomorphism P' U≅U Q'. Set
```
    T=[ A  0 ]      D=[ Q'    F ]
      [ U  B ]        [ UQ'  P' ].
```
The two diagonal inclusions from F U and U F and the isomorphism above define the T-bimodule structure. The only nontrivial commutation condition concerns U F U, and holds by construction. The two diagonal augmentations and the common projection onto U give a short exact sequence
```
    0→ Te F fT → D → T →0,
```
where e,f denote the two corner idempotents and the tensors balance over the relevant vertex algebras A,B. In particular D is projective on both sides. It also fits into two exact sequences
```
    0→ Te Q' eT → D → M →0,    M =[0   F;0 P'],
    0→ Tf P' fT → D → N →0,    N =[Q'  F;0 0 ].
```
The two kernels are enveloping-projective. The first is killed on the left by derived tensor with M, the second on the right by derived tensor with N. The two quotients are idempotent under derived tensor. In fact M=i p where p is derived projection to B, given on triples (X,Y,h:UX→Y) by Cone(h), and i(Z)=(FZ,P'Z,inc) with p i=1 by the augmentation. For N take the right-module version. Consequently D acts idempotently modulo perfect bimodules. This achieves strict projective comparison between two idempotents by first shifting the off-diagonal syzygy.

## Residual trace

For positive r, Hochschild homology with coefficient D^r has the two direct sum decompositions
```
    HH(T,D^r) ≅ HH(A,Q'^r) ⊕ HH(B)
              ≅ HH(B,P'^r) ⊕ HH(A).
```
Here these are graded vector-space isomorphisms, with no preferred splitting asserted.

Indeed D^r e=Te Q'^r and f D^r=P'^r fT by iteration. Also D^r acts by the identity on modules supported at e on the left, and on modules supported at f on the right, by the exact sequence with kernel Te F fT. Writing W=e D^r f gives exact sequences
```
    0→ W U→ Q'^r→ A→0,          0→ U W→ P'^r→ B→0.
```
These follow by tensoring D^r with the two-term presentations of the indicated supported modules, using side projectivity. The bimodule W is projective on each side, as restriction of a one-sided projective from T remains projective over each vertex algebra.

The usual relative two-term sequence Te U fT→Te eT⊕Tf fT→T for the triangular diagonal gives a long exact sequence with map
```
    HH(A,W U) ≅ HH(B,U W) → HH(A,Q'^r) ⊕ HH(B,P'^r).
```
The first identification uses cyclic tensor interchange, and the two components of the map are induced by the two exact sequences, with a choice of opposite signs. These assertions also follow by resolving the indicated terms separately over A, B and A⊗Bᵒᵖ, using flatness of all side modules. The right-hand terms are concentrated in degree zero. Their two maps in degree zero have equal kernels under the cyclic identification. In fact for a symmetric algebra H and any H-bimodule Z embedded into an external projective, the kernel on HH₀ to that projective is dual to stable Hom from Z to H. To see this, the dual of HH₀(H,Z) identifies with Hom over Hᵉ from Z to H by the symmetric form. Maps Z→H factoring through an external projective are precisely those extending across the given embedding, by selfinjectivity of Hᵉ. Now the dual of cyclic interchange is the usual chain of adjunctions
```
    Hom_{A-A}(W U,A) ≅ Hom_{A-B}(W,DU) ≅ Hom_{B-B}(U W,B),
```
where DU denotes the k-dual of U, unrelated to the triangular bimodule D. With the symmetric forms this identifies the two cyclic functionals: on w⊗u both are evaluation on u of the middle image of w. All adjunctions preserve projective-factor maps in both directions since tensoring with the side-projective U or its dual preserves external projectives. This proves equality of kernels.

It follows that the combined map has the same rank as either projection in degree zero. The long exact sequence gives the claimed decompositions by taking either projection, with the other external term as a degree-zero summand. In particular the projective contributions survive at the same degree as HH₀(A), HH₀(B), which is precisely the obstruction to comparing those groups by degree separation. For projective traces HH₀(A,Q'^r), HH₀(B,P'^r) their dimension discrepancy is unchanged with r because cyclic permutation identifies the mixed terms W U and U W. Equivalently the matrices on projectives have the form 1+F U and 1+U F, and the trace discrepancy of their powers is constant.
