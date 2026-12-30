# Stable mesh, not projective corrections, controls the AR-relation sign

Date: 2026-08-10T05:43:00+09:00

Agent: codex

## Status

This is a proved/agent correction to Claim 75 and its evidence note.  The
determinant factorization itself remains valid, but the earlier interpretation
of the AR-relation determinant was false.  Projective summands in AR middle
terms do not affect that determinant.

## Correction

Keep the notation of Claim 75 and order indecomposables as nonprojectives
`N`, then projectives `P`.  For the stable AR triangle ending at `X`, write

```text
tau X -> Ebar_X -> X -> Sigma tau X,
```

where `Ebar_X` is the nonprojective part of the middle term.  Define the
stable mesh column

```text
m_X = [tau X] - [Ebar_X] + [X]
```

in the free lattice on `N`, and let `M` have the columns `m_X`.

If the projective part of the exact AR middle term is recorded in a matrix
`B`, then the full relation matrix of Claim 75 has block form

```text
U = [ M  0 ]
    [ B  I ].                                         (1)
```

Therefore

```text
det U = det M.                                       (2)
```

Although deleting a projective middle summand changes a relation column, it
changes only the lower-left block `B`, which cannot change the determinant.
The earlier claim that these projective corrections control `det U` is
retracted.

For a split CM-finite Gorenstein host `R` with CM-Auslander algebra `Gamma`,
the correct factorization is consequently

```text
det C(Gamma) det M = det C(R).                       (3)
```

Here `M` is determined by the stable triangulated category together with its
AR triangles, whereas `C(R)` belongs to the projective boundary of the
Frobenius model.  Thus stable data alone still do not determine the final
Cartan sign, but they determine one of the two signs exactly.

## Revised construction target

The cleanest pathology-first target is now:

1. construct a finite algebraic triangulated category whose stable mesh
   matrix has negative determinant;
2. realize it as `stable Gproj R` for a split CM-finite Gorenstein algebra
   `R` of Gorenstein dimension at least three;
3. arrange `det C(R)=-det M`.

Then (3) gives `det C(Gamma)=-1`, and Beligiannis gives finite global
dimension.  In the especially attractive case

```text
det M=-1,   det C(R)=1,
```

the CM-Auslander algebra is immediately a counterexample.

Selfinjective representation-finite realizations cannot supply the sign
mismatch: their CM-Auslander algebra is the classical Auslander algebra with
determinant one, so (3) forces `det C(R)=det M`.  A successful realization
must therefore change the projective Cartan boundary, not merely add or
delete projective summands from fixed AR conflations.

## Canonical implications

- Replace `det U` by the stable mesh determinant `det M` everywhere in the
  Claim-75 compiler.
- A pathological finite triangulated category can supply the negative
  orientation directly; the remaining realization problem is to give it a
  higher-Gorenstein Frobenius model with the opposite projective Cartan sign.
- Claims 72--74 concern incomplete relative generators, so their determinant
  flips are not evidence that projective corrections change the full
  CM-Auslander mesh determinant.
