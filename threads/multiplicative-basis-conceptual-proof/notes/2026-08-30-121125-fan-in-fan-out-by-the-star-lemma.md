Date: 2026-08-30T12:11:25+09:00
Agent: Claude
Type: theory

# Fan-in and fan-out of valued diamonds are excluded by the star lemma

## Scope

Closes the residual case of the saturation note and removes Prop. 7.1 and
most of Prop. 6.4 from the linear proof.  Fix a degree `i`, a mild `P`
and a valued diamond `D=(ab,gd)` from `t` to `x` with ray `G`, first
and last arrows `a,b` (through `y`) and `g,d` (through `z`), live cut
at `y` and dead cut at `z`.  `g_w` is the degree-`i` loop at `w`.
Tools: Lemma 6.1, endpoint valuation, cancellation, the star lemma
(general-case note, item 1: an object with two in-arrows and two
out-arrows whose four composites are nonzero makes `P`
representation-infinite; source `D̃_4`, templates "arrow factors through
arrow"), and the parent's statement (rho-not-through-source):
`ρ_x≠hG` for every ray `h:x→t` (source 26, four templates, hand-refuted).

## Result

1. **Cheap facts.**  `b` is of type `B` at `y` (`g_yb≠0` by the live
   cut, `bρ_x≠0` by target valuation), so `g_yb=bρ_x`.  By Lemma 6.1(1)
   `ρ_x=λb` or `ρ_x=λ'd`; the second would make the cut at `z` live,
   so `ρ_x=λb`, and right cancellation of `b` in `g_yb=bλb` gives
   `g_y=bλ`.  If `D` is also source-valued, `a` is of type `B` at `t`,
   `σ_ta=ag_y`, and Lemma 6.1(2) gives `σ_t=au` or `σ_t=gv`: in the
   first case cancellation of `a` in `aua=abλ` gives `ua=g_y`
   (alternative (c), `κ:=u`); in the second, cancellation of `g` in
   `gva=gdλ` gives `va=dλ` (alternative (e), `m:=v`).  No tree source
   is needed for this dichotomy.
2. **Last arrow of the loop.**  Choose a path for `λ` and let `e:w→y` be
   its last arrow.  Then `e≠a`: otherwise `λ=λ_1a` and
   `ρ_x=λ_1ab=λ_1G`, contrary to (rho-not-through-source).
3. **Fan-out is impossible.**  Let `D'=(ab',g'd')` be a second valued
   diamond with the same first arrow `a` and `b'≠b`.  At `y` take the
   in-arrows `a,e` and out-arrows `b,b'`.  The composites `ab=G`,
   `ab'=G'`, `eb` (a subpath of the path `bλ_1eb` of the nonzero ray
   `g_yb`) and `eb'` (a subpath of `g_yb'=b'ρ_{x'}≠0`) are nonzero.
   The star lemma makes `P` representation-infinite.  Coincidences of
   the ambient objects `t,w,x,x'` are irrelevant: the templates are
   `e=ha`, `a=he`, `b'=bh`, `b=b'h`, all excluded by irreducibility.
4. **Fan-in is impossible under (c).**  Let `D'=(a'b,g'd')` share the
   last arc arrow `b`, `a'≠a`, and let `g_y=κa` with first arrow
   `f:y→v` of a path for `κ`.  If `f=b`, then `κ=bκ_1`, cancellation
   of `b` in `bλ=bκ_1a` gives `λ=κ_1a`, and `ρ_x=κ_1G`, contrary to
   (rho-not-through-source).  So `f≠b`, and the star at `y` with
   in-arrows `a,a'` and out-arrows `b,f` has nonzero composites `G`,
   `G'`, `af` (subpath of `ag_y=σ_ta≠0`) and `a'f` (subpath of
   `a'g_y=σ_{t'}a'≠0`).
5. **What remains imported for diamonds.**  (i) Every valued diamond is
   bitransit (parent Prop. 6.4 Step 1, tree 24 with five hand-refuted
   templates, about 90 lines); (ii) (rho-not-through-source), source 26,
   about 40 lines; (iii) alternative (e) is impossible (parent Steps 3--4:
   four crowns and source 27 with four templates, about 90 lines).  With
   (i)--(iii) every valued diamond satisfies (c), and items 3--4 give
   arc privacy.  Prop. 6.4 Steps 2, 5, 6 and all of Prop. 7.1 (sources
   25, 28, 29, cases G02, D01, D02, D05, D06) are not used.
6. **Composite folds and bridges.**  The linear proof still needs that
   no fold or bridge has a composite endpoint loop (Prop. 6.2 Step 6,
   about 100 lines; Prop. 6.3(2), about 35 lines) so that the only
   valued equations at composite-loop objects are diamonds.  Both are
   short imports by the mandate's standard.

## Evidence

1. Live cut: `ag_yb≠0`.  Target valuation: `Gρ_x=abρ_x≠0`.  Endpoint
   valuation identifies the two deepenings of a bitransit arrow.  Lemma
   6.1(1)--(2) as stated in the parent (Section 6.1).  Cancellation is
   the ray-category axiom.  2--4. Subpaths of nonzero paths are nonzero;
   `b'` is of type `B` at `y` by the same argument as `b`.  The star
   lemma is applied to the corner of `P` itself, no quotient needed, since
   the `D̃_4` source has no relations.  5. Reading of body.tex lines
   3499--3590, 3690--3730, 3750--3880.  6. Reading of lines 2899--2982 and
   3254--3287.

## Canonical implications

Certificate audit: sources 25, 28, 29 and cases G02, D01, D02, D05, D06
are no longer touched.  The residual case of the saturation note is
closed.  Page estimate: the diamond package shrinks from about 750 lines
to about 250 (items 5(i)--(iii) plus this note); overall estimate about
50 pages against 69.
