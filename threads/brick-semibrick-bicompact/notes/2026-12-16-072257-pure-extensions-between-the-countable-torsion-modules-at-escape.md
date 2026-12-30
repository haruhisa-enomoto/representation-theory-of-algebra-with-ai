# Pure extensions between the countable torsion modules at escape

Date: 2026-12-16T07:22:57+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use [Claim 112](2026-12-16-071710-inverting-one-countable-presentation-and-taking-the-trace-in-the-large-heart.md)
in a minimum-rank model B over algebraically closed k. Write
𝒯=lim→ t, h=f[1]*t and H=Ind h. Let L and K be any nonzero
members of 𝒯 of projective dimension at most one with

    Ext¹_B(L,t)=0=Ext¹_B(K,t).

This assumes escape. Use 𝒫 for the ideal of projectively trivial
maps in h.

## Statement

Each finite subset of L is contained in a finite t-submodule.
Each finite t-submodule U⊂L lies in a finite t-submodule V⊂L
with U→V in 𝒫. Conversely any nonzero sequential union of finite
t-modules along ordinary injections in 𝒫 satisfies the conditions
on L. All L admit the same finite t-submodules up to isomorphism.

All extensions of L by a module in 𝒯 are pure, that is, split on
pullback along every map to L from a finite module. Nevertheless,
if L and K have countable dimension, then

    dimₖ Ext¹_B(L,K) = |k|^ℵ₀.                                    (1)

For example these countable modules have self-extensions of this
dimension. In particular the countable presentation of Claim 112
does not come from a partial tilting module.

There is a uniform failure of extending maps. Fix a nonzero finite
submodule T⊂L and a finite t-submodule U⊂L containing T. Write

    H_U(K) = im( Hom_B(U,K) → Hom_B(T,K) ).

There is a finite t-submodule W containing U, independent of K,
such that H_U(K)/H_W(K) has infinite dimension for every K as
above. This assertion does not require countability or T∈t.

## Factorization and finite pieces

For X,Y∈h there is one map a:K→Y giving

    𝒫(X,Y) = a Hom_H(X,K).                                        (2)

This extends the lower-generator case of Claim 112. Indeed set
C=H⁰X and use the minimal two-term projective presentation D_C.
Both X and D_C map onto C in h with kernel in f[1]. Precomposition
identifies the three spaces 𝒫(−,Y) by the
[source test](2026-12-15-224401-vanishing-of-projectively-trivial-maps-out-of-an-object-and-a-change-of-heart.md).
It also identifies the three spaces of maps into K since K
is in degree zero. As Hom_B(C,B)=0, derived Nakayama sends D_C
to τC[1]. Thus the argument of Claim 112 applies verbatim to
D_C. More explicitly take a making precomposition injective on
Hom_h(Y,(fτC)[1]) by the infinite-rank test there. Under

    D Hom(D_C,Z) = Hom(Z,τC[1]),

for Z=Y or K and derived Hom, a functional at Y vanishing on
a Hom(D_C,K) has zero composite with a. Its projection to
(fτC)[1] therefore vanishes, so it annihilates 𝒫(D_C,Y) by
the source test. The reverse inclusion follows from exactness
of Hom_H(K,−) on h.

Since L∈𝒯 it is a union of finite t-submodules by taking finite
sums of images. Take a length-one projective resolution of L,
writing its terms as sums of finite projectives. Restrict its
injection to a finite subsum of the source, with any finite
subsum of the target containing the image. The resulting finite
cokernels C form a filtered system with colimit L. Each satisfies

    pd_B C ≤ 1,      Ext¹_B(C,t)=0.

Indeed extend a map out of the smaller source to the whole
source by zero, then across the injection by the property of L,
and restrict to the smaller target. It follows that
Ext¹_B(C,𝒯)=0 by finite presentation of the resolution. This
proves purity as each map from a finite module to L factors
through one such C.

In particular the inclusion of U factors through C and then a
finite t-submodule V of L, taking the latter to contain the
image of C. The composite U→V is projectively trivial since
Hom in the derived category from C to Z[1] vanishes for every
Z∈h by the two displayed properties. Conversely an arrow of 𝒫
between members of t factors through a finite lower tilting
generator up to taking finite sums, by lifting through a heart
epimorphism. This is an ordinary factorization through a module
of projective dimension at most one. Thus each transition acts
by zero on Tor₂ with all right modules, and also on Tor₁ with
D t by projective triviality. Passing to the colimit proves the
converse assertion for unions, using that flat modules are
projective over B.

Now apply (2) to U→V. The inclusion factors as U→K→V, so U embeds
in K. The same argument applies to any finite number of copies
simultaneously.

## Strict decreases at every nonzero restriction

First L has no nonzero finite direct summand. Indeed such
a summand X would be in t and R⊗ᴸ_B X=0 by Claim 112. Thus
Hom_H(X,G[1])=0 for any simple F-module G, contrary to Claim 96.
In particular no ordinary map L→V to a finite submodule V⊂L
can restrict to the identity on T. Otherwise the resulting finite
rank endomorphism of L fixes T, and a stable image of its powers
gives a nonzero finite direct summand by Fitting decomposition.

Choose V as above for U→V. There is some finite t-submodule
W⊇V such that no map W→V restricts to the inclusion of T.
Indeed otherwise the linear equations for a map L→V fixing T
are finitely consistent and hence soluble. In bases these are
scalar equations on a set of unknowns, each involving finitely
many unknowns. Extend the prescribed linear functional on their
row span to the whole free vector space.

For any m≥1 use (2) to factor the m-fold sum of U→V as

    U^m → K → V^m.

The m coordinate maps from U to K restrict to independent
elements modulo H_W(K). Otherwise postcomposition of an extending
linear combination with one component to V and rescaling would
give the forbidden map W→V. This proves the strict decrease
assertion.

## Dimension of the extension space

For L countable take a sequence U_i as above exhausting L, with
U₀≠0 and transitions in 𝒫. The inclusion of a larger finite
set at each step can always be arranged by enlarging the target.
Put A_i=Hom_B(U_i,K) with restriction maps r_ij:A_j→A_i.
The sum presentation of a sequential colimit gives the injection

    coker( ∏ A_i → ∏ A_i ) ↪ Ext¹_B(L,K),
    using the difference map (x_i) ↦ (x_i−r_{i,i+1}x_{i+1}).

In fact this is an isomorphism by purity. Put E_i=r_{0i}A_i
inside A₀. These spaces have infinitely many strict drops by the
preceding argument with T=U₀. The cokernel surjects onto

    (lim← A₀/E_i) / im A₀,

by summing r_{0j}x_j for j<i modulo E_i. Differences telescope
to a diagonal element, and successive differences of compatible
representatives lift to the x_j. The inverse limit contains
a copy of the product k^ℕ by choosing one vector in each of
infinitely many strict successive differences and summing with
arbitrary coefficients. This product has dimension |k|^ℵ₀ by
cardinality if |k|^ℵ₀>|k|, and by the independent Vandermonde
sequences otherwise. For countable K the image of A₀ has at
most countable dimension. The matching upper bound follows
from the product presentation since all A_i have at most
countable dimension. This proves (1).

## Canonical implications

This strengthens Claim 112. The extensions are invisible on every
finite input. The assertion does not produce ordinary finite
bricks with any specified Hom or extension behavior.
