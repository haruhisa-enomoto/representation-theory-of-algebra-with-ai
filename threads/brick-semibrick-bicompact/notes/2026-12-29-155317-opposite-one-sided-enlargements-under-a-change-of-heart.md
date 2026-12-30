# The two one-sided enlargements under a lower tilt

Date: 2026-12-29T15:53:17+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Use the setting of the [stage transport through a lower tilt killed
by induction](2026-12-29-155317-transport-of-a-stage-through-a-lower-tilt-killed-by-induction.md). Thus S is a sufficiently late stage in B⊂F and
d⊆J=ker(S⊗_B−) a functorially finite torsion class with basic
classical tilting generator M. Write X=M[−1], N=τ_B M and
H=d^⊥∗d[−1]. As there, use the algebras

    Λ=End(X)ᵒᵖ → C ↪ R=End(S⊗ᴸ_B X)ᵒᵖ

where C is the faithful quotient on the long labels. Let A be
the preimage of the left d-radical of F/B. It lies in S and is
an algebra, with F/A in d^⊥, as in the [calculation for J](2026-12-29-155317-no-extra-rank-at-a-kernel-of-induction.md).
Put

    P_A=A⊗ᴸ_B X,      E=End_(Dᵇ(A))(P_A)ᵒᵖ.

Then P_A is tilting and the natural maps give

    C⊆E⊆R.

On the right **E/C is the largest submodule of R/C whose dual
belongs to d[−1]** in H. The same assertion holds in the whole
simple target of C, on using all sufficiently late S. In particular
the two one-sided enlargements A/B on the left and E/C on the
right arise by the same construction on opposite sides. They have
equal rank as algebras. This applies to any such d, whether or not
the rank is n.

## The tilting and the restrictions

The complex P_A generates the perfect category by induction. For
positive self-extensions only degree one needs testing. By derived
adjunction this is

    Ext¹_B(M,A⊗_B M)=0.

Indeed the image of the unit is a quotient of M and the cokernel
(A/B)⊗_B M is a quotient of sums of A/B. Both belong to d.
Also Hom_B(M,A)=0 from A∈f, so the dual projective complex
of P_A resolves a right module in degree zero. Hence P_A is tilting.

Adjunction identifies its heart with the A-objects whose underlying
complexes belong to H. This heart is mod E, and restriction to H
corresponds to the map Λ→E. In particular ordinary S-modules belong
to this heart. This gives the two maps Λ→E→R. The second is injective:
in the triangle from P_A to S⊗ᴸ_B X the third term is

    Tor₁^B(S/A,M) ∈ d^⊥,

since D(S/A)∈f on the right, and this Tor embeds in a sum of
copies of S/A. Thus the third term belongs to the E-heart.
Applying Hom from P_A gives injectivity, and the image of Λ
is C by the comparison at R.

## Computing the right quotient

In H the E-injective DE restricts to the ordinary module

    Z=Hom_B(A,N) ⊆ N,

with the inclusion evaluation at 1. In fact the dual projective
complex of P_A is Ext¹_B(M,A) on the right, so its k-dual is the
injective cogenerator for P_A by Nakayama duality. This is Z by
the formula for N. The inclusion is monic in the ordinary B-category
since A/B∈d. In parallel, DR restricts to Hom_B(S,N) and the map
DR→DE is ordinary restriction of functions. It is surjective in
the ordinary category too, by dualizing the injection

    Ext¹_B(M,A) → Ext¹_B(M,S)

which follows from Hom_B(M,S/A)=0. Consequently

    D(R/E) ≅ Hom_B(S/A,N) ∈ f

as an object of H. Indeed it is the kernel of this surjection,
and lies in f by embedding in copies of D(S/A). By contrast
D(E/C) is the kernel in H of Z→N, hence

    D(E/C) ≅ (t_d(N/Z))[−1],

where t_d denotes the ordinary d-radical. The latter is the
H-kernel by taking cohomology in H of the ordinary cokernel.
This also describes D(E/C) without using S.

Thus D(E/C) is the largest quotient of D(R/C) in d[−1], since
the kernel D(R/E) is ordinary and has no maps to d[−1]. This is
the required maximality. As S increases the R form an increasing
union in the germs, and their union is the simple target over C.
For this last assertion one can use cofinality of any infinite
increasing sequence of genuine stages over C, as in
[the exhaustion theorem](2026-12-12-215101-elementary-extensions-and-the-loss-of-labels-in-the-simple-target.md).
The natural maps from successive R come by further induction of
a projective generator and are injective. They are strictly
increasing for every strict increase of S, by taking a summand
isomorphic to the regular module in a power of the generator.
This proves maximality in the full target as well.

## The left quotient

Let Q=A/B and U=Tor₁^B(Q,M). There is a short exact sequence
in H

    0 → U/t_d U → E/C → (Q⊗_B M)[−1] → 0.                        (1)

Indeed the cone of X→P_A is Q⊗ᴸ_B X with ordinary cohomology U
and Q⊗_B M in degrees zero and one, the latter in d. The cokernel
in H is the degree-zero H-cohomology of this cone, proving (1).
In particular

    D(A/B)∉d^⊥  ⇒  E/C∉t′,

where t′=t∩d^⊥. This implication requires no right sign at A.
It does not by itself show whether both one-sided enlargements
are genuine stages.

## Trivial dominion

If Dom(B,S)=B then A=B, since S⊗_B A≅S by A/B∈J.
Thus E=C=Λ, and the lower tilt is faithful without dividing by
a radical ideal. Moreover

    Dom(C,R)=C.

Here are details of the last assertion. Write Ω=S/B. For the
two signs at S the universal derivation S→ker(S⊗_B S→S) is
surjective as a linear map, by Ω⊗_B Ω=0. Its kernel is B by
hypothesis, so Ω becomes an S-bimodule with that universal
derivation δ. Put P=S⊗ᴸ_B X. Since P is a projective generator,
Ω⊗ᴸ_B X=Ω⊗_S P is ordinary and lies in d^⊥. The triangle from
X to P gives a linear identification

    R/C ≅ Hom_S(P,Ω⊗_S P).

More explicitly the map is obtained on End_S(P) by taking the
difference of the two maps induced by the sections of S into
S⊗_B S, or by the following matrix formula. Use a two-term
complex of B-projectives for X and view P as its induced complex.
Lift any endomorphism of P to a chain map, writing its entries
as matrices over S relative to projective summands extended
from B. Apply δ entrywise. Since the differentials come from B
and δ kills B this gives a chain map P→Ω⊗_S P independently
of homotopy. The product rule gives a derivation into the
indicated R-bimodule, using the opposite conventions for R.
The map is the same as postcomposing the adjunction map X→P
with reduction of the coefficients modulo B. Hence it induces
the displayed identification. Its kernel is C. Every derivation
over C vanishes on Dom(C,R) by the universal derivation identity.
This proves the assertion.

In particular one may use this observation at elementary steps
where the upper stage has trivial dominion over the lower one,
by [the dominion calculation at covers](2026-12-16-135248-the-dominion-at-a-stage-and-the-kernels-at-covers.md).
When the single step itself need not be late over its lower
base, the comparison of the transported signs only requires
the two original signs and the indicated classical tilt.

## General two-term presentations

In fact the stage transport, the two one-sided enlargements above
and the trivial-dominion conclusion do not require classicality
or lateness of S. For any functorially finite d⊆J use its basic
two-term silting complex L→V shifted to degrees 0,1 for X,
with differential a and M=coker a. As in the
[change-of-heart proof](2026-12-16-002128-a-single-positive-simple-detecting-all-crossing-maps.md),
its dual resolves a right module because Hom_B(M,B)=0. Hence
it is tilting. Write N=ker(νa), so that

    D Hom_D(X,Y) = Hom_B(Y,N)

on ordinary modules Y. The standard two-term torsion pair is
d=Fac M and d^⊥=Sub N. The positive self-extension test over A
is now Hom_D(X,(A⊗_B M)[1][−1])=Hom_D(X,A⊗_B M)=0 by the
two-term presentation test on d. Indeed in Hom_D(X,P_A[1])
only the degree-one cohomology of P_A contributes, by the two
projective terms of X. Its value is A⊗_B M as before.
The dual projective complex resolves a module over A by the
same vanishing against A, and all the heart and injective
descriptions remain valid.

For any bimodule W in these arguments replace Tor₁^B(W,M)
by ker(W⊗_B a), the degree-zero cohomology of W⊗_B X.
Replace Ext¹_B(M,−) by Hom_D(X,−). The needed injection for
A→S follows from the exact sequence on Hom_D(X,−) because
Hom_D(X,(S/A)[−1])=Hom_B(M,S/A)=0. All remaining calculations
use only these cohomology statements and the signs. In particular
the quotient lemma used for stage transport needs no lateness:
its proof uses only the two signs, the largest-stage test and
the simple restrictions of genuine stages.
