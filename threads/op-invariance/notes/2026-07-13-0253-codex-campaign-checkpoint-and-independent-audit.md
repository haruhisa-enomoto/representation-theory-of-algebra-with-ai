Date: 2026-07-13 02:53 JST
Agent: codex
Type: handoff

# OP campaign checkpoint: new class theorems, two AR scattering gates, and the exact surviving boundary

## 0. Verdict

General OP and corank four remain open.  This campaign nevertheless produced
four theorem-level advances, two sharp corrections, and a literature-based
localization of the remaining corank-four problem.

The principal new results are:

1. **Finite-field Dynkin quotients.**  If `H` is a representation-finite
   hereditary algebra over a finite field and `A=H/I`, then graded OP holds
   for `A`.  In the folded ORT notation the common profile is

   ```text
   sum_(v in W_sigma, b <=_W v) q^(N_sigma-ell_sigma(v)).
   ```

   The independent audit in
   `2026-07-13-0140-codex-dqf-independent-audit-and-grading-repair.md`
   repairs a circular auxiliary induction by reading the folded grading
   directly from the ORT TeX source.  This is a genuine algebra class
   theorem, not a translation-quiver experiment.

2. **Extreme faithful coefficients.**  Over the algebraically closed field,
   faithful Q/S coefficients agree in absolute ranks `k<=3` and `k>=n-3`.
   Consequently FL1 holds whenever its faithful core size `m<=2` or its
   outsider number `r=n-m<=4`.  The coefficientwise annihilator induction
   and the one-inverse Green deletion formulas were independently audited
   without correction.

3. **Small tau-component classes.**  Every finite marked translation
   multiquiver with one `tau`-component has a reversal-invariant ladder
   profile.  If a connected acyclic loop-free multiplicity-free object has
   at most two components and full old-wall ladder coverage, it is only
   `A1`, one arrow, or the three-vertex `A2` AR path.  I independently
   checked the equality-orbit reflection in the one-component proof and the
   source-deletion/positive-part cancellation in the two-component proof;
   both pass.

4. **Two corank-four scattering gates.**  In a representation-finite AR
   quiver, every eligible odd chain incident with an ascent-active
   `tau`-component is a self-loop.  This gives the decorated scattering
   bijection and the strict nonperiodic completion rows

   ```text
   #A_0=#B_1,             #A_1=#B_0=0.
   ```

   Combining that theorem with an exact audit of every q5 fed-set exclusion
   proves, in valuation-one AR scope,

   ```text
   x_Q(O)=x_S(O)
   ```

   for the diagonal q5 self-exit count of every chain orbit `O` of length at
   least five.

These statements do not yet constitute a certified corank-four assembly.
In particular, the full folded/foreign ordered E1 flux and the replacement
assembly behind the scalar B4 formula have not been independently closed.

## 1. Independent audit of the q5 repair

The pure parity-rail proposal is false.  The six-vertex witness in
`2026-07-13-0234-codex-q5-self-exit-translation-quiver-counterexample.md`
satisfies the complete translation-incidence axiom but has

```text
x_Q=0,                 x_S=1.
```

A foreign oriented triangle suppresses only the Q base candidate.  The
three relevant mesh rows sum to the coordinate functional `ell(y_3)`, so
every mesh-additive vector has `ell(y_3)=0`; the witness is not an AR quiver.

I independently checked the repaired proof in
`2026-07-13-0245-codex-ar-q5-self-exit-balance.md`.  Its exact formula is

```text
x_Q(O)=r(O)-[y_(L-4)->y_(L-2)],
x_S(O)=r(O)-[y_2->y_4].
```

Here the two parity rails give the same raw candidate count `r(O)`.  The
case list is exhaustive:

- for even `L=2m`, the wall-to-wall odd rail is disjoint from the even rail;
  an even cycle of period `p>=2` contributes
  `r=1+floor((m-2)/p)`, while an even path contributes `r=1`;
- for odd `L=2m+1`, disjoint rails give `r=1`; merged rails with offset
  `c>=1` give `r=1+[c<=m-2]`.

Every non-base candidate survives.  A blocker back into its source would be
a 2-cycle with no `tau`-fixed member, contradicting Lemma D; a blocker into
the wall endpoint or a second feeder gives a CBHR transitive triangle.  For
the base candidate, Lemma D and CBHR remove all failures except the displayed
ascent arrow.  The strict wall itself is legal by Lemma X.

For even `L`, the two ascent positions lie on one `tau`-component and
propagate by two mesh rotations.  For odd `L`, they are respectively the
target/source activity indicators of the eligible odd edge; active
cross-isolation makes an edge incident with activity a self-loop, after which
the same propagation applies.  This proves the equality.  The repaired
verifier separately computes `r`, both ascent indicators, and both actual
`op_packet` counts on 25 genuine AR control orbits; all pass.  The computation
is a handedness/fold check, not proof input.

## 2. What Iyama and Brenner contributed

The literature was used as proof machinery rather than searched only for a
verbatim OP statement.

Iyama's `math/0311281` source was read from the downloaded TeX

```text
references/items/arxiv/math-0311281v1/source/CHAIN.tex.
```

It supplies the direct-sum-safe equivalence between quotient closure and
right rejectivity and the strict factor-ladder/Green interface.  The older
rejection-lemma paper has no usable embedded text, so its complete searchable
copy is the OCR derivative

```text
references/derived/text/iyama-generalization-rejection-lemma.ocr.txt.
```

Only the quiver diagrams required targeted page inspection.  The exact
methodological outputs are:

- rejectability is local in the marked valued translation subquiver;
- quotient AR meshes are reconstructed by principal compression followed by
  common-summand cancellation, with an exceptional self-loop case, not by
  induced vertex deletion;
- nonfaithful corank-four states reduce coefficientwise to quotient corank at
  most three;
- the faithful residue consists exactly of four-sets containing no nonempty
  two-sided rejectable subpacket.

Iyama's displayed at-most-four catalogue is announced with the word
“should” and is not proved in that source; it was not promoted to a
literature theorem.

Brenner's exact H1/H2 hammock criterion was checked from a full searchable
extraction.  Ambient projective-row/injective-column pairing does not descend
through principal compression, already for hereditary A3.  If `D` is the
principal set and `K` its complement, the paired rows differ precisely by
the two orientations of

```text
H_DK H_KK^(-1) H_KD.
```

Thus the useful new object is oriented exterior scattering, not an inherited
hammock involution.  The deterministic corrected generator found no profile
asymmetry among 1,774 genuine TQs profiled through eight vertices or among
233 generated H1/H2 cases through ten, but this remains bounded evidence.

## 3. Corrections and genuine-TQ search

The earlier 68 advertised asymmetric synthetic translation-quiver witnesses
all fail the defining incidence identity

```text
mult(y->x)=mult(tau(x)->y).
```

The old generator froze a mesh and later added successors to its translated
vertex.  Those records cannot support any translation-quiver counterexample
or axiom-independence claim.

The independent equality-orbit generator preserves the incidence identity
by construction.  Its exhaustive scopes contain every connected acyclic
topological presentation (with labeled duplication): multiplicity-free
through six vertices and multiplicity at most two through five.  No ladder
profile mismatch was found.  The recorded multiplicity-free total is
184,610 connected presentations through six vertices; the multiplicity-two
total through five is 199,808.  Constrained random searches and the fixed AR
corpus also found no mismatch.  These are exact computational scopes, not a
general theorem, and the cyclic six-vertex q5 witness explains why an
acyclic search cannot test every ambient-exclusion phenomenon.

The Auslander-coordinate notes also received a necessary handedness repair:
for right `A`-modules and `Gamma=End_A(G)^op`, Q corresponds to right
`Gamma`-projectivity of the coordinate ideal, while S corresponds to left
projectivity.  The moduli obstruction survives unchanged.

## 4. Exact surviving frontier

The best next corank-four target is no longer active scattering or diagonal
q5 balance.  It is the **folded foreign-component E1 flux**: prove that every
decorated foreign DR component meeting a folded chain contributes the same
signed boundary flux after reversal, with collision multiplicity retained.
The old one-run argument is false on the lollipop; the proof must use
decorated components and the now-proved activity/self-exit correction.

In parallel, the scalar B4 formula should be reassembled from its definitions
and independently audited after the failure of Lemma X'''.  The periodic and
nonperiodic `D5tau` sectors now balance, but those sector theorems should not
be advertised as B4 until the replacement formula's exhaustiveness and side
conditions are checked in one clean proof.

Outside corank four, the strongest class direction is to remove full coverage
from the two-`tau`-component theorem by proving a transfer identity for the
forced-kept rail pieces.  The strongest faithful direction remains the range

```text
m>=3,                 r>=5,
```

where the one-inverse Green margins require aggregate row/column cancellation
rather than a pointwise Nakayama label.

## Proposed ledger changes

None without owner instruction.  If the owner records this checkpoint, route
each theorem through its dedicated note and retain the following as open:
general OP, corank four, full ordered E1, the independently reassembled B4
formula, unrestricted FL1, and the all-two-component translation-quiver
profile identity.
