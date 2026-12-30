# Wall-orbit exchange: a proof program for the scalar trace identity

Date: 2026-07-27T23:06:39+09:00
Agent: claude
Thread: op-invariance
Depends on: claim 20 and its note
`2026-07-27-225335-trace-reduction-and-kernel-chain-duality.md`.

Target: the scalar trace identity `tr pi(w) = tr pi(w*)` for every word
`w` on the canonical automaton of a simply-laced Coxeter system.  By
claim 20 this closes the cyclic stratum O2 on every graph at once.  This
note fixes the combinatorial model, proves the core exchange
computations, and states the two remaining lemmas.

## 1. Terms as periodic runs

A term of `tr pi(w)`, `w = s_1...s_n`, is a pair `(b, x)`: a mask `b`
and a state `x` fixed by the composite `F_b`.  Unwinding: states `x_c`
at all `n` cuts, constant across omitted slots, stepping through the
automaton transition at selected slots, closing up after one pass, and
at each omitted slot with letter `t` the certificate `x_c in dom U_t`
(readability).  Weight `q^(#selected)`.

Iterating the closed run: the selected subword `v` spells a straight
period; write `u` for its element based at a fixed cut.  With
`x = A(u_0)` for any representative past `u_0` (`A(u) := {small beta :
u beta < 0}`, transitions right-multiplication), closure means
`A(u_0 u) = A(u_0)` and `l(u_0 u^m) = l(u_0) + m l(u)` for all m.

## 2. Walls, orbits, and the certificate dichotomy

The selected letters of the periodic run read a bi-infinite reduced
word `mu`.  Position `p` of `mu` carries the wall root `gamma_p`
(transport of its letter's simple root to the base cut); reducedness
says every `gamma_p` is positive until read and negative after, i.e.
each wall root crosses exactly once, at its own reading.  Periodicity:
`gamma_(p+|v|) = u gamma_p`, so the walls split into `|v|` u-orbits,
one per selected slot.

An omitted slot with letter `t` at cut `c` has certificate root
`rho` := transport of `alpha_t` to the base.  Two cases:

- `rho` is not a wall of `mu`: it is never inverted in either
  direction; the past-certificate (forward scan) and future-certificate
  (reversed scan) both hold.  Such markers impose no constraint on
  either side.
- `rho = gamma_(p_0)` for a unique reading time `p_0`.  Then the
  past-certificate holds iff `p_0` is strictly in the future of `c`,
  and the future-certificate holds iff strictly in the past.  This is
  the crossing dichotomy of claim 18 in exact positional form: every
  wall-marker is past-good or future-good, never both, never neither.

The certificate is periodic-invariant because shifting the cut by one
period moves the test root along its orbit equivariantly.

## 3. The exchange move

Let `(b, x)` be a term, and let an omitted slot `i` (letter `t`, cut
`c`) have its root read at a future time `p_0`, with connecting selected
segment `p` (as an element) and colliding letter `f` at slot `j`, so
that `t p f` drops length.  Then:

**(a) `t p = p f` as elements, both reduced of length `l(p)+1`.**
Since `tp` is reduced and `tpf` is not, the deletion hits `f`, giving
`tpf = p`, i.e. `tp = pf`.  Equivalently the transported root satisfies
`p alpha_f = alpha_t`: the collision wall pulled back to the cut is the
marker's root.

**(b) The exchange preserves the period element and reducedness.**
Exchange the mask bits of slots `i` and `j` (select `t`, deselect `f`).
The new period word spells `t p r = p f r =` the old period element
`u`, with the same length, hence is reduced.  Weight is preserved: one
bit in, one bit out.

**(c) The selected-part run survives.**  From `l(u_0 u) = l(u_0) +
l(u)` and prefix-additivity of reduced factorizations, every new prefix
is reduced from the same base, and closure is unchanged because the
element `u` is unchanged.  Run states change only at cuts strictly
inside the transit window `(c, p_0)`, where they differ by the
reflection in the exchanged root `gamma := p alpha_f`.

**(d) Distinct orbits do not interact.**  A simple reflection changes
the sign of a positive root only for the root itself; hence another
marker's certificate changes under the exchange only if its root equals
`gamma` — i.e. only markers on the same wall-orbit are affected.

**(e) The exchanged marker flips sides.**  After the exchange the root
`gamma` is read at time `c`; the new omitted slot `j` tests `gamma` at
a cut in the future of its new reading: its future-certificate holds
and its past-certificate fails.  So the exchange converts a past-only
marker into a future-only marker on the same orbit.

Worked instance (affine A2, `w = 0012`): the exchange sends the
forward term `(0111, x)` to the configuration whose reversed scan is
the term `(1101, y)` of `w* = 2100`, matching the recorded
mask-by-mask failure pairing exactly.  The induced state duality is
the affine involution `beta -> delta - beta` on small roots (state
`{alpha_0, alpha_2}` to `{alpha_1+alpha_2, alpha_0+alpha_1}`),
consistent with the He--Nie sigma-duality expectation.

**Weight rigidity per orbit.**  Each wall-orbit is read exactly once
per period no matter which of its slots does the reading, so the number
of selected slots equals the number of wall-orbits per period in every
configuration reachable by exchanges.  The q-grading is constant on
exchange classes — this is why the identity holds coefficientwise.

## 4. Remaining lemmas

**L1 (dictionary).**  Full bookkeeping of Section 2 including boundary
conventions (marker cut equal to a reading time cannot occur since cuts
and positions interleave), the multiplicity of fixed states over one
period structure, and the identification of forward terms of `w*` with
future-certificate configurations of `w` under run reversal.  All
ingredients are standard reduced-word combinatorics; this is a writing
task.

**L2 (exchange).**  Proved above, (a)-(e).

**L3 (global normalization).**  On each wall-orbit independently,
exchanges move the reading among the orbit's slot-instances; define the
normalization sending each past-side configuration to the corresponding
future-side configuration orbitwise, and prove: (i) exchanges on
distinct orbits commute (expected from (d): each exchange's effect on
the other's data is through states only, and only via the exchanged
root's reflection); (ii) the composite over all orbits is a
weight-preserving bijection terms(w) -> terms(w*); (iii) finiteness:
each orbit needs finitely many elementary exchanges (the reading moves
monotonically toward the markers' far side).

Proving L1 and L3 completes the scalar trace identity for all words on
all simply-laced canonical automata, hence by claim 20 the reversal
identity, the character identity `chi(pi_w) = chi(pi_(w^(-1)))` on all
straight periods, and with claims 15, 17, 18, 19 the cyclic-deck
stratum O2 in full.

## 5. Consistency checks against the computational record

- The exchange model predicts mask-by-mask failure exactly at
  configurations whose orbits carry past-only markers, with aggregate
  equality after orbitwise regrouping: matches `maskwise_probe`
  (failures start at words with a repeated letter adjacent to its own
  orbit's reading, e.g. `0012`).
- It predicts reversal invariance for arbitrary words, straight or not:
  matches `allword_reversal` (9515 words, zero failures).
- It predicts failure for random partial-map families (no wall/orbit
  geometry): matches the random-family refutations.
- It predicts the q-weight rigidity: the identity holds per q-degree,
  as observed at level B.
