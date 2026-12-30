# Mixed bricks and second extension classes

Date: 2026-10-25T16:54:58+09:00
Agent: OpenAI coding assistant (/root)
Status: proved/agent; not independently audited or owner-checked.

The mixed modules left by the right-tilting construction have a precise
description by second extensions over A. This describes the remaining
obstruction; it does not show that such bricks are finite or produce a
competing semibrick over A.

## 1. The comparison

Keep the notation and hypotheses of
[Claim 153's proof](2026-10-25-164430-right-tilting-and-the-finite-tensor-kernel.md).
Thus E=P tensor_Gamma -, F=Hom_A(P,-), and

    X=ker E,             Y=ker Tor_1^Gamma(P,-)

are a torsion pair. For X in X and Y in Y, put

    K=Tor_1^Gamma(P,X),       Z=E(Y).

The earlier theorem gives K in F_1, Z in T_1, and fully faithful
functors on both halves. There are natural isomorphisms

    Hom_A(Z,K)=0,
    Ext_A^1(Z,K)=Hom_Gamma(Y,X),                         (1)

and a natural exact sequence

    0 -> Ext_Gamma^1(Y,X) -> Ext_A^2(Z,K)
      -> Hom_Gamma(Y,Ext_A^2(P,K)).                     (2)

The last map pulls a second extension back along every map P -> Z,
using Y=Hom_A(P,Z). Thus Ext_Gamma^1(Y,X) identifies exactly with
the second extensions that pull back to zero along all such maps.

These statements hold over any field and require no bound on pd_A P.
In particular Ext_A^2(Z,K)=0 implies Ext_Gamma^1(Y,X)=0.

## 2. Proof using short exact sequences

First suppose Y belongs to C=F(H), so Z belongs to H. Choose the
presentation of X from the tensor-kernel theorem:

    0 -> K -> H_X -> P_X -> 0

with H_X in H and P_X in add P. Applying F gives

    0 -> F(H_X) -> F(P_X) -> X -> 0.                   (3)

Compare the long exact sequences obtained by applying Hom_A(Z,-) to
the first sequence and Hom_Gamma(Y,-) to (3). Their adjacent Hom and
Ext^1 terms agree: F is an exact equivalence H -> C, both categories
are extension-closed, and hence it preserves their ambient Ext^1
groups. Also Hom_A(Z,K)=0 since Z is in T_1 and K is in F_1.
The comparison therefore identifies

    Ext_A^1(Z,K)=Hom_Gamma(Y,X).                        (4)

Now let Y be any object of Y. Choose

    0 -> L -> Q -> Y -> 0

with Q projective. Both L and Q belong to C. Tor vanishing gives

    0 -> E(L) -> E(Q) -> Z -> 0.                      (5)

All three terms are in T_1 and have no maps to K. Apply Hom_A(-,K)
to (5). The relevant part is

    0 -> Ext_A^1(Z,K) -> Ext_A^1(E(Q),K)
      -> Ext_A^1(E(L),K) -> Ext_A^2(Z,K)
      -> Ext_A^2(E(Q),K).

For E(L) and E(Q), (4) identifies the two middle first-Ext terms with
Hom_Gamma(L,X) and Hom_Gamma(Q,X). The projective presentation of Y
now gives (1) and an injection

    Ext_Gamma^1(Y,X) -> Ext_A^2(Z,K)

whose image is the kernel of pullback along E(Q) -> Z.

Since Q -> Y is epic, every map P -> Z lifts to E(Q). Consequently
vanishing on that one epimorphism is equivalent to vanishing on every
map P -> Z. This proves exactness of (2). The constructions are natural
in X and Y, by the natural connecting maps and the presentation
comparison. They therefore respect the actions of endomorphisms of
K and Z, identified with those of X and Y by full faithfulness.

## 3. An exact brick criterion for mixed extensions

Fix nonzero X in X and Y in Y. An extension

    e: 0 -> X -> M -> Y -> 0

is automatically the torsion decomposition of M. Write c for the image
of its class under the injection in (2), and define

    Stab(c)={ (a,b) in End_A(K) x End_A(Z) : a_*c=b^*c }.

This is a finite-dimensional algebra under componentwise composition.
Then M is a brick if and only if

    Ext_A^1(Z,K)=0  and  Stab(c) is a division algebra. (6)

For an algebraically closed field, the second condition says
Stab(c)=k(1_K,1_Z). For nonzero X and Y, (6) also forces c to be
nonzero.

Indeed, every endomorphism of M preserves its torsion submodule X.
The endomorphisms inducing zero on X and Y are precisely the maps
that factor as

    M -> Y -> X -> M.

They form a square-zero ideal isomorphic to Hom_Gamma(Y,X). The image
in End_Gamma(X) x End_Gamma(Y) consists exactly of the pairs (a,b)
satisfying a_*e=b^*e: this is the usual lifting criterion for a map
of extensions. Naturality and injectivity in (2) identify this image
with Stab(c). Thus

    0 -> Hom_Gamma(Y,X) -> End_Gamma(M) -> Stab(c) -> 0.

A division algebra has no nonzero square-zero ideal. Now use (1) to
obtain both directions of (6). If c=0, its stabilizer is the product
of the two nonzero endomorphism algebras and cannot be a division
algebra.

This is also a description of all mixed bricks: choose nonzero X and
Y in the two halves, and a class c in the kernel in (2) satisfying
(6); its unique preimage extension class gives a brick. Neither X
nor Y is required to be a brick.

## 4. What this changes in the proof route

In the canonical cofinite-faithfulness situation, X is brick-finite
and its Tor image lies in the finite-brick outer class F_1. Nevertheless
K can have arbitrarily many brick filtration factors. The Y-quotient
can also be nonbrick. Thus the finite boundary count does not bound
either side of (6).

The missing comparison can now be tested in ordinary homological terms:
mixed Gamma-bricks require a nonzero class in Ext_A^2(Z,K) which is
killed by pullback from P, has Ext_A^1(Z,K)=0, and has division
stabilizer. If all relevant Ext_A^2 groups vanish, the torsion pair
(X,Y) is split and there are no mixed indecomposables. No such
vanishing is proved under U(A), and the absence of mixed modules
alone is not asserted to settle finite-size uniqueness.

## Canonical implications

Strengthen Claim 153 by the natural cross-Ext comparison. Specify
second extensions and their stabilizers as the obstruction to
controlling mixed bricks in the active route. This is an exact
description of one remaining module class, not a resolution or a
counterexample to the owner target.

The proof uses the preceding constructing-agent theorem and elementary
Hom and Ext sequences; it does not independently audit that theorem.
No module computation or data file was used or produced.
