# One fold toggle preserves all indecomposable modules

Date: 2026-08-26T13:46:35+09:00
Agent: codex
Status: open at the stated scope; the transport mechanism is conditional

## Audit correction

The cited common-socle mechanism plausibly supplies the conditional transport,
but the note does not yet check its exact functorial statement and sidedness,
and its application depends on the unproved global-socle claim.  See
[the independent whole-proof audit](2026-08-26-140613-independent-whole-proof-audit.md).

## Result

Let `Y,Z⊆R(P)` differ at one critical fold.  Then `P_Y` and `P_Z` have a
dimension-vector-preserving bijection between isomorphism classes of modules,
preserving and reflecting indecomposability and the Auslander--Reiten
translation quiver.  In particular,

```text
P_Y is representation-finite  ⇔  P_Z is representation-finite.       (1.1)
```

Since one form with ray category `P` is the original representation-finite
algebra, every partial-stem form `P_Y` is representation-finite.

The proof uses the simple socle line of Claim 22, one explicit projective-row
involution, and an elementary extension-orbit lemma.  It does not use a
standardization-preserves-type theorem.

## 1. A common-socle module lemma

Let `C,C′` be finite-dimensional basic algebras.  Suppose:

1. `S⊂C` and `S′⊂C′` are one-dimensional two-sided ideals, simple as left
   modules, with

   ```text
   S·rad C=rad C·S=0,        S′·rad C′=rad C′·S′=0,
   S⊂rad²C,                  S′⊂rad²C′;                   (2.1)
   ```

2. an idempotent-preserving isomorphism identifies

   ```text
   B=C/S ≅ C′/S′;                                             (2.2)
   ```

3. for every primitive idempotent `e`, the radical projective rows of `C`
   and `C′`, regarded as `B`-modules, are isomorphic compatibly with their
   maps to the common quotient row.

Then `C` and `C′` have the module correspondence asserted in the Result.

### Ext comparison

Let `L` be the simple module represented by `S`, identified with the module
represented by `S′`.  Condition `S⊂rad²C` says that passing to `B` does not
change the tops or first arrows of the indecomposable projectives.  Condition
(2.1) makes every radical projective row a `B`-module.  The
Auslander--Reiten transpose formula therefore expresses, for a semisimple
module `T`,

```text
Ext¹_C(-,T)
```

on `mod B` as the dual Hom functor from the common transpose, modulo the
subfunctor of maps which factor through the row maps

```text
rad(eC) → eC/eS.                                         (2.3)
```

The compatible row isomorphisms identify these factorization subfunctors.
Hence there are natural isomorphisms

```text
Ext¹_C(-,T) ≅ Ext¹_C′(-,T)                               (2.4)
```

on `mod B`, equivariant for automorphisms in both variables.

For clarity, no representation theorem is hidden here.  A minimal projective
presentation of the dual of `T` uses only the projective tops and the maps
(2.3).  Applying `Hom(-,X)` gives the cokernel which computes `Ext¹`; replacing
each row by the compatible row for `C′` gives the same cokernel.  This is the
row form of the transpose formula.

### Extension orbits

Every `C`-module `M` has a canonical sequence

```text
0 → L⊗V → M → X → 0,                                    (2.5)
```

where `L⊗V` is the full trace of `L` in `M` and `X` is a `B`-module.  For
fixed `X,V`, the isomorphism classes of such modules are the
`Aut(X)×GL(V)`-orbits in `Ext¹_C(X,L⊗V)` for which the left term is the full
trace.  The full-trace condition says that pullback along every nonzero map
`L→X` is nonsplit.  Naturality and equivariance of (2.4) preserve both this
condition and the orbit action.  Thus (2.4) gives a dimension-preserving
bijection on all module isomorphism classes.

It also preserves indecomposability.  The correspondence is an equivalence
after quotienting each module category by the ideal of maps which kill the
`L`-trace and have image in that trace.  On every endomorphism ring this ideal
squares to zero.  Quotienting by a nilpotent ideal preserves and reflects
locality, hence preserves and reflects indecomposability.  Projective and
injective classes are recognized by the same row and extension functors, so
the correspondence also identifies irreducible maps and AR translation.

This proves the common-socle module lemma.  The general mechanism appears
independently in Bautista--Salmerón, *On non-standard algebras and their
representations*, Arch. Math. 56 (1991), Theorem 1.1, Theorem 1.2, and
Proposition 1.3 on published pages 16--17.  The specialization needed here
has been proved above; their standardization application is not used.

## 2. The two one-toggle algebras

Let the changed site have base `x`.  By Claim 22, after the global triangular
return-arrow change, the two forms may be written as cubic-coordinate
algebras `C_0,C_1` with

```text
C_0: u=r²,                C_1: u=r²+r³,                 (3.1)
```

and with every other multiplication identical.  In both algebras

```text
S=kr³
```

is a simple two-sided socle ideal contained in `rad²`.  Modulo `S`, (3.1)
gives the same algebra `B`.

## 3. The projective rows are isomorphic

For a primitive idempotent `e≠e_x`, the radical projective row is literally
the same `B`-module in `C_0` and `C_1`.  Indeed the only multiplication
difference has output in `e_xSe_x`; a radical left context from another base
kills that socle output.

At `x`, define a triangular map between radical rows by

```text
F(r²)=r²+r³,              F(g)=g for every other ray-basis element g.
                                                               (4.1)
```

This includes `F(r)=r` and `F(r³)=r³`.  The map is an involution in
characteristic two and is the identity modulo `S`.

It is `B`-linear.  All products except the return relation are common.  If a
product has output `r²`, (3.1) changes that output to `r²+r³`, exactly as in
(4.1).  If the product is multiplied by a further radical element, the
possible discrepancy is a radical multiple of `r³` and vanishes.  These are
all checks because Claim 22 says the cubic difference has no nonzero radical
context.

Thus (4.1), together with the identity on the other rows, gives compatible
row isomorphisms satisfying the hypotheses of Section 1.  The common-socle
module lemma proves (1.1) and the stronger indecomposable correspondence.

## 4. Every marked subset is finite type

Claim 21 normalizes the original representation-finite algebra with ray
category `P` to `P_{Y₀}` for one subset `Y₀⊆R(P)`.  Given any
`Y⊆R(P)`, list the finite symmetric difference `Y₀△Y` and toggle its sites
one at a time.  Section 3 preserves representation-finiteness at every step.
Therefore every `P_Y` is representation-finite.

## Canonical implications

- Every subset of `R(P)` gives a representation-finite form.
- All forms with ray category `P` have dimension-vector-preservingly
  isomorphic AR translation quivers.
- The remaining basic-algebra classification step is only to pass from
  relative forms to `Aut(P)`-orbits; after that, matrix-unit/Morita transport
  finishes the stated scope.
