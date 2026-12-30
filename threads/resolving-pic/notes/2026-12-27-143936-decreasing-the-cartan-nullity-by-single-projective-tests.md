# Decreasing the Cartan nullity by single projective tests

Date: 2026-12-27T14:39:36+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

Let k be a commutative local Artin ring. Consider contravariantly
finite resolving subcategories E of finite left modules over Artin
k-algebras. Write p for the number of projective types of E and
r for the rank of its exact Grothendieck group.

**Theorem.** For any fixed value of r−p which occurs over k the
least possible ambient Cartan nullity over k is max(0,p−r).
Consequently any failure of counting over any Artin algebra
gives one over a local Artin base with nonsingular ambient Cartan
matrix and more relative injective types than simple types.
There is no assumption on residue division rings.

Write P₁,…,Pₚ for the indecomposable projectives, h for base length
of Hom, and put

    D_{ab} = h(P_a,P_b),
    ν = nullity D,      κ = dim ker(ℚᵖ → K₀(E)⊗ℚ),

where the map uses projective classes. The matrix D differs from
the ordinary Cartan matrix by scaling its rows by nonzero division
lengths. Write P_v for a rational combination of the P_a with
coefficient column v. We give operations decreasing ν whenever
it exceeds the lower bound, with at most two single tests per
decrease.

## The two numerical defects

Let V be the right class of the complete hereditary pair. Use the
[evaluation theorem](2026-12-27-115849-artin-presentations-and-the-evaluation-pairing.md).
Its category of exact contravariant functors identifies with V by
Y ↦ Hom(−,Y)|E, by projective evaluation and the Ext¹ test on
projective covers. This gives a perfect rational pairing by h
between the two exact groups. We have

    κ ≤ ν,       κ ≥ p−r.

Indeed each h(P_a,−) is additive on E.

Write E†=Vᵒᵖ, realized by applying Artin duality to V over the
opposite algebra. This is again contravariantly finite resolving
by completeness. It has the same p and r. Its projectives are
the opposites of the ambient injectives J_a corresponding to
the P_a. Thus D† is Dᵗ by the Nakayama equivalence. For every w,

    h(P_w,X)=0 for all X∈E  ⇔  [J_w]=0 in K₀(V)⊗ℚ.             (1)

Indeed h(P_w,X)=h(X,J_w) and the pairing is perfect. This space
of w lies in ker Dᵗ and has dimension κ†. The same exchange in
the reverse direction uses E, since the right class of E† is the
dual of E.

A proper test at a nonprojective indecomposable Z keeps precisely
the conflations preserved by Hom(Z,−). The projective list gains
Z and the injective list gains the relative translate τZ by the
[relative test argument](2026-12-27-120140-ideal-quotients-of-exact-categories.md).
Thus p and r each increase by one by the rank formula. The new
exact category is dualizing since the additive category has
not changed. It admits a contravariantly finite resolving
realization by evaluating at its projective generator. Indeed
projective presentations give full faithfulness. An epimorphism
between evaluations is a deflation by factoring a projective
deflation through it. Extensions lift by projective presentations
and pushout. Right approximations exist because Hom from the
evaluation into any module on the generator is finitely presented
by the
[presentation theorem](2026-12-27-115259-projective-presentations-of-left-exact-functors.md).

## A single marked object

Let A be the ambient algebra. Choose an ambient projective H and
consider diagrams

    (X,W,b),        b:H ⊗ₖ W → X,

with X∈E, W finite free over k and b an A-linear map. Use commuting
pairs of maps and componentwise short exact sequences. Call this
category L.

It is resolving in finite modules over the triangular algebra with
diagonal A,k and upper-right bimodule H. Indeed the old projectives
(P_a,0) together with the one new indecomposable

    P_* = (H,k,1)

are its ambient projectives. The component conditions are preserved
under extensions, summands and kernels of epimorphisms. For a right
approximation of (X₀,W₀,b₀), take a right E-approximation X→X₀ and
a finite free epimorphism W→W₀. The first map is epic, and
projectivity of H permits a lift H⊗W→X. Enlarge W by a free
summand mapping to zero in W₀ to include generators of all maps
H→ker(X→X₀). This gives a right approximation, since after separately
factoring the two components the error has image in that kernel.
Hence L has the required finiteness.

The exact group is K₀(E)⊕ℤ by the old part and the rank of W.
Indeed each diagram is an extension of (0,W) by (X,0). The new
projective has class ([H],1), so p and r increase by one and κ
is unchanged. The Hom matrix is

    D_L = [ D    h(P,H) ]
          [ 0     d     ],

where d is the length of k. Because H is projective, h(P,H)
is a combination of the columns of D. Thus ν is unchanged and
the right and left kernels of D_L are exactly the old ones
extended by zero.

Suppose z is a nonzero vector in ker D. There exists an ambient
module M with no projective summand such that h(M,P_z)≠0.
Indeed the ambient Hom columns are independent. The Euler
combination of the almost split source sequence starting at an
indecomposable projective detects its coefficient. For a
projective-injective use its map onto the quotient by its
socle instead, since nonsections out of it kill its simple
essential socle. All projective summands of a test module
have zero pairing with P_z and can be removed.

For any Y∈E put X=P_M⊕Y, with P_M a projective cover of M.
Use H projective mapping onto ker(P_M→M)⊕Y and take

    Z=(X,k,b),        im b = ker(P_M→M)⊕Y.

This is indecomposable. In a nontrivial decomposition one summand
has zero k-component by locality. Its nonzero A-component is the
target of a split projection from X killing im b. Since this kills
Y it is a split epimorphism from P_M and the target is projective.
The projection factors through M, giving a nonzero projective
summand of M, impossible.

For old projectives in L we have

    h_L(Z,P_z) = h(M,P_z) ≠ 0,
    h_L(P_w,Z) = h(P_w,Y)            for w∈ker Dᵗ.             (2)

The first identity uses coker b=M and the second uses that
P_M is projective. In particular Z is nonprojective in L since
a projective would pair to zero against its right kernel z.
Also the class of Z is outside the span of projectives in L
whenever [Y] is outside the span of projectives in E, since the
new projective has A-component H projective.

## Decreasing the nullity

Assume ν>max(0,p−r).

First suppose κ†<ν. By (1) there are w∈ker Dᵗ and Y∈E with
h(P_w,Y)≠0. Use any nonzero z∈ker D in the marked construction
and make the proper test at Z in L. The new Hom matrix is D_L
bordered by the row and column of Z. By (2) its rank increases
by two, since the new column is outside the old column span
and the new row is outside the old row span. Thus ν decreases
by one, preserving r−p. If κ<ν the same procedure works starting
instead from E†.

It remains to handle κ=κ†=ν. We have r>p−κ, so choose Y whose
class is outside the projective span in E. Now take a nonzero z
in the kernel on projective classes and make the same construction
and test at Z. The Hom row of Z increases the rank by at least
one, so ν cannot increase. Moreover κ drops by at least one.
Indeed a new relation on projective classes maps, on forgetting
the proper test, to a relation in K₀(L)⊗ℚ. Its coefficient at
Z is zero by the choice of Y. Thus only old projective relations
remain possible. Such a relation must also vanish under h_L(Z,−)
since this is now exact, and z fails that test by (2). If ν has
not dropped, the new category has κ<ν, already treated above.

This proves the claimed minimum. For a general commutative Artin
base the algebra and exact class decompose over the local factors,
so a nonzero discrepancy appears on some factor. Passing to the
opposite exact category by the projective evaluation realization
exchanges p and the injective count and reverses the sign of r−p.

The operations also retain the discrepancy by residual division
type up to reversing ring multiplication. In the marker step the
new injective is (0,k), injective by splitness in the free
component. The old injective types lift via diagrams (I,W,b) with
W→Hom(H,I) a minimal free cover. Indeed a map into this diagram
extends along an inflation by extending the I-component first
and solving the equation on a complement in the split free
component. The minimal cover implies indecomposability by the
idempotent test and leaves the same residual division ring as
End(I), since every endomorphism of I lifts and every one lifting
a unit is invertible. These and (0,k) are all by the rank formula
for L. The proper test adds Z and τZ with the same residual
division ring. The operation † replaces both lists by their
opposites under the ambient duality and Nakayama identification.
