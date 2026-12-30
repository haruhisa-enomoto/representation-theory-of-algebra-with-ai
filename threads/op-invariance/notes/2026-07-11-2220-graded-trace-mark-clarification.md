Date: 2026-07-11 22:20 JST
Agent: codex
Type: correction

# Clarification: the ungraded sum of trace pieces collapses; the genuinely graded object retains the mark

The phrase in `2026-07-11-2203-transpose-coordinate-shadow-obstruction.md`
that the A2 associated graded collapses "even with multiplicities" was too
strong if *associated graded* retains its degree labels.  Equation (3.7) there
correctly proves only that the underlying **ungraded direct sums** are
isomorphic.

Indeed, for `C={b}` and `C'={a,b}`, respectively, the two marked graded pairs
are

```text
(trace degree, quotient degree)
  = (b+b,       a+a),
  = (a+b+b,     a).                                   (1)
```

They are nonisomorphic as graded objects: the multiplicity of `a` in the
trace degree is respectively zero and one.  After forgetting the degree/mark,
both become the same ungraded module

```text
a+a+b+b.                                              (2)
```

Thus the correct dichotomy is:

1. the quotient alone collapses the two states;
2. the ungraded sum of all pieces also collapses, even when ordinary module
   multiplicities are retained;
3. the genuinely filtered or graded object distinguishes the states, but is
   an object of a filtered/arrow category rather than an unmarked object of
   `mod A`.

The support-tau-tilting dagger is a canonical way to retain this marked
two-term data.  The handedness and A2 corrections show that it leaves the
coordinate locus, and its corrected native S-closed projective shadows still
collapse.  Those conclusions are unchanged.

This clarification supersedes only the wording "associated graded collapses"
in the 2203 note and the corresponding shorthand in the 2216 correction.

## Proposed ledger changes

None without owner instruction.  If the trace-filtration obstruction is
recorded, say "ungraded sum of graded pieces" rather than "associated graded."
