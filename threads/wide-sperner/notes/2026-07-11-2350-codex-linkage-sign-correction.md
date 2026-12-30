Date: 2026-07-11 23:50 JST
Agent: codex
Type: correction

# Correction to the P1 linkage surplus wording

In `2026-07-11-2348-codex-symmetric-linkage-peck-criterion.md` §4, the
sentence saying that source surplus occurs "exactly" in negative-deviation
fibers (and target surplus exactly in positive-deviation fibers) needs the
qualification **among active fibers**, meaning fibers meeting at least one of
the two endpoint ranks `i,n-i`.

Precisely, with `s_C(i),t_C(i)` as in that note:

    s_C(i) > t_C(i)  iff  delta(C)<0 and s_C(i)+t_C(i)>0;
    t_C(i) > s_C(i)  iff  delta(C)>0 and s_C(i)+t_C(i)>0.

Centered active fibers have equal slices.  A fiber missing both endpoint
ranks has `s_C=t_C=0` and contributes neither surplus, regardless of its
deviation.  The deficit formula, Boolean partial flow, residual-flow theorem,
generic determinant theorem, and every other conclusion of the note are
unchanged.

## Proposed ledger changes

- Apply this active-fiber qualification whenever recording the P1
  linkage-escape theorem from the 2348 note.
