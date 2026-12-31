# What homological counterexamples force

Counterexamples to the major homological conjectures make several older
structural theorems applicable to actual algebras. They force failures of
approximation, produce infinite families of tilting complements, expose
large modules invisible to finite-module descriptions, and create derived
categories with unexpected orthogonality or stratification.

The starting point is familiarity with finite-dimensional algebras,
projective and injective resolutions, Ext, and basic derived categories.
Modules are left modules unless stated otherwise. Write `add(T)` for
summands of finite sums of T, `Add(T)` for summands of arbitrary sums,
and `|T|` for the number of its indecomposable summand types. A module is
self-orthogonal if all its positive self-Ext groups vanish.

There are three different conclusions to keep apart:

| Kind of result | What it tells us |
|---|---|
| Necessary property | Every witness satisfying the stated hypotheses has this feature, on the same algebra |
| Transfer construction | A witness yields another algebra or module with a specified feature |
| Universal equivalence | Failure guarantees some witness to another phenomenon, without identifying it with the original algebra |

The [annotated bibliography](SOURCES.md) supplies primary sources and reading
locators. The December update includes the all-field examples and their explicit
approximation and transport properties.

## Nakayama counterexamples and failed approximations

Let Γ be nonselfinjective with infinite dominant dimension: every term of
the minimal injective resolution of its regular module is projective.
Let `Dom_infinity(Γ)` consist of finite modules with the same property.

Martínez-Villa proves that this subcategory is contravariantly finite
exactly when Γ is self-injective. Thus a Nakayama counterexample forces a
failure of right approximations by modules of infinite dominant dimension.
This is stronger than merely saying that the subcategory has infinitely
many indecomposables. [Martínez-Villa 1992 and 1994](SOURCES.md#martinez-villa-1992-and-1994)

For the projective Wakamatsu example, let W be the sum of the
projective-injective Γ-modules. The resolving subcategory of modules with
an infinite `add(W)`-coresolution is precisely `Dom_infinity(Γ)`, and

```text
Inj(E) = add(W) ⊊ add(Γ) = Proj(E).
```

It has enough projectives and injectives but is not Frobenius. Its
injective cogenerator has intrinsic projective dimension zero, whereas
its projective generator has infinite intrinsic injective dimension.
The category is not contravariantly finite in `mod Γ`. Consequently this
example does not settle the structural counting question with functorial
finiteness imposed.

Enomoto's classification explains the broader setting: a Wakamatsu tilting
module T defines a resolving exact category `X_T` with projectives
`add(A)` and injectives `add(T)`. Its objects admit proper infinite
T-coresolutions. The distinction between this category and an Ext
perpendicular is essential. For injective W, `^perp W = mod Γ`, while
`X_W` can be much smaller. [Enomoto](SOURCES.md#enomoto-2016)

### Which finite modules lack right approximations

Let R be the sum of simples whose injective envelopes are nonprojective.
The terms of the minimal injective resolution of X are eventually
projective exactly when Extⁿ(R,X) vanishes for all large n. By
Martínez-Villa's individual criterion this is precisely the test for X
to have a right approximation by Dom_∞. For a Nakayama counterexample
the semisimple top of the regular module and all its syzygies fail
the test.

The [stable functor version](notes/2026-12-31-193038-stable-functor-torsion-and-explicit-failures-of-approximation.md)
detects this on the representable functor of maps to X modulo
projectives. The trace from Dom_∞ then fails to be finitely generated,
and this representable has no torsion decomposition in the category of
finitely presented functors. The torsion theory of Martínez-Villa 1994
uses mutual Hom-perpendiculars, so the failure is compatible with his
definition.

In the right-module conventions of [hexagon:2612.03817v1](https://hexagonmath.org/2612.03817v1),
put B=Γ_k and let e project onto the symmetric summand. Then R is
the one-dimensional simple B/BeB. It has Yoneda algebra k[u] with
u in degree two, so R itself fails the test. For P=(1−e)B the almost
split sequence ending in I(P)/rad P lifts all maps to this term from
Dom_∞, although its kernel has infinite injective dimension.

### The Auslander condition

Under the Auslander condition on an Artin algebra, the intersection
of the finite syzygy categories equals the module Auslander category
and the intersection of the n-torsionfree categories. For a
non-Iwanaga–Gorenstein algebra on this stratum these categories
fail contravariant finiteness on both sides and the additive syzygy
categories never stabilize. The first conclusion is Huang's criterion,
the second uses the composition in
[homological-implications:60–61](../homological-implications/notes/2026-07-21-040114-expanded-map-and-source-audit.md#42-approximation-and-syzygy-stability-reformulations-of-agc).

At infinite dominant dimension the n-th syzygies are exactly the
modules of dominant dimension at least n. Their intersection is
Dom_∞. Here every member admits a single infinite projective
coresolution, supplied by its injective resolution. No such
identification outside this setting is needed.

## Wakamatsu counterexamples and infinite complements

Let T be Wakamatsu tilting over an Artin algebra A, with finite projective
dimension, but not tilting. Put

```text
F_T = { X ∈ mod A : pd X < ∞ and Ext_A^i(X,T)=0 for all i>0 }.
```

Mantese–Reiten proves that `F_T` is not contravariantly finite and its
projective dimensions are unbounded. The regular left module A must also
have infinite injective dimension. Thus a failed finite-pd tilting theorem
comes with a particular approximation failure and unbounded dimensions
inside a specified perpendicular class, not just somewhere in `mod A`.
[Propositions 4.3 and 4.4](SOURCES.md#mantese-reiten-2004)

There is a further conclusion if T admits a tilting completion. A complement
means a module X, without summands in `add(T)`, such that `T ⊕ X` is
tilting. Proposition 5.3 constructs infinitely many pairwise nonisomorphic
complements by successive minimal `add(T)`-approximations. Corollary 5.4
forces every complement to have infinite injective dimension. The
complements need not be indecomposable.

This applies to the projective-injective W over Γ: the regular module Γ
is already a tilting completion. It therefore gives an actual infinite
family of complements. General Wakamatsu counterexamples need not have
a completion, so that hypothesis must remain visible.

### Completeness changes in all modules

For the projective-injective W over a Nakayama counterexample, the
[finite and unrestricted cotorsion pairs](notes/2026-12-31-193318-wakamatsu-cotorsion-pairs-and-the-size-of-dominant-dimension-approximations.md)
give a concrete distinction. Among finite modules the pairs are
(finite pd, infinite codominant dimension) and (infinite dominant
dimension, finite id). Neither is complete. In all modules the
associated Mantese–Reiten pairs are complete. The minimal right
approximation by modules of infinite dominant dimension has finite
domain at a finite target X precisely when the preceding Ext test
holds. For the quotient simple R over Γ_k the domain and kernel are
infinite-dimensional pure-injectives of dimension at most |k|^ℵ₀.
The kernel has infinite injective dimension.

The bimodule eΓ_k has infinite relative dominant dimension on
both sides in Huang's sense. Its projective and injective dimensions
are both zero on the Γ_k side and both infinite on the symmetric side.
[Calculation](notes/2026-12-31-193318-wakamatsu-cotorsion-pairs-and-the-size-of-dominant-dimension-approximations.md#the-wakamatsu-bimodule-of-the-same-example)

## Symmetric Tachikawa witnesses and large modules

Suppose A is symmetric and M is nonprojective with
`Ext_A^{>0}(M,M)=0`. Set `G=A ⊕ M` and `Γ=End_A(G)^op`. The familiar
endomorphism construction gives a nonselfinjective Γ of infinite dominant
dimension. Chen–Xi's work says considerably more about this Γ.

An Artin algebra B is virtually Gorenstein when
`GProj(B)^perp = ^perp GInj(B)` in the category of **all** modules, with
orthogonality in every positive Ext degree. For the above Γ, virtual
Gorensteinness fails. The supporting symmetric algebra A is itself
virtually Gorenstein; the failure occurs after the endomorphism construction.
[Chen–Xi 2022 and 2025](SOURCES.md#chen-xi-2022-and-2025)

Now consider all A-modules X with

```text
Ext_A^{>0}(G,X)=0=Ext_A^{>0}(X,G).
```

They form a relative Frobenius category C whose projective-injectives are
`Add(G)`. Chen–Xi proves that C contains modules which cannot be written
as filtered colimits of finite modules in C. Also, the stable quotient
`C/[Add(G)]` has compact objects with no finite-module representative.
Here compact means that Hom from the object commutes with coproducts;
the quotient kills morphisms factoring through `Add(G)`.

These are concrete structural consequences of a finite-dimensional witness
in a category of infinite modules. They are not failures of finite
generation of the original M. The source gives relative stable recollements
and approximation constructions for studying these objects.

Beligiannis–Krause adds another consequence. The thick subcategory of
`mod Γ` generated by its projectives and injectives is neither
contravariantly nor covariantly finite. “Thick” here means closure under
summands and two-out-of-three in short exact sequences in the module
category. [Beligiannis–Krause](SOURCES.md#beligiannis-krause-2006)

For general Nakayama counterexamples the field of application is narrower:
Chen–Xi's 2025 theorem assumes an additional regular Ext vanishing, or
uses the strongly Morita hypothesis. It does not state that every algebra
of infinite dominant dimension which is not self-injective is automatically
non-virtually-Gorenstein.

## Finitistic dimension and derived orthogonality

Let A have infinite little finitistic dimension. Its big finitistic
dimension is then infinite too. Rickard's theorem gives a nonzero object
`Z ∈ D^+(A-Mod)` with

```text
Hom_{D(A-Mod)}(DA,Z[n]) = 0 for every integer n.
```

Thus the dual regular module cannot detect Z in any shift, and injectives
do not generate the unbounded derived category as a localizing subcategory.
The existence of such a bounded-below object is actually equivalent to
infinite **big** finitistic dimension. Arbitrary modules are allowed; Z is
not asserted to belong to the bounded derived category of finite modules.
[Rickard](SOURCES.md#rickard-2018)

This now applies to the [audited 336-dimensional algebra A_l](../openai-homological-counterexample-audit/CLAIMS.md#7-explicit-336-dimensional-characteristic-zero-counterexample)
over every characteristic-zero field. Its finite left modules N_m have
dimension 16(m+1) and projective dimension 4+2m, so injective left modules
do not generate D(A_l-Mod), and the nonzero bounded-below orthogonal
object above exists for this same algebra. The witness has `proved/agent`
evidence; Rickard's input retains its matched `proved/literature` scope.
This application gives no opposite-side finitistic-dimension value.

Over every field k the integral construction of
[hexagon:2612.03817v1, Corollary B](https://hexagonmath.org/2612.03817v1)
provides finite **left** Δ_k-modules of every positive projective
dimension. Thus the same derived obstruction applies to left modules
over Δ_k. The augmentation line violating ARC there is a **right**
module.

The proof constructs Z from a family of modules of increasing finite
projective dimensions: shift their minimal resolutions, compare their
direct sum with their direct product, and use the resulting noncontractible
acyclic complex. This makes the categorical obstruction available from the
counterexample family itself.

Cummings supplies a complementary construction. Starting from a basic
algebra over an algebraically closed field, one obtains another algebra B
whose finitistic dimension is at least as large, while both little and big
finitistic dimensions on the opposite side are zero. Injectives generate
on that opposite side. Applied to a counterexample, this creates left-right
asymmetry of both finiteness and derived generation. It changes the algebra;
it does not diagnose the opposite side of every original witness.
[Cummings](SOURCES.md#cummings-2022)

## Symmetric algebras with nontrivial derived stratifications

Chen–Fang–Xi proves a fixed-field equivalence: symmetric Tachikawa II holds
universally if and only if every indecomposable symmetric algebra has no
nontrivial stratifying ideal. Therefore a symmetric Tachikawa counterexample
over k guarantees an indecomposable symmetric k-algebra B with a nonzero
proper stratifying ideal `BeB`.

Here stratifying means that multiplication
`Be ⊗_{eBe} eB → BeB` is an isomorphism and
`Tor_i^{eBe}(Be,eB)=0` for every i>0. Such an ideal gives a recollement
of the unbounded derived categories of `B/BeB`, B, and `eBe`.
[Chen–Fang–Xi](SOURCES.md#chen-fang-xi-2022)

The source's mirror-reflective construction connects this to families of
symmetric and gendo-symmetric algebras. The consequence asserts existence
of a transformed algebra; it does not place a stratifying ideal in the
original Tachikawa algebra. The unbounded derived formulation is also
essential. The [explicit E₄₁₀ calculation](../auslander-reiten-counterexample/notes/2026-12-06-165936-d2-trivial-extension-resolution-and-symmetric-stratifying-recollements.md)
identifies a stratifying ideal with quotient k and corner E₃₆₀,
and the compact object corresponding to the augmentation stalk in
the specified derived model. This separate application has
`proved/agent` status.

## ARC witnesses and transport between algebras

ARC asks whether a finite module M with
`Ext_A^{>0}(M,M ⊕ A)=0` must be projective. Once such a nonprojective
module exists, invariance theorems propagate failure along derived
equivalences. Chen–Hu–Qin–Wang recovers derived invariance and proves
stronger results for singular equivalences coming from suitable adjoint
tuples with a perfectness condition. [Source](SOURCES.md#chen-hu-qin-wang-2020)

The implication concerns existence of a module witness over the new algebra.
It does not say that a chosen derived equivalence takes the original M to
a module concentrated in degree zero. Nor does the checked theorem cover
every abstract equivalence of singularity categories. This distinction
matters when trying to turn one counterexample into simpler or structurally
different examples.

### Tracking particular modules under canonical tilting

For the right modules of the symmetric all-field example write
M_i=Ω^(−i)M for the shifts of the nonprojective self-orthogonal
augmentation line M. Set V_i=Σ⊕M_i and B_i=End_Σ(V_i), so B_0=Γ_k.
The [canonical tilting calculation](notes/2026-12-31-193520-following-the-injective-arc-witness-through-canonical-tilting.md) gives an explicit
comparison. For p≤i the right B_i-modules D Hom_Σ(M_p,V_i) are
indecomposable ARC witnesses with injective and dominant dimensions
both i−p. They are syzygies of a single indecomposable injective.
Thus each finite injective dimension occurs on one fixed algebra.

For i≤j the derived equivalence given by Hom_Σ(V_i,V_j) carries
this witness to D Hom_Σ(M_p,V_j) in degree zero. It sends the
quotient simple attached to M_i to the corresponding simple with
cohomology concentrated in degree j−i. This is a calculation for
this specific family of tilting equivalences.

### Obstruction to finite generation

Let L=A/rad A. If Ext^*(L,L) is finitely generated over a commutative
Noetherian graded Hochschild subalgebra, eventual vanishing of
self-Ext for a finite module is equivalent to finite projective
dimension and to finite injective dimension. The
[argument via composition series](notes/2026-12-31-193318-wakamatsu-cotorsion-pairs-and-the-size-of-dominant-dimension-approximations.md#finite-generation-over-arbitrary-fields)
works over every field. The simple ARC witnesses over Δ_k and Σ_k
already obstruct finite generation over any graded Hochschild
subalgebra, even without Noetherianity. This gives no conclusion
about Noetherianity of the Hochschild ring alone.

## Where these results apply now

The [integral construction and its field fibres](SOURCES.md#additional-sources-used-on-2026-12-31)
supply the ordinary algebra Δ_k, the symmetric algebra Σ_k and its
endomorphism algebra Γ_k over every field. The symmetric example
and its endomorphism algebra activate the dominant-dimension,
Wakamatsu, relative Gorenstein and complement results above. The
finitistic-dimension and symmetric examples also activate the stated
algebra-changing constructions in their respective field scopes.

The matched source statements retain `proved/literature` evidence.
The additional target, size, transport and finite-generation deductions
are `proved/agent` without independent audit. See the
[claim catalog](CLAIMS.md) for the exact statements.
