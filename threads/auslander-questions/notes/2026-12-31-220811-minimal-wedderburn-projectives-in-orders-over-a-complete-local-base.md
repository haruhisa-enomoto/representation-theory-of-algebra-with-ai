# Minimal Wedderburn projectives in orders over a complete local base

Date: 2026-12-31T22:08:11+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

This specializes the [canonical ideal criterion](2026-12-31-220811-a-canonical-ideal-test-for-minimal-wedderburn-projectives.md) for
[AUS-057](../status/AUS-057.md). Let R be a complete commutative
Noetherian local ring with maximal ideal m, and Γ a nonzero
module-finite R-algebra. Use left modules. It is semiperfect,
since mΓ is in the Jacobson radical, Γ/mΓ is Artinian and
idempotents lift by completeness. For example an approximate
idempotent b modulo mΓ is corrected by repeated substitution
of 3b²−2b³, squaring the error ideal each time. Successive
lifts in complementary corners give an orthogonal system.

If depth_R Γ ≥ 2, no minimal Wedderburn projective exists.
If R has dimension one and depth_R Γ = 1 the following
two-fiber criterion is necessary and sufficient. Choose a
Γ-regular parameter x ∈ m, and put

    B = Γ/xΓ,                C = Γ[1/x].

Both rings are Artinian. Let e be the sum of one primitive
idempotent in Γ for each simple type occurring in the left
socle of B, using lifts of its projective covers. Mark the
simple left C-modules S with

    Hom_C(S,C) ≠ 0  or  Ext¹_C(S,C) ≠ 0.

**Theorem.** The projective exists iff eS ≠ 0 for every marked
generic simple S. When it exists one may take Γe. In particular
every order over a complete discrete valuation ring with
semisimple generic fiber has such a projective. For a
Cohen–Macaulay Γ over a complete regular local base of dimension
d, the alternatives are automatic existence at d = 0, this
fiber test at d = 1 and nonexistence for d ≥ 2, assuming Γ
has depth d.

## Proof

Every simple Γ-module T is killed by m. If x ∈ m is Γ-regular
then Hom(T,Γ) = 0. Also the exact sequence of multiplication
by x gives

    Ext¹_Γ(T,Γ) ≅ Hom_Γ(T,Γ/xΓ),

because the action of x on Ext¹ can be computed in the first
variable and is zero. A second regular element on Γ/xΓ kills
this Hom group. Thus in depth at least two no simple is marked,
so the canonical ideal is zero and the criterion fails.

In the one-dimensional case such a parameter can be chosen
by prime avoidance, avoiding the associated primes of Γ and
the minimal primes of R. Inverting x removes the closed point,
so R[1/x] is Noetherian of dimension zero. The marking formula
above gives exactly the stated e. Let U = ΓeΓ and X = Γ/U.
By the canonical criterion it suffices to test

    Hom_Γ(X,Γ) = 0 = Ext¹_Γ(X,Γ).                              (1)

There are no nonzero maps X → B, since any nonzero image in B
contains a simple in its socle, and e kills all subquotients
of X. Thus multiplication by x is injective on Ext¹_Γ(X,Γ)
by the same long exact sequence, and on Hom_Γ(X,Γ) by regularity.
Both groups vanish iff they vanish after inverting x. These
localizations compute the corresponding Hom and Ext over C,
since X has a resolution by finitely generated projectives.
The localized module is C/CeC. The ideal criterion over C,
or a composition series of C/CeC and its subquotients, now gives
exactly eS ≠ 0 for the marked simple types. Indeed if (1) holds
after localization, every module killed by e has vanishing Hom
and Ext¹ into C. Conversely vanishing for the simple factors of
C/CeC implies it for the entire module.

When R is a complete discrete valuation ring take x to be a
uniformizer and suppose Γ is an order with C semisimple.
Every simple left C-module occurs as a left ideal S ⊆ C.
The lattice L = Γ ∩ S is nonzero and x-saturated in Γ.
Hence L/xL is a nonzero submodule of B and contains a simple
on which e acts nontrivially. This forces eS ≠ 0, proving
the assertion.

## A failure in dimension one

Let R be any complete discrete valuation ring with fraction
field K, and take Γ to be the upper triangular two-by-two
matrix algebra over R, with no restriction on its entries
above the diagonal. The left socle after reduction consists
of copies of the simple at the first diagonal idempotent e.
The generic second simple S has projective resolution

    0 → C e₁ → C e₂ → S → 0,

using the off-diagonal matrix unit. Applying Hom_C(−,C)
gives a nonzero Ext¹, since the one-dimensional space e₂C
cannot surject onto the two-dimensional e₁C. But eS = 0.
The criterion fails, so dimension one and freeness over the
base alone are insufficient.
