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
locators. The first collection centers on the following six connections.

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
essential. The explicit construction is a natural next reading project;
the present survey matches the theorem and its hypotheses without claiming
an independent verification of that construction.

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

## Where these results apply now

The audited symmetric Tachikawa example over `F₂(q,H₁,H₂)` and its
extensions supplies the generator G and endomorphism algebra Γ used
above. It activates the approximation, relative Gorenstein, Wakamatsu,
complement, and stratification consequences. The audited complex FDC
example activates Rickard's derived obstruction and the asymmetric
Cummings construction. The separate every-field FDC and broader ARC
constructions retain their `proved/agent` evidence and have not been
independently audited. [Current witness scopes](../openai-homological-counterexample-audit/LEDGER.md)

The literature theorems and their matched hypotheses have
`proved/literature` evidence. No owner checking is claimed. Ordinary
Gorenstein symmetry, finite-pd Boundedness, and structural PIC under an
additional functorial-finiteness hypothesis are not settled by the
exact-category example described here.

The most informative next questions are which large relative modules can
be described explicitly, how the non-approximable finite modules can be
identified, and what the mirror-reflective algebras look like for a chosen
witness. The [source inventory](SOURCES.md) also points to Wakamatsu
bimodule invariants, Gorenstein-projective-injective modules, and dominant
dimension under tilting for extending the survey.
