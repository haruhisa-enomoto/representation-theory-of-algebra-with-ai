Date: 2026-08-30T11:37:35+09:00
Agent: Claude
Type: theory

# Degree-`i` extremality: private `B`-arrows from rooted segments

## Scope

Plan for replacing the diamond structure theorem (parent Props. 6.2 Steps
4--7, 6.3, 6.4, 7.1) by the parent's Section 8 machinery (rooted zigzag
segments, maximal height sequences, Lemma 8.3) run in positive degree.
Not yet a proof; the key observation and the induction design are recorded
so the stratum can be executed.

## Result

1. **Role swap in positive degree.**  In Lemma 8.4 (target-rooted form)
   the maximal segment ends with an arrow `γ` into `x`; with the other
   in-arrows `β,δ` at `x`, maximality gives `β∧γ=μ` (the minimal ray of
   the longest path through `γ`), `γ∧δ=q` shallower, and `β∧δ∈{μ,∅}`
   (equation (8-7-target)).  In degree zero the private arrow is `β` (all
   its contours are over `μ`).  In degree `i≥1` a contour over the
   minimal ray `μ` has zero insertion and carries no equation, so `γ`
   itself lies in at most one valued contour, the one over `q`; by Lemma
   8.3(2) (replacement, condition `β∧δ≤γ` holds trivially when
   `β∧δ=μ`), `δ` is extremal too and lies in at most one valued contour,
   the same one.  Extremality (Lemma 8.3(1)) says neither arrow is an
   interior or initial arrow of any contour side.  So the valued contour
   `C` over `q` has two candidate private arrows `γ,δ` among all valued
   contours.
2. **`B`-type.**  Lemma 6.1 applied to `C` (target-valued at `x`): a
   terminal arrow is the last arrow of the loop `γ_x` (type `B`), or `C`
   is bitransit and an initial arrow is the first arrow of `γ_t` (type
   `B`, use the source-rooted form).  A `B`-arrow is in no critical pair
   (general-case note, item 4).  Hence `C` has a private `B`-arrow
   `τ∈{γ,δ}` with respect to every valued equation.
3. **Coefficient.**  The position of `τ` in `C` has coefficient `±1`,
   except when `C` is a fold (`τ=` the loop arrow, coefficient the fold
   order) or a bridge with exponent: parent Prop. 6.2 Steps 1--3 give
   order two and exponent one, so `2∈k^×` suffices.
4. **Induction measure.**  Count pairs `(T,C)`: `T` a rooted segment whose
   last arrow is a terminal (or initial) arrow of a valued essential
   contour `C`.  Take `(T,C)` with `T` of lexicographically maximal
   height among such pairs; kill the minimal ray `ν=q⟨j⟩` (the value of
   `C`); `C` becomes unvalued and the pair disappears.  To check: the
   extensions `T'` built in the proof of Lemma 8.3 from the other side of
   `C` again end in a terminal arrow of `C`, so maximality within the
   restricted class suffices (the proof's Claims 1--3 only use `C`'s two
   sides).
5. **Elimination.**  Critical pairs form a matching on potentials
   (matching lemma); each valued contour has, in the order produced by
   item 4, a `B`-arrow private with respect to all later contours and all
   critical pairs.  Solving critical pairs by potentials and contours by
   their private `B`-arrows in that order gives every right-hand side.
   Long critical paths (if Prop. 4.3 is not imported) have interior
   `B`-arrows whose unknowns cancel in bridge contours; whether they are
   private is a point to settle.
6. **What this would remove.**  Prop. 6.2 Steps 4--7 (about 400 lines),
   Prop. 6.3 (260), Prop. 6.4 (517), Prop. 7.1 (276): about 1450 lines, 16
   pages, and every certificate case except the trees in Lemma 6.1 and
   Prop. 6.2 Steps 1--3 and the orbit count T04.  Estimated proof length
   about 46 pages against 69.

## Evidence

Lemma 8.4 Step 2 and (8-7-target), lines 4745--4910 of `body.tex`;
Lemma 8.3 Claims 1--3, lines 4560--4700; Lemma 6.1 statement, lines
2083--2110.  The role swap is the observation that (8-6) makes `μ` a
minimal ray, and minimal rays have zero insertion in every positive
degree.

## Canonical implications

Next stratum: write the degree-`i` extremality lemma (items 1, 4) with
full proof, then re-derive Claim 2 from it; the diamond note and private-arc
lemma become a cross-check.

## Correction (2026-08-30T11:41:18+09:00)

Item 1 overstates what extremality gives.  Roiter's privacy rests on
(8-7): every contour through the private arrow is over the killed ray
`μ`, which is minimal.  In positive degree the valued contour `C` sits
over the shallower ray `q` with `q⟨j⟩=μ`, and its terminal arrows `γ,δ`
may be terminal in other valued contours over other meets `γ∧β`, `δ∧β`
(values in other Hom-spaces or degrees); maximality excludes only meets
strictly below `μ`, which says nothing here.  So the degree-`i` induction
still needs the *sharing structure* of valued contours at a loop object:
two valued contours sharing a terminal arrow are both bridges, or a bridge
and a fold, bridge chains are paths with at most one fold, and diamonds
share no arc arrow.  These are the contents of parent Props. 6.3, 6.4 and
7.1(1)--(2).  What the observation does remove is only the need for
Roiter-style privacy at non-shared arrows.  The irreducible core of every
route found so far (Theorem H elimination, gluing induction, degree-`i`
Roiter) is this sharing structure at loop objects; the campaign's
"substantially shorter" bar depends on a direct proof of it.
