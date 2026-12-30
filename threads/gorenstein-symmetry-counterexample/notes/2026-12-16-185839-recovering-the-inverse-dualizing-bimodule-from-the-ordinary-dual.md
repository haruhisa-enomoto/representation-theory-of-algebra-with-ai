# The dual of the diagonal in the bounded category is the ordinary dual bimodule

Date: 2026-12-16T18:58:39+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Let R be a finite-dimensional k-algebra with separable semisimple
quotient. This includes every split example over any field. Use
left modules and dg enhancements. Write D for k-linear duality,
𝓑=Dᵇ(R-mod), 𝓟=per R, 𝓘=Kᵇ(inj R). The inverse dualizing
bimodule Θ of a smooth dg category is the perfect bimodule dual
of the diagonal, with the two module sides exchanged.

**Theorem.** The category 𝓑 is smooth. For bounded finite
X,Y its inverse dualizing bimodule is

    Θ_𝓑(X,Y) ≃ RHom_{Rᵉ}(DR, Y⊗ₖ D X)
              ≃ RHom_R(DR⊗ᴸ_R X, Y).                                 (1)

The diagonal itself has R in place of DR in the first formula.
There is no finiteness assumption on either injective dimension.
In particular

* id(_R R)<∞ iff (1) is corepresentable in Y for every X,
* id(R_R)<∞ iff (1) is representable in X for every Y.

This identifies the two sides intrinsically in the bounded category
with its enhancement. The same argument identifies the Hochschild
chains of 𝓑 with the k-dual of the Hochschild chains of R as
complexes, and their Hochschild cohomology rings with each other.

Here is the interpretation relevant to one-sided Serre duality.
Choose S the sum of the simple left modules and use **left**
modules over the dg algebra

    T=RHom_R(S,S),                 per T ≃ 𝓑ᵒᵖ.

It has nonnegative cohomology and is smooth. If id(_R R)<∞, then

    h=Θ_T⊗ᴸ_T− : D(T) ⇄ D(T) : v

is an adjunction with **fully faithful right adjoint**, h
preserves compacts and its action there is the opposite of the
ordinary derived Nakayama functor N=DR⊗ᴸ_R−. More precisely,

    D_fd(T) ≃ 𝓟ᵒᵖ,                 v|_{D_fd(T)} ≃ λᵒᵖ,

where λ is the left Serre functor on 𝓟. Thus v restricts to
the right Serre functor of this proper category. Its image there
is proper exactly when id(R_R)=∞. Equivalently Θ_T is then perfect
on its left side and fails perfection on the right.

This puts **every** split example of the indicated asymmetry
in the inverse-dualizing adjunction of the [tensor construction](2026-12-16-104618-a-tensor-algebra-for-a-fully-faithful-functor-and-the-conormal-of-a-flag.md),
with no shift needed. The identification is formal once the
ordinary example is known. It is not an independent existence
proof, and the dg algebra T here need not be connective in
nonpositive cohomological degrees.

## 1. A bimodule equivalence

Use 𝓑-bimodules contravariant in the first argument. In this
paragraph a right 𝓑-module is a contravariant functor. The
representable at Y is 𝓑(−,Y), and a kernel K acts on it by
giving K(−,Y). For M∈Dᵇ(Rᵉ-mod) set

    H_M(X,Y) = RHom_{Rᵉ}(M,Y⊗ₖ D X).

Then M↦H_M is an enhanced equivalence

    Dᵇ(Rᵉ-mod)ᵒᵖ ≃ per(𝓑-bimodules),                 H_M^! ≃ H_{D M},  (2)

where D M has the actions switched. To see this first use
M=U⊗ₖ D V, with U,V finite complexes. There is a natural formula

    H_M(X,Y) ≃ 𝓑(U,Y) ⊗ₖ 𝓑(X,V).

Compute by bounded-above projective resolutions of the exterior
factors and bounded targets. In each total Hom degree there are
only finitely many contributing pairs of degrees, so the tensor
formula applies without a completion. The same Künneth calculation
on morphisms between two exterior products, and Yoneda on the
right, prove full faithfulness there. The exterior products
generate the source. Indeed the semisimple quotient of R tensored
with its opposite is semisimple by separability. Its regular
module contains every simple of Rᵉ as a summand, since the
kernel of the projection onto it is nilpotent. The indicated
exterior representables generate the target.

Duality of a perfect bimodule exchanges the two objects in this
rank-one formula, which is exactly D on exterior products.
This identification is natural on complexes of maps, with the
usual interchange sign. More formally the dg category of exterior
pairs with tensor products of the mapping complexes maps fully
faithfully up to quasi-isomorphism to the two generating
subcategories just used. On this category both operations exchange
the two entries, with evaluation on each representable factor.
Passing to finite cones and retracts gives the duality in (2).

Taking M=R gives the diagonal by tensor-Hom adjunction, proving
smoothness. Formula (2) now gives (1). It also gives the stated
Hochschild formulas. Endomorphisms of the diagonal correspond to
endomorphisms of R with the opposite product, which agrees on
cohomology by graded commutativity. Hochschild chains of a smooth
category are the maps from its dual diagonal to its diagonal
by perfect duality. Here they are RHom_{Rᵉ}(R,DR), i.e.
D(R⊗ᴸ_{Rᵉ}R) with the usual switched action. This last assertion
is about complexes, without a comparison of mixed structures.

## 2. Representability and the two sides

If DR is perfect on the right, DR⊗ᴸ_R X is bounded finite and
corepresents (1) in Y. Conversely, corepresentability implies
that evaluation at the injective cogenerator Y=DR is finite-total,
so DR⊗ᴸ_R X has finite total cohomology. Taking X the sum of the
simples detects finiteness of a minimal right projective resolution
of DR. This is id(_R R)<∞. The other variable uses

    Θ_𝓑(X,Y) ≃ RHom_R(X,RHom_R(DR,Y)).

Evaluate at X=R and let Y run over simples to get the opposite
test. These arguments prove the assertions on representability.

For the passage to T, the generator S identifies left T-modules
with right modules on 𝓑ᵒᵖ. Its representable for Xᵒᵖ is 𝓑(X,−).
The kernel Θ_T acts on this representable by (1) with X fixed,
since passage to the opposite transposes the variables. Thus it
preserves compacts exactly under the first test, and its action
there is Nᵒᵖ. On the opposite orientation the test is exactly
perfection of Θ_T on the right. The identification of h with
Ind(Nᵒᵖ) proves full faithfulness of v by [the general Nakayama
localization](2026-12-16-184613-nakayama-localization-for-every-algebra-of-finite-left-regular-dimension.md#2-the-two-localizations). Equivalently,
when the first test holds the inverse dualizing functor on
Ind 𝓑 is the fully faithful right adjoint of Ind N, by (1)
as the formula for precomposition by N.

Every finite-total T-module is perfect by smoothness, by tensoring
a finite construction of the diagonal out of exterior projectives
with that module. The representable 𝓑(X,−) is finite-total on
the generator exactly when X is perfect over R, by a minimal
resolution tested on S. Finally v takes this representable for
X∈𝓟 to

    Y ↦ RHom_R(X,NY) ≃ RHom_R(λ X,Y).

The identification of λ with the left Serre functor and the
criterion for a proper image follow from Nakayama equivalence
between projectives and injectives. This proves the theorem.

## 3. Relation to the positive algebra model

Over a split basic algebra one can use a finite list of generators
and a quadratic differential for T. Choose the vertex subalgebra
I splitting the quotient and J=rad R. The relative bar resolution
of the vertex simples gives the tensor algebra on the dual of J
in cohomological degree one, with the appropriate order of corners
for composition. The differential on a generator is dual to
multiplication J⊗_I J→J, with the bar sign. Indeed cochains on
successive radical letters compute the derived endomorphisms,
and the diagonal cut of the bar resolution gives their product.
Explicitly the action on the bar resolution evaluates a cochain
on the ending segment of the bar letters, leaving the initial
segment. This gives the dg comparison to endomorphisms, using
the opposite concatenation convention if one reads arrows in
the opposite order. Composing with augmentation is the identity
on cochains and a quasi-isomorphism from endomorphisms because
the bar resolution is projective. Nilpotence of J orders these
generators triangularly using bases adapted to its powers. Thus
the formal dual in (1) is accessible in a finite smooth dg
presentation, even when neither ordinary regular dimension is
finite.
