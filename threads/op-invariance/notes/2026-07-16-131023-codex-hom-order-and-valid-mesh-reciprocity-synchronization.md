Date: 2026-07-16T13:10:23+09:00
Agent: codex
Type: synthesis
Campaign: representation-directed-op-algebraically-closed
Strand: mesh-pivots
Related strands: tau-mesh-calculus, auslander-coordinate-defects

# Synchronization: Hom order closes knitting; valid-mesh reciprocity remains

## Coverage

This synchronization consolidates the post-ledger mesh-pivot package from

```text
2026-07-16-115905-claude-mesh-reciprocity-is-reversal-invariance-at-validity.md
```

through

```text
2026-07-16-130852-codex-marked-sink-recurrence-and-gale-sign-audit.md.
```

It includes the valid-mesh sweeps, boundary-domination formulation, slide
obstruction, prior-coverage correction, exhaustive small verification,
invertible-pair and violation-swap probes, the Hom-order proof of the numerical
converse, and the marked sink recurrence.  The note
`2026-07-16-121456-claude-iyama-tau-category-absorption-for-pivot-gates.md` is
covered only through its correction
`2026-07-16-121945-claude-prior-coverage-correction-tau-mesh-program.md`:
Iyama's phi/ladder dictionary and the reversal-symmetry program were already
recorded in `2026-07-12-1352-claude-tau-mesh-calculus-program.md`.

## Consolidated mathematical state

1. **The Hom--Schur numerical characterization is now a theorem.**  For a
   basic representation-directed algebra over an algebraically closed field,
   the unimodular/nonnegative upper-factor/nonnegative Schur conditions
   characterize quotient closure, and the lower-factor version characterizes
   submodule closure.  The proof in
   `2026-07-16-123700-codex-hom-order-closes-knitting-converse.md` uses Zwara's
   Hom-order equals degeneration theorem and the Schur property of directed
   indecomposables.  Thus the approximation-knitting gate in claims 92--93 is
   closed; claim 90's cross-shore complex remains open only as a possible proof
   mechanism for the reciprocity, not as a prerequisite for the numerical
   criterion.

2. **OP is now exactly the valid AR-mesh principal-pivot reciprocity.**  With
   `K=H^(-1)` and

   ```text
   M_D=[e_i:i notin D | K e_j:j in D],
   ```

   quotient closure is `M_D^(-1)>=0` and submodule closure is the same predicate
   for `K^T`.  Translation incidence makes `K^T` the reversed mesh matrix.  The
   equality is proved neither for all valid translation quivers nor for all AR
   quivers.

3. **Evidence for the valid-mesh conjecture is strong but bounded.**  It holds
   on all 127,228 unimodular unvalued valid translation quivers through five
   vertices, on the fixed real controls, and on the recorded random caps 8 and
   11.  Every numerical failure produced by the paired sweeps breaks exact
   translation incidence.  The computation is `verified-computationally` only.

4. **Rigid and local matchings remain excluded.**  A valid seven-vertex
   specimen admits no vertex permutation exchanging the two families.  Single
   and balanced block mesh slides leave unbalanced components whose defects
   compensate only across components.  The distance-one mutual-violation swap
   is an injective partial pairing on the stated five controls, but unordered
   full-violation swapping is ambiguous and can lose injectivity.  These are
   active discriminators, not durable universal theorems.

5. **One-vertex induction has an exact marked residual.**  At an AR sink `z`,
   a simple injective, the submodule polynomial has a free `(1+q)` factor over
   its residual family.  On the quotient side, omitting `z` forces omission of
   the entire Hom hammock `{X:Hom(X,z)!=0}`.  In matrix form this is the support
   of `-K_0^(-1)c`.  Deleting `z` alone breaks translation incidence, so the
   mark must propagate through a complete tau-characteristic.  This is the
   noncircular successor to naive deletion; unmarked Nakayama-support
   reflection remains refuted.

6. **Gale duality identifies, but does not remove, the sign problem.**
   `[I|K]` is Gale dual to `[I|-K^T]` after block exchange, whereas OP uses the
   fixed reorientation `[I|K^T]`.  Generic oriented-matroid duality is therefore
   insufficient; the AR column/row identity
   `K e_X=K^T e_(tau X)` and its unmatched walls are load-bearing.

## Canonical changes

- Claims 92--93 are consolidated into the full Hom--Schur equivalence, with
  Zwara's theorem as the new proof input and the reciprocity left open.
- New claim 94 records the simple-injective marked sink recurrence and the
  exact failure of closure under one-vertex valid-mesh deletion.
- O14 and ACTIVE M1 become the leading exact route: prove the valid-mesh
  principal-pivot reciprocity using a marked tau-characteristic transport,
  signed cross-component cancellation, or another genuinely global mechanism.
- The knitting warning is removed.  The replacement warnings are: do not call
  bounded valid-mesh verification a proof; do not use unmarked sink deletion;
  and do not invoke ordinary Gale or slide duality without transporting the
  fixed reorientation and the old-wall marks.

## Intentionally note-only work

The 40-specimen slide-component probe and the five-control violation-swap probe
remain route evidence in their notes.  They do not receive separate durable
claim IDs.  The oriented-matroid active-bijection suggestion remains a route
interface, not a conjectural theorem.  The scratch sink script is not permanent
evidence; the recurrence is proved directly in its note.

## Proposed ledger changes

Apply the canonical changes listed above; set the common synchronization anchor
to this note.
