# Projective descent replaces the mesh-window equality transfer

Date: 2026-08-26T10:56:55+09:00
Agent: Codex (GPT-5.6)

## Result

Let `Abar=C/G` be the standard form of a connected representation-finite
algebra, presented by its universal covering functor

```text
F:C -> Abar.
```

Assume every indecomposable finite-dimensional `C`-module is
composition-multiplicity-free.  Then `Abar` is biserial.  Consequently, any
representation-finite algebra `Lambda` having the same Auslander--Reiten
translation quiver as `Abar` is special biserial.

Applied after equality in the covering average, this replaces the former
argument which chose a separate finite convex control window for every
lifted almost-split mesh.

## 1. The covering category is biserial

Let `D` be a finite convex full object subcategory of `C`.  Extension by zero
identifies `mod D` with the full exact subcategory of `mod C` formed by the
modules supported in `D`; in particular, it preserves indecomposability.
Thus every indecomposable `D`-module is multiplicity-free.  By
Pogorzały--Skowroński, Proposition 1, `D` is representation-finite and
biserial.

Now fix an object `x` of `C`.  Since `C` is locally bounded, each of the left
and right representables at `x` has finite support.  Bretscher--Gabriel,
Lemma 2.7, places that support in a finite convex full subcategory `D`.  For
the left representable, for example,

```text
C(?,x)=D(?,x)
```

after extension by zero.  Its radical decomposition in the biserial algebra
`D` is therefore also its radical decomposition in `mod C`.  The same
argument for the right representable shows that the radical of every
indecomposable projective left or right `C`-module is a sum of two uniserial
submodules whose intersection is simple or zero.  Hence `C` is biserial.

Only a projective's finite support is enlarged here.  No almost-split mesh,
factorization package, or nonprojectivity witness is put into `D`.

## 2. Biseriality descends by pushdown

Write `F_lambda` for pushdown.  Bongartz--Gabriel, Section 3.2, proves that
`F_lambda` is exact and that, for every finite-dimensional `C`-module `M`,

```text
F_lambda C(?,x) = Abar(?,Fx),
F_lambda(rad M) = rad(F_lambda M),
```

and pushdown sends simple modules to simple modules.

It follows by induction on length that pushdown sends uniserial modules to
uniserial modules.  Indeed, the radical of a uniserial module is uniserial;
its pushdown is the radical of the pushdown by the displayed identity and is
uniserial by induction.  The simple top also pushes down to a simple top.
Every proper submodule is consequently contained in the radical, so the
pushdown is uniserial.

Take an indecomposable projective `P_x=C(?,x)` and a biserial decomposition

```text
rad P_x=U+V,             W=U intersection V,
```

where `U,V` are uniserial and `W` is simple or zero.  Apply the exact functor
`F_lambda` to the sum sequence

```text
0 -> W -> U direct-sum V -> rad P_x -> 0.
```

Using radical preservation gives

```text
rad Abar(?,Fx)=F_lambda U+F_lambda V,
(F_lambda U) intersection (F_lambda V)=F_lambda W.
```

The first two modules are uniserial and the intersection is simple or zero.
Applying the same argument to the opposite covering handles right
projectives.  Therefore `Abar` is biserial.

This conclusion is deliberately only *biserial*.  Special biseriality is not
claimed to descend through an arbitrary orbit; known representation-infinite
orbit examples rule out that shortcut.

## 3. Transfer from the standard form

For a representation-finite algebra, the Skowroński--Waschbüsch criterion
says that biseriality is equivalent to

```text
beta<=2,
```

where `beta` is the maximum number of nonprojective middle summands in an
almost-split sequence.  Thus `beta(Abar)<=2`.  The standard form and the
original algebra `Lambda` have the same Auslander--Reiten translation quiver,
so

```text
beta(Lambda)=beta(Abar)<=2.
```

The same finite-type criterion, equivalently its usual special-biserial
form, makes `Lambda` special biserial.

In the magnitude proof, equality in the covering average already implies
that every indecomposable finite-dimensional `C`-module is multiplicity-free.
The three steps above therefore finish the difficult equality implication
without preserving any individual lifted mesh in a finite convex algebra.

## Sources and verification

- Bongartz--Gabriel, *Covering spaces in representation theory*, Section 3.2,
  printed pp. 344--345: pushdown of representables, exactness, preservation of
  radicals and projectivity.  Checkable derivative:
  `references/derived/text/covering-spaces-in-representation-theory.ocr.txt`,
  lines 1526--1624.  Because these statements are load-bearing and the
  derivative is OCR, they were also checked against rendered source PDF pages
  14--15.
- Pogorzały--Skowroński, *On algebras whose indecomposable modules are
  multiplicity-free*, Proposition 1, derivative lines 94--98.
- Skowroński--Waschbüsch, *Representation-finite biserial algebras*,
  Corollary of Theorem 1, derivative lines 25--70.  The equivalent
  special-biserial formulation used in the source magnitude paper is
  Proposition `lem:WW`(i), source lines 769--775.
- Bretscher--Gabriel, *The standard form of a representation-finite algebra*,
  Lemma 2.7, derivative lines 711--737.

## Exact dependency reduction

The former equality transfer required, for each lifted almost-split mesh, a
finite convex window containing the mesh, every possible factorization
witness, and witnesses that its nonprojective middle summands remained
nonprojective.  It then bounded that mesh and descended its arrows.

The replacement uses finite convex enlargement only to read the radical of
one representable.  Exact pushdown transports its two uniserial branches and
their intersection.  The standard-form AR-quiver comparison is used once,
at the end, to transport `beta<=2`.  Thus all mesh-specific finite-control
work is removed from the equality implication.

## Canonical implications

- Claim 21's equality implication can use projective descent instead of the
  lifted-mesh finite-window argument.
- The finite covering-average lemma no longer needs almost-split
  factorization or projectivity witnesses for the *final* equality transfer;
  its local deletion comparison retains only the finite control actually
  required for deletion.
