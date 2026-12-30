# Double derivations are inner after one-sided multiplication

Date: 2026-12-16T17:49:42+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [simple target of Claim 95](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
over an algebraically closed field k. Put R=Fᵉ=F⊗ₖFᵒᵖ. View a
double derivation d:F→F⊗ₖF as having coefficients in the left
regular R-module, using the two outer actions. Thus the right
R-action on values is

    (x⊗y)·(u⊗vᵒᵖ) = xu⊗vy.

## Statement

The right R-module HH¹(F,R) is singular. In fact the same holds
even on restricting to **either** F or Fᵒᵖ. Here singular means
that the annihilator of every element meets every nonzero right
ideal nontrivially. A finite-dimensional space of classes admits
the same common-annihilator statement. In particular, on any
of these three sides there is no nonzero map from HH¹(F,R)
to the regular module.

More explicitly, for any stage A use

    M=F/A,     C=End_{Aᵒᵖ}(M),     E=End_A(M).

Define V_A to be the sum of the images of all left A-maps
i:U→F with U finite and D U embeddable in a finite power of
M on the right. Then V_A is a nonzero (A,F)-subbimodule of F.
For every double derivation d with d(A)⊆A⊗ₖA,

    d·(u⊗1) is inner for every u∈V_A.                              (1)

Use the opposite statement for multiplication on the second
factor. The stages to which (1) applies include all sufficiently
large stages for every fixed finite tuple of double derivations.

## The two slices

The [commuting endomorphisms theorem](2026-12-16-122555-a-bounded-stage-for-the-torsion-ideal-of-the-commutant.md)
applies over A by [stage transfer](2026-12-13-035704-the-minimum-rank-hypotheses-at-finite-stages-and-on-images-of-tilting-modules.md)
and cofinality. In particular C and E commute. For any A-bimodule
map Δ:M→M⊗ₖM, the slices

    c_φ=(φ⊗1)Δ∈C,                 e_ψ=(1⊗ψ)Δ∈E

are defined for arbitrary linear functionals φ,ψ on M. Therefore

    Δ c=(c⊗1)Δ,       Δ e=(1⊗e)Δ,       c_φ c=c_{φ c}             (2)

for all c∈C, e∈E. For instance the first identity follows after
applying every 1⊗ψ, by commutation. In particular all these maps
are coassociative with the mixed identity

    (Δ⊗1)Δ'=(1⊗Δ')Δ,

by slicing at the two ends. The quotient of d modulo A in
both factors defines such a Δ, by the derivation rule. For
every stage S⊇A it restricts to a map on S/A with values in
(S/A)⊗ₖ(S/A), by preservation of that subspace by C and E.

Take i:U→F as in the statement and an embedding j:D U→M^m of
right modules. Fix z∈U and put u=i(z). For every linear form λ
on F killing i(U) we have a right A-map

    h_λ:M→D U,      h_λ(x+A)(w)=λ(x i(w)).

Write evaluation at z on D U as Σ ξ_q j_q for linear forms ξ_q
on M and the components j_q of j. Then for
φ(x+A)=λ(xu) the first slice satisfies

    c_φ = Σ c_{ξ_q} j_q h_λ.

Indeed j_q h_λ∈C and we used (2). Consequently the images of
these slices lie in a **common finite-dimensional subspace** of M,
the sum of c_{ξ_q} j_q(D U). Its preimage W in F is still finite
dimensional. Slicing d·(u⊗1) by all such λ now gives

    (d·(u⊗1))(F) ⊆ i(U)⊗ₖF + F⊗ₖW.                               (3)

This bound is on the whole of F.

## A finite-dimensional bound forcing innerness

Let D':F→F⊗ₖF be any double derivation whose image lies in
V⊗ₖF+F⊗ₖW with V,W finite dimensional. As F has no nonzero
finite-dimensional left ideals, choose finitely many a_j∈F
such that the map

    V→(F/V)^s,      v↦(a_j v+V)_j

is injective. Apply the projections on F/V and F/W to the
formula D'(a_j x)=a_j D'(x)+D'(a_j)x. Before projecting the
first factor, D'(x) modulo the second W belongs to V⊗ₖ(F/W).
Use a k-linear left inverse of the displayed injection on the
projected first factors. It follows that D'(x) agrees with
w x modulo F⊗ₖW, for a single w∈V⊗ₖF independent of x. Namely
apply the left inverse to the first factors of the tuple of
−D'(a_j) taken modulo V there, leaving the second factors intact.

Subtract the inner derivation x↦w x−x w. The remainder has
image in F⊗ₖW' for a fixed finite-dimensional W', obtained by
adjoining the second coefficients of w. The right multiples
of each of its values are in the same space by the derivation
rule. The absence of nonzero finite-dimensional right ideals
forces the remainder to vanish. Applying this to (3) proves (1).

## Meeting all right ideals

The right ideal V_A is nonzero. Indeed use an
[elementary pair](2026-12-12-215101-elementary-extensions-and-the-loss-of-labels-in-the-simple-target.md)
at A. Its negative label U embeds in F and D U embeds into
a finite power of M by the
[joint injectivity calculation](2026-12-16-123618-finite-rank-operators-on-opposite-sides-have-zero-product.md).
The bimodule assertion is immediate from the definition.

Given a finite tuple of derivations take a stage A₀ containing
the coefficients of their values on B. Every later stage A is
preserved in the required sense by
[Claim 97](2026-12-12-222204-double-derivations-zero-cyclic-contractions-and-extension-of-actions.md),
using uniqueness of extension, or the vanishing of a derivation
zero on B into F⊗ₖF on restriction to A by the sign tests.

Take any 0≠a∈F, enlarging A₀ to contain it. For every sufficiently
late A, every nonzero left A-module is faithful on A₀. Indeed
all the A-simples restrict to sufficiently long labels faithful
there, and one can test on a simple subquotient. Thus
a V_A≠0. By (1) any nonzero element of a V_A is a common
annihilator in aF. Use the opposite construction for Fᵒᵖ.

Finally for a nonzero element Σ a_i⊗b_iᵒᵖ of R write the b_i
independent and a₁≠0. Apply the first-side conclusion to the
finite family of the given classes multiplied on the right by
the a_i⊗1, taking a common multiplier u with a₁u≠0. Such a
multiplier exists by (1) and a₁V_A≠0 for late A. This gives a
nonzero element Σ a_i u⊗b_iᵒᵖ of the prescribed principal ideal
annihilating the initial family.

The rings here are right nonsingular. Indeed F is simple, and
R is simple as well. To see the latter, take a nonzero tensor
of minimum rank in an ideal. By simplicity of F one can make
its first coefficient 1 using a sum of left and right products,
keeping the independent second coefficients. Commutation with
F on the first side then gives zero by minimality. The center
of F is k by simplicity, local finiteness and algebraic closure,
so this gives a nonzero tensor of rank one and hence the whole
ring. In a simple ring the right singular ideal is zero since
it is a proper two-sided ideal. This proves the assertion about
maps to the regular modules.

The argument gives essential annihilators. It does not show
that any fixed tail of the V_A generates F as a right ideal,
or that every double derivation is inner.
