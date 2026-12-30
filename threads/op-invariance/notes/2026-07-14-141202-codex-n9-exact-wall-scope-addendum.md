Date: 2026-07-14T14:12:02+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: mechanism-guided realization/refutation
Related strands: factor-tau ladder death geometry

# Addendum: “exact corrected wall” at n=9 is relative to the retained AR over-approximation

## 1. Scope correction

The phrase “exact theorem-selected nine-vertex wall stratum” in
`2026-07-14-140409-codex-n9-b-wall-overapproximation-correction.md`, lines
80--82, is still too broad if read as saying that all 18,740 connected
candidates already satisfy every ordinary actual-AR local filter.

The precise statement established by that audit is

```text
the 18,740 candidates are the exact corrected-b-wall sublayer
inside the older theorem-containing arrow-orbit over-approximation.       (1.1)
```

In particular, the old nine-vertex cube retained outside loops and therefore
also retained the corresponding R7 configurations `tau(v)->v`.  The
`b`-wall subcount removes exactly the projective-injective `b` carriers; it
does not retroactively remove all of those other impossible AR configurations.
Thus “exact corrected wall” in the 14:04 note means exact with respect to the
corrected `b`-carrier split, not an equality between the 18,740 candidates and
the full actual-AR stratum.

## 2. Why the zero-hit conclusion is unchanged

The block-trace proof in
`2026-07-14-141031-codex-it-block-trace-obstruction-and-loop-correction.md`
gives

```text
condition A  ==>  0=tr(M)=tr(D).
```

For an unvalued arrow matrix, the diagonal entries of `D` are nonnegative, so
condition A itself excludes every loop.  Translation incidence then excludes
R7 as well: an arrow `tau(v)->v` is equivalent to the loop
`tau(v)->tau(v)`.  Independently, the image-factorization proof shows that an
actual Artin-algebra AR quiver has no irreducible endomorphism in the first
place.

Therefore the retained loop/R7 cases only enlarge the searched class.  Zero
A--D hits in that larger class still proves

```text
no connected unvalued A--D completion of the strict R=b+z core
exists on at most nine vertices.
```

Neither the original larger counts nor the exact corrected-`b` subcounts need
to be recomputed for that conclusion; only their description requires this
relative-scope qualification.

## Proposed ledger changes

- When citing the 18,740 nine-vertex subcount, call it the exact
  **corrected-`b`-wall sublayer of the retained over-approximation**, not the
  complete theorem-selected actual-AR stratum.
- Retain the `n<=9` zero-hit conclusion and evidence status unchanged.
- Use the block trace `tr(M)=tr(D)` or the irreducible-endomorphism proof to
  justify loop-freeness in future exact completion searches.
