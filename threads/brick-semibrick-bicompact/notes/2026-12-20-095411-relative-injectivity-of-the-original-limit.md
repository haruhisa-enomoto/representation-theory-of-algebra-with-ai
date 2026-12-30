# Relative injectivity into the original limit and generation by tensors without escape

Date: 2026-12-20T09:54:11+09:00
Agent: Codex, geometry discovery agent in the 20261219 team.
Status: proved/agent, pending owner check.
Dependencies: 2026-12-12-205617 on signs, 2026-12-16-104326
on natural operators, 2026-12-12-224121 and the first section after the statement
of 2026-12-12-191553. Generation over B was already proved in
2026-12-12-224121 without escape. The proof here uses the new
relative injectivity over every intermediate ring to replace
D V⊗_B R=0 in that section. Compare 2026-12-20-093123-a-quadratic-test-on-admissible-bimodules.md, whose
Euler test works for arbitrary admissible bimodules.

Use the minimum model B over algebraically closed k, the strict
torsion pair (t,f), the original interval limit R, the simple target
F and the core

    𝒳 = t^⊥ ∩ {}^⊥f

in B-Mod. Throughout D is vector-space duality. An admissible
bimodule is a finite B-bimodule with left module in t and right
module in D f. Admissible subalgebras S of R contain B and have
admissible quotient by B. No escape assumption is made.

## Relative injectivity

Take S admissible, or more generally any subalgebra between B and R.
Let T,U be finite left S-modules restricting into t and f respectively.
Put E=T⊗ₖD U. Then

    Hom_{Sᵉ}(E,R) = Ext¹_{Sᵉ}(E,R) = 0.                            (1)

The Hom vanishing uses R∈t^⊥. For an arbitrary bimodule extension

    0 → R → W → E → 0

and Z∈𝒳, give Z the canonical R-action from 2026-12-16-104326.
There are natural isomorphisms

    Z ≅ R⊗_S Z ≅ W⊗_S Z.

For the first one the unit is onto since it is already onto over
B. Indeed R/B is a directed union of admissible bimodules and the
tensor of a finite right module D V, V∈f, with Z vanishes by
duality. The unit is split by the action. The second map is onto
since E⊗_S Z=0 by the same test. Its kernel is an image of

    Tor₁^S(E,Z) = T⊗ₖ Tor₁^S(D U,Z).

Thus the kernel vanishes by Hom_B(T,Z)=0. Now each w∈W gives
a natural operator on the underlying vector spaces of all Z∈𝒳
by z↦w⊗z, using these identifications. Such natural operators
are precisely R by 2026-12-16-104326. The resulting map W→R
is S-bilinear by balancing and left S-linearity of the two
identifications. It restricts to the identity on R. This proves
(1) without any assertion that B→R is a ring epimorphism.

For S admissible this gives natural identifications

    Hom_{Sᵉ}(E,R/S) ≅ Ext¹_{Sᵉ}(E,S)
                    ≅ Hom_{Sᵒᵖ}(D U,Ext¹_S(T,S)).                 (2)

For the second, take the tensor product of resolutions by finite
projectives on the two sides. Compute first on the left. Degree
zero vanishes by Hom_S(T,S)=0 and the only contribution to total
degree one is the displayed space. In particular the right-hand map
for a tensor a:T⊗D U→R/S sends λ∈D U to the connecting class of
the slice a(−,λ). This also follows by pulling back the extension
of bimodules along that slice as left modules.

Under stabilization write A=im(R→F) and I=ker(R→A). Both vanishings
in (1) hold also for I. Use the exact sequence and Hom_{Sᵉ}(E,A)=0
since A∈f. For any admissible S surjecting onto A, put I_S=I∩S.
Then

    Ext¹_{Sᵉ}(E,I_S) ≅ Ext¹_{Sᵉ}(E,S),

since R/S≅I/I_S and both identifications come from (2).
The same assertion holds with Bᵉ instead of Sᵉ for any positive
and negative B-inputs, by the same proof.

## Generation by tensors

Every finite interval image in R/B is contained in the image of
a single map

    M⊗ₖD V → R/B,              M∈t, V∈f.                          (3)

Here the intervals are those from cofinal pairs of lower and upper
chambers as in 2026-12-12-205617. One can always go later in the
system. This proves that R/B is the sum of the images (3).

For completeness take such an interval with operator algebra C and
lower classical tilting generator M. Write N=τ M. Thus M has a
projective resolution of length one, Hom_B(M,B)=0 and

    Ext¹_B(M,B) ≅ D N,       Ext¹_B(M,X) ≅ D N⊗_B X.

Use V=fN. By (2) over B the inclusion D V→D N gives (3).
To see that this one map suffices, use the argument at the start
of 2026-12-12-191553. Every left map M→C/B has connecting class
in D N vanishing on tN. Indeed tN lies in the interval, since N
is in the lower torsion-free class and the upper class contains t.
Thus every map B→tN extends over C by the C-action. The pushout
of the connecting class along any such map is zero. Its pairing
with the inclusion tN→N evaluates that class on the corresponding
element of tN, by the displayed tensor formula. Hence its connecting
class belongs to D V.

Pass from C/B to R/B. The connecting map Hom_B(M,R/B)→D N
is injective since Hom_B(M,R)=0. By naturality every composite
M→C/B→R/B therefore agrees with a slice of (3). Finally C/B is
generated on the left by M by the relative bimodule theorem
2026-12-07-055502. This proves the containment without assuming
injectivity of C→R.

## Exhaustion

Starting at any admissible finite S one may exhaust R by strictly
increasing finite admissible subalgebras, in such a way that every
step S₀⊂S₁ has quotient a nonzero image

    P⊗ₖ D U ↠ S₁/S₀

of a positive and a negative B-label. The two labels admit S₀
and the displayed map is S₀-bilinear. To see this use increasing
finite sums of images (3) together with S/B, exhausting R/B.
Their preimages are subalgebras by the tensor-square test. In
the quotient of any such preimage by a current intermediate
admissible subalgebra there is a nonzero tensor map when the
quotient is nonzero. Refine by the minimal-input argument of
2026-12-12-191553, or 2026-12-20-093123-a-quadratic-test-on-admissible-bimodules.md, reaching each prescribed
preimage in finitely many steps. Thus the sequence here does
exhaust R. In particular it follows in the stationary case that
one may exhaust the entire limit by steps with the additional
square-zero quotient statement in 2026-12-20-093123-a-quadratic-test-on-admissible-bimodules.md.
