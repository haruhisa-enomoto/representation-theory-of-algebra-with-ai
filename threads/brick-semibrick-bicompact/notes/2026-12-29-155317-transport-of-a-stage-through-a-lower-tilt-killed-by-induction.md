# Transporting a stage through a lower tilt killed by induction

Date: 2026-12-29T15:53:17+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Use the [minimum model and its simple target](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
B⊂F over an algebraically closed field. Let S be a sufficiently late
genuine stage. Set J=ker(S⊗_B−), G=ker Hom_B(S,−), as in the
[two faces theorem](2026-12-16-133602-the-two-tilting-faces-detected-by-induction-at-a-stage.md).
Take any functorially finite lower torsion class d⊆J with classical
tilting generator M, and put

    X=M[−1],            H=d^⊥∗d[−1],          Λ=End(X)ᵒᵖ.

Use M basic and identify H with mod Λ. Write C for the faithful
quotient of Λ on the long labels, using the
[change of heart](2026-12-16-002128-a-single-positive-simple-detecting-all-crossing-maps.md).
The transported sides are t′=t∩d^⊥ and f′=f∗d[−1], restricted to C.
Put

    P=S⊗ᴸ_B X,                   R=End_S(P)ᵒᵖ.

Then R is Morita equivalent to S and **R is a genuine stage over C**.
Under the equivalence the induced pair on R restricts to the original
two signs on S. The new kernels of induction and coinduction at R are

    ker(R⊗_C−) = J∩d^⊥,            ker Hom_C(R,−) = G∗d[−1]

on C-modules, meaning intersection of the indicated classes in H with
mod C. In particular at d=J the new kernel of induction is zero.
Thus the C-simples all embed in R-simples, and the positive C-labels
all admit R. There are opposite assertions at an upper chamber.

## The inclusion and restriction

Since S⊗_B M=0 the two-term projective complex P in degrees 0,1
reduces to a projective in degree zero by splitting off an identity.
It generates the perfect category by induction from X, so it is a
projective generator of S. Restriction from R to Λ along the
endomorphism map is the usual passage from an S-module to its
underlying object of H by derived adjunction. Indeed every S-module
lies in J^⊥ by definition of J. The sufficiently long labels admit S
faithfully, so their images under Morita equivalence are faithful over
R. For example P embeds in a finite sum of copies of each such label,
and the restricted right endomorphism action is detected there.
Consequently the image of Λ is C, and R embeds in the germs of
endomorphisms of these labels in their H-coordinates. The comparison
of signs follows immediately from the ordinary cohomologies.

## The left sign

We show Hom_C(R/C,Y)=0 for every C-module Y in f′. Equivalently every
H-map P→Y vanishing on X→P is zero. By the cohomology sequence it
suffices to take Y∈f. Indeed P is ordinary so has no maps to d[−1],
and any factorization through the degree-zero subobject preserves
the vanishing on X.

For a map a:P→Y with Y∈f take its ordinary image Y₀. This is an
S-quotient of P by the f-quotient test. Moreover Y₀→Y is monic
in H since Y/Y₀∈J^⊥ by the
[quotient lemma](2026-12-29-124702-filtrations-at-every-stage-and-inverse-matrices-of-the-two-tilting-faces.md).
The map P→Y₀ is S-linear and detected by precomposition with X
by adjunction. This proves the left sign R/C∈t′.

## The right sign

In H the injective cogenerator DΛ is the ordinary N=τ_B M.
Indeed D Ext¹_B(M,−)=Hom_B(−,N) on ordinary modules since M
has projective dimension at most one. The R-injective DR corresponds
to the S-module Hom_B(S,N). For an S-module Y one has

    Hom_S(Y,Hom_B(S,N)) = Hom_B(Y,N) = D Hom_S(P,Y).

The transpose DR→DΛ of Λ→R is evaluation at 1. This follows
by applying the displayed natural identifications to an arbitrary
map from an S-module into DR, then precomposing with X→P.
Thus D(R/C) is its kernel in H. Its ordinary degree-zero cohomology
is Hom_B(S/B,N), a submodule of D(S/B)^m by embedding N in a
finite sum of ordinary B-injectives. This lies in f by the stage
sign for S/B. Its remaining cohomology in degree one belongs to d
by definition of H. Thus D(R/C)∈f′, as required.

## The two kernels

An R-module regarded in H is an ordinary S-module. A C-module killed
by induction has no maps to R-modules. In particular it lies in t′.
Indeed if its f′-quotient is nonzero, a shortest nonzero f′-quotient
is a negative label, which embeds in the simple target over C and
therefore maps nontrivially to an R-module. Now on an ordinary
member of t′ the test is exactly the original J test by the full
inclusion of mod C in H. Conversely J∩d^⊥ gives no maps to an
S-module. The coinduction formula follows directly since every map
from an S-module to an object of H factors through its degree-zero
cohomology. For d=J apply the
[positive label unit test](2026-12-15-235429-the-largest-stage-acting-on-one-label-and-a-quadratic-bound.md).
