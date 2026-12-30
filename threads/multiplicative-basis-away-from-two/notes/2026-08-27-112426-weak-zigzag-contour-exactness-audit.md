# Weak-zigzag contour exactness audit

Date: 2026-08-27T11:24:26+09:00
Agent: codex
Status: proved/agent

## Result

Claims 71--74 attach to the repaired Claim 42 at exactly its proved strength.
The contour-exactness theorem needs only low tackles and the absence of
infinite low zigzags.  It does not need the withdrawn assertion that the
nonstandard algebra directly excludes every unrestricted ray crown.

The proof now gives, for every abelian group `Z`,

```text
every Z-valued contour function on P is an arrow coboundary.       (0.1)
```

Here `P` is the finite mild ray category supplied by the zero-detecting
minimal-counterexample induction.

## 1. The join crowns are low

If incomparable rays `α,β` have two minimal common upper bounds, their four
residual factors form the usual crown.  Every residual factor is
nonprofound: it has a nonzero multiplication by the last arrow of `α` or
`β`.  The same observation makes all six residual factors in the
three-incomparable-join argument nonprofound.  Claim 42 therefore excludes
the required four- and six-crowns without any unrestricted-crown input.

This proves the fixed-endpoint join theorem, and cancellation then proves
that an essential contour ray is the join of its two boundary arrows.

## 2. The efficient-tackle proof stays low

A tackle is now defined to be a finite low zigzag ending in an irreducible
ray.  Claim 42 excludes infinite low zigzags, so the finitely branching tree
of tackles at one root has bounded height and admits a lexicographically
efficient member.

In the boundary walk, every newly inserted composite has a displayed
nonzero outside context, and each newly inserted boundary arrow has a
nonzero neighbor on its contour side.  Thus none is profound.  Every
efficiency comparison in the alternating backward walk is consequently a
comparison of low tackles.  The three-arrow replacement also stays low:
each replacement arrow has a strict nonzero upper context in its join with
the original hook.

This proves the exposed-boundary and replacement lemmas at the weak-zigzag
strength.

## 3. The residue induction is strict

For an efficient low tackle with last arrow `τ`, choose a longest nonzero
path through `τ` and let its ray be `μ`.  Then `μ` is profound and its ideal
is the singleton nonzero ray ideal `{μ}`.  Since `τ` is low, `μ≠τ`; the
residue `P/<μ>` is therefore proper and all arrows survive.

No new low tackle appears in this residue.  A factorization between two
surviving displayed rays has one of those surviving rays as its value, so it
survives the quotient; a nonzero quotient multiplication witnessing lowness
lifts to `P`.  The selected pair consisting of the tackle and `μ` disappears.
Hence the finite tackle--ray measure decreases strictly.

If there is no low tackle at the root, all starting arrows are profound.
Such an arrow lies in no essential contour, and every ray starting there has
one interlacing class.  This supplies the base case which the original
unrestricted-tackle proof stated as “no arrow starts”.

The one-, two-, and three-class corrections are then finite occurrence
balances.  The boundary lemma makes every selected hook occurrence unique;
the join theorem shows that each surviving contour sees either none of the
selected arrows or one on each side.  The correction therefore preserves
the entire residue while killing the remaining discrepancy over `μ`.

## 4. Source comparison and the sign correction

Bongartz, *On representation-finite algebras and beyond*, arXiv
`1301.4088v2`, TeX lines 638--707, explicitly records the Geiss weakening of
Roiter's theorem to weakly zigzag-finite ray categories.  It changes tackles
to low tackles, proves the boundary walk at that strength, and notes the
profound-arrow base case.  It then refers back to BGRS §8.5--8.6 instead of
repeating the correction induction.  Thus it validates the right
abstraction but does not provide a shorter complete replacement for the
active proof.

The source image of BGRS, *Representation-finite algebras and multiplicative
bases*, published pages 266--268, confirms another necessary repair.  In
§8.6(c), Figures 58 and 60 leave the contour between the companion arrows
`γ,δ` alive, but the text assigns opposite correction values.  With the
paper's own coboundary rule this leaves the discrepancy `2c` on that
surviving contour.  The two values must be equal.  Equal values kill the
target contour and have zero coboundary on the residue over every abelian
coefficient group.

## 5. Fair architectural verdict

The retained proof is not a verbatim copy of either source:

- Bongartz supplies the correct low-zigzag organization;
- Claim 42 supplies a self-contained coefficient-retraction and profound-ray
  quotient proof of weak zigzag-finiteness;
- Claims 71--73 give the join and boundary mechanisms explicitly; and
- Claim 74 gives the complete finite residue correction, with the printed
  sign repaired.

This is shorter than rebuilding full zigzag-finiteness and more complete than
the later survey, while retaining the genuinely ingenious Roiter induction
where no simpler valid global contraction was found.

## Canonical implications

- Claims 71--74 have status `proved/agent`.
- The scalar exactness input for Claim 75 is now available without a BGRS,
  Bongartz, or formal theorem as a black box.
- The next obligation is the scalar attachment and final basis,
  standardness, and matrix-unit assembly.
