# Transport of an elementary step through any lower tilt

Date: 2026-12-29T16:12:57+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Use the [minimum model and its simple target](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
B⊂F over an algebraically closed field. Write t,f for its strict cut.
Take any functorially finite d⊂t and its two-term silting presentation
X=(L→V) in degrees 0,1, shifted so that it is a tilting object for
the ordinary heart H=d^⊥∗d[−1]. Write M=coker(L→V). Use

    Λ=End(X)ᵒᵖ → C=Λ/ann(long labels),

with C the faithful algebra of this tilt, as in the
[change of heart](2026-12-16-002128-a-single-positive-simple-detecting-all-crossing-maps.md).
Put t′=t∩d^⊥ and f′=f∗d[−1] in H. Let

    B ↪ W ↠ S,       W/B = T⊗ₖD U

be an [elementary extension](2026-12-12-215101-elementary-extensions-and-the-loss-of-labels-in-the-simple-target.md),
including its radical quotient S⊂F. Here T is a positive label,
U a negative label. We require no condition d⊆ker(S⊗_B−).

## Transport

The induced complex P=W⊗_B X is silting over W and tilting if T∉d. Write

    Γ=End(P)ᵒᵖ,       R=Γ/ann(long labels),

using the long labels with their W-actions via S. These assertions
hold.

1. C⊆R is a genuine stage of the simple target of C, allowing equality.
2. If T∈d then C=R. If T∉d then Λ→Γ is injective and its cokernel
   as a Λ-bimodule is T⊗ₖD U in H-coordinates. Thus R/C is a quotient
   of this tensor.
3. If C=R, then S⊆A_d, the preimage of the d-radical of F/B.
   In particular S⊈A_d certifies that the stage is strict after the tilt.
### Proof

We have H¹(P)=W⊗_B M, a quotient of M because (W/B)⊗_B M=0.
Hence Hom_D(X,P[1])=0 by the two-term test on d. Adjunction gives
positive self-extension vanishing. Generation follows by induction.
The long labels are W-modules belonging to d^⊥ upon restriction
to B. Thus Hom_D(P,−) on them is concentrated in degree zero by
adjunction. This defines their Γ-actions, with Λ-actions the original
ones by adjunction. Passing to images in the germs gives C⊆R.

Use the triangle

    X → P → (T⊗ₖD U)⊗_B X → X[1]

on restriction. The third term is a module T⊗ₖH⁰(D U⊗_B X) in
degree zero. Under H≅mod Λ its coefficient is the right module
D Hom_H(X,U), since X uses finite projectives. After applying
Hom_D(X,−) the map to the third term is the cokernel of Λ→Γ,
using adjunction at P and the tilting test at X. The bimodule
structure is the stated one, by precomposition for the source
and induction of endomorphisms of X for the second argument.
If T∈d this cokernel vanishes. Then C=R and S/B∈d by generation.

Now let T∉d. Its label property gives T∈d^⊥, since any nonzero
map from a member of d to T is epic. The third term therefore
lies in H and the triangle gives injectivity at Λ. Also W∈d^⊥,
by the extension W/B and B∈f. Thus Hom_B(M,W)=0, so the dual
projective complex of P resolves a right module in degree zero.
This proves that P is tilting. The cokernel bimodule description
in part 2 follows. In C⊆R its left quotient belongs to t′ and
its right dual to f′ by the respective closure properties.
The germs and these two signs give the stage assertion.

Finally suppose C=R. Let A be the preimage in F of the left
d-radical of F/B. It is contained in any sufficiently late
genuine stage Z, since the torsion class d is finitely generated
and killed by induction to Z, so F/Z∈d^⊥. Also F/A∈d^⊥. Choose
Z containing S and A. Its regular module is a W-module via S
and its underlying object of H is a C-module. Indeed a long
label is faithful over Z, so Z embeds in a power of that label
as ordinary B-modules. The cokernel lies in d^⊥ since it is a
Z-module. Thus this embedding is monic in H. Likewise A is a
C-module in H, by its embedding into Z with quotient in d^⊥.

The action on A therefore comes from Γ because C=R. Under the
derived equivalence for P the restriction functor on its heart
is restriction from Γ to Λ. This follows from derived adjunction,
since membership in the heart is tested by the degrees of Hom
from P and X. In particular A is an ordinary W-module, as its
B-restriction is ordinary. The inclusion A→Z is W-linear by the
target sign test since W/B is left positive and Z∈f. Its image
contains 1, so S⊆A. We have asserted only the containment,
since the torsion class d need not be closed under submodules.

### A single positive simple

For d=t∩{}^⊥T in the situation of the single-simple change of
heart, T becomes a positive simple in H. Then the quotient tensor
in part 2 makes every proper enlargement R of C obtained this
way have left quotient supported on that simple. Thus if any
elementary step on T leaves A_d, it gives a proper such
enlargement over C. In this case the simple remains active
over C. Indeed take a nonzero left summand T in R/C and use
the left isotypic decomposition R/C=T⊗ₖD Y. The right sign
places Y in f′, so the inclusion R/C into the quotient of the
simple target gives Hom_C(τ_C T,Y)≠0 by the tensor formula.
