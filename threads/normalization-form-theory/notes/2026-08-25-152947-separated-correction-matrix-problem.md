# The separated correction matrix problem has finite type

Date: 2026-08-25T15:29:47+09:00
Agent: codex

## Purpose

Proposition 83 fixes one terminal target `Y` and realizes the complete space
category of its correction module. A collision or zero-support configuration
may involve several nonisomorphic targets. Allowing all of them at once gives
a bimodule matrix problem rather than an ordinary one-sided module.

The same graph construction realizes its entire category of elements inside
the finitely constrained category. The projection again has radical kernel
and reflects indecomposability. Therefore the whole separated correction
matrix problem has finite representation type.

This supplies the ambient carrier realization for every already scalarized
nonfolded gain system: the correction matrix problem itself is the carrier.
A translation-rigid balanced gain cycle would create a one-parameter family
in it and is therefore impossible. Classifying possible residual scaling
actions remains necessary.

## The correction bimodule

Retain the relative radical-trivial flag

`0→T→N→Q→0`                                       `(84.1)`

and the marked source aggregate `𝒜` of Proposition 83. Thus an object of
`𝒜` is an injective quotient space

`Z=(U,i,X)`

assembled from pairwise nonisomorphic marked sources.

Choose pairwise nonisomorphic indecomposables `Y₁,…,Y_s`, none isomorphic to
an indecomposable source object `X_i`, and put

`𝒴=add{Y₁,…,Y_s}`.

For `Z=(U,i,X)∈𝒜` and `Y∈𝒴`, choose the additive lift `s_Z` from
Proposition 83 and define

`D(Z,Y)={c:X→Y | Q(c)i=0}`,

`C(Z,Y)=Hom_k(U,T(Y))/{N(c)s_Z | c∈D(Z,Y)}.        `(84.2)`

This is contravariant in `Z` and covariant in `Y`.

- If `α=(φ,a):Z→Z′`, precomposition by `φ` sends `C(Z′,Y)` to `C(Z,Y)`;
  the calculation in `(83.3)` proves translation stability.
- If `β:Y→Y′`, postcomposition by `T(β)` sends `C(Z,Y)` to `C(Z,Y′)`;
  a translation represented by `c` is sent to the translation represented
  by `βc`.

Hence `C` is a finite `𝒴`–`𝒜` bimodule.

Its category of elements `El(C)` has objects

`(Z,Y,[h])`,  `[h]∈C(Z,Y)`,                        `(84.3)`

and morphisms `(α,β):(Z,Y,[h])→(Z′,Y′,[h′])`
satisfying

`C(α,β)[h]=[h′]`.                                  `(84.4)`

Direct sums are given by block matrices, so `(84.3)` includes arbitrary
source and target multiplicities and arbitrary correction matrices.

## Graph realization

Choose a representative `h:U→T(Y)` of `(84.3)` and form

`F_h=(U,(s_Z,h),X⊕Y)`.                              `(84.5)`

It is admissible because `U→K(X)` is injective. Let `𝒢(𝒜,𝒴)` be the full
additive category of all such graph lifts.

An object morphism between two graph lifts has blocks

`a:X→X′`,  `b:Y→X′`,  `c:X→Y′`,  `β:Y→Y′`.

The quotient equation makes `a`, together with the induced domain map
`φ`, a morphism `α=(φ,a):Z→Z′` and gives `Q(c)i=0`. The `Y′`-component of
the lifted equation is

`N(c)s_Z+T(β)h=h′φ`.                               `(84.6)`

Modulo the translations in `(84.2)`, this is exactly `(84.4)`. We therefore
obtain an additive, essentially surjective projection

`Π:𝒢(𝒜,𝒴)→El(C)`.                                  `(84.7)`

### Proposition 84 — Separated correction matrix finite-type theorem

The category `El(C)` has a finite spectroid.

#### Proof

Consider the kernel of the endomorphism map induced by `(84.7)` at a graph
lift `F_h`. If an endomorphism maps to zero, then its marked-source block
`α=(φ,a)` is zero and its target block `β` is zero. Only the two
source–target off-diagonal blocks remain.

No target indecomposable is isomorphic to a source indecomposable. Hence all
such off-diagonal blocks lie in the categorical radical. The kernel of

`End(F_h)→End(ΠF_h)`

is therefore a nilpotent ideal. As in Proposition 83, an idempotent of
`End(F_h)` whose image is zero must be zero, and one whose image is the
identity must be the identity. Thus `Π` reflects indecomposability.

Every object of `El(C)` has a representative graph lift by construction. An
indecomposable object has an indecomposable graph lift, and nonisomorphic
objects cannot have isomorphic lifts because `Π` preserves isomorphisms.
Consequently the indecomposable isoclasses of `El(C)` inject into those of
the original finitely constrained category. The latter set is finite, so
`El(C)` has a finite spectroid. ∎

## Gain-cycle consequence

Suppose a scalarized subsystem of the correction problem has gauge map given
by a connected gain graph as in Claim 24. Its parameters and allowed source
and target changes are a full block subproblem of `El(C)`.

For a balanced boundary component, Claim 24 leaves one residual scalar; for a
balanced coboundary cycle it leaves a free cycle scalar. If all remaining
semisimple stabilizers act trivially on that scalar, varying it gives
infinitely many matrix-problem isoclasses, contradicting Proposition 84.

An additional stabilizer may instead act by nonzero scaling and collapse a
one-dimensional residue to the two orbits `{0}` and `k×`. Proposition 84
does not rule this out by itself. Its value is that every such stabilizer is
visible inside one finite matrix problem; none can be hidden in an external
endomorphism algebra. The next rigidity theorem must prove that a separated
free cycle has trivial residual weight, or that its nontrivial scaling
contracts the support to a smaller correction block. In the repeated-target
case excluded from `𝒴`, Claim 26 clears the one-line part and Claim 27 gives
the expected loop-square two-column residue.

There is still one logical interface to prove before terminal normalization
is complete: the actual collision and zero-support correction table must be
functorially embedded as a scalarized block subsystem of `El(C)`. Claim 24
gives the binary gain reduction once this embedding is made, but the common
choice of quotient action basis and correction action basis has not yet been
constructed.

## Canonical implications

- All separated correction matrices, with arbitrary source and target
  multiplicities, form a finite-type matrix problem.
- The matrix problem itself supplies the ambient constrained carrier; no
  separate realization of its source and target changes is required.
- Translation-rigid balanced gain cycles are forbidden in the separated
  case; nontrivial residual scaling remains to be classified.
- The remaining nonfolded gate is the functorial embedding of the actual
  two-flag correction table into this finite matrix problem; the remaining
  folded gate is the source–target isomorphism case.
