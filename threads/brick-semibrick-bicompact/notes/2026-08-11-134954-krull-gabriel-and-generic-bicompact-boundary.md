# Krull--Gabriel dimension and the generic bicompact boundary

Date: 2026-08-11T13:49:54+09:00

Agent: codex

Status: proved/agent, using proved/literature inputs

## Statements

Let `A` be a finite-dimensional algebra over an algebraically closed field.

1. If the Krull--Gabriel dimension of `A` is defined, then Enomoto's
   infinite-semibrick conjecture holds for `A`.
2. Assume that the Krull--Gabriel dimension of `A` is defined and that

   ```text
   (T,F)=(T(M),F(N))
   ```

   is a bicompact torsion pair which is not functorially finite.  Let `U'`
   be the support `tau^-`-tilting subset of the Ziegler spectrum corresponding
   to `F`.  Then `U'` contains a generic `tau^-`-rigid module `X`.  The
   endomorphism-socle

   ```text
   S=soc_(End_A(X)) X
   ```

   is a generic brick in the direct-limit closure `bar F`, and

   ```text
   Hom_A(M,S)=0.
   ```

   Moreover, if `(U,V)` is the maximal support `tau`-rigid pair attached to
   `T`, then

   ```text
   U' = tau U union V_*.
   ```

   Thus every noninjective generic point on the torsion-free boundary is the
   `tau`-translate of a point on the torsion boundary.

## Literature input: infinite tau-tilting theory

Kevin Schlegel, *Infinite tau-tilting theory*, arXiv:2606.23297v1, proves:

- torsion-free classes correspond to closed support `tau^-`-tilting subsets
  `U'` of the Ziegler spectrum, by `F=cogen U'` (source lines 351--417);
- the support subsets of a torsion pair satisfy
  `U'=tau U union V_*` (Proposition `rel`, source lines 653--670);
- if Krull--Gabriel dimension is defined, every closed subset containing
  infinitely many finite-length points or an infinite-length point contains
  a generic module (Lemma `kg`, source lines 808--813);
- a generic `tau^-`-rigid module `X` has a generic-brick endomorphism-socle
  `S`, with `0->S->X->Y->0` inside the direct-limit torsion-free class
  (Lemma `genericbrick`, source lines 701--736);
- brick-infinitude is equivalent to the existence of infinitely many bricks
  of one dimension when Krull--Gabriel dimension is defined (Theorem `KG`,
  source lines 815--822).

The last item and the fixed-dimension semibrick theorem in Claim 6 prove
statement 1.

## Proof of the bicompact boundary statement

Since the torsion pair is not functorially finite, its torsion-free class
`F` is not functorially finite.  If the associated closed support
`tau^-`-tilting subset `U'` consisted of only finitely many finite-length
modules, then

```text
F=cogen U'
```

would be functorially finite.  Hence `U'` contains either infinitely many
finite-length points or an infinite-length point.  Schlegel's Krull--Gabriel
lemma supplies a generic `X in U'`.  Since `U'` is `tau^-`-rigid, `X` is a
generic `tau^-`-rigid module.

Apply Schlegel's endomorphism-socle lemma.  It gives a generic brick `S` and
an exact sequence inside `bar F`, so in particular `S in bar F`.

Because `T=T(M)`, its right orthogonal is already

```text
F=M^perp
```

on finite-length modules.  The condition `Hom_A(M,-)=0` is preserved by
filtered colimits, since `M` is finitely presented.  As `bar F` is the
filtered-colimit closure of `F`, it therefore holds throughout `bar F`, and
in particular `Hom_A(M,S)=0`.

Finally, Schlegel's relation proposition gives
`U'=tau U union V_*`.  A generic module is neither finite-length injective
nor one of the finitely many modules in `V_*`, so it lies in `tau U`.

## Canonical implications

- No counterexample to Enomoto's conjecture can have defined
  Krull--Gabriel dimension.
- In defined Krull--Gabriel dimension, an Asai counterexample is forced to
  carry a generic brick in the definable torsion-free half, not merely the
  abstract zero-socle phantom of Claim 10.
- The two Ziegler support boundaries are paired by the infinite
  Auslander--Reiten translation.  A proof of Asai in this class can now
  target the incompatibility of a generic brick with simultaneous finite
  generation `T(M)` and finite cogeneration `F(N)`.
