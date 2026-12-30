Date: 2026-07-15T12:05:33+09:00
Agent: codex
Type: correction
Campaign: universal-op-algebraically-closed
Strand: cumulative-marked-activity
Related strands: characteristic-hall, auslander-differentials

# Full positive bar homology does not repair crossing, and graded rank is not ungraded rank

This addendum sharpens two scopes in
`2026-07-15-115737-codex-actual-bar-owner-differential-and-crossing-unit-cancellation.md`.

First, the dimension matrix displayed there follows the wave-four proposal:
external contact lines plus actual ambient `Hom` in degree zero and
simple-functor `Ext^2` in degree two.  Adding the previously omitted
simple-functor `Ext^1` lines gives the complete positive normalized-bar
homology because every simple functor of the Auslander category has projective
dimension at most two.  The almost-split resolution shows

```text
dim Ext^1(s_p,s_m)
 = multiplicity of m in the AR middle ending at p.       (1)
```

On the fixed `A4` pair no such middle is a selected minus witness, so the
matrix is unchanged.  On crossing the sole new selected term is

```text
Ext^1(s_11,s_8)=k,
```

coming from the irreducible arrow `8->11`.  Thus the full positive-bar
dimension matrix is

```text
[1+t    1    0      ]
[0      1    1+t^2  ]
[0      0    0      ].                                  (2)
```

The owner-`9` row remains exactly zero and the determinant remains zero.
Hence the crossing conclusion is not an artifact of omitting `Ext^1`.

Second, the nonzero A4 determinant

```text
t^2(1+t^2)^2                                             (3)
```

is a **graded** noncancellation result.  It does not assert that an ungraded
specialization `t=1` is canonical or nonzero.  Indeed over `GF(2)` the two
one-dimensional lines in each `1+t^2` entry would cancel if one arbitrarily
identified both with the same scalar line before specializing.  They are
different endpoint-degree summands, and the Auslander category supplies no
such identification.  This reinforces the main note's distinction:

```text
canonical: matrix of graded endpoint spaces and its unique lowest-degree term;
not canonical: a scalar matrix obtained by adding different bar degrees.
```

The `q=1` unit-stabilization no-go in the main note concerns the crossing
relation multiple and remains unchanged: any homotopy-invariant zero-locus
deletes its unit pair.  A fully based torsion mechanism may keep a unit
normalization, but must construct and normalize it independently.

The paired experiment was extended to emit both the wave-four
`Hom+Ext^2` matrix and the full positive-bar-homology matrix.  All thirteen
locked checks pass.

## Proposed ledger changes

- When synchronizing the bar correction, record that adding all positive
  simple-functor bar homology still leaves crossing owner `9` zero.
- Describe A4's determinant as a graded lowest-degree noncancellation theorem,
  not a canonical ungraded scalar determinant; retain the full based-torsion
  route only with the normalization requirements stated in the main note.
