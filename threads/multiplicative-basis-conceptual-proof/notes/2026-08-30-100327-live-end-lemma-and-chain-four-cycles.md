Date: 2026-08-30T10:03:27+09:00
Agent: Claude
Type: theory

# Live cuts reach an end; critical four-cycles along bridge chains are excluded

## Scope

Fix `i≥1`, `P=ray(A)` mild with the AR degree; notation of the
[cut formula](2026-08-30-085653-cut-formula-coupling-graph-and-extremality-correction.md)
and [local system](2026-08-30-093544-local-system-at-a-loop-arrow-object.md)
notes.  This note closes items (i) and (ii) of the ledger's open list and
records the structure found at composite loops.

## Result

1. **Live-end lemma (proved).**  Let `v=α_1⋯α_n` be a stable path with a
   live cut `j`, `0<j<n`, at the object `y`.  Then cut `0` or cut `n` is
   live.  Consequently every essential contour carrying a degree-`i`
   value is of source type or of target type, its value is `g_xq` or
   `qg_z`, and every internal live cut is bridged to a live end.  In
   particular the reservation in item 6 of the local-system note is
   void: item 1 there holds for all contours with a value inserted at a
   loop-arrow object, and item 2 (local independence) holds without the
   diamond proviso.
2. **Critical four-cycles along a bridge chain are excluded (proved).**
   Let `x_0→⋯→x_k` be a bridge chain with loop arrows `γ_j`, and suppose
   `α,α'∈F` enter the chain at `x_a,x_{a'}` and `β,β'∈L` leave it at
   `x_b,x_{b'}`, with all four critical paths
   `αγ^{·}g⋯gβ, α'⋯β, α'⋯β', α⋯β'` (loop powers allowed).  Put
   `c=max(a,a')` and let `r,r'` be the rays of the prefixes ending at
   `x_c` and `s,s'` the rays of the suffixes starting there.  Then the
   `D̃_4` star with in-rays `r,r'` and out-rays `γ_cs,γ_cs'` has all four
   products nonzero, and every factorization test of Lemma 3.4 at its
   centre reduces, by cancellation of common bridge factors, to an
   end-cut contour at a loop-arrow object whose terminal (initial) arrows
   are a bridge arrow and an `F`-arrow (an `L`-arrow), or to a
   factorization of an arrow through a nonidentity ray; both are
   impossible by item 1 of the local-system note and irreducibility.
   Hence `A` would be representation-infinite.  So the critical edges on
   a chain form a forest, and with item 1 of this note and items 2--3 of
   the local-system note, **the degree-`i` system of a bridge chain
   whose loop objects all have loop arrows is linearly independent when
   `2∈k^×`.**
3. **Composite loops: structure (recorded, not yet closed).**  If
   `γ_y=a_1⋯a_k` is composite, then by the parent's Prop. 6.2 Step 6 and
   Prop. 6.3(2) no fold and no essential bridge has `y` as base or
   endpoint, and Lemma 6.1's second alternative is impossible at `y`
   (the interlacing iteration would end in an elementary bridge with a
   loop arrow at `y`).  So an end-cut contour at `y` has the last arrow
   `a_k` of the loop as a terminal arrow.  The objects `y_j` on the
   loop's cycle carry the rotated composite loops `a_{j+1}⋯a_ja_1⋯`
   when nonzero, all of the same degree, and the cycle arrows are
   `B`-arrows for the rotation identities.  Inner derivations act on
   the cycle unknowns `c_{a_j}` with the single invariant `C=Σ_jc_{a_j}`,
   the analogue of the loop unknown `c_γ`; there is no fold to ground it
   and no equation with coefficient `2`.  The open question is whether
   a closed walk of the coupling graph can run around such a cycle with
   total weight zero; the cover picture says this is a recurrence with
   monodromy along the cycle, which must be shown `≠1` or excluded.

## Evidence

**1.**  Write `v=v'v''` at cut `j`.  If the source controls `v'` then
`b_{v'}b_{g_y}∈U(b_{v'})=R_xb_{v'}`, so `v'g_y=σ^ev'` with `e≥1`, and
the value `v'g_yv''=σ^eq` shows cut `0` live (degree forces
`e=i/d_x`).  Dually if the target controls `v''`.  Otherwise only the
target controls `v'` and only the source controls `v''`, and parent Lemma
4.2 (which needs no zero product) puts `b_{v'}R_yb_{v''}` in the endpoint
socle with dimension at most one; it contains `b_q` and `b_ν` with
`ν<q` (Prop. 2.2(3)), a contradiction.

**2.**  All four products `rγ_cs` etc. are the critical insertions.
The source star has two sources, two sinks and one centre, Tits value
`0` at `(1,1,2,1,1)`.  Tests at the centre: `r=hr'`, `r'=hr` (common
target), `γ_cs=γ_cs'h`, `γ_cs'=γ_csh` (common source).  For `r=hr'`
with `a<a'`, cancelling `g_{a'+1}⋯g_c` gives `αg_{a+1}⋯g_{a'}=hα'`, an
essential-or-interlaced contour at `x_{a'}` with terminal arrows
`g_{a'},α'` and target-type value (its insertion is a proper factor of
the critical insertion); by the local-system note it must be a fold
(terminal arrows `γ_{a'}` and a cycle arrow from a loop-free object) or
an elementary bridge (terminal arrows `g,γ`), neither of which has `α'`
as terminal arrow.  With loop powers the same cancellation leaves
`αγ^{m}=hα'`-type comparisons whose only candidates are again
folds/bridges, excluded by the types.  For `a=a'` the test reads
`α=hα'`.  The source tests are dual.  Corollary `occurrence-transfer`
of the parent applies.

**3.**  Prop. 6.2 Step 6 (T18), Prop. 6.3(2) (T22), Lemma 6.1; the
gauge computation of the cut formula note.

## Canonical implications

Ledger open list reduces to composite loops and the global assembly.
