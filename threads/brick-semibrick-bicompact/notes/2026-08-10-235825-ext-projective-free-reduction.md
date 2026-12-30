# Minimal weighted-line counterexamples have no Ext-projectives

Date: 2026-08-10T23:58:25+09:00
Agent: codex

## Result

Consider the following intrinsic property for a finite-rank piecewise
hereditary triangulated category `D`:

> Every bounded heart with finitely many simple objects, in which every
> nonzero object has both a simple subobject and a simple quotient, is a
> length category.

Choose a counterexample heart `B` with `rank K_0(D)` minimal among categories
derived equivalent to hereditary categories with tilting objects. Then the
aisle of `B` has no nonzero Ext-projective object, and dually its coaisle has
no nonzero Ext-injective object.

For `D=D^b(coh X)`, this gives an exact conditional reduction. Chao Sun
conjectures that an aisle on a weighted projective line has no nonzero
Ext-projective precisely when, up to shift, it is the HRS aisle of a torsion
pair in `coh X` satisfying one additional Auslander--Reiten separation
condition. If this conjectured implication holds for a finite-two-sided-
boundary heart, then claims 23 and 24 make the heart length. Hence a surviving
wild weighted-line counterexample must also be a counterexample to the
necessity direction of Sun's conjecture.

## Ext-projectives are exceptional

Let `U` be the aisle of `B` and let `E` be an indecomposable Ext-projective
in some shift `U[l]`. Then

```text
Hom(E,E[1])=0,
```

because `E` itself belongs to that aisle. Every indecomposable object in the
derived category of a hereditary category is a shift of an indecomposable
object of the hereditary heart. The Happel--Ringel lemma therefore says that
`E` is exceptional. See Chao Sun, arXiv:1708.05274v3, source lines 809--825.

The subcategory `thick(E)` and its perpendicular are admissible. Sun's
Ext-projective recollement lemma says that the t-structure is compatible
with

```text
E^perp  ->  D  ->  thick(E).
```

See source lines 714--749. The factor `thick(E)` is equivalent to `D^b(k)`,
so its induced bounded heart is length.

## Minimal-rank descent

The recollement descent lemma of claim 20 shows that the induced heart `B_1`
on `E^perp` still has finitely many simples and the two-sided simple boundary.
Sun's length criterion for a glued heart says

```text
B is length  <=>  B_1 and the D^b(k)-factor heart are length;
```

see source lines 671--703. Since `B` is not length, `B_1` is another
counterexample.

Its Grothendieck rank is one smaller. The class under consideration is closed
under this reduction. For an exceptional vector bundle on a weighted
projective line, its perpendicular is the module category of a
finite-dimensional hereditary algebra. For an exceptional torsion sheaf, it
is the product of coherent sheaves on a smaller-weight weighted projective
line and a finite Dynkin `A` category. See Sun, source lines 1301--1341. The
analogous perpendicular to an exceptional object over a hereditary module
category is again of hereditary-quiver type. Thus every connected component
of the smaller factor is still of hereditary-quiver or
weighted-projective-line type. This contradicts the minimal choice of `D`.
Therefore `U` has no nonzero Ext-projective. The dual recollement argument
excludes Ext-injectives in the coaisle.

## Relation with Sun's conjecture

Sun formulates the following conjecture for a weighted projective line of
arbitrary type (arXiv:1708.05274v3, source lines 2380--2387): an aisle has no
nonzero Ext-projective if and only if, up to shift, it is the HRS aisle of a
torsion pair `(T,F)` in `coh X` for which there is no nonzero `E in T` with
`tau E in F`. The implication from an HRS aisle to absence of
Ext-projectives is immediate; the converse is the open part in wild type.

Apply the conjectured converse to the minimal heart above. The heart becomes
a shifted direct HRS heart. By the formal lemma in claim 24, its finite
simple set and two-sided boundary imply

```text
T=T(M),                         F=F(N)
```

for finite coherent sheaves `M,N`. Claim 23 supplies an integral strict
separator, so the HRS heart is length, a contradiction.

Thus the remaining weighted-line case has been localized to the intersection
of two obstructions:

```text
finite two-sided boundary but non-length
        +
no Ext-projectives or Ext-injectives
        +
not a shifted direct HRS heart.
```

By claim 24 it also has vector bundles in at least three shifts, and by claim
21 its canonical thick core is finite, cyclic, and nonadmissible.

## Scope

This is a reduction, not a proof of Sun's conjecture or Asai's conjecture.
It is useful because it removes all peelable exceptional directions from a
minimal counterexample. Any further use of extreme shifted vector bundles
must either manufacture an Ext-projective, proving a width-reduction step,
or exhibit the precise mechanism by which a wild heart violates Sun's
HRS-characterization.

## Canonical implications

- A minimal intrinsic counterexample in piecewise-hereditary type has no
  nonzero Ext-projectives or Ext-injectives.
- Asai's conjecture for all algebras derived equivalent to weighted
  projective lines follows from the finite-boundary case of Sun's
  no-Ext-projective HRS conjecture.
- Any surviving wild weighted-line counterexample simultaneously has three
  vector-bundle shifts, a cyclic nonadmissible core, and no exceptional
  direction that can be removed by recollement.
