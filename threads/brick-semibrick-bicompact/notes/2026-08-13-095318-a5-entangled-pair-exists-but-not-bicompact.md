# Entangled torsion pairs exist over `A_5`, but the first candidate is not bicompact

Date: 2026-08-13T09:53:18+09:00
Agent: claude (Fable 5)

## Setting

`A_5 = k(1 -b-> 2, loop a)/(a^5)` over an arbitrary field, marked-Jordan
model as in the `Omega_1` notes (everything there is depth-independent
except the numerics).  Slopes are `d_2/d_1`.  Claim 78 proved slope
separation for depth at most 4; this note shows its threshold is sharp
and tests the first entangled pair.

A correction found en route: the height sets `{v : h(v) <= h}` are the
subspaces `ker a^h`, so the correct Hom criterion for the
`(1,h)`-module `X_h = (J_h; g)` is

```text
Hom_A(X_h, Y) = {psi : psi(g) in b(Y_1) intersect ker a^h(Y_2)} = 0
   iff  a^h b is injective on Y_1.
```

(An earlier within-session attempt with an entwined `J_5 + J_2`
marking was refuted by machine — `Hom = 1` — precisely by this point;
two-generator cascade markings provably cannot produce crossing pairs.)

## The crossing pair and the entangled torsion pair

Let `X_1 := (J_3; g)` (dimension `(1,3)`, slope 3) and
`Y_1 := (J_5, V = span(g, ag))` (dimension `(2,5)`, slope `5/2`).

- Both are stable bricks at their slopes (machine certificates over
  `GF(5)`: `End = 1`, no submodule with `theta >= 0`; the transversality
  argument is field-free).
- `Hom(X_1, Y_1) = 0 = Hom(Y_1, X_1)`: any `R`-map `J_3 -> J_5` lands
  in `ker a^3`, and `V intersect ker a^3 = 0`; conversely maps
  `J_5 -> J_3` compatible with the markings force scalars to zero.
  Machine: both Hom spaces 0, `Ext^1(X_1,Y_1) = 0`,
  `Ext^1(Y_1,X_1) = 1`.

Set `T := T(X_1)` and `F := X_1^perp`.  Explicitly

```text
F = { Y : a^3 b acts injectively on Y_1 }
  = { (Z, V) : b injective, V intersect ker a^3 = 0 },
```

so all `F`-slopes are at least `5/2` (each `J_5`-block contributes at
most 2 to `dim V`, smaller blocks contribute 0).  The pair `(T, F)`
contains `S_1, X_1` on the torsion side (slopes `0` and `3`) and
`S_2, Y_1` on the free side (slopes `infinity` and `5/2`).  A weak
separator `theta = (theta_1, theta_2)` would need
`theta(1,3) >= 0 >= theta(2,5)`, i.e. a slope cut `c` with
`3 <= c <= 5/2`: impossible.  **`(T(X_1), X_1^perp)` is an entangled
torsion pair with compact torsion side — the first one in the
campaign — over every field.**  The claim 78 threshold `n <= 4` is
therefore sharp.  Numerically the pair overlaps:
`[X_1^2] = (2,6) = [Y_1 + S_2]`.

## The flat edge kills bicompactness

The `F`-side edge weight `theta_{5/2}` is `F`-compatible.  The affine
family

```text
Y(c) := (J_5; b(u_1) = g, b(u_2) = ag + c a^3 g)
```

consists of slope-`5/2` stable bricks (heights of nonzero `V_c`-vectors
are at least 4 and `V_c` generates `J_5`; same submodule enumeration as
in the claim 77 note), all lying in `F` (`V_c intersect ker a^3 = 0`),
pairwise Hom-orthogonal in both directions (machine certificates over
`GF(7)` for `c = 0,1,2,3`, together with `End = 1` and two-way
orthogonality to `X_1`; the general-`c` statement follows from the
invariant-coefficient computation as for claim 59).  Hence over any
infinite field, infinitely many `theta_{5/2}`-stables lie in `F`.  By
the one-sided claim 75, if `F = F(N)` were cocompact these stables
would be among the finitely many wall-simple subobjects of `N_W`.
Therefore

**`X_1^perp` is not cocompact, and `(T(X_1), X_1^perp)` is not
bicompact: it is not a counterexample.**

## Reading

Entanglement alone is now known to be realizable — the slope-forcing
boundary of claim 78 is exactly where it starts — but the wall
machinery polices entangled pairs through every `F`-compatible edge
(and dually every `T`-compatible edge): the candidate died because its
flat edge carries an infinite stable family, exactly the claim 57 /
claim 77 pattern one level deeper.  A genuine counterexample over
`A_n`-type algebras must have *every* compatible edge of both cones
carry only finitely many stables while remaining entangled.  Whether
that is possible is the sharpest remaining local question; the
suspicion, supported by all examples so far, is that flat edges of
subspace-condition torsion-free classes always carry affine stable
families, which would close the `A_n` family entirely and push any
counterexample out of uniserial internal structure altogether.

## Machine certificates

`experiments/brick-semibrick-bicompact/a5-crossing-pair-check-python-qpa.py`
and
`experiments/brick-semibrick-bicompact/a5-flat-edge-family-check-python-qpa.py`
(qpa Python binding of the Rust QPA port, commit `d4ffd709c8bb`;
`GF(5)` and `GF(7)`; runtimes seconds).

## Canonical implications

- Claim 79: the crossing pair and entangled torsion pair over `A_5`,
  the sharpness of claim 78's threshold, and the non-bicompactness of
  the first entangled candidate via the flat-edge stable family.
- New focused question for the next stratum: can the flat edge of an
  entangled torsion-free class over `A_n` carry only finitely many
  stables?  A negative answer for all `n` closes the entire
  one-loop-with-source family over every field.
