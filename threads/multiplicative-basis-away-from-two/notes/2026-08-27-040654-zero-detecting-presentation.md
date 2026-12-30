# Every representation-finite algebra has a zero-detecting presentation

Date: 2026-08-27T04:06:54+09:00
Agent: codex

## Theorem

Let `A` be a basic representation-finite algebra over an algebraically closed
field.  Representatives of the ordinary-quiver arrows can be chosen so that
an arrow path evaluates literally to zero if and only if its product in
`ray(A)` is zero.

The theorem is characteristic-independent.  It is the complete zero-detection
input required by Claim 23.

## Proof

Start with arbitrary ordinary-arrow representatives.  A ray-zero path is
either universally zero or singular.  Every singular path contains a
minimal contiguous singular subpath; that subpath is critical.  Claim 32 says
that it has length two.  Hence

```text
every singular path contains a singular adjacent pair.             (1.1)
```

Claim 33 says that distinct singular adjacent pairs share no arrow.  For
each such pair `αβ`, apply Claim 24.  Its inward unit calculation replaces one
of the two arrow representatives by a same-ray representative and makes

```text
αβ=0.                                                        (1.2)
```

Because the pairs are arrow-disjoint, these changes are simultaneous and
independent.  Each change differs from the old arrow by an element of
`rad² A`, so the ordinary-quiver arrow class is unchanged.

Now take any ray-zero path.  If it is universally zero, it vanishes for every
presentation.  If it is singular, `(1.1)` supplies a pair killed in `(1.2)`,
so the whole path vanishes by associativity.  Conversely, a path with nonzero
ray product has nonzero evaluation for every representatives by Claim 9.
Thus the constructed presentation detects zero ray products exactly.

## Consequence for induction

Claim 23 applies without a remaining hypothesis: every ray ideal lifts to
the corresponding Hom-chain-tail ideal of `A`, and quotient ray categories
agree.  In a minimal-dimensional counterexample to the target theorem, every
proper nonzero ray quotient is therefore standard and representation-finite.
The ray category may now be treated as mild for the contour and scalar
normalization stages.

## Canonical implications

- The singular-product gap in Claims 8 and 13 is closed for the selected
  presentation.
- Abstract induction on ray ideals is now valid; no algebra quotient can
  retain a hidden lower product beneath a zero ray product.
- The next campaign phase is contour proportionality and scalar-cocycle
  vanishing inside a mild ray category, followed by Claim 22.

