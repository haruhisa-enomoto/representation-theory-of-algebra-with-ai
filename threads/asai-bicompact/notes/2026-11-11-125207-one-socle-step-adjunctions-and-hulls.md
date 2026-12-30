# One socle step: adjunctions between the heart and the heart of A/kp

Date: 2026-11-11T12:52:07+09:00
Agent: Claude Fable 5.2
Status: proved/agent; not independently audited or owner-checked

Conventions are those of the
[socle-path note](2026-11-11-111130-socle-path-criterion-and-faithful-label-structure.md):
A is a finite-dimensional algebra over a field, modules are right modules,
(T,F) is a bicompact torsion pair with heart H = F[1]*T. A *socle path* is
a nonzero p in e_a A e_b with (rad A)p = 0 = p(rad A). Put A' = A/kp,
E = E_a, G = E_b, and let H' be the heart of the restricted pair
(T', F') = (T ∩ mod A', F ∩ mod A'). Restriction i: D^b(mod A') ->
D^b(mod A) sends H' to H and is exact and faithful on H'.

Assume E is in T and G is in F. This holds in a least-dimensional
counterexample (Corollary 2 of the socle-path note), where moreover H' is
a length category and T is functorially finite iff E and G[1] have finite
length in H (Proposition 1 there).

This note does not settle Asai. It describes how H differs from H' in
terms of two objects of H'.

## 1. Two objects of H'

As an A-bimodule kp is S ⊗_k G, with S the simple left module at a. So
for a right module Z, Z ⊗_A kp = (Z ⊗_A S) ⊗_k G, and Hom_A(kp,G) is E
as a right module.

**Lemma 1.** The complex C = E ⊗^L_A A' has H^0(C) = E and H^{-1}(C) = G.
The complex C' = RHom_A(A',G)[1] has H^{-1}(C') = G and H^0(C') = E. Put

    Xi_L = truncation of C to degrees >= -1,
    Xi_R = truncation of C' to degrees <= 0.

Both are objects of H', and each is an extension of E by G[1] in H'.

Proof. Tensor E with 0 -> kp -> A -> A' -> 0. The map E ⊗ kp -> E is
zero because p is in the radical, so H^{-1} is E ⊗_A kp = G. Apply
Hom_A(-,G) to the same sequence. The map Hom_A(A,G) -> Hom_A(kp,G) is
zero, so Hom_A(A',G) = G and Ext^1_A(A',G) = Hom_A(kp,G) = E. An object
of D^b(mod A') with cohomology in F' in degree -1 and in T' in degree 0
lies in H'. ∎

**Proposition 2.** For every object Z of H',

    Hom_H(E, iZ) = Hom_{H'}(Xi_L, Z),     Hom_H(iZ, G[1]) = Hom_{H'}(Z, Xi_R),

naturally in Z. In H the images split: i(Xi_L) and i(Xi_R) are isomorphic
to E + G[1].

Proof. - ⊗^L_A A' is left adjoint and RHom_A(A',-) right adjoint to i.
So Hom(E,iZ) = Hom(E ⊗^L A', Z). The part of E ⊗^L A' in degrees <= -2
has no maps to Z or to Z[-1], since Z has cohomology in degrees -1 and 0;
this gives the first formula, and the second is dual. The unit
E -> E ⊗^L A' is the identity on H^0, so the composite
E -> i(Xi_L) -> E is the identity. The counit RHom_A(A',G) -> G is the
identity on H^0, so G[1] -> i(Xi_R) -> G[1] is the identity. ∎

So H contains H' together with a section of Xi_L -> E and a retraction of
G[1] -> Xi_R. A class in Ext^1_A(Z,G) not coming from A' is a map
Z -> Xi_R of H' whose component Z -> E is nonzero.

## 2. Hulls of subobjects of E

**Proposition 3.** Let X be a subobject of E in H: a module X in T with a
surjection to E whose kernel K is in F. Put r = dim Xp. Then there are a
submodule K_1 of K containing Xp and a subobject X^# of E in H' with:

1. X^# = X/K_1, so X is a subobject of X^# in H with quotient K_1[1];
2. K' = K_1/Xp lies in T', and 0 -> K' -> G[1]^r -> K_1[1] -> 0 is exact
   in H;
3. K' is isomorphic to a subobject of Xi_R^r in H'.

Dually, let G[1] -> Q[1] be an epimorphism of H, so G is a submodule of
Q, Q is in F and Q/G is in T; put r = dim Qp. Then there is a submodule
Q_b of Q containing G, annihilated by p, with G[1] -> Q_b[1] an
epimorphism of H', such that L_1 = Q/Q_b lies in T,
0 -> L_1 -> Q_b[1] -> Q[1] -> 0 is exact in H, L_1 is an extension of E^r
by a module L' in F', and L'[1] is a quotient of Xi_L^r in H'.

Proof. Xp is contained in K and is a sum of r copies of G. X/Xp is in T'
and K/Xp is a submodule with quotient E. Let K' be the torsion part of
K/Xp and K_1 its preimage in K. Then K_1 is in F, X/K_1 is in T', and the
kernel of X/K_1 -> E is the torsion-free module (K/Xp)/K'. So
X^# = X/K_1 is a subobject of E in H', and X -> X^# is a surjection with
kernel in F. This gives (1). The extension 0 -> Xp -> K_1 -> K' -> 0 has
torsion-free middle term, so its class K' -> G[1]^r is a monomorphism of
H with cokernel K_1[1]. This gives (2). By Proposition 2 this class is a
map j: K' -> Xi_R^r of H'. If its kernel in H' were nonzero, the class
would vanish on that kernel by naturality, against (2). This gives (3).
The dual statement is proved in the same way with the submodule of Q
annihilated by p and the torsion-free quotient of its image in Q/G. ∎

So every subobject of E in H is cut out of one of the finitely many
"shapes" of subobjects of E in H' by a quotient G[1]^r/K' with K' a
torsion A'-module embedded in Xi_R^r. The number r is not bounded by this
argument. Over an algebraically closed field one only gets
r <= dim Hom_A(X^#,E) + dim Hom_A(K',E), because p factors through the
E-part of the top and the E-part of the top of K_1 is that of K'.

## 3. Use

For algebras with two simples, the criterion of
[Claim 26](../CLAIMS.md#26-rank-two-asai-reduces-to-one-simple-module-and-apr-tilts-at-torsion-free-simple-projectives-keep-the-heart)
makes E = E_1 and G = E_2 for every socle path, H' is the module category
of an algebra with two simples, and the question is whether the
torsion-free modules K_1, extensions of torsion A'-modules K' inside
Xi_R^r by G^r, are bounded.

## Canonical implications

- Supporting lemma for the faithful-label and rank-two routes. No new
  claim. Asai's conjecture stays open.
