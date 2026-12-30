Date: 2026-07-13 16:32 JST
Agent: codex
Type: proof

# Old-target trace addendum for the reflected terminal-carrier lift

The targetwise lift proof in
`2026-07-13-1626-codex-reflected-terminal-carrier-dynamical-system.md`, as
corrected by
`2026-07-13-1631-codex-reflected-carrier-old-to-fork-trace-correction.md`,
also needs the following old-target direction stated explicitly.

Let `C in L_Q(Gamma_(s-1))`, and adjoin a subset of the new carriers allowed
by the lift lemma.  For an old indecomposable target `N`, consider the image
of a map from a selected new source.

* If the source is `widehat T`, its image in `N` is an old quotient of
  `widehat T`.  Every indecomposable summand of such an image is a quotient
  of the truncation `T`.  Eligibility says `T in C`, so quotient closure of
  `C` selects every image summand.
* If the source is `F_s`, the same statement holds with the truncation
  `F_(s-1)`, which is selected by the eligibility rule.

Therefore the trace in `N` of all selected new sources is a sum of old
objects already in `add C`.  Adding the old-source trace does not change
this conclusion.  If the total trace is `N`, then `N` is a quotient of an
object of `add C`, so `N in C`.

Thus no arbitrary direct sum involving new sources generates a missing old
target.  Together with the new-target calculation in the 16:31 correction,
this exhausts all target kinds and completes the `Fac(add -)` audit of the
lift classification.

## Proposed ledger changes

None.  Cite this addendum with the reflected carrier proof if it is
consolidated.
