Date: 2026-07-13 03:40 JST
Agent: codex
Type: proof

# Independent audit of the ordered E1 theorem

## Verdict

I independently checked
`2026-07-13-0320-codex-ordered-e1-foreign-flux-and-sectional-collision.md`
against the literal implementation in `lib/python/subcat/op_packet.py`.
After the occurrence-grid, short-wall, cyclic-endpoint, and return-residue
repairs incorporated in that note, its theorem is correct in the stated
scope:

> For the valuation-one AR quiver of a representation-finite algebra, the
> ordered matrices
>
> ```text
> E_Q=-M2_Q-M3_Q+M5_Q+M6_Q,
> E_S=-M2_S-M3_S+M5_S+M6_S
> ```
>
> agree entrywise after transposing S arrows back into the original
> sigma-arrow-orbit space.

This is stronger than the scalar E1 identity needed for corank four.  The
proof retains decorated occurrences under folds and does not use the invalid
synthetic seed objects or the refuted constant-weight self formula.

## 1. Literal long foreign row

Let the hook word be `O=(y_0,...,y_L)`, `L>=5`, and let a foreign chain
satellite word be `C=(x_0,...,x_M)`.  Put

```text
z_(f,e)=[x_f=y_e].
```

Whenever both sides exist, translation injectivity gives the two-way square
law

```text
z_(f,e)=z_(f+2,e+2).                                  (1.1)
```

Directly from `e1_terms`, before incoming-return suppression, the ordered
entry is

```text
B_Q=sum_(e=2)^(L-4) z_(M-2,e)
    +sum_(f=1)^(M-1)(z_(f,L-3)+z_(f,L-2)),

B_S=sum_(e=4)^(L-2) z_(2,e)
    +sum_(f=1)^(M-1)(z_(f,2)+z_(f,3)).                 (1.2)
```

The first Q sum is exactly `M6-M2-M3`: the projective-source arrow of `C`
is counted at positions `2,...,L-2`, and its two hook-wall contacts are
subtracted.  The second Q sum is the raw outgoing wall channel.  The S
formula is the literal transpose, using the injective-target arrow of `C`.

The nonzero decorated cells in (1.2) form finite diagonals under (1.1).
Each diagonal has one northeast mark in `B_Q` and one southwest mark in
`B_S`.  The apparent `f=1` cells vanish because `x_1` is injective whereas
the hook-strip occurrences are noninjective; the apparent `f=M-1` cells
vanish because `x_(M-1)` is projective whereas those occurrences are
nonprojective.  Thus the boundary map is a genuine bijection with folded
occurrences retained.

For a same-orbit immediate return, mark the candidate cell together with
its adjacent blocking arrow.  Applying `sigma^2` to the pair gives the same
square law, and its endpoint cells vanish by the identical injective/
projective wall argument.  Hence return subtractions also have equal Q/S
boundary sums.

For cyclic `C`, the satellite-wall sums disappear and the same square map
is read modulo the arrow period.  It bijects the two upper hook slots with
the two lower hook slots, including return marks.

## 2. Why no foreign orbit can delete only one exit

At the Q hook wall `P->u->b`, a raw candidate is `u->s` or `b->s`.  I
rechecked the complete incoming-blocker list.

- For `u->s`, a blocker `s->b` is a CBHR-forbidden transitive triangle;
  `s->u` is a 2-cycle and Lemma D makes `s` tau-fixed, so the blocker is
  the immediate sigma-neighbour in the same satellite orbit.
- For `b->s`, a blocker `s->b` is the same immediate-return case.  A blocker
  `s->u` makes the cycle `s->u->b->s`.  If it were sectional it would
  contradict ARS Corollary VII.2.6.  Its three possible failures of
  sectionality say respectively: `s=P` (excluded projective satellite),
  the satellite orbit is the hook orbit (diagonal), or blocker and candidate
  are immediate sigma-neighbours in the same satellite orbit.

The cited ARS corollary is visible in the local searchable source at
`references/derived/text/auslander-reiten-smalo-representation-theory-of-artin-algebras.ocr-pymupdf.txt`,
lines 11883--11897, and applies to every artin algebra.  Simultaneous exits
give a CBHR transitive triangle.  These cases exhaust precisely the fed-set
subtractions in the implementation.  The opposite-algebra argument is
identical.

Therefore a foreign ordered row is its raw decorated flux minus a balanced
same-orbit return flux, proving its equality.

## 3. Diagonal, short, and cyclic hook sectors

For a long diagonal row, the proved decorated parity involution gives

```text
M2=1,       M3=0,       M6=(number of self crossings)/2.
```

The only remaining coordinate is diagonal `M5`; its Q/S equality is the
independently audited AR self-exit theorem.  Hence the diagonal row agrees.

For `L=3`, direct substitution gives

```text
B_Q=-z_(M-2,0)-z_(M-2,1)+sum_f(z_(f,0)+z_(f,1)),
B_S=-z_(2,2)-z_(2,3)+sum_f(z_(f,2)+z_(f,3)).
```

The square shift pairs the remaining terms after the projective/injective
endpoint zeros; the diagonal value is `-1` on both sides.  For `L=4`, the
common `e=2` sum cancels literally, while the Q `e=1` sum shifts to the S
`e=3` sum.  `M6-M2` cancels entrywise and the diagonal wall-suppression
indicators are sigma-square translates.  Thus every short row agrees.

If a cyclic hook orbit has a tau-fixed head, its alternating 2-cycle gives
a backarrow at every possible mesh, so the whole row is zero.  Otherwise
only `M6` remains.  A cyclic satellite orbit has no wall event.  For a chain
satellite orbit, moving inside the same sigma-arrow word from its unique
projective-source arrow to its unique injective-target arrow transports a
hook occurrence by a fixed residue modulo the cyclic hook period.  This is
a bijection on decorated occurrences, so it preserves folds and the ordered
satellite label.  Hence cyclic hook rows agree as well.

## 4. Re-verification and sharp boundary

I reran

```text
bash tools/uv-run python \
  experiments/op-invariance/e1_foreign_flux_boundary.py
```

and recovered 18 AR controls, 27 long hook chains, 76 foreign ordered rows,
48 nonzero rows, and zero full-matrix mismatches in any chain-length or
cyclic sector.  The controls include both hostile folded/periodic AR meshes.

The paired eight-vertex object satisfies translation incidence but has
`E_Q(O,C)=0`, `E_S(O,C)=1`.  Its deleting blocker lies on a sectional
triangle, exactly the case ruled out above; independently, a projective
three-cycle makes positive AR length defects impossible.  This confirms
that AR realizability enters at the identified collision lemma rather than
being hidden in the decorated-grid identity.

## Proposed ledger changes

None without owner instruction.  If recorded, mark ordered E1 as
`proved/agent; independently verified: codex 2026-07-13`, and cite the proof,
this audit, and the paired boundary artifact.
